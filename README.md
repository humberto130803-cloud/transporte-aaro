# Facebook Marketplace Finder (Panama)

A CLI for searching Facebook Marketplace listings in Panama, caching them
locally in SQLite, and surfacing only **new** matches across runs.

Built for authorized personal use on an account **you own**. Designed to be
driven interactively (you run `mpf search ...`) or by an AI assistant that
owns a shell (Claude can invoke it and summarize results for you).

---

## Risk, in plain terms

Facebook has no public Marketplace API and automated access violates their
Terms of Service. Even on your own account, aggressive scraping can result in:

- Checkpoints (phone/ID verification)
- Rate limits or temporary feature locks
- Permanent account suspension

To minimize that risk the tool:

1. Uses **your own interactive login** — no credentials ever live in code.
2. Runs a **real Chromium** with realistic locale (`es-PA`), timezone
   (`America/Panama`), UA, viewport and light anti-fingerprinting.
3. Adds **random jitter** between actions.
4. Does **not** run on a timer by default. You explicitly invoke `watch run`.

Do not run this on your primary account if losing it would matter. Keep
volumes modest (a handful of saved searches, checked a few times a day).

---

## Install

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e .
playwright install chromium
```

Python 3.10+ required.

---

## First-time login

```bash
mpf login
```

A Chromium window opens. Log into Facebook normally (solve 2FA/checkpoints
if any), then come back to the terminal and press Enter. Your session is
saved to `data/storage_state.json` (gitignored). Never commit that file.

---

## Usage

### One-shot search

```bash
mpf search "iphone 13" --max-price 500 --location panamacity
mpf search "nevera" --min-price 100 --max-price 400 --sort creation_time_descend
mpf search "rtx 3060" --condition used_good --days 7 --json
```

Useful flags:

- `--location` — Panama city slug (`mpf locations` to list)
- `--min-price` / `--max-price` — USD
- `--condition` — `new`, `used_like_new`, `used_good`, `used_fair`
- `--sort` — `creation_time_descend` (default), `price_ascend`, `price_descend`, `distance_ascend`, `best_match`
- `--days N` — only items listed in the last N days
- `--headed` — watch the browser live (debugging)
- `--json` — machine-readable output (for piping to an assistant)

### Saved searches (watches)

```bash
mpf watch add pc-gamer --query "rtx 3060" --max-price 800
mpf watch add fridge   --query "nevera inverter" --max-price 600
mpf watch list
mpf watch run                # run all, report only new items
mpf watch run pc-gamer --json
mpf watch remove fridge
```

`watch run` stores every seen `item_id` in SQLite, so re-running only reports
listings that weren't already in the cache.

### Querying the cache (no network)

```bash
mpf list --since 24h
mpf list --query "iphone 13" --max-price 450 --since 7d
mpf list --since 2h --json
```

`--since` accepts `Nm` / `Nh` / `Nd` or an ISO timestamp.

### List Panama location slugs

```bash
mpf locations
```

---

## Data layout

```
data/
├── storage_state.json   # your FB session  (gitignored)
└── marketplace.sqlite   # listings + saved searches  (gitignored)
```

Change the root with `MPF_DATA_DIR=/some/path mpf ...`.

---

## How Claude uses this

In a Claude Code session, once you've run `mpf login` once on this machine,
you can say things like:

> "Find me the best deals on a used iPhone 13 under $450 in Panama City,
>  only listings from the last 3 days."

Claude will run:

```bash
mpf search "iphone 13" --location panamacity --max-price 450 --days 3 --json
```

…parse the JSON, rank by price-per-condition, and summarize the top picks
with links. For recurring hunts, ask Claude to create a saved search and
then "run the pc-gamer watch and show me what's new."

---

## Troubleshooting

- **"No Facebook session"** — run `mpf login` first.
- **"No results" but you know listings exist** — try `--headed` and watch
  the browser; Marketplace sometimes shows an interstitial you need to
  dismiss once.
- **Prices don't parse** — Panama prices use both `$` (USD) and `B/.` (PAB).
  Both are supported; anything else falls back to the raw text with no numeric
  value.
- **Account got checkpointed** — stop running the tool for a day, log in via
  a real browser, clear the checkpoint, then `mpf login` again.

---

## Legal / ethical

This tool is for personal use on accounts the operator controls.
Do not use it to:

- Harvest listings at scale for resale.
- Collect personal information from sellers.
- Operate multiple accounts or evade account-level rate limits.

You are responsible for how you use it.
