# The World Today — 4 December 2026 in one picture

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/edojohn42-lab/makefun-news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/edojohn42-lab/makefun-news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

An entry for make.fun's **news-image-20261204** contest ("Sum up
4 December's world news in one image") — the bounty page is
[make.fun/bounty/news-image-20261204](https://make.fun/bounty/news-image-20261204).

`main.py` copies `entry.png` to the grader's `/output/entry.png`,
byte for byte. The image itself — a one-page newspaper front page —
is drawn by `draw.py` (flat vector style, PIL), so every headline is
crisp: Venezuela's González comes home, the embassy strike in Kyiv,
a peace force for Gaza, Nvidia's Senate hearing, the super El Niño
warning, Gaia's new Milky Way map, and a markets ticker.

Run it the way the grader does:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```
