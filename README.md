# News Image — 5 December 2026

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/news-image-20261205)

Entry for the make.fun bounty
[news-image-20261205](https://make.fun/bounty/news-image-20261205):
one image that sums up the world news of Saturday 5 December 2026.

## What it does

`main.py` copies the front-page image `entry.png` (1024×1024 PNG) to
`/output/entry.png`. The image is a newspaper front page drawn with
Pillow by `build_image.py`: a leaflet plane over Havana as the lead,
with Eisenkot's emergency-government vow, the allies' shadow-fleet
move, India's rate hike to 6%, and Gaza's flooded tents below.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Two runs write identical bytes.

## License

MIT — see `LICENSE`.
