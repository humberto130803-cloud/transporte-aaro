from __future__ import annotations

import asyncio
import random
import signal
from datetime import datetime, timedelta
from pathlib import Path

from rich.console import Console

from .db import Database
from .models import Listing, SavedSearch
from .notify import NotifyError, TelegramNotifier
from .scraper import fetch_listings

console = Console()


async def _run_one(
    db: Database,
    search: SavedSearch,
    storage_state: Path,
    notifier: TelegramNotifier | None,
    *,
    headless: bool,
    max_results: int,
) -> None:
    console.print(f"[cyan]>[/] {search.name}  ({search.query} · {search.location})")
    started = datetime.utcnow()
    try:
        listings = await fetch_listings(
            search.query,
            storage_state=storage_state,
            location=search.location,
            min_price=search.min_price,
            max_price=search.max_price,
            condition=search.condition,
            sort_by=search.sort_by,
            days_listed=search.days_listed,
            max_results=max_results,
            headless=headless,
        )
    except Exception as e:  # noqa: BLE001
        console.print(f"  [red]fetch failed:[/] {e}")
        db.mark_search_run(search.name, [], 0, started)
        return

    new_ids: list[str] = []
    new_listings: list[Listing] = []
    for lst in listings:
        if db.upsert_listing(lst):
            new_ids.append(lst.item_id)
            new_listings.append(lst)

    db.mark_search_run(search.name, new_ids, len(listings), started)

    if new_listings:
        console.print(f"  [green]{len(new_listings)} new[/] / {len(listings)} total")
    else:
        console.print(f"  [dim]no new · {len(listings)} seen[/]")

    if search.notify and notifier and new_listings:
        header = f"{search.name} · {search.location}"
        sent = 0
        for lst in new_listings:
            try:
                notifier.send_listing(lst, header=header)
                sent += 1
            except NotifyError as e:
                console.print(f"  [red]notify error:[/] {e}")
                break  # don't hammer a failing chat
        if sent:
            db.mark_search_notified(search.name, datetime.utcnow())
            console.print(f"  [magenta]pushed {sent} to Telegram[/]")


async def run_daemon(
    db: Database,
    storage_state: Path,
    notifier: TelegramNotifier | None,
    *,
    poll_interval: float = 30.0,
    headless: bool = True,
    max_results: int = 60,
    jitter_seconds: float = 8.0,
) -> None:
    stop = asyncio.Event()

    def _stop(*_: object) -> None:
        stop.set()

    try:
        loop = asyncio.get_running_loop()
        loop.add_signal_handler(signal.SIGINT, _stop)
        loop.add_signal_handler(signal.SIGTERM, _stop)
    except NotImplementedError:
        pass  # Windows

    console.print(
        f"[bold green]mpf daemon[/] started · polling every {poll_interval:.0f}s"
        + (" · Telegram ON" if notifier else " · Telegram OFF")
    )

    while not stop.is_set():
        now = datetime.utcnow()
        due: list[SavedSearch] = []
        for s in db.list_searches():
            if not s.interval_seconds:
                continue
            if s.last_run_at is None or now - s.last_run_at >= timedelta(
                seconds=s.interval_seconds
            ):
                due.append(s)

        for s in due:
            await _run_one(
                db, s, storage_state, notifier,
                headless=headless, max_results=max_results,
            )
            # small jitter between searches so we don't hammer FB in bursts
            await asyncio.sleep(random.uniform(2.0, 2.0 + jitter_seconds))

        try:
            await asyncio.wait_for(stop.wait(), timeout=poll_interval)
        except asyncio.TimeoutError:
            pass

    console.print("[yellow]daemon stopped[/]")
