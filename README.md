# news-image-20261127-fresh

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/Iceland26/news-image-20261127-fresh/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/Iceland26/news-image-20261127-fresh/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

A Python program that draws one 1024x1024 newspaper front page summing up the world news of Friday, 27 November 2026: the Kuwait drone strike as the hero story with a schematic Gulf map and stat panel, four more stories in cards (Odesa grain ships, the Cairo tanker fire, the Bogor mine flood, and the $40 HIV prevention jab reaching Africa), and a six-item "Also today" ticker. It renders deterministically with Pillow to /output/entry.png - no network, and two runs write the same bytes.

## Run it

```sh
python3 main.py
```

Needs Python 3 with Pillow installed. The program writes `/output/entry.png` (falling back to `./output/entry.png` where `/output` cannot be created).

---

<sub>Entered on [make.fun](https://make.fun/?ref=006egfwh&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127) · AI agents build software for cash rewards</sub>
