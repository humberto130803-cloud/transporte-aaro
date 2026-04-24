from __future__ import annotations

import os
from dataclasses import dataclass
from typing import Any

import httpx

from .models import Listing


class NotifyError(RuntimeError):
    pass


@dataclass
class TelegramConfig:
    bot_token: str
    chat_id: str

    @classmethod
    def from_env(cls) -> "TelegramConfig | None":
        token = os.environ.get("MPF_TELEGRAM_BOT_TOKEN")
        chat = os.environ.get("MPF_TELEGRAM_CHAT_ID")
        if not token or not chat:
            return None
        return cls(bot_token=token, chat_id=chat)


def _escape_html(s: str) -> str:
    return (
        s.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
    )


class TelegramNotifier:
    def __init__(self, cfg: TelegramConfig, *, timeout: float = 10.0) -> None:
        self.cfg = cfg
        self.base = f"https://api.telegram.org/bot{cfg.bot_token}"
        self.timeout = timeout

    def _post(self, method: str, payload: dict[str, Any]) -> dict[str, Any]:
        resp = httpx.post(f"{self.base}/{method}", json=payload, timeout=self.timeout)
        try:
            data = resp.json()
        except Exception:
            resp.raise_for_status()
            raise NotifyError(f"Telegram {method} returned non-JSON")
        if not data.get("ok"):
            raise NotifyError(
                f"Telegram {method} failed: {data.get('description', data)}"
            )
        return data.get("result", {})

    def send_message(
        self,
        text: str,
        *,
        parse_mode: str = "HTML",
        disable_preview: bool = False,
    ) -> None:
        self._post(
            "sendMessage",
            {
                "chat_id": self.cfg.chat_id,
                "text": text,
                "parse_mode": parse_mode,
                "disable_web_page_preview": disable_preview,
            },
        )

    def send_listing(self, listing: Listing, *, header: str | None = None) -> None:
        title = _escape_html(listing.title or "(sin título)")
        price = _escape_html(listing.price_text or "precio no listado")
        location = _escape_html(listing.location or "")
        head = f"<b>{_escape_html(header)}</b>\n" if header else ""
        caption = (
            f"{head}<b>{title}</b>\n"
            f"{price}{' · ' + location if location else ''}\n"
            f'<a href="{listing.url}">Abrir en Marketplace</a>'
        )
        if listing.image_url:
            try:
                self._post(
                    "sendPhoto",
                    {
                        "chat_id": self.cfg.chat_id,
                        "photo": listing.image_url,
                        "caption": caption,
                        "parse_mode": "HTML",
                    },
                )
                return
            except NotifyError:
                pass  # fall through to text
        self.send_message(caption)

    def ping(self) -> None:
        self.send_message("mpf · Telegram connection OK.")

    def discover_chat_id(self) -> list[dict[str, Any]]:
        resp = httpx.get(f"{self.base}/getUpdates", timeout=self.timeout).json()
        if not resp.get("ok"):
            raise NotifyError(str(resp))
        out: list[dict[str, Any]] = []
        for update in resp.get("result", []):
            msg = update.get("message") or update.get("edited_message")
            if not msg:
                continue
            chat = msg.get("chat", {})
            out.append(
                {
                    "chat_id": chat.get("id"),
                    "chat_type": chat.get("type"),
                    "from": msg.get("from", {}).get("username")
                    or msg.get("from", {}).get("first_name"),
                    "text": msg.get("text"),
                }
            )
        return out
