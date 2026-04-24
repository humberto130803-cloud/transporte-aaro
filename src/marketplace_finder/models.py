from __future__ import annotations

from dataclasses import dataclass, field, asdict
from datetime import datetime
from typing import Any


@dataclass
class Listing:
    item_id: str
    url: str
    title: str | None
    price_text: str | None
    price_value: float | None
    currency: str | None
    location: str | None
    image_url: str | None
    raw_text: str
    query: str
    first_seen: datetime = field(default_factory=datetime.utcnow)
    last_seen: datetime = field(default_factory=datetime.utcnow)

    def to_json(self) -> dict[str, Any]:
        d = asdict(self)
        d["first_seen"] = self.first_seen.isoformat()
        d["last_seen"] = self.last_seen.isoformat()
        return d


@dataclass
class SavedSearch:
    name: str
    query: str
    location: str = "panamacity"
    min_price: float | None = None
    max_price: float | None = None
    condition: str | None = None  # "new", "used_like_new", "used_good", "used_fair"
    sort_by: str | None = None    # "creation_time_descend", "price_ascend", etc.
    days_listed: int | None = None
    interval_seconds: int | None = None  # how often the daemon re-runs it
    notify: bool = False                 # push to Telegram on new matches
    created_at: datetime = field(default_factory=datetime.utcnow)
    last_run_at: datetime | None = None
    last_notified_at: datetime | None = None
