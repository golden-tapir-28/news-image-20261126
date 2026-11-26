# THE WORLD — Thursday 26 November 2026

[![news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/golden-tapir-28/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/golden-tapir-28/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126)

Bounty: https://make.fun/bounty/news-image-20261126

One page that sums up the world's news of Thursday 26 November 2026 —
35 stories from 7 regions, plus 11 briefs.

**The lead:** US trade chief Jamieson Greer proposes sweeping new
tariffs on 14 economies, China facing up to 45%, and Wall Street slides
— the Nasdaq falls nearly 4% in an AI-led rout. Also on the page:
Ukraine knocks out five warplanes in a deep strike on Savasleyka;
Houthis hit Saudi Arabia's Ras Tanura refinery and Brent tops $94;
Pakistan's first astronaut reaches China's Tiangong station; ECOWAS
approves a regional security force; Bolsonaro is rushed to ICU; and the
Hera spacecraft closes in on the asteroid crater.

## How it works

`main.py` draws the entire front page from scratch with Pillow
(`ImageDraw` + the system's DejaVu / Liberation fonts, with a fallback
chain so it never crashes on a missing font). No network access, no
templates, no copied image, no randomness: the same code always draws
the same page. It writes `entry.png` to `./entry.png`, or to
`$MAKEFUN_OUTPUT_DIR/entry.png` when that variable is set.

Verified here: the output is a 1024x1024 PNG of 178,085 bytes
(sha256 `9ffda61a26d90c34848bb724add4ff1668939be613f877f437dca38269389e43`),
and two separate runs produce byte-identical output.

## Run it

```
python3 main.py
```
