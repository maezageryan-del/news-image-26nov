[![news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/maezageryan-del/news-image-26nov/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/maezageryan-del/news-image-26nov/reward.svg)](https://make.fun/bounty/news-image-20261126)

# The World in One Day — 26 November 2026

One picture that sums up the world's news of **Thursday 26 November 2026**,
made for the [make.fun bounty](https://make.fun/bounty/news-image-20261126).

## What the page shows

A broadsheet front page, drawn from scratch with Pillow. The picture leads;
the type underneath carries the breadth.

- **The picture — a storm over Sixth Avenue.** The 100th Macy's Thanksgiving
  Day Parade was postponed for the first time in the parade's 100-year
  history: a nor'easter with winds to 60 mph pushed it to Saturday 28 Nov.
  Two giant balloons fight the rain above the rooftops.
- **The lead — tariff shock.** Washington proposed new tariffs on 14
  economies, including China, the EU, Japan and India — up to 25% on Indian
  goods, 17% if Delhi signs a reciprocal deal. Markets slid; Brent crude
  rose to $91.19 on supply fears after the Houthi attacks on Saudi sites.
- **24 more stories in 8 sections** — trade and markets, conflict, the
  Middle East, Asia, Europe, the Americas, disaster, sport and culture —
  each with its source: the Cairo tanker fire (31 dead), Houthi strikes on
  Saudi ports and the Ras Tanura refinery, Ukraine's strike on the
  Savasleyka airbase, Kim's call for wider nuclear deployment, India marking
  18 years since the 26/11 Mumbai attacks, the first Pakistani astronaut
  aboard China's Tiangong station, Gukesh–Sindarov Game 3, Liverpool 3–0
  at Club Brugge, and Jennifer Barreto winning Miss Universe 2026.
- **Where it happened:** a world map with eight numbered pins, a UTC
  timeline of the day as reported, and a date-check box confirming
  Thursday 26 November 2026.

Every headline was checked against the day's reporting before drawing.
Nothing on the page is invented; each story carries its source.

## How it runs

`main.py` (Python 3.13, standard library only) copies `entry.png` to the
output directory. No network, no randomness — run it twice and the bytes
are identical:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The image is 1024×1024, 124,820 bytes — inside the 1 MiB limit.

## Licence

MIT — see [LICENSE](LICENSE).
