from __future__ import annotations

import os
from pathlib import Path


def _parse_env_file(path: Path) -> dict[str, str]:
    out: dict[str, str] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        key = key.strip()
        value = value.strip()
        if (value.startswith('"') and value.endswith('"')) or (
            value.startswith("'") and value.endswith("'")
        ):
            value = value[1:-1]
        out[key] = value
    return out


def load_env(data_dir: Path) -> None:
    """Populate os.environ from data/.env and ./.env without overwriting existing."""
    for candidate in (data_dir / ".env", Path.cwd() / ".env"):
        if candidate.exists():
            for k, v in _parse_env_file(candidate).items():
                os.environ.setdefault(k, v)
