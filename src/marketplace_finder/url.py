from __future__ import annotations

from urllib.parse import urlencode

from .locations import DEFAULT_LOCATION

BASE = "https://www.facebook.com/marketplace"


def build_search_url(
    query: str,
    location: str = DEFAULT_LOCATION,
    *,
    min_price: float | None = None,
    max_price: float | None = None,
    condition: str | None = None,
    sort_by: str | None = None,
    days_listed: int | None = None,
    radius_km: int | None = None,
) -> str:
    params: dict[str, str] = {"query": query}
    if min_price is not None:
        params["minPrice"] = str(int(min_price))
    if max_price is not None:
        params["maxPrice"] = str(int(max_price))
    if condition:
        # FB accepts comma-separated list: new,used_like_new,used_good,used_fair
        params["itemCondition"] = condition
    if sort_by:
        params["sortBy"] = sort_by
    if days_listed:
        params["daysSinceListed"] = str(days_listed)
    if radius_km:
        params["radius"] = str(radius_km)
    params["exact"] = "false"
    return f"{BASE}/{location}/search?{urlencode(params)}"


def item_id_from_url(url: str) -> str | None:
    # /marketplace/item/1234567890/?...  -> 1234567890
    import re
    m = re.search(r"/marketplace/item/(\d+)", url)
    return m.group(1) if m else None
