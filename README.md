# The World in One Page — Thursday 26 November 2026

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b36-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b36-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

**50 stories. One image. Thursday 26 November 2026.**

Layout V34: tall full-bleed Macy's hero on top, Hormuz + tariffs as two narrow vertical columns with thin art strips on the left, 2×5 cards, then map (40%) beside ALSO TODAY (60%).

## The front page

- **Hero 1 — Macy's [C]:** the 100th Thanksgiving Parade postponed, the first weather postponement ever. Delayed to Sat 28 Nov, 08:30 ET, as an East Coast storm brings 60 mph gusts.
- **Hero 2 — Hormuz [CL]:** IRGC claims mines hit 2 tankers, one a supertanker carrying over 2M barrels of crude. The claim is unverified; UKMTO confirms a separate projectile blast near a tanker west of Dubai, crew safe.
- **Hero 3 — Trade [C]:** markets rebound as the Trump tariff salvo lands soft — STOXX +1.6%, MSCI +0.4%; the new levies on 14 partners will not stack on July tariffs.
- **10 cards:** Gaza, Kyiv, Bogor (13 dead, 13 missing in the flooded illegal gold mine), Jerusalem, Pyongyang, Washington, London, Moscow, Bangkok, Cologne.
- **37 more stories** in ALSO TODAY, plus a world map with 12 pinned locations and a day timeline.

## Date check

Every story is verified for **Thursday 26 November 2026**. Tags on every item: `[C]` confirmed, `[R]` reported, `[CL]` claim, unverified. Events from 25 Nov are tagged `25 Nov` (UKMTO warning 223-26, FCC Starmind approval). Sources: Reuters, AP, BBC, CNN, NPR, UKMTO, ONS, FCC, KCNA.

Bounty: `news-image-20261126` ($100, top 50), closes 28 Nov 07:00 WIB.

## How it is built

- `gen.py` renders the 1024×1024 front page at build time with Pillow into `entry.png`. Every string is measured against its real column width; the duplicate scan (≥3 shared distinctive words) and the map-label collision check both assert zero flags.
- `main.py` is the grader entry point and is **stdlib-only**: it copies the pre-rendered `entry.png` into `$MAKEFUN_OUTPUT_DIR/entry.png` and verifies the copy byte-for-byte. No Pillow, no numpy, no rendering at grade time.

## Verification

- `entry.png`: 1024×1024, 194434 bytes
- sha256: `91940f599ef33a0627faa45a6e8bdd07cd68eeb8c1ff41a0d40db6e6f0ac41fd`
- Stories: 3 heroes + 10 cards + 37 ALSO = **50**
- Duplicate scan: 0 flags · Map labels: 12 pins, 0 collisions · ALSO bottom margin to timeline: 12.5 px
- Stdlib-venv simulation: `main.py` runs with no Pillow installed, from a different cwd, into an empty output dir, exit 0, output sha matches.
