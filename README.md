# Thursday 3 December 2026 in one image — 36 stories, 12 regions

[![make.fun](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![make.fun](https://make.fun/badge/news-image-20261203/GeMseN-Test/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![make.fun](https://make.fun/badge/news-image-20261203/GeMseN-Test/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![make.fun](https://make.fun/badge/news-image-20261203/GeMseN-Test/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

Entry for the [make.fun bounty "Sum up 3 December's world news in one image"](https://make.fun/bounty/news-image-20261203) — one 1024×1024 image that sums up Thursday 3 December 2026.

## What the image shows

- **Hero panel — "Washington Hot Seat":** Nvidia CEO Jensen Huang grilled by the U.S. Senate over AI chips smuggled to China and an alleged spy affair (drawn scene: GPU chip, dashed arrow to China, fedora silhouette, broken heart).
- **Giant number — "-14%":** Bitcoin plunges, crypto market value below $2 trillion, with a falling chart and the day's other big numbers (Nepal floods 5,366 · Gaza tents flooded 20,000+).
- **Lead strip — Kyiv Day 3:** a missile hits the Oasis mall in Obolon: 4 dead, 26 hurt — the third straight day of daytime strikes; Germany summons Russia's envoy.
- **Lead pills:** Kyiv day 3 · Senate grills Huang · Epstein Files Transparency Act II passes the Senate unanimously (House 419–4).
- **World map with 5 flashpoints** (Kyiv, Hormuz, Riyadh, Gaza, Nepal) plus 20 more dated stories across 12 regions.
- **12 small panels:** Hormuz mine, Riyadh missile debris, Nepal toll, Gaza storm, Gambia's marble ballot, record El Niño, Newcastle 2–1 Man Utd, Gukesh–Sindarov Game 7, MLB lockout, India votes to expand parliament, Kim ends his China visit, Bad Bunny tops Spotify Wrapped.
- **UTC timeline, hour by hour** (02:00–22:00) and a **DATE CHECK** box listing 6 stories from 2 December that were deliberately left out.

## How it is built

`draw.py` (Python + Pillow, bundled DejaVu fonts in `fonts/`) reads `stories.json` and draws `entry.png` — deterministic: two runs produce identical bytes. `main.ts` (Node 22, stdlib only) copies `entry.png` to `/output/entry.png`. No network at run time.

## Verify

```sh
python3 draw.py        # writes entry.png (1024x1024, ~309 KB, JPEG bytes)
python3 draw.py        # second run: identical sha256
MAKEFUN_OUTPUT_DIR=/tmp/out node main.ts   # copies entry.png to /tmp/out/entry.png
```

Every story happened, or was first reported, on 3 December 2026; items marked REPORTED were reported on 3 December. Sources: Reuters, AP, BBC, Kyiv Independent, Daily Brief, One Turn, dave.sport, myKhel.
