# news-image-20261204

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/forfito10/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/forfito10/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

One 1024×1024 image summing up the world news of Friday, 4 December 2026 — six verified stories: Iran claims three tankers hit mines in the Strait of Hormuz, the US sheds 6,000 jobs while unemployment falls to 4.0%, Trump breaks ground at TSMC's fifth Arizona fab, Bitcoin sinks toward $50,000, SpaceX launches the MDA CHORUS radar satellites, and Russia expands military sites near Finland. `main.py` writes the image to `/output/entry.png` — deterministic, no network, no randomness. `build_image.py` is the Pillow program that drew it.

## The six stories (all first reported 4 Dec 2026)

- **Strait of Hormuz** — Iran's Revolutionary Guards say three oil tankers caught fire after hitting naval mines overnight; the claim is unverified, two more tankers turned back.
- **US economy** — Nonfarm payrolls fell 6,000 in November, against forecasts of a gain; unemployment edged down to 4.0%.
- **Arizona** — Trump breaks ground on TSMC's fifth Arizona fab; the chipmaker pledges $265bn in the US (not the $365bn he cited).
- **Markets** — Bitcoin falls to about $51,100, its lowest since August 2024, on quantum-encryption fears and an AI-stock sell-off.
- **Space** — SpaceX Falcon 9 launches two Canadian MDA CHORUS radar satellites from Cape Canaveral at 7:55 a.m. ET; the booster lands back on shore.
- **Europe** — Satellite images show Russia expanding five military sites from the Leningrad region to the Arctic, with new troop housing and training grounds.

Four more in brief: OpenAI's revenue run rate stuck near $50bn (WSJ), Woolworths misled shoppers with "Prices Dropped" deals (Federal Court), Kim Jong Un ends his first state visit to China, and Princeton PhD student Eva Yi Xie walks free from ICE detention.

Checked and left out: Nvidia's Senate grilling was 3 Dec, the UN famine warning for Sudan was 2 Dec, the record El Niño warning was 3 Dec, and Trump's 63 pardons were signed 3 Dec.

## Run it

```sh
python3 main.py
```

To redraw the image from scratch (needs Pillow, as on the build machine):

```sh
python3 build_image.py
```
