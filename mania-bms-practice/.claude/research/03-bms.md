# 03: BMS mechanics (7K+1 SP)

> **Relevance to this project:** BMS is used only as a source of practice charts, played as osu!mania 7K converts without scratch. The **Difficulty tables** section is the useful part: it is how to pick convert charts by level, using **Satellite (sl) and Stella (st)**. Everything else (judgement, gauges, lamps, scratch, options, dan) is background for reading BMS community material, and is not a training target.

Primary sources:
- beatoraja source code: https://github.com/exch-bms2/beatoraja (JudgeProperty.java, GaugeProperty.java, ClearType.java, PlayerConfig.java; read 2026-12-09)
- https://en.wikipedia.org/wiki/Be-Music_Source and the ja Wikipedia article "BMS (音楽ゲーム)"
- Stellaverse: https://stellabms.xyz/ (/introduce, /link, /skill-simulator)
- iidx.org: /terminology, /compendium/random, /advanced/tips_to_reach_kaiden

## Clients
- **beatoraja**: modern, Java, actively maintained. It is the recommended client. It supports LN/CN/HCN/BSS modes, "green number" display, FAST/SLOW, assist options, difficulty-table import, course creation and IR (internet ranking).
- **LR2 (Lunatic Rave 2)**: the legacy client, still used for some courses and skins. The en Wikipedia article claims LR2IR (its online ranking) shut down on 2026-05-31 **(unverified: single source)**.
- Score/lamp tracking across tables: **Stellaway** (stellabms.xyz) and other IRs such as Mocha or MinIR **(community knowledge)**.

## Judgements
Order from best to worst: **PGREAT (PG) › GREAT (GR) › GOOD (GD) › BAD (BD) › POOR (PR)**, plus **empty POOR (空POOR / kuu-poor)**, a penalty for pressing a key when no note is close enough to judge.

- **Combo**: PG/GR/GD keep combo. BAD and POOR break it.
- **BP (Bad+Poor)**: the count of combo-breaking judgements per play. It is the standard "miss count" stat; lower is better. Whether empty POORs count depends on the client **(community knowledge)**.

### Hit windows
`#RANK` in the chart sets the judge difficulty: 0 = VERY HARD, 1 = HARD, 2 = NORMAL, 3 = EASY.

beatoraja 7K base windows from source (ms, ±). The "early" and "late" sides differ for BAD and miss:

| Judge | Key note | Scratch | LN end |
|---|---|---|---|
| PG | 20 | 30 | 120 |
| GR | 60 | 70 | 160 |
| GD | 150 | 160 | 200 |
| BD | −280 / +220 | −290 / +230 | — |

beatoraja scales these by rank (VERY HARD 25%, HARD 50%, NORMAL 75%, EASY 100%; mapping **unverified**). At NORMAL that gives PG ≈ ±15 ms and GR ≈ ±45 ms. Judge offset can be set within ±500 ms.

LR2 windows as commonly cited **(community knowledge)**, PG / GR / GD / BD in ms:
- EASY 21 / 60 / 120 / 200
- NORMAL 18 / 40 / 100 / 200
- HARD 15 / 30 / 60 / 200
- VERY HARD 8 / 24 / 40 / 200

For comparison, real IIDX uses PG ±16.67 and GR ±33.33 ms **(community knowledge)**.

## Score: EX SCORE and DJ LEVEL
- **EX SCORE = 2 × PG + 1 × GR**. Max = 2 × notes.
- **DJ LEVEL** is graded on the fraction of max EX: **AAA ≥ 8/9 (88.9%)**, AA ≥ 7/9, A ≥ 6/9, B ≥ 5/9, C ≥ 4/9, D ≥ 3/9, E ≥ 2/9, else F **(community knowledge; matches IIDX)**.
- A **MAX** is all PGREATs (理論値, "theoretical value").

## Gauges
Clearing a chart means surviving or finishing on the chosen gauge. Values below are beatoraja 7K:

| Gauge | Start | Clear condition | Character |
|---|---|---|---|
| ASSIST EASY | 20% | ≥ 60% at end | Most lenient |
| EASY | 20% | ≥ 80% at end | Lenient damage (POOR −4.5) |
| NORMAL (groove) | 20% | ≥ 80% at end | POOR −6, BAD −3 |
| HARD | 100% | Never reach 0% | Survival. POOR −10, BAD −5. "Guts": damage is reduced at low HP (×0.4 below 10% … ×0.8 below 50%). |
| EX-HARD | 100% | Never reach 0% | POOR −16, BAD −8. Tiny recovery. |
| HAZARD | 100% | Any BAD or POOR ends the play | Effectively "full combo or fail" |

- Recovery on the groove gauges scales with the chart's `#TOTAL`. High TOTAL means faster recovery.
- **Gauge auto-shift (GAS)**: beatoraja can start on HARD and drop to a lower gauge if you fail, then record the best lamp reached. This makes it easy to attempt a HARD clear without wasting the play.
- **Course/dan gauges** start at 100% and act as survival gauges (CLASS, EX-CLASS, EX-HARD-CLASS). CLASS damage is milder than HARD: BAD −1.5, POOR −3, with guts.

## Clear lamps (lowest → highest)
NO PLAY → **FAILED** → **ASSIST CLEAR** → **LIGHT ASSIST CLEAR** → **EASY CLEAR** (green) → **NORMAL CLEAR / CLEAR** → **HARD CLEAR** (white) → **EX-HARD CLEAR** (yellow) → **FULL COMBO** → **PERFECT** → **MAX**

beatoraja has 11 lamp types. Lamp colours follow IIDX convention **(community knowledge)**. "All-green" or "all-white" a folder means every chart in a difficulty folder is easy-cleared or hard-cleared.

**Lamps are the main progression currency in BMS.** Difficulty tables are rated by the gauge needed. Stellaverse rates on **EASY** gauge, and the old insane table on NORMAL **(community knowledge)**.

## Note types
- **Normal note**: tap.
- **Scratch**: turntable note with slightly wider windows. On keyboard, it is a dedicated key.
- **LN (Long Note)**: hold. Only the head is judged; releasing early gives a POOR. Pure "LN" mode is lenient.
- **CN (Charge Note)**: head and tail both judged, so you must release on time (IIDX style).
- **HCN (Hell Charge Note)**: like CN, but the gauge ticks up while you hold and drains while you are released, every 200 ms.
- **BSS (Backspin Scratch)**: a scratch hold with a reverse flick at the end.
- **Mines (地雷)**: holding the lane key when a mine passes damages the gauge.
- Which LN behaviour applies is set by the chart (`#LNTYPE`, `#LNOBJ`) and/or the client's LN-mode option.

## Play options
- **Lane options** (1P side):
  - **OFF**
  - **MIRROR**: reverses keys 1–7.
  - **RANDOM**: permutes lanes; 7! = 5040 possibilities. Patterns stay intact, only the columns move.
  - **R-RANDOM**: rotates lanes.
  - **S-RANDOM**: every note is placed independently. It breaks chart patterns and can create jacks.
  - **H-RANDOM**: S-RANDOM that avoids jacks above a threshold BPM (beatoraja default 120).
  - **ALL-SCRATCH**: moves notes onto scratch.

  Source for the lane options: iidx.org/compendium/random and beatoraja PlayerConfig.
- **HI-SPEED**: scroll multiplier. **Floating hi-speed** keeps the on-screen time constant across BPMs.
- **Green number**: how long a note is visible on screen. beatoraja shows it as note duration. It is the single most important reading setting, so keep it consistent. In IIDX, lower green numbers mean faster scroll.
- **SUDDEN+**: a cover over the top of the lane. **HIDDEN+**: a cover over the bottom. **LIFT**: raises the judgement line. These are used to tune visible area and green number.
- **FAST/SLOW display**: shows whether non-PG hits were early or late. This is essential feedback for timing training. beatoraja can also show ±ms.
- **Assist options** (beatoraja): legacy note, expand judge, BPM guide, no mines, auto-scratch. Using one gives an ASSIST lamp.

## Difficulty tables
Tables are community-maintained lists that rate BMS charts. Load one into beatoraja by adding its URL in the launcher's table settings **(menu path unverified)**, or manage tables with BeMusicSeeker.

**For this project, Satellite and Stella are the primary tables.** They are maintained and updated; the old insane ★ table has not been updated for years. Use ★ / ★★ numbers only to translate older references. Site: https://stellabms.xyz/

| Table | Symbol | Range | Status / notes |
|---|---|---|---|
| **Satellite** | sl | sl0–sl12 | **Primary.** Stellaverse, mid difficulty, roughly ☆11 to ★19. Rated on EASY gauge. |
| **Stella** | st | st0–st12 | **Primary.** Stellaverse, high difficulty. Continues above Satellite, roughly ★19 to ★★7. Rated on EASY gauge. |
| Starlight | — | — | Stellaverse, low difficulty |
| Normal table (通常難易度表) | ☆ | ☆1–☆12 | Legacy. Non-insane charts. |
| Insane BMS table (発狂BMS難易度表) | ★ | ★1–★25, ★??? | Legacy. Not updated for years. |
| Overjoy | ★★ | ★★1–★★7 | Legacy. Extreme, beyond the insane table. |
| LN tables, NEW GENERATION tables | — | — | Exist. Not relevant (rice focus). |

### Equivalence to the legacy tables
Source: stellabms.xyz, from screenshots supplied by the user on 2026-12-09. The site warns that the comparison reflects the standards from when the site was founded, may differ significantly from today, and is for reference only.

Qualifiers: 上 = upper, 中 = middle, 下 = lower part of a level. For example, "11上" is upper ★11.

**Satellite → insane ★**

| sl | Equivalent |
|---|---|
| sl0 | (normal) ☆11上 – ☆12 |
| sl1 | ★1 – ★2下 |
| sl2 | ★2中 – ★4下 |
| sl3 | ★4中 – ★5 |
| sl4 | ★6 – ★7 |
| sl5 | ★8 – ★9 |
| sl6 | ★10 – ★11中 |
| sl7 | ★11上 – ★13下 |
| sl8 | ★13中 – ★14 |
| sl9 | ★15 – ★16下 |
| sl10 | ★16中 – ★17下 |
| sl11 | ★17中 – ★18中 |
| sl12 | ★18上 – ★19中 |

**Stella → Overjoy ★★**

| st | Equivalent |
|---|---|
| st0 | (insane) ★19上 – ★20 |
| st1 | ★★1 |
| st2 | ★★2 |
| st3 | ★★3 |
| st4–st5 | ★★4 |
| st6–st8 | ★★5 |
| st9–st10 | ★★6 |
| st11–st12 | ★★7 |

Read the two tables together as one ladder: ☆11 → sl0…sl12 (≈ ★1–★19) → st0 (≈ ★19–20) → st1…st12 (≈ ★★1–★★7).

Table URLs (Stellaverse; more at https://stellabms.xyz/link):
- Satellite: `https://stellabms.xyz/sl/table.html` (recommended: `/sl/table_rec.html`)
- Stella: `https://stellabms.xyz/st/table.html` (recommended: `/st/table_rec.html`)
- Starlight: `https://stellabms.xyz/sr/table.html`

## Dan courses (段位認定)
A course of usually 4 charts played in a row on a survival course gauge. Passing it certifies a rank.
- **Normal dan (☆)**: 1段–10段, 中伝 (chuuden), 皆伝 (kaiden) **(community knowledge)**
- **Insane dan / GENOCIDE (発狂段位)**: ★1–★10 then ★★ (発狂皆伝) and Overjoy-level courses **(unverified detail)**
- **Satellite Skill Analyzer v2 / Stella Skill Simulator v4**: one course per sl or st level, downloadable from stellabms.xyz/skill-simulator. These are the modern benchmarks.
- Courses can carry constraints such as no hi-speed change or mirror/random allowed.

## Community training wisdom (iidx.org, "Tips to reach Kaiden")
These are opinion pieces, not rules:
- Insane BMS (now Satellite/Stella) is "the most efficient way" to build toward IIDX kaiden.
- **Play on RANDOM** by default, to train reading instead of memorisation.
- Focus on reducing BP and getting HARD clears. Play HARD gauge to learn denims, fast stairs and soflan. Don't spend much time on EX-HARD early.
- Warm up before serious attempts, watch hand-cams, and record your own play.
- The limit is mostly **reading, not stamina**. Read **horizontally** (chord shapes), not lane by lane.
- Don't attempt the same dan more than once or twice a day.
