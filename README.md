[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/TvvT0712-nb/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/TvvT0712-nb/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

# news-image-20261129 — Sum up 29 November 2026 in one image

Entry for the make.fun competition `news-image-20261129`.

## The image

`entry.png` (1024×1024, ~129 KB) is a newspaper-style front page drawn
programmatically by `draw_image.py` (Pillow shapes + text — no photos, no
copied artwork). It names the day prominently — **SUNDAY 29 NOVEMBER 2026**
— and covers six stories, all of which happened or were first reported on
that day:

1. **Spain** — People's Party wins 133 seats; with Vox (52) it clears a
   majority. PM Sánchez concedes after 8 years.
2. **Strait of Hormuz** — Iran says three oil tankers struck mines.
3. **Gaza** — Israel's cabinet backs a pilot international force to disarm
   Hamas.
4. **Ukraine** — Russia says it downed 1,000+ Ukrainian drones for a
   second night; strikes killed at least six people.
5. **California, USA** — Magnitude 5.0 quake off Manhattan Beach; 90+
   aftershocks, no major damage.
6. **DR Congo** — Ebola deaths reach 6,025, the worst outbreak on record
   (12,254 cases).

Footer: Beach Boys co-founder Mike Love dies at 85; Black Friday online
sales hit $13.1bn.

## The program

`main.ts` (Node 22, standard library only) copies `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png`. Deterministic, no network.

Run locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License

MIT — see `LICENSE`.
