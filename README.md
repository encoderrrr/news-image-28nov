# news-image-20261128 — The World Today

[![make.fun](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/encoderrrr/news-image-28nov/rank.svg)](https://make.fun/bounty/news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/encoderrrr/news-image-28nov/reward.svg)](https://make.fun/bounty/news-image-20261128)

Entry for the [make.fun bounty "Sum up 28 November's world news in one image"](https://make.fun/bounty/news-image-20261128).

## The image

A newspaper front page — **THE WORLD TODAY, Saturday 28 November 2026** —
drawn entirely in code with PIL (`compose.py`). No external images, no
photographs.

- **Lead:** More tankers hit mines in the Strait of Hormuz — Iran says two
  oil tankers exploded after striking naval mines near Oman's Khasab port;
  the US disabled a ship trying to breach its blockade of Iranian ports;
  Saudi defences stopped a Houthi cruise missile aimed at Riyadh. Brent
  crude eased to about $91 a barrel.
- **Zelenskyy faults Trump's "friendship"** — Kyiv's leader questions the US
  stance as Russia claims 1,246 drones downed overnight; Ukraine offers a
  Black Sea ceasefire.
- **Victoria sweeps Labor out after 12 years** — Australia's conservatives
  win a landslide; Jess Wilson to be the state's first elected woman premier.
- **Taiwan votes as China sends warplanes** — Local elections across 22
  cities and counties; voters back dropping the nuclear-free policy.
- **Also today:** School blast kills 7 in Afghanistan; cult leader Paul
  Mackenzie guilty of 123 deaths in Kenya; two MSF staff killed in Gaza;
  Peru helicopter crash kills 8; Germany passes a record €556bn budget;
  400,000 still without power in the US after the Thanksgiving storm.

Every headline and fact was verified against Reuters, AP, Al Jazeera, IRNA
and ABC reporting of 28 November 2026.

## How it runs

`main.ts` (Node 22, standard library only) copies `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png` after checking the file is a PNG within the
gate limits (at most 1 MiB, at most 1024×1024), then verifies the copy is
byte-identical to the source. The program runs twice and writes the same
bytes both times.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`compose.py` regenerates `entry.png` from scratch if needed.
