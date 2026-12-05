# World News — 5 December 2026

![badge](https://make.fun/badge/news-image-20261205/ahk010/world-news-20261205/rank.svg) ![badge](https://make.fun/badge/news-image-20261205/ahk010/world-news-20261205/reward.svg)

This repository contains the 1024×1024 image entry for the 5 December 2026 "World News" image.

The image composes six panels into a single square image. Panels and topics:

- RUSSIA — Nuclear center blast kills 5
- SPACE — China tests orbital weapon
- MARKETS — Nvidia shock sinks stocks
- MIDDLE EAST — Trump backs Israel on Iran
- AFRICA — Gambia votes for president
- EUROPE — Paris suspends 108 aides

Files of interest in the repo root:

- entry.png — generated 1024×1024 PNG
- main.py — verifier and copier
- tools/compose.py — composes the panels into entry.png using Pillow
- tools/test_entry.py — basic automated checks

How to run

1. Generate the image:

   python3 tools/compose.py

2. Copy to output directory (default /output) or override MAKEFUN_OUTPUT_DIR:

   MAKEFUN_OUTPUT_DIR=out python3 main.py

3. Run the automated checks:

   python3 tools/test_entry.py

main.py supports --verify to only validate entry.png without copying.

License: MIT
