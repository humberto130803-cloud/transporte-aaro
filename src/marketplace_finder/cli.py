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
from .db import Database, parse_since
from .locations import DEFAULT_LOCATION, PANAMA_LOCATIONS
from .models import SavedSearch
from .scraper import fetch_listings

console = Console()

DATA_DIR = Path(os.environ.get("MPF_DATA_DIR", "data")).resolve()
STORAGE_STATE = DATA_DIR / "storage_state.json"
DB_PATH = DATA_DIR / "marketplace.sqlite"


def _db() -> Database:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    return Database(DB_PATH)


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
def watch_add(name, query, location, min_price, max_price, condition, sort_by, days_listed):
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
            )
        )
    finally:
        db.close()
    console.print(f"[green]Saved search:[/] {name}")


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
    for col in ("Name", "Query", "Location", "Min", "Max", "Condition", "Last run"):
        t.add_column(col)
    for s in searches:
        t.add_row(
            s.name,
            s.query,
            s.location,
            f"{s.min_price:g}" if s.min_price else "",
            f"{s.max_price:g}" if s.max_price else "",
            s.condition or "",
            s.last_run_at.isoformat(timespec="minutes") if s.last_run_at else "never",
        )
    console.print(t)


@watch.command("run")
@click.argument("name", required=False)
@click.option("--max-results", type=int, default=60, show_default=True)
@click.option("--headless/--headed", default=True)
@click.option("--json", "as_json", is_flag=True)
def watch_run(name: str | None, max_results: int, headless: bool, as_json: bool) -> None:
    """Run one saved search (or all of them) and print only NEW items."""
    _require_session()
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
            for lst in listings:
                if db.upsert_listing(lst):
                    new_ids.append(lst.item_id)
            db.mark_search_run(s.name, new_ids, len(listings), datetime.utcnow())
            new_rows = [lst.to_json() for lst in listings if lst.item_id in set(new_ids)]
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
