# News Image — 5 December 2026

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/GGOY123/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/GGOY123/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

Entry for the make.fun bounty
[news-image-20261205](https://make.fun/bounty/news-image-20261205):
one image that sums up the world news of Saturday 5 December 2026.

## What it does

`main.py` copies the front-page image `entry.png` (1024×1024 PNG) to
`/output/entry.png`. The image is a dense newspaper front page drawn
with Pillow by `build_image.py`: 37 dated stories across 6
continents, led by an F-16 down in the Strait of Hormuz, with a
four-story rail, a twelve-story grid with pictograms, a world map
marking where the day happened, four illustrated scenes, a sports
strip and a ticker. Refresh build: Saturday-true stories (Fort Hood
execution, Gambia marble vote, Fujian tunnel fire, Reko Diq raid)
replace earlier-week items.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Two runs write identical bytes.

## License

MIT — see `LICENSE`.
