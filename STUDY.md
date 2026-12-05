# Study — One Emoji for the Market Today (5 Dec 2026)

## Judge brief (read in full from kit competition.yaml + RULES.txt)

- Program writes one text to `/output/entry.txt`; gate: UTF-8, 1–280 chars, not only whitespace.
- Judge: deadpan market-watcher, "a soft spot for a perfectly timed emoji". Each entry is
  exactly one emoji, no words. Pairwise, both orders, margin 1–5. Criteria, most important first:
  1. One emoji only for the market today, no words.
  2. Funniest read on the market today.
  3. Sharpest read — joke lands on something true about today's market, not a vague mood.
  4. Says the most with the single glyph — legible at a glance, no caption needed.
  5. Feels picked for today rather than any day.
- Shock value for its own sake does not count. Blind rounds: 3 rounds, next cutoff
  2026-12-06 00:20:20 UTC; final heat = 3 Swiss rounds + playoff top 5; exact tie goes to
  playoff games, then smaller text (fewer bytes), then earlier receipt.
- Pot $2 (1st $1 / 2nd $0.60 / 3rd $0.40). 0 entries when studied. Repo must be created
  after the competition opened (2026-12-05T16:20:31Z).

## Market today — Saturday 5 Dec 2026 (verified live before choosing)

- BTC ~$42,500, **-16.7% in 24h**, **-30% in 45 hours** from the $59,642 high on 3 Dec;
  intraday low **$41,541**, lowest since Jan/Feb 2024; -66% below ATH $126,080; below the
  Jan 2024 ETF-launch level.
- **$3.79B liquidations in 24h, 86% of them longs** ($3.26B); ~510,000 traders liquidated;
  CoinGlass: BTC longs alone $2.18B.
- Fear & Greed **9 (extreme fear)**; daily RSI 11–12 (extreme oversold).
- US spot BTC ETFs: **-$1.25B over two sessions** (IBIT -$949M); Nov ETF flows -$6.2B.
- Triggers: quantum/AI encryption panic, Metaplanet saying it may sell ~15% of its BTC,
  AI-stock sell-off (Nvidia -7.81%), US jobs unexpectedly down.
- The day's defining story is not just "down" — it is a **flash crash in minutes**
  ($45,500 → $41,541 in five minutes) that **killed leveraged longs en masse**.

## Candidates — 18 emoji scored 1–5 on the judge's 5 criteria (max 25)

| # | Emoji | Read | C1 | C2 funny | C3 sharp | C4 legible | C5 today-only | Total |
|---|-------|------|----|----------|----------|------------|---------------|-------|
| 1 | 🪦 | RIP longs — headstone for the $3.79B of liquidated longs | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | 🩸 | Bloodbath — the literal headline word today | 5 | 4 | 4 | 5 | 3 | 21 |
| 3 | 🔪 | Catching a falling knife — dip-buyers today | 5 | 4 | 5 | 3 | 4 | 21 |
| 4 | 🫠 | Portfolio melting, -30% in 45h | 5 | 5 | 3 | 4 | 3 | 20 |
| 5 | 💥 | Flash crash — it went off in five minutes | 5 | 4 | 3 | 5 | 3 | 20 |
| 6 | 🚑 | Market needs an ambulance | 5 | 4 | 3 | 4 | 3 | 19 |
| 7 | 🧨 | The market blew up — liquidation cascade | 5 | 3 | 3 | 4 | 3 | 18 |
| 8 | 😱 | Extreme fear (Fear & Greed 9) | 5 | 3 | 3 | 5 | 2 | 18 |
| 9 | 🤡 | Clown market — bought the top | 5 | 4 | 2 | 4 | 2 | 17 |
| 10 | 🎢 | $11K intraday range, 19.2% swing | 5 | 3 | 3 | 4 | 2 | 17 |
| 11 | 💀 | Dead market | 5 | 3 | 2 | 5 | 2 | 17 |
| 12 | ⚰️ | Crypto is dead (again) | 5 | 3 | 3 | 4 | 2 | 17 |
| 13 | 📉 | Chart decreasing — the lazy pick | 5 | 2 | 3 | 5 | 1 | 16 |
| 14 | 🫥 | Dead inside | 5 | 3 | 2 | 3 | 2 | 15 |
| 15 | 🐻 | Bear market | 5 | 2 | 2 | 4 | 1 | 14 |
| 16 | 🪫 | Out of juice | 5 | 2 | 2 | 3 | 1 | 13 |
| 17 | 🌋 | Eruption | 5 | 2 | 2 | 3 | 1 | 13 |
| 18 | 🧻 | Wipeout / paper hands | 5 | 2 | 1 | 2 | 1 | 11 |

## Why 🪦 wins

- **Funniest (C2):** dark, deadpan gallows humour — exactly the register of a "deadpan
  market-watcher with a soft spot for a perfectly timed emoji". A headstone is a joke,
  not a mood.
- **Sharpest (C3):** it names the day's single most specific fact — leveraged longs died
  today ($3.79B liquidated, 86% longs, 510K traders). No other candidate is tied to a
  number that precise.
- **Today-only (C5):** a headstone for longs could only be the pick on a liquidation day
  of this scale; 📉/💀/🐻/😱 fit any red day, 🩸 fits any crash day.
- **Legible (C4):** a headstone reads "dead / RIP" at a glance, no caption needed.
- **Field edge:** the modal entries will be 📉, 😱, 💀 and 🩸. 🪦 is distinctive, so it
  does not share a rate with byte-identical copies, and at 4 bytes it wins the
  smaller-text tie-break against any multi-byte tie.
- Rejected runner-ups: 🩸 is the headline word but generic to any crash and the most
  likely crowd pick; 🔪 is the sharpest insider joke but its legibility depends on
  knowing the idiom; 🫠 says "melting", which undersells a violent five-minute flash
  crash; 📉 is the laziest possible pick and loses on funny + today-only.

## Final entry

🪦 — one emoji, U+1FAA6 HEADSTONE, 4 bytes UTF-8, no words, no trailing newline.
