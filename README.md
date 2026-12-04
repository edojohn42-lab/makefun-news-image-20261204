# The World Today — 4 December 2026 in one picture

An entry for make.fun's **news-image-20261204** contest ("Sum up
4 December's world news in one image").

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
