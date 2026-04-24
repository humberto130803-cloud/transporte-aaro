from __future__ import annotations

import random
from contextlib import asynccontextmanager
from pathlib import Path
from typing import AsyncIterator

from playwright.async_api import BrowserContext, Page, async_playwright

# Realistic UA — keep Chrome major in sync with your installed Playwright chromium
DEFAULT_UA = (
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
)

# Panama viewport default
DEFAULT_VIEWPORT = {"width": 1366, "height": 850}


async def _apply_stealth(context: BrowserContext) -> None:
    """Minimal anti-fingerprinting patches.

    We avoid playwright-stealth (extra dep, can break) and apply just the
    pieces that matter: webdriver flag, languages, plugins length, chrome obj.
    """
    await context.add_init_script(
        """
        Object.defineProperty(navigator, 'webdriver', { get: () => undefined });
        Object.defineProperty(navigator, 'languages', { get: () => ['es-PA','es','en'] });
        Object.defineProperty(navigator, 'plugins', { get: () => [1,2,3,4,5] });
        window.chrome = window.chrome || { runtime: {} };
        const origQuery = navigator.permissions && navigator.permissions.query;
        if (origQuery) {
          navigator.permissions.query = (p) =>
            p && p.name === 'notifications'
              ? Promise.resolve({ state: Notification.permission })
              : origQuery(p);
        }
        """
    )


@asynccontextmanager
async def marketplace_context(
    storage_state: Path,
    *,
    headless: bool = True,
    locale: str = "es-PA",
    timezone: str = "America/Panama",
) -> AsyncIterator[tuple[BrowserContext, Page]]:
    """Launch Chromium and yield (context, page).

    Uses storage_state if it exists (created by `mpf login`).
    """
    async with async_playwright() as pw:
        browser = await pw.chromium.launch(
            headless=headless,
            args=[
                "--disable-blink-features=AutomationControlled",
                "--disable-features=IsolateOrigins,site-per-process",
            ],
        )
        context_kwargs: dict = {
            "user_agent": DEFAULT_UA,
            "viewport": DEFAULT_VIEWPORT,
            "locale": locale,
            "timezone_id": timezone,
        }
        if storage_state.exists():
            context_kwargs["storage_state"] = str(storage_state)

        context = await browser.new_context(**context_kwargs)
        await _apply_stealth(context)
        page = await context.new_page()
        try:
            yield context, page
        finally:
            await context.close()
            await browser.close()


async def jitter(min_ms: int = 400, max_ms: int = 1600) -> None:
    import asyncio
    await asyncio.sleep(random.uniform(min_ms, max_ms) / 1000)


async def interactive_login(storage_state: Path) -> None:
    """Open a headed browser, wait for the user to log in, save storage."""
    print(
        "Opening a browser window. Log into Facebook normally, solve any "
        "checkpoints, then come back to the terminal and press Enter.\n"
    )
    async with async_playwright() as pw:
        browser = await pw.chromium.launch(headless=False)
        context = await browser.new_context(
            user_agent=DEFAULT_UA,
            viewport=DEFAULT_VIEWPORT,
            locale="es-PA",
            timezone_id="America/Panama",
        )
        await _apply_stealth(context)
        page = await context.new_page()
        await page.goto("https://www.facebook.com/login", wait_until="domcontentloaded")
        input("Press Enter here once you are logged in and see your feed... ")
        await context.storage_state(path=str(storage_state))
        print(f"Saved session to {storage_state}")
        await context.close()
        await browser.close()
