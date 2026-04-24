from __future__ import annotations

import json
import sqlite3
from contextlib import contextmanager
from datetime import datetime, timedelta
from pathlib import Path
from typing import Iterator

from dateutil import parser as dateparser

from .models import Listing, SavedSearch

SCHEMA = """
CREATE TABLE IF NOT EXISTS listings (
    item_id        TEXT PRIMARY KEY,
    url            TEXT NOT NULL,
    title          TEXT,
    price_text     TEXT,
    price_value    REAL,
    currency       TEXT,
    location       TEXT,
    image_url      TEXT,
    raw_text       TEXT,
    query          TEXT,
    first_seen     TEXT NOT NULL,
    last_seen      TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_listings_last_seen  ON listings(last_seen);
CREATE INDEX IF NOT EXISTS idx_listings_query      ON listings(query);
CREATE INDEX IF NOT EXISTS idx_listings_price      ON listings(price_value);

CREATE TABLE IF NOT EXISTS saved_searches (
    name              TEXT PRIMARY KEY,
    query             TEXT NOT NULL,
    location          TEXT NOT NULL DEFAULT 'panamacity',
    min_price         REAL,
    max_price         REAL,
    condition         TEXT,
    sort_by           TEXT,
    days_listed       INTEGER,
    interval_seconds  INTEGER,
    notify            INTEGER NOT NULL DEFAULT 0,
    created_at        TEXT NOT NULL,
    last_run_at       TEXT,
    last_notified_at  TEXT
);

CREATE TABLE IF NOT EXISTS search_runs (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    saved_search  TEXT,
    ran_at        TEXT NOT NULL,
    new_count     INTEGER NOT NULL,
    total_count   INTEGER NOT NULL,
    new_item_ids  TEXT
);
"""


class Database:
    def __init__(self, path: Path) -> None:
        self.path = path
        path.parent.mkdir(parents=True, exist_ok=True)
        self._conn = sqlite3.connect(path, detect_types=sqlite3.PARSE_DECLTYPES)
        self._conn.row_factory = sqlite3.Row
        self._conn.executescript(SCHEMA)
        self._migrate()
        self._conn.commit()

    def _migrate(self) -> None:
        """Idempotent migrations for DBs created by earlier builds."""
        for ddl in (
            "ALTER TABLE saved_searches ADD COLUMN interval_seconds INTEGER",
            "ALTER TABLE saved_searches ADD COLUMN notify INTEGER NOT NULL DEFAULT 0",
            "ALTER TABLE saved_searches ADD COLUMN last_notified_at TEXT",
        ):
            try:
                self._conn.execute(ddl)
            except sqlite3.OperationalError:
                pass  # column already exists

    def close(self) -> None:
        self._conn.close()

    @contextmanager
    def tx(self) -> Iterator[sqlite3.Connection]:
        try:
            yield self._conn
            self._conn.commit()
        except Exception:
            self._conn.rollback()
            raise

    # ---- Listings -----------------------------------------------------

    def upsert_listing(self, listing: Listing) -> bool:
        """Insert new or refresh last_seen. Returns True if it was new."""
        cur = self._conn.execute(
            "SELECT item_id FROM listings WHERE item_id = ?", (listing.item_id,)
        )
        existed = cur.fetchone() is not None
        if existed:
            self._conn.execute(
                "UPDATE listings SET last_seen = ?, price_text = ?, price_value = ? "
                "WHERE item_id = ?",
                (
                    listing.last_seen.isoformat(),
                    listing.price_text,
                    listing.price_value,
                    listing.item_id,
                ),
            )
        else:
            self._conn.execute(
                "INSERT INTO listings(item_id, url, title, price_text, price_value, "
                "currency, location, image_url, raw_text, query, first_seen, last_seen) "
                "VALUES (?,?,?,?,?,?,?,?,?,?,?,?)",
                (
                    listing.item_id,
                    listing.url,
                    listing.title,
                    listing.price_text,
                    listing.price_value,
                    listing.currency,
                    listing.location,
                    listing.image_url,
                    listing.raw_text,
                    listing.query,
                    listing.first_seen.isoformat(),
                    listing.last_seen.isoformat(),
                ),
            )
        self._conn.commit()
        return not existed

    def find_listings(
        self,
        *,
        query: str | None = None,
        since: datetime | None = None,
        min_price: float | None = None,
        max_price: float | None = None,
        limit: int = 100,
    ) -> list[dict]:
        sql = "SELECT * FROM listings WHERE 1=1"
        args: list = []
        if query:
            sql += " AND query = ?"
            args.append(query)
        if since:
            sql += " AND last_seen >= ?"
            args.append(since.isoformat())
        if min_price is not None:
            sql += " AND price_value >= ?"
            args.append(min_price)
        if max_price is not None:
            sql += " AND price_value <= ?"
            args.append(max_price)
        sql += " ORDER BY last_seen DESC LIMIT ?"
        args.append(limit)
        return [dict(r) for r in self._conn.execute(sql, args).fetchall()]

    # ---- Saved searches ----------------------------------------------

    def save_search(self, s: SavedSearch) -> None:
        self._conn.execute(
            "INSERT OR REPLACE INTO saved_searches(name, query, location, min_price, "
            "max_price, condition, sort_by, days_listed, interval_seconds, notify, "
            "created_at, last_run_at, last_notified_at) "
            "VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)",
            (
                s.name,
                s.query,
                s.location,
                s.min_price,
                s.max_price,
                s.condition,
                s.sort_by,
                s.days_listed,
                s.interval_seconds,
                1 if s.notify else 0,
                s.created_at.isoformat(),
                s.last_run_at.isoformat() if s.last_run_at else None,
                s.last_notified_at.isoformat() if s.last_notified_at else None,
            ),
        )
        self._conn.commit()

    def mark_search_notified(self, name: str, at: datetime) -> None:
        self._conn.execute(
            "UPDATE saved_searches SET last_notified_at = ? WHERE name = ?",
            (at.isoformat(), name),
        )
        self._conn.commit()

    def remove_search(self, name: str) -> int:
        cur = self._conn.execute("DELETE FROM saved_searches WHERE name = ?", (name,))
        self._conn.commit()
        return cur.rowcount

    def list_searches(self) -> list[SavedSearch]:
        rows = self._conn.execute(
            "SELECT * FROM saved_searches ORDER BY name"
        ).fetchall()
        return [_row_to_search(r) for r in rows]

    def get_search(self, name: str) -> SavedSearch | None:
        r = self._conn.execute(
            "SELECT * FROM saved_searches WHERE name = ?", (name,)
        ).fetchone()
        return _row_to_search(r) if r else None

    def mark_search_run(
        self, name: str, new_ids: list[str], total: int, ran_at: datetime
    ) -> None:
        self._conn.execute(
            "UPDATE saved_searches SET last_run_at = ? WHERE name = ?",
            (ran_at.isoformat(), name),
        )
        self._conn.execute(
            "INSERT INTO search_runs(saved_search, ran_at, new_count, total_count, "
            "new_item_ids) VALUES (?,?,?,?,?)",
            (name, ran_at.isoformat(), len(new_ids), total, json.dumps(new_ids)),
        )
        self._conn.commit()


def _row_to_search(r: sqlite3.Row) -> SavedSearch:
    keys = r.keys()
    return SavedSearch(
        name=r["name"],
        query=r["query"],
        location=r["location"],
        min_price=r["min_price"],
        max_price=r["max_price"],
        condition=r["condition"],
        sort_by=r["sort_by"],
        days_listed=r["days_listed"],
        interval_seconds=r["interval_seconds"] if "interval_seconds" in keys else None,
        notify=bool(r["notify"]) if "notify" in keys else False,
        created_at=dateparser.isoparse(r["created_at"]),
        last_run_at=dateparser.isoparse(r["last_run_at"]) if r["last_run_at"] else None,
        last_notified_at=(
            dateparser.isoparse(r["last_notified_at"])
            if "last_notified_at" in keys and r["last_notified_at"]
            else None
        ),
    )


def parse_duration(s: str) -> int:
    """Return seconds. Accepts '30s', '15m', '1h', '2d', or raw seconds."""
    s = s.strip().lower()
    if s.endswith("s") and s[:-1].isdigit():
        return int(s[:-1])
    if s.endswith("m") and s[:-1].isdigit():
        return int(s[:-1]) * 60
    if s.endswith("h") and s[:-1].isdigit():
        return int(s[:-1]) * 3600
    if s.endswith("d") and s[:-1].isdigit():
        return int(s[:-1]) * 86400
    return int(s)


def parse_since(since: str) -> datetime:
    """Parse '1h', '24h', '7d', or ISO timestamp."""
    since = since.strip().lower()
    now = datetime.utcnow()
    if since.endswith("h") and since[:-1].isdigit():
        return now - timedelta(hours=int(since[:-1]))
    if since.endswith("d") and since[:-1].isdigit():
        return now - timedelta(days=int(since[:-1]))
    if since.endswith("m") and since[:-1].isdigit():
        return now - timedelta(minutes=int(since[:-1]))
    return dateparser.isoparse(since)
