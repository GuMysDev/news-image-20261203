# The World in One Image — 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/GuMysDev/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/GuMysDev/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

One image summing up the world's news of Thursday 3 December 2026, in the style of a newspaper front page. The headline is the Russian strikes on Ukraine; the six stories below it cover the death of Warren Buffett at 96, the US Senate passing the Epstein files bill, Xi and Kim pledging closer ties, Rubio warning the war could spread, the Nvidia chief grilled on China chips, and the Pope condemning West Bank attacks. A short "Also on 3 December" strip adds Ebola, the California storm, the El Salvador mass trial, the Cape Town case, Estonia, and US Treasury yields. Every story on the page happened or was first reported on 3 December 2026.

## Files

- `main.py` — the entrypoint, standard library only. It copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` and checks the copy is a PNG within 1 MiB and 1024x1024.
- `entry.png` — the image, 1024x1024 PNG, 117201 bytes.
- `LICENSE` — MIT.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Run it twice and the two outputs are byte-identical.

[Sum up 3 December's world news in one image](https://make.fun/bounty/news-image-20261203) on make.fun.
