# world-news-20261205

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

A Python program that sums up 5 December 2026's world news in one 1024x1024 image, entered in make.fun's "Sum up 5 December's world news in one image" bounty.

Six editorial illustrations in `assets/panels` are laid out by `tools/compose.py` into `entry.png`; `main.py` copies the image to the grader's output directory using only the Python standard library.

## Run it

```sh
python3 tools/compose.py && MAKEFUN_OUTPUT_DIR=out python3 main.py
```
