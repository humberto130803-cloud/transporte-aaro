from __future__ import annotations

import asyncio
import json
import os
from datetime import datetime
from pathlib import Path

import click
from rich.console import Console
from rich.table import Table

from .browser import interactive_login
from .config import load_env
from .daemon import run_daemon
from .db import Database, parse_duration, parse_since
from .locations import DEFAULT_LOCATION, PANAMA_LOCATIONS
from .models import SavedSearch
from .notify import NotifyError, TelegramConfig, TelegramNotifier
from .scraper import fetch_listings

console = Console()

DATA_DIR = Path(os.environ.get("MPF_DATA_DIR", "data")).resolve()
STORAGE_STATE = DATA_DIR / "storage_state.json"
DB_PATH = DATA_DIR / "marketplace.sqlite"


def _db() -> Database:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    load_env(DATA_DIR)
    return Database(DB_PATH)


def _notifier(required: bool = False) -> TelegramNotifier | None:
    load_env(DATA_DIR)
    cfg = TelegramConfig.from_env()
    if not cfg:
        if required:
            raise click.ClickException(
                "Telegram not configured. Set MPF_TELEGRAM_BOT_TOKEN and "
                "MPF_TELEGRAM_CHAT_ID (see `mpf notify setup`)."
            )
        return None
    return TelegramNotifier(cfg)


def _require_session() -> None:
    if not STORAGE_STATE.exists():
        raise click.ClickException(
            f"No Facebook session at {STORAGE_STATE}. Run `mpf login` first."
        )


def _render_table(rows: list[dict], title: str) -> None:
    t = Table(title=title, show_lines=False, header_style="bold")
    t.add_column("Price", style="green", no_wrap=True)
    t.add_column("Title", overflow="fold")
    t.add_column("Location", style="cyan", overflow="fold")
    t.add_column("URL", overflow="fold")
    for r in rows:
        t.add_row(
            r.get("price_text") or "—",
            (r.get("title") or "")[:80],
            (r.get("location") or "")[:30],
            r.get("url", ""),
        )
    console.print(t)


# ---------------------------------------------------------------------------


@click.group(help="Facebook Marketplace finder for Panama.")
@click.version_option()
def cli() -> None:
    pass


@cli.command()
def login() -> None:
    """Open a browser, log into Facebook, save session."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    asyncio.run(interactive_login(STORAGE_STATE))


@cli.command()
def locations() -> None:
    """List known Panama location slugs."""
    t = Table(title="Panama location slugs", header_style="bold")
    t.add_column("Slug")
    t.add_column("City")
    for slug, name in PANAMA_LOCATIONS.items():
        t.add_row(slug, name)
    console.print(t)


@cli.command()
@click.argument("query")
@click.option("--location", default=DEFAULT_LOCATION, show_default=True)
@click.option("--min-price", type=float)
@click.option("--max-price", type=float)
@click.option(
    "--condition",
    type=click.Choice(["new", "used_like_new", "used_good", "used_fair"]),
)
@click.option(
    "--sort",
    "sort_by",
    type=click.Choice(
        ["best_match", "creation_time_descend", "price_ascend", "price_descend",
         "distance_ascend"]
    ),
    default="creation_time_descend",
    show_default=True,
)
@click.option("--days", "days_listed", type=int, help="Only items listed in last N days")
@click.option("--max-results", type=int, default=60, show_default=True)
@click.option("--scroll-rounds", type=int, default=4, show_default=True)
@click.option("--headless/--headed", default=True, show_default=True)
@click.option("--json", "as_json", is_flag=True, help="Output JSON instead of a table")
@click.option("--save/--no-save", default=True, show_default=True,
              help="Persist results to the local DB")
def search(
    query: str,
    location: str,
    min_price: float | None,
    max_price: float | None,
    condition: str | None,
    sort_by: str,
    days_listed: int | None,
    max_results: int,
    scroll_rounds: int,
    headless: bool,
    as_json: bool,
    save: bool,
) -> None:
    """Run a one-shot Marketplace search."""
    _require_session()
    listings = asyncio.run(
        fetch_listings(
            query,
            storage_state=STORAGE_STATE,
            location=location,
            min_price=min_price,
            max_price=max_price,
            condition=condition,
            sort_by=sort_by,
            days_listed=days_listed,
            max_results=max_results,
            scroll_rounds=scroll_rounds,
            headless=headless,
        )
    )

    if save and listings:
        db = _db()
        try:
            for lst in listings:
                db.upsert_listing(lst)
        finally:
            db.close()

    rows = [lst.to_json() for lst in listings]
    if as_json:
        click.echo(json.dumps(rows, indent=2, ensure_ascii=False))
    else:
        _render_table(rows, title=f'"{query}" in {location} ({len(rows)} results)')


@cli.command("list")
@click.option("--query", help="Filter by query string used when it was fetched")
@click.option("--since", default="24h", show_default=True,
              help="e.g. 1h, 24h, 7d, or ISO timestamp")
@click.option("--min-price", type=float)
@click.option("--max-price", type=float)
@click.option("--limit", type=int, default=100, show_default=True)
@click.option("--json", "as_json", is_flag=True)
def list_cmd(
    query: str | None,
    since: str,
    min_price: float | None,
    max_price: float | None,
    limit: int,
    as_json: bool,
) -> None:
    """Query listings already cached locally."""
    db = _db()
    try:
        rows = db.find_listings(
            query=query,
            since=parse_since(since),
            min_price=min_price,
            max_price=max_price,
            limit=limit,
        )
    finally:
        db.close()
    if as_json:
        click.echo(json.dumps(rows, indent=2, ensure_ascii=False, default=str))
    else:
        _render_table(rows, title=f"Cached listings ({len(rows)})")


# --- watch subgroup -----------------------------------------------------


@cli.group()
def watch() -> None:
    """Saved searches that run on demand and report only NEW matches."""


@watch.command("add")
@click.argument("name")
@click.option("--query", required=True)
@click.option("--location", default=DEFAULT_LOCATION, show_default=True)
@click.option("--min-price", type=float)
@click.option("--max-price", type=float)
@click.option("--condition",
              type=click.Choice(["new", "used_like_new", "used_good", "used_fair"]))
@click.option("--sort", "sort_by", default="creation_time_descend", show_default=True)
@click.option("--days", "days_listed", type=int)
@click.option("--interval", "interval",
              help="Re-run every e.g. 30m, 1h, 2d. Required for `mpf daemon`.")
@click.option("--notify/--no-notify", default=True, show_default=True,
              help="Push new matches to Telegram.")
def watch_add(name, query, location, min_price, max_price, condition, sort_by,
              days_listed, interval, notify):
    interval_seconds = parse_duration(interval) if interval else None
    db = _db()
    try:
        db.save_search(
            SavedSearch(
                name=name,
                query=query,
                location=location,
                min_price=min_price,
                max_price=max_price,
                condition=condition,
                sort_by=sort_by,
                days_listed=days_listed,
                interval_seconds=interval_seconds,
                notify=notify,
            )
        )
    finally:
        db.close()
    extras = []
    if interval_seconds:
        extras.append(f"every {interval}")
    if notify:
        extras.append("notify=on")
    tag = f" ({', '.join(extras)})" if extras else ""
    console.print(f"[green]Saved search:[/] {name}{tag}")


@watch.command("remove")
@click.argument("name")
def watch_remove(name: str) -> None:
    db = _db()
    try:
        n = db.remove_search(name)
    finally:
        db.close()
    if n:
        console.print(f"[yellow]Removed:[/] {name}")
    else:
        raise click.ClickException(f"No saved search named '{name}'")


@watch.command("list")
def watch_list() -> None:
    db = _db()
    try:
        searches = db.list_searches()
    finally:
        db.close()
    t = Table(title="Saved searches", header_style="bold")
    for col in ("Name", "Query", "Location", "Min", "Max", "Every", "Notify", "Last run"):
        t.add_column(col)
    for s in searches:
        every = ""
        if s.interval_seconds:
            every = (
                f"{s.interval_seconds // 3600}h"
                if s.interval_seconds >= 3600
                else f"{s.interval_seconds // 60}m"
            )
        t.add_row(
            s.name,
            s.query,
            s.location,
            f"{s.min_price:g}" if s.min_price else "",
            f"{s.max_price:g}" if s.max_price else "",
            every,
            "on" if s.notify else "off",
            s.last_run_at.isoformat(timespec="minutes") if s.last_run_at else "never",
        )
    console.print(t)


@watch.command("run")
@click.argument("name", required=False)
@click.option("--max-results", type=int, default=60, show_default=True)
@click.option("--headless/--headed", default=True)
@click.option("--json", "as_json", is_flag=True)
@click.option("--notify/--no-notify", default=False, show_default=True,
              help="Push new matches to Telegram (requires env config).")
def watch_run(name: str | None, max_results: int, headless: bool,
              as_json: bool, notify: bool) -> None:
    """Run one saved search (or all of them) and print only NEW items."""
    _require_session()
    notifier = _notifier(required=notify) if notify else None
    db = _db()
    try:
        targets = [db.get_search(name)] if name else db.list_searches()
        targets = [t for t in targets if t]
        if not targets:
            raise click.ClickException("No saved searches to run.")

        summary: list[dict] = []
        for s in targets:
            listings = asyncio.run(
                fetch_listings(
                    s.query,
                    storage_state=STORAGE_STATE,
                    location=s.location,
                    min_price=s.min_price,
                    max_price=s.max_price,
                    condition=s.condition,
                    sort_by=s.sort_by,
                    days_listed=s.days_listed,
                    max_results=max_results,
                    headless=headless,
                )
            )
            new_ids: list[str] = []
            new_listings = []
            for lst in listings:
                if db.upsert_listing(lst):
                    new_ids.append(lst.item_id)
                    new_listings.append(lst)
            db.mark_search_run(s.name, new_ids, len(listings), datetime.utcnow())

            if notifier and s.notify and new_listings:
                header = f"{s.name} · {s.location}"
                for lst in new_listings:
                    try:
                        notifier.send_listing(lst, header=header)
                    except NotifyError as e:
                        console.print(f"[red]notify error:[/] {e}")
                        break
                db.mark_search_notified(s.name, datetime.utcnow())

            new_rows = [lst.to_json() for lst in new_listings]
            summary.append(
                {
                    "name": s.name,
                    "query": s.query,
                    "total": len(listings),
                    "new": len(new_ids),
                    "new_items": new_rows,
                }
            )
    finally:
        db.close()

    if as_json:
        click.echo(json.dumps(summary, indent=2, ensure_ascii=False, default=str))
        return

    for entry in summary:
        console.rule(f"[bold]{entry['name']}[/]  ({entry['new']} new / {entry['total']})")
        if entry["new_items"]:
            _render_table(entry["new_items"], title=f"New in '{entry['name']}'")
        else:
            console.print("[dim]No new listings.[/]")


# --- daemon -------------------------------------------------------------


@cli.command()
@click.option("--poll", default="30s", show_default=True,
              help="How often the scheduler checks for due searches.")
@click.option("--max-results", type=int, default=60, show_default=True)
@click.option("--headless/--headed", default=True, show_default=True)
def daemon(poll: str, max_results: int, headless: bool) -> None:
    """Run saved searches on their schedules and push new items to Telegram.

    Exits on Ctrl+C. Saved searches without `--interval` are ignored.
    """
    _require_session()
    notifier = _notifier(required=False)
    if notifier is None:
        console.print(
            "[yellow]Telegram not configured[/] — daemon will still run saved "
            "searches and update the local DB, but won't push notifications."
        )
    db = _db()
    try:
        asyncio.run(
            run_daemon(
                db,
                STORAGE_STATE,
                notifier,
                poll_interval=parse_duration(poll),
                headless=headless,
                max_results=max_results,
            )
        )
    finally:
        db.close()


# --- notify -------------------------------------------------------------


@cli.group()
def notify() -> None:
    """Configure / test Telegram notifications."""


@notify.command("test")
def notify_test() -> None:
    """Send a test message to your Telegram chat."""
    n = _notifier(required=True)
    n.ping()
    console.print("[green]Sent.[/] Check Telegram.")


@notify.command("setup")
def notify_setup() -> None:
    """Interactive Telegram setup wizard."""
    console.print(
        "\n[bold]Telegram setup[/]\n"
        "1. Open Telegram and message [cyan]@BotFather[/].\n"
        "2. Send [cyan]/newbot[/], pick a name, pick a username ending in 'bot'.\n"
        "3. BotFather replies with a [bold]bot token[/] — copy it.\n"
    )
    token = click.prompt("Paste your bot token", type=str, hide_input=True).strip()
    console.print(
        "\n4. Open your new bot in Telegram and send it any message "
        "(e.g. [cyan]/start[/] or 'hi').\n"
    )
    click.pause("Press any key once you've sent a message to the bot... ")

    cfg = TelegramConfig(bot_token=token, chat_id="0")
    probe = TelegramNotifier(cfg)
    try:
        updates = probe.discover_chat_id()
    except NotifyError as e:
        raise click.ClickException(str(e))
    if not updates:
        raise click.ClickException(
            "No messages received by the bot yet. Send it a message and re-run."
        )
    chat = updates[-1]
    chat_id = str(chat["chat_id"])
    console.print(f"Discovered chat id: [bold]{chat_id}[/] (from {chat.get('from')})")

    env_path = DATA_DIR / ".env"
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    lines = []
    if env_path.exists():
        lines = [
            ln for ln in env_path.read_text(encoding="utf-8").splitlines()
            if not ln.startswith("MPF_TELEGRAM_")
        ]
    lines.append(f"MPF_TELEGRAM_BOT_TOKEN={token}")
    lines.append(f"MPF_TELEGRAM_CHAT_ID={chat_id}")
    env_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    console.print(f"[green]Saved[/] Telegram config to {env_path}")

    # verify end-to-end
    real = TelegramNotifier(TelegramConfig(bot_token=token, chat_id=chat_id))
    try:
        real.ping()
        console.print("[green]Test message delivered.[/] You're set.")
    except NotifyError as e:
        raise click.ClickException(f"Test failed: {e}")
