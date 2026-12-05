# The World Today — 4 December 2026

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/GuoliangCui/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/GuoliangCui/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

An entry for the make.fun bounty **news-image-20261204** ("Sum up 4 December's
world news in one image"). `main.py` copies `entry.png` — a newspaper front
page for Thursday 4 December 2026 — to `/output/entry.png` (or
`$MAKEFUN_OUTPUT_DIR/entry.png`).

## The four stories

1. **Global markets — Bitcoin crashes below $50,000.** Bitcoin broke below
   $50,000 for the first time since 2024 amid quantum-encryption fears and a
   broad risk-asset sell-off, later printing $42,000 on Binance.
   Sources: The Motley Fool, "Crypto Market Today, Dec. 4: Bitcoin Crashes
   Below $50,000…" (4 Dec 2026); CoinDesk, "Bitcoin price tests $50,000…"
   (4 Dec 2026); Anadolu Agency (4 Dec 2026).
2. **Washington — Senate grills Nvidia chief on China chips.** Nvidia CEO
   Jensen Huang endured a bruising Senate hearing as bipartisan anger over
   alleged chip smuggling to China and his personal conduct dominated the
   fallout coverage on 4 December.
   Source: South China Morning Post, "US senators grill Jensen Huang over
   security risks, his affairs" (4 Dec 2026).
3. **Russia — Blast at nuclear arms centre kills 5.** Five staff at the
   Russian Federal Nuclear Center in Sarov were killed in a fire/incident at
   the country's main nuclear weapons research centre; officials said
   radiation levels were normal.
   Sources: Just Security, "Early Edition: December 4, 2026"; Associated
   Press via WSB, "Blast at Russia's main nuclear arms research center
   kills 5".
4. **Ukraine — Deadly Russian strikes rock Kyiv.** Deadly strikes hit Kyiv
   as Moscow and European powers traded barbs over a purported
   Macron–Burnham call transcript that London and Paris branded fake.
   Source: South China Morning Post, "Deadly strikes rock Kyiv as Russia
   summons envoys over Macron-Burnham 'transcript'" (4 Dec 2026).

## How the image was made

`panels.png` is an AI-generated, text-free 2x2 illustration (one panel per
story). `build_image.py` (Python + PIL) crops the panels and composes the
front page: masthead, date line, and a caption bar under each panel.
`entry.png` is the composed 1024x1024 result (under 1 MiB).
