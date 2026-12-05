# Notes — news-image-20261204 (acct058)

## What this entry is

A single 1024×1024 PNG newspaper page covering Friday 4 December 2026:
42 verified stories (15 drawn heroes + 27 in brief), a real-coastline
world map with numbered pins, a numbers strip, a UTC timeline, and a
date-check box that names what was deliberately left out (events from
other days).

## How the image was made

The page was rendered from a behavior spec: header, ticker, numbers
strip, UTC bar, three big heroes, twelve small heroes, an "also on
Friday" panel, a map panel, a date-check box, and a sources footer.
The 15 hero illustrations are flat drawn scenes (no faces, no victims,
no blood, no logos). The Bitcoin panel shows the verified full-day
chart: a downtrend from $53k to a $42k low, with one green bounce.
The map uses Natural Earth 110m land outlines in an equirectangular
projection, so every pin sits on true geography.

## How the entrypoint works

`main.py` is a copy entrypoint: it copies the pre-rendered `entry.png`
that ships in this repo into the grader's output directory
(`$MAKEFUN_OUTPUT_DIR`, else a temp folder) and verifies the byte
count. Standard library only.

## Verification done locally

- `entry.png` sha256 matches the rollout manifest for acct058.
- `python3 main.py` exits 0 and the copied file is byte-identical.
- No font files are committed (`git ls-files | grep -i -E "ttf|otf"`
  is empty).
