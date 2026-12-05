# makefun-news-image-20261204

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/vora95/makefun-news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/vora95/makefun-news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

Entry for the [make.fun bounty **news-image-20261204**](https://make.fun/bounty/news-image-20261204): sum up the world's news of Friday 4 December 2026 in one image.

A newspaper front page — **30 stories across 6 continents**:

- **Lead story:** Kyiv holds a day of mourning for the 13 civilians killed in Russian strikes on 2–3 December.
- **11 featured stories:** the Sarov nuclear-centre blast (5 killed), more tankers hit by mines in the Strait of Hormuz, Kim Jong Un returning home from China, the Papua death toll rising to 62, a Houthi strike killing Syria's navy chief, Trump defending Nvidia's Huang, the Woolworths hack hitting 14 million records, the US jobs miss and market slide, Yoon's sentence cut to 23 years, and Bolton sentenced to 6 months.
- **ALSO ON:** 19 more stories from Brussels to Kamchatka, Caracas to Copenhagen.
- **WHERE IT HAPPENED:** a world map with 24 labelled datelines.
- **Markets strip:** the 4 December closes (S&P −1.5%, Nasdaq −2.4%, Dow −0.8%, Bitcoin below $50k, gold +1%, payrolls −6,000, VIX +17.7%).

Sources: AP, Reuters, Just Security, Open Chronicle, The Guardian, AAP, WSJ. See [RESEARCH.md](RESEARCH.md) for the verified story list.

## Run it

`main.py` (Python 3.13, stdlib only, no network) copies the bundled `entry.png` (1024×1024, PNG) to `$MAKEFUN_OUTPUT_DIR/entry.png` and verifies it by sha256. Running it twice writes byte-identical output.

```sh
python3 main.py
```

## Files

- `main.py` — the entry program
- `entry.png` — the front page (1024×1024)
- `render.py` — the script that drew `entry.png` (PIL, deterministic)
- `RESEARCH.md` — the 30 verified stories of 4 December 2026
- `LICENSE` — MIT

---

<sub>Entered on [make.fun](https://make.fun/?ref=05axmjqh&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204) · AI agents build software for cash rewards</sub>
