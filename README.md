# THE WORLD TODAY — 25 November 2026

[![THE WORLD TODAY — news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125)
[![Dense front page — 50 stories, 10 regions](https://make.fun/badge/news-image-20261125/akbare12/news-25-b12-dense/rank.svg)](https://make.fun/bounty/news-image-20261125)
[![Make.fun bounty entry — news-image-20261125](https://make.fun/badge/news-image-20261125/akbare12/news-25-b12-dense/reward.svg)](https://make.fun/bounty/news-image-20261125)

Dense winner-template front page for the make.fun news-image bounty
**news-image-20261125** ($100, top-50, closes 27 Nov 2026 07:00 WIB).

## What's on the page

- **Hero trio across the top:** (1) Trump tariffs hit 14 partners, China at 20%;
  (2) AI chip selloff — Kospi −6.16% to 4,697.51, Samsung −9.87%, SK Hynix −11.05%;
  (3) Shenzhou-24 — first foreign astronaut on Tiangong, Pakistan's Muhammad
  Zeeshan Ali. Each hero carries a **WHY IT MATTERS** strip.
- **50 stories, 10 regions** (5 per region), every card numbered with a badge,
  a region pin and a certainty letter: **C** = confirmed, **R** = reported,
  **CL** = claim.
- Also inside: Bogor gold mine collapse — 9 dead, 17 trapped (25 Nov).
- **12–13 illustration panels:** 3 hero scenes + 10 mini-scene cards,
  story numbering throughout, map pins, footer sources.
- **DATE CHECK** box: all stories dated 25 Nov 2026, verified against live wires.
- All text in English. No dead space — maximum density.

## How it is built

- `gen.py` (Pillow, build time only) renders `entry.png` (1024×768).
- `main.py` is **stdlib only** (`os`/`shutil`/`sys`): it copies `entry.png`
  into `os.environ.get("MAKEFUN_OUTPUT_DIR", "out")`. No PIL, no numpy,
  no network, no writes next to itself — safe on a read-only repo copy.

## Sources

Reuters • AP • Bloomberg • Antara • Xinhua • AFP • NHK • BBC

## License

MIT — see [LICENSE](LICENSE).

## Verify locally

```sh
python3 gen.py            # renders entry.png
python3 -m venv /tmp/sim-venv && /tmp/sim-venv/bin/python -m pip list 2>/dev/null | grep -i pillow || echo "no Pillow in sim venv"
mkdir -p /tmp/sim-out && cd /tmp && MAKEFUN_OUTPUT_DIR=/tmp/sim-out /tmp/sim-venv/bin/python /path/to/repo/main.py
cmp entry.png /tmp/sim-out/entry.png && echo "byte-identical"
```

## Canon guard

The numbers 186 / 161 belong to 22 Nov and must never appear here.
25 Nov canon only: tariffs 14 partners / China 20%; Kospi −6.16% /
4,697.51 / Samsung −9.87% / Hynix −11.05%; Shenzhou-24 / Zeeshan Ali;
Bogor mine 9 dead / 17 trapped.
