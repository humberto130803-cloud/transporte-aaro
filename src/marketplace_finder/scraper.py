from __future__ import annotations

import asyncio
import re
from datetime import datetime
from pathlib import Path
from urllib.parse import urljoin

from playwright.async_api import TimeoutError as PWTimeout

from .browser import jitter, marketplace_context
from .models import Listing
from .url import build_search_url, item_id_from_url

PRICE_RE = re.compile(r"(B/\.?|US\$|\$)\s*([\d.,]+)", re.IGNORECASE)
# Marketplace card selector — anchor into /marketplace/item/<id>/
CARD_SELECTOR = 'a[href*="/marketplace/item/"]'


def _parse_price(text: str) -> tuple[str | None, float | None, str | None]:
    m = PRICE_RE.search(text)
    if not m:
        return None, None, None
    raw = m.group(0).strip()
    symbol = m.group(1)
    num = m.group(2).replace(",", "")
    # Handle "1.299" European style vs "1,299"
    try:
        value = float(num)
    except ValueError:
        return raw, None, None
    currency = "USD" if symbol in ("$", "US$") else "PAB" if symbol.startswith("B/") else None
    return raw, value, currency


def _first_line(text: str, *, skip: str | None = None) -> str | None:
    for line in (ln.strip() for ln in text.splitlines()):
        if not line:
            continue
        if skip and line == skip:
            continue
        return line
    return None


async def _auto_scroll(page, rounds: int, delay_ms: int = 800) -> None:
    for _ in range(rounds):
        await page.evaluate("window.scrollBy(0, document.body.scrollHeight)")
        await asyncio.sleep(delay_ms / 1000)


async def fetch_listings(
    query: str,
    *,
    storage_state: Path,
    location: str = "panamacity",
    min_price: float | None = None,
    max_price: float | None = None,
    condition: str | None = None,
    sort_by: str | None = None,
    days_listed: int | None = None,
    max_results: int = 60,
    scroll_rounds: int = 4,
    headless: bool = True,
) -> list[Listing]:
    url = build_search_url(
        query,
        location=location,
        min_price=min_price,
        max_price=max_price,
        condition=condition,
        sort_by=sort_by,
        days_listed=days_listed,
    )

    async with marketplace_context(storage_state, headless=headless) as (ctx, page):
        await page.goto(url, wait_until="domcontentloaded", timeout=45_000)
        await jitter(800, 1600)

        # Cookie/consent banner — best effort.
        for label in ("Allow all cookies", "Permitir todas", "Permitir todo"):
            try:
                await page.get_by_role("button", name=label).click(timeout=1500)
                break
            except Exception:
                pass

        # Wait for at least one item card.
        try:
            await page.wait_for_selector(CARD_SELECTOR, timeout=20_000)
        except PWTimeout:
            return []

        await _auto_scroll(page, rounds=scroll_rounds)
        await jitter(400, 900)

        anchors = page.locator(CARD_SELECTOR)
        count = await anchors.count()

        seen_ids: set[str] = set()
        out: list[Listing] = []
        now = datetime.utcnow()

        for i in range(count):
            if len(out) >= max_results:
                break
            a = anchors.nth(i)
            href = await a.get_attribute("href")
            if not href:
                continue
            full_url = urljoin("https://www.facebook.com", href.split("?")[0])
            item_id = item_id_from_url(full_url)
            if not item_id or item_id in seen_ids:
                continue
            seen_ids.add(item_id)

            # Grab visible text of the card.
            try:
                text = (await a.inner_text(timeout=2000)).strip()
            except Exception:
                continue
            # Try an image inside the card.
            img_url: str | None = None
            try:
                img = a.locator("img").first
                if await img.count() > 0:
                    img_url = await img.get_attribute("src")
            except Exception:
                pass

            price_text, price_value, currency = _parse_price(text)
            title = _first_line(text, skip=price_text) if price_text else _first_line(text)
            # FB often has title on line 2 and location on last line.
            lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
            location_line = lines[-1] if len(lines) >= 3 else None
            if location_line and (location_line == title or location_line == price_text):
                location_line = None

            out.append(
                Listing(
                    item_id=item_id,
                    url=full_url,
                    title=title,
                    price_text=price_text,
                    price_value=price_value,
                    currency=currency,
                    location=location_line,
                    image_url=img_url,
                    raw_text=text,
                    query=query,
                    first_seen=now,
                    last_seen=now,
                )
            )

        return out
