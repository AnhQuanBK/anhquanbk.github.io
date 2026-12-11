# 09: Orbital Space collection (Satellite sl7–sl12), chart analysis with rates

**[local]** Measured on 2026-12-11 from the player's own files: `F:\osu!\collection.db` (collection `2|  Orbital Space`), the `.osu` charts in `Songs/`, `osu!.db` (SR at NoMod, HT and DT) and `scores.db`. 447 charts, all 7K Satellite sl7–sl12 converts, none with more than 10% LNs. Same method as [08-stratosphere-charts.md](08-stratosphere-charts.md), plus **rate columns**, because most of this collection is above the current level at 1.0x.

- **Every metric, one row per chart:** [research_notes/orbital-space-charts.csv](research_notes/orbital-space-charts.csv) (adds `sr_ht`, `sr_dt`, `loc_p90` to the Stratosphere columns).
- **Refresh**, from `.claude/tools/`:
  1. `python -I collscan.py "F:/osu!" "Orbital Space" ../research/research_notes/orbital-space-charts.csv`
  2. `python -I colldoc.py ../research/research_notes/orbital-space-charts.csv ../research/09-orbital-space-charts.md --rates --C 4.1`

  Step 2 rewrites only the tables between the `BEGIN`/`END` markers; re-check the prose numbers by hand. **Pass the current C with `--C`** whenever C moves: the "Rate → C" column and the first two lists depend on it.

## How to read the tables

The columns shared with Stratosphere (SR, eSR, Type, BPM, nps, Chord, Peak, ≥16 / ≥19 %, CS / S / JK %, Thumb/min, Best / now) are explained in [08-stratosphere-charts.md](08-stratosphere-charts.md#how-to-read-the-tables). Short version: eSR = SR + skill offset (stream +0.8, tech +0.7, jack +0.4, chordstream 0); Peak = densest ±1 s window in notes/s; 16 notes/s is where hits went late on 2026-12-10.

| Rate column | Meaning |
|---|---|
| HT SR | osu! SR with HalfTime (0.75x), from `osu!.db` |
| eSR at 0.9 / 0.85 / 0.75x | eSR at that rate. SR at a rate is taken as a straight line between HT and NoMod. **Checked on 2026-12-11 against 324 rate-edited copies (0.6–0.95x) in the library: mean error 0.014★.** The skill offset is assumed not to change with rate (not checked). |
| Rate → C | The fastest 0.05 step that brings eSR down to C (4.1 in this version). "<0.6x" = not reachable at a sensible rate. |
| Peak / p90 | Densest ±1 s window, and the 90th percentile of the per-note ±1 s density, at 1.0x. **Both scale with the rate** (×0.85 at 0.85x). |
| Wall rate | floor(19.5 / Peak, 0.05): the rate at which the densest moment drops to ≤19.5 notes/s. At that rate, a chart whose p90 × rate is still ~15 or more becomes a drill on the 16–19 notes/s wall. |

**Rates in practice.**
- **HT (0.75x) is built into osu! stable.** Anything else (0.8, 0.85, 0.9, 0.95x) needs a rate-edited copy. **The player has osu-trainer installed and working** (2026-12-11; see baseline.md, Setup). For many charts at once, `tools/rategen.py` (the `rate-gen` skill) makes the copies in batch.
- Rate copies keep the chart's OD, so the hit windows in real time are the same as at 1.0x.
- At these SRs, **each 0.05x slower lowers eSR by about 0.25** (median).
- **15 charts here are already rate-edited copies** (14 speed-ups at 1.05–1.1x, one 0.91x). Their SR is the copy's own, so their eSR-at-rate columns compound the two rates.
- A slowed chart is not the same skill as a native chart at that SR: the BPM drops, so jacks and trills become slower motions, and reading changes. Count rate plays as practice of the pattern, and keep the plan's rule of moving back up in +0.05x steps once a rate is held at ≥96% on two days.

## 1. The collection by level

<!-- BEGIN:STATS -->
| Level | Charts | Never played | Median SR | Median eSR | Type mix (CS / stream / jack) | Tech flag | Median peak | Notes ≥16 nps | Played, median best NoMod |
|---|---|---|---|---|---|---|---|---|---|
| sl7 | 72 | 30 | 5.59 | 5.85 | 52 / 13 / 7 | 15 | 30.5 | 81% | 42, 97.19% |
| sl8 | 77 | 31 | 5.82 | 5.93 | 63 / 9 / 5 | 8 | 31.5 | 86% | 46, 96.60% |
| sl9 | 56 | 34 | 5.97 | 5.99 | 46 / 4 / 5 | 7 | 32.0 | 86% | 22, 96.28% |
| sl10 | 71 | 35 | 6.03 | 6.12 | 61 / 5 / 5 | 11 | 32.0 | 87% | 36, 96.10% |
| sl11 | 74 | 34 | 6.24 | 6.39 | 55 / 10 / 9 | 8 | 33.8 | 86% | 40, 95.41% |
| sl12 | 97 | 54 | 6.33 | 6.44 | 78 / 11 / 8 | 19 | 34.5 | 87% | 43, 94.47% |
| **All** | 447 | 218 | 6.03 | 6.17 | 355 / 52 / 39 | 68 | 32.5 | 86% | 229, 96.15% |
<!-- END:STATS -->

- **Every level is dense.** The median peak is 30.5–34.5 notes/s, and 81–87% of notes sit in ≥16 notes/s windows. The median wall rate across the collection is 0.60x.
- **Chordstream dominates (355 of 447 charts).** Stream-led charts are rare (52), and so are jack-led ones (39). **53 charts spend ≥20% of their time in jack/chordjack bars**, 24 of them never played. That is more than Stratosphere (31), but fewer than Sea of Stars (152).
- **The pre-break record matches the baseline's 96% edge:** median best 97.2% at sl7, 96.1% at sl10 and 94.5% at sl12. 229 of 447 charts have been played; 218 never.
- **No post-break plays yet** (Section 2).

## 2. Post-break plays

<!-- BEGIN:POST -->
No NoMod pass since the return yet.
<!-- END:POST -->

## 3. When this collection becomes usable

Never-played charts without BPM changes (188), counted by how many land in the consolidation band (eSR C−0.3 to C) at each rate:

| C | 1.0x | 0.95x | 0.9x | 0.85x | 0.8x | 0.75x (HT) |
|---|---|---|---|---|---|---|
| **4.1 (now)** | 0 | 0 | 0 | 0 | 0 | 4 |
| 4.5 | 0 | 0 | 1 | 4 | 5 | 20 |
| 5.0 | 3 | 3 | 7 | 21 | 34 | 62 |
| 5.5 | 12 | 19 | 32 | 60 | 56 | 24 |
| 5.9 (pre-break) | 25 | 48 | 49 | 34 | 21 | 8 |

- **At the current C (≈4.1), Orbital Space is push material, not consolidation material.** Only 4 never-played charts reach the consolidation band, and only at HT. But **64 never-played charts sit in the push band (eSR 4.9–5.3) at HT**, 50 at 0.85x and 27 at 0.9x.
- **It opens up for consolidation at C ≈ 5.0 with 0.8–0.85x**, and at C ≈ 5.5 with 0.85–0.9x. At the pre-break level (5.9) it is mostly native-rate material again.
- **Jack:** at C ≈ 4.1, no jack chart here reaches consolidation even at HT. **16 jack charts land in the push band (4.9–5.3) at HT**, 9 at 0.8x and 7 at 0.85x: usable now as knock targets on Day A. For jack consolidation at the current level, keep using the Jack dan practice pack and the `7k Jack Maps` sets. At C ≈ 5.0, 8 jack charts reach consolidation at HT and 3 at 0.85x.

## 4. Practice-role lists (C = 4.1)

Never-played charts unless a list says otherwise, and no charts with BPM changes. The first two lists depend on C; the others are sorted so they stay useful when C moves. Read the rate for any band off the eSR-at-rate column.

<!-- BEGIN:ROLES -->
### Consolidation at HT (0.75x, built into osu!): never played, eSR at 0.75x 3.8–4.1

No rate tool needed. Sorted by type, then eSR at 0.75x.

| SR | HT SR | eSR | eSR at 0.9 / 0.85 / 0.75x | Rate → C | Wall rate | Type | BPM | Len s | nps | Chord | Peak / p90 | ≥16 / ≥19 % | CS / S / JK % | Thumb/min | Best / now | Chart |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4.90 | 3.98 | 4.90 | 4.53 / 4.35 / 3.98 | 0.75x | 0.70x | chordstream | 123 | 142 | 16.8 | 2.18 | 27.5 / 22.0 | 81 / 31 | 67 / 6 / 5 | 41 |  | 38k - レトロモダンの玩具工場 [INSANE] |
| 4.10 | 3.30 | 4.80 | 4.48 / 4.32 / 4.00 | 0.75x | 1.0x | chordstream +tech | 130 | 118 | 14.8 | 2.06 | 19.5 / 18.0 | 69 / 3 | 67 / 17 / 0 | 24 |  | 七草くりむ mov.都森れん obj.Mary_Sue - IDOLL [DOLLISH] |
| 5.12 | 4.07 | 5.12 | 4.70 / 4.48 / 4.06 | 0.75x | 0.75x | chordstream | 128 | 136 | 17.6 | 2.17 | 26.0 / 23.5 | 80 / 67 | 45 / 1 / 14 | 48 |  | crossworld / obj. Lennon - Zero Feet [INSANE] |
| 4.08 | 3.19 | 4.88 | 4.52 / 4.35 / 3.99 | 0.75x | 0.95x | stream | 190 | 141 | 15.6 | 1.08 | 20.5 / 19.5 | 87 / 78 | 0 / 75 / 0 | 153 |  | mitssi feat. SeeU obj:goe - あなた [Delay24] |

### Push at 1.0x: never played, eSR 4.9–5.3

The plan's push band (C+0.8 to C+1.2) without a rate. The 8 lowest-eSR charts of each type.

| SR | HT SR | eSR | eSR at 0.9 / 0.85 / 0.75x | Rate → C | Wall rate | Type | BPM | Len s | nps | Chord | Peak / p90 | ≥16 / ≥19 % | CS / S / JK % | Thumb/min | Best / now | Chart |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4.90 | 3.98 | 4.90 | 4.53 / 4.35 / 3.98 | 0.75x | 0.70x | chordstream | 123 | 142 | 16.8 | 2.18 | 27.5 / 22.0 | 81 / 31 | 67 / 6 / 5 | 41 |  | 38k - レトロモダンの玩具工場 [INSANE] |
| 5.12 | 4.07 | 5.12 | 4.70 / 4.48 / 4.06 | 0.75x | 0.75x | chordstream | 128 | 136 | 17.6 | 2.17 | 26.0 / 23.5 | 80 / 67 | 45 / 1 / 14 | 48 |  | crossworld / obj. Lennon - Zero Feet [INSANE] |
| 5.27 | 4.17 | 5.27 | 4.83 / 4.61 / 4.17 | 0.70x | 0.70x | chordstream | 134 | 128 | 14.8 | 2.29 | 26.5 / 24.5 | 78 / 73 | 52 / 0 / 0 | 30 |  | 哀愁マニア / obj.siokaze - the lost dedicated [nostalgia] |
| 5.28 | 4.22 | 5.28 | 4.86 / 4.64 / 4.22 | 0.70x | 0.65x | chordstream +tech | 162 | 142 | 14.5 | 2.19 | 29.0 / 26.5 | 84 / 73 | 40 / 6 / 6 | 34 |  | eicateve - Vorota Collapse -Hopeless- |
| 5.30 | 4.17 | 5.30 | 4.85 / 4.63 / 4.18 | 0.70x | 0.65x | chordstream | 150 | 132 | 20.7 | 2.07 | 29.5 / 25.5 | 94 / 88 | 65 / 15 / 0 | 63 |  | Sterrite - Σnergy -яevolution-[Steяrite] |

### Jack: jack-led, or ≥20% of the time in jack/chordjack bars

Played charts included. Sorted by eSR, lowest first. Read the rate off the eSR-at-rate column for the band you need.

| SR | HT SR | eSR | eSR at 0.9 / 0.85 / 0.75x | Rate → C | Wall rate | Type | BPM | Len s | nps | Chord | Peak / p90 | ≥16 / ≥19 % | CS / S / JK % | Thumb/min | Best / now | Chart |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5.44 | 4.33 | 5.44 | 5.00 / 4.77 / 4.33 | 0.65x | 0.65x | chordstream | 240 | 127 | 20.4 | 3.37 | 29.0 / 27.0 | 94 / 83 | 31 / 0 / 28 | 4 | 93.89 | Nurm/さ - Lonely Hina (-ω-) |
| 5.52 | 4.40 | 5.52 | 5.07 / 4.85 / 4.40 | 0.65x | 0.65x | chordstream | 190 | 121 | 16.8 | 2.17 | 29.5 / 25.0 | 81 / 73 | 31 / 10 / 20 | 42 |  | EBIMAYO - GOODTEK [鷺梁津駅1番出口から徒歩10分] |
| 5.17 | 4.12 | 5.57 | 5.15 / 4.94 / 4.53 | 0.60x | 0.75x | jack | 215 | 133 | 15.8 | 1.91 | 26.0 / 22.0 | 65 / 38 | 15 / 7 / 21 | 27 |  | 3034 - NS20 [7key CHAOSDEATH] |
| 5.77 | 4.60 | 5.77 | 5.30 / 5.07 / 4.60 | 0.60x | 0.60x | chordstream | 180 | 88 | 22.9 | 2.86 | 30.5 / 29.0 | 94 / 92 | 48 / 0 / 28 | 46 | 98.30 | Est/さ - cotton39% (EX) |
| 5.38 | 4.27 | 5.78 | 5.34 / 5.12 / 4.67 | 0.60x | 0.70x | jack | 130 | 118 | 14.8 | 2.30 | 26.5 / 25.0 | 65 / 54 | 18 / 0 / 19 | 24 |  | music:litmus* / bms: :Poin7less - Flashdance [#] |
| 5.87 | 4.72 | 5.87 | 5.41 / 5.18 / 4.72 | 0.60x | 0.55x | chordstream | 200 | 139 | 19.9 | 1.97 | 33.0 / 27.0 | 86 / 75 | 28 / 10 / 21 | 62 | 96.48 | kei_iwata - フロンティア↑↑エクスプローラー [EARTH] |
| 5.90 | 4.76 | 5.90 | 5.44 / 5.22 / 4.76 | 0.60x | 0.60x | chordstream | 222 | 87 | 21.3 | 3.00 | 32.0 / 27.5 | 90 / 84 | 38 / 1 / 33 | 34 | 97.59 | Syatten / obj:BAECON - In The Wind -うままう- |
| 5.99 | 4.71 | 5.99 | 5.48 / 5.22 / 4.71 | 0.60x | 0.60x | chordstream | 222 | 117 | 21.6 | 2.35 | 31.5 / 27.5 | 95 / 82 | 45 / 5 / 22 | 67 | 95.62 | EBIMAYO / obj.7zs - GOODRAGE [#MAGiCVL_R4G3] |
| 5.61 | 4.55 | 6.01 | 5.58 / 5.37 / 4.94 | <0.6x | 0.65x | jack | 230 | 152 | 14.2 | 2.54 | 29.0 / 24.5 | 67 / 46 | 15 / 1 / 33 | 20 |  | しーけー - アトロポスと最果の探求者 [dilaceration] |
| 5.62 | 4.45 | 6.02 | 5.55 / 5.32 / 4.85 | <0.6x | 0.65x | jack +tech | 180 | 159 | 17.8 | 2.36 | 30.0 / 27.5 | 76 / 66 | 14 / 7 / 26 | 41 | 97.99 | COWBELL MASTER 心愛 -COCOA- - GET ON WiTH FUNKOT [SP UNKNOWN] |
| 6.05 | 4.78 | 6.05 | 5.54 / 5.29 / 4.78 | 0.60x | 0.60x | chordstream | 172 | 80 | 25.9 | 3.12 | 32.0 / 28.5 | 100 / 99 | 51 / 0 / 36 | 27 |  | fen/obj:BOKKI - Ready to Go (^ω^;) |
| 5.74 | 4.65 | 6.14 | 5.70 / 5.48 / 5.05 | <0.6x | 0.65x | jack | 155 | 133 | 20.3 | 3.62 | 30.0 / 27.5 | 92 / 85 | 3 / 0 / 73 | 14 | 99.20 | ueotan / obj:秘密 - Mario Paint (Time Regression Mix for BMS) [Hi] |
| 5.76 | 4.56 | 6.16 | 5.68 / 5.44 / 4.96 | <0.6x | 0.65x | jack | 150 | 131 | 15.5 | 2.63 | 28.5 / 25.5 | 73 / 49 | 26 / 0 / 37 | 18 |  | anubasu-anubasu - Materialize Anything [Almighty] |
| 6.30 | 4.99 | 6.30 | 5.78 / 5.51 / 4.99 | <0.6x | 0.55x | chordstream | 176 | 131 | 18.8 | 2.44 | 33.0 / 30.0 | 84 / 74 | 30 / 5 / 22 | 37 | 97.71 | P4koo (Vocal : ToRuCHi) - Hot Heart is Sprinting Love~!! [地球最後の日] |
| 5.92 | 4.65 | 6.32 | 5.81 / 5.56 / 5.05 | <0.6x | 0.55x | jack | 180 | 108 | 19.2 | 2.51 | 33.0 / 31.0 | 84 / 82 | 27 / 1 / 28 | 22 | 97.76 | 秋山 澪 - 水晶世界 ～Fracture～ [Quartz] |
| 5.92 | 4.79 | 6.32 | 5.87 / 5.64 / 5.19 | <0.6x | 0.60x | jack | 132 | 145 | 20.6 | 3.42 | 30.5 / 26.5 | 99 / 95 | 30 / 0 / 54 | 21 | 99.21 | ブースター / obj. hplaner - tightrope city [taxy] |
| 5.99 | 4.74 | 6.39 | 5.89 / 5.64 / 5.14 | <0.6x | 0.60x | jack | 140 | 96 | 19.7 | 3.28 | 32.0 / 29.0 | 91 / 86 | 21 / 0 / 47 | 18 | 95.45 | roop × Mentalstock / selene. - Disco Balls -Eclipse- |
| 6.39 | 5.04 | 6.39 | 5.85 / 5.58 / 5.04 | <0.6x | 0.55x | chordstream | 188 | 166 | 19.5 | 2.22 | 33.0 / 31.5 | 91 / 87 | 24 / 20 / 23 | 56 |  | DJ TECHNORCH Remixed by tpa:pbr / obj:夢瑠 - Gothic System -C.H.S_NRG Mix- [yumether] |
| 6.02 | 4.75 | 6.42 | 5.91 / 5.65 / 5.14 | <0.6x | 0.60x | jack | 215 | 132 | 25.3 | 3.21 | 31.5 / 30.0 | 98 / 97 | 40 / 0 / 50 | 13 |  | Hidingpast/さ - 非徘徊主義 (-ω-) |
| 6.03 | 4.76 | 6.43 | 5.93 / 5.67 / 5.17 | <0.6x | 0.60x | jack | 156 | 119 | 16.9 | 3.18 | 32.0 / 30.5 | 84 / 76 | 1 / 0 / 4 | 17 |  | るり / A - recollect [失われた思い出] |
| 6.04 | 4.82 | 6.44 | 5.95 / 5.70 / 5.21 | <0.6x | 0.65x | jack | 225 | 119 | 17.0 | 2.66 | 30.0 / 27.5 | 74 / 65 | 20 / 0 / 23 | 27 |  | CAELUS / obj:K-SPIN - Aloft -Montgolfier- |
| 6.04 | 4.79 | 6.44 | 5.94 / 5.70 / 5.20 | <0.6x | 0.60x | jack | 112 | 158 | 17.0 | 2.71 | 30.5 / 28.5 | 87 / 81 | 24 / 0 / 27 | 18 | 95.16 | Frums / obj :Lennon - Wavetapper[ATHLETIC] |
| 6.49 | 5.15 | 6.49 | 5.96 / 5.69 / 5.15 | <0.6x | 0.55x | chordstream | 184 | 115 | 22.1 | 2.87 | 34.5 / 32.0 | 92 / 90 | 37 / 0 / 27 | 39 | 96.02 | Sakamiya feat.前野 - 翼の折れた天使たちのレクイエム [Despair] |
| 6.11 | 4.86 | 6.51 | 6.01 / 5.76 / 5.26 | <0.6x | 0.50x | jack | 118 | 146 | 17.7 | 2.53 | 35.5 / 27.0 | 81 / 73 | 24 / 3 / 31 | 42 | 96.20 | litmus* / obj.7zs - All is fair in Rage [Toasty Fatality] |
| 6.13 | 4.84 | 6.53 | 6.01 / 5.75 / 5.24 | <0.6x | 0.55x | jack | 170 | 135 | 16.3 | 2.47 | 33.5 / 29.0 | 79 / 71 | 16 / 17 / 19 | 36 | 98.87 | mossari - Coda [ZOI] |
| 6.15 | 4.89 | 6.55 | 6.05 / 5.80 / 5.29 | <0.6x | 0.60x | jack | 174 | 98 | 21.1 | 3.72 | 31.5 / 27.5 | 89 / 86 | 1 / 0 / 64 | 9 | 98.57 | Sakamiya feat.一花 - 煉情ミスティフィリア [Purgatory] |
| 6.15 | 4.91 | 6.55 | 6.05 / 5.81 / 5.31 | <0.6x | 0.60x | jack | 136 | 127 | 22.9 | 3.36 | 31.0 / 26.0 | 99 / 85 | 17 / 0 / 56 | 58 |  | maki / obj. hplaner vs. 関西マヨ会 - sunken azure world [マヨマヨ] |
| 6.17 | 4.91 | 6.57 | 6.07 / 5.82 / 5.32 | <0.6x | 0.60x | jack | 171 | 94 | 22.5 | 3.87 | 32.0 / 27.0 | 95 / 88 | 0 / 0 / 87 | 27 |  | カラフル・サウンズ・ポート / obj:Lennon - 村 [村 of a Bitch] |
| 6.18 | 4.96 | 6.58 | 6.09 / 5.84 / 5.35 | <0.6x | 0.50x | jack | 120 | 150 | 21.6 | 3.60 | 36.0 / 29.0 | 99 / 78 | 0 / 0 / 65 | 22 | 98.54 | guna / obj. hplaner - 雪月夜鐘 [まだまだ走れます] |
| 6.26 | 4.94 | 6.66 | 6.13 / 5.87 / 5.34 | <0.6x | 0.55x | jack +tech | 167 | 91 | 22.3 | 3.20 | 34.0 / 30.0 | 94 / 92 | 3 / 0 / 64 | 27 | 96.97 | Kuwagata feat.つゆり花鈴 / obj:七海千秋 - 夢の地図と僕らの旅 -To The Future- |
| 6.67 | 5.39 | 6.67 | 6.16 / 5.90 / 5.39 | <0.6x | 0.55x | chordstream | 192 | 100 | 21.8 | 2.79 | 35.0 / 30.0 | 92 / 87 | 51 / 0 / 22 | 32 |  | P*Light / po - Poppin' Shower[ANOTHER+] |
| 6.28 | 5.03 | 6.68 | 6.18 / 5.93 / 5.43 | <0.6x | 0.55x | jack | 191 | 132 | 17.9 | 2.80 | 33.0 / 29.0 | 85 / 77 | 8 / 2 / 42 | 33 | 96.94 | P4koo/つゆり花鈴/BlueArpeggio - カタリスト [Excitation] |
| 6.28 | 5.18 | 6.68 | 6.24 / 6.02 / 5.58 | <0.6x | 0.50x | jack | 230 | 134 | 15.8 | 2.84 | 36.0 / 26.5 | 75 / 66 | 15 / 0 / 28 | 13 | 95.88 | しーけー - クロートーと星の観測者 [MANIAC] |
| 6.29 | 4.99 | 6.69 | 6.17 / 5.91 / 5.40 | <0.6x | 0.55x | jack | 184 | 133 | 19.0 | 3.25 | 34.0 / 30.0 | 92 / 90 | 7 / 0 / 59 | 11 | 97.99 | Ym1024 feat. lamie* - 7 colors* -To The Future- |
| 6.36 | 5.12 | 6.76 | 6.26 / 6.02 / 5.52 | <0.6x | 0.55x | jack | 240 | 132 | 17.5 | 2.54 | 33.5 / 32.0 | 82 / 80 | 10 / 2 / 38 | 14 |  | tetorimino - Megalovania HardRockArrange [決意] |
| 6.07 | 4.82 | 6.77 | 6.27 / 6.02 / 5.53 | <0.6x | 0.60x | chordstream +tech | 256 | 138 | 21.2 | 3.10 | 31.5 / 30.0 | 90 / 86 | 39 / 0 / 22 | 31 | 95.56 | 梅干茶漬け/obj:赤い人 - Stray Toy's Adventure!![HARDEST] |
| 6.12 | 4.85 | 6.82 | 6.31 / 6.06 / 5.56 | <0.6x | 0.55x | chordstream +tech | 226 | 125 | 18.5 | 2.52 | 34.0 / 28.5 | 87 / 78 | 36 / 6 / 20 | 53 | 94.94 | yukitani / DKN  /差分 赤い人 - Amusing Colorful Pudding. [HARDEST] |
| 6.57 | 5.22 | 6.97 | 6.43 / 6.16 / 5.62 | <0.6x | 0.55x | jack | 201 | 125 | 18.9 | 2.80 | 35.0 / 30.0 | 86 / 79 | 9 / 3 / 43 | 36 |  | P4koo/つゆり花鈴/BlueArpeggio - カタリスト [Excitation] |
| 6.57 | 5.22 | 6.97 | 6.43 / 6.16 / 5.62 | <0.6x | 0.55x | jack | 205 | 120 | 24.6 | 3.61 | 33.0 / 29.5 | 93 / 87 | 2 / 1 / 70 | 21 | 92.32 | Kuwagata - Charlotte, -To The Future- |
| 6.58 | 5.22 | 6.98 | 6.44 / 6.16 / 5.62 | <0.6x | 0.50x | jack | 170 | 158 | 23.3 | 3.03 | 36.5 / 30.0 | 94 / 89 | 27 / 0 / 45 | 33 | 96.19 | Trinity / obj. Tristan97 - char fleuri [Dewero] |

7 more match; filter the CSV.

### Speed: never played, stream-led

Sorted by peak, lowest first. At the wall rate the densest moment drops to ≤19.5 notes/s, so the chart becomes a drill on the 16–19 wall (check that its p90 × rate is still ≥ ~15).

| SR | HT SR | eSR | eSR at 0.9 / 0.85 / 0.75x | Rate → C | Wall rate | Type | BPM | Len s | nps | Chord | Peak / p90 | ≥16 / ≥19 % | CS / S / JK % | Thumb/min | Best / now | Chart |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4.08 | 3.19 | 4.88 | 4.52 / 4.35 / 3.99 | 0.75x | 0.95x | stream | 190 | 141 | 15.6 | 1.08 | 20.5 / 19.5 | 87 / 78 | 0 / 75 / 0 | 153 |  | mitssi feat. SeeU obj:goe - あなた [Delay24] |
| 5.31 | 4.19 | 6.01 | 5.56 / 5.34 / 4.90 | <0.6x | 0.70x | stream +tech | 200 | 112 | 15.7 | 1.57 | 27.0 / 26.0 | 86 / 82 | 1 / 56 / 0 | 76 |  | uet / obj.rat + C4 - Anarchist [Autonomism] |
| 5.38 | 4.26 | 6.18 | 5.73 / 5.51 / 5.06 | <0.6x | 0.70x | stream | 190 | 111 | 17.6 | 1.70 | 27.5 / 26.5 | 76 / 67 | 17 / 33 / 0 | 82 |  | しらいし - XIX [MM] |
| 5.11 | 4.05 | 5.91 | 5.48 / 5.27 / 4.85 | <0.6x | 0.70x | stream | 208 | 83 | 17.4 | 1.34 | 27.5 / 24.0 | 74 / 50 | 2 / 57 / 0 | 111 |  | DJ Ash Ketchum / obj : LindBlum - LOSTSILVER .EXE |
| 5.39 | 4.28 | 6.09 | 5.65 / 5.42 / 4.98 | <0.6x | 0.65x | stream +tech | 96 | 142 | 17.3 | 1.53 | 28.5 / 25.0 | 75 / 67 | 1 / 43 / 1 | 102 |  | qfeileadh＆レゾナンスもえこ - Psalms ～魂の還るばしょ～ [SP INSANE] |
| 5.45 | 4.29 | 6.25 | 5.79 / 5.56 / 5.10 | <0.6x | 0.65x | stream | 220 | 140 | 17.5 | 1.79 | 28.5 / 26.0 | 86 / 75 | 25 / 31 / 1 | 63 |  | ROKINA - キミとボクへの葬送歌 [Requiem] |
| 5.90 | 4.69 | 6.70 | 6.22 / 5.97 / 5.49 | <0.6x | 0.65x | stream | 208 | 166 | 18.1 | 1.97 | 28.5 / 26.0 | 82 / 78 | 9 / 31 / 11 | 56 |  | SP-# - tinnitus -7 Minether- |
| 5.36 | 4.30 | 6.06 | 5.64 / 5.43 / 5.00 | <0.6x | 0.65x | stream +tech | 158 | 112 | 16.1 | 1.52 | 29.0 / 24.0 | 74 / 55 | 13 / 44 / 0 | 86 |  | Sobrem feat.Sound piercer - HoneyButterBass [Toxic] |
| 5.52 | 4.34 | 6.32 | 5.85 / 5.62 / 5.15 | <0.6x | 0.65x | stream | 180 | 128 | 16.6 | 1.83 | 29.5 / 27.0 | 92 / 79 | 18 / 49 / 0 | 60 |  | Lian - Remembrance [INSANE] |
| 5.52 | 4.45 | 6.22 | 5.79 / 5.58 / 5.15 | <0.6x | 0.65x | stream +tech | 210 | 93 | 18.8 | 1.84 | 29.5 / 26.0 | 88 / 64 | 26 / 37 / 18 | 59 |  | Se-U-Ra - LOSHAXI -Hopeless- |
| 5.44 | 4.35 | 6.24 | 5.80 / 5.59 / 5.15 | <0.6x | 0.65x | stream | 242 | 125 | 18.7 | 1.89 | 29.5 / 26.0 | 93 / 72 | 24 / 25 / 14 | 69 |  | psi - EVERLASTING HAPPiNESS↑ [INSANE] |
| 5.49 | 4.39 | 6.29 | 5.85 / 5.63 / 5.18 | <0.6x | 0.65x | stream | 185 | 146 | 16.2 | 1.72 | 30.0 / 24.5 | 81 / 68 | 14 / 42 / 0 | 68 |  | Ark-Z  Illustration by 春雨 / obj:BAECON - Singing of Night birds [SKY] |
| 5.69 | 4.65 | 6.49 | 6.07 / 5.86 / 5.45 | <0.6x | 0.60x | stream | 220 | 139 | 13.9 | 1.94 | 31.0 / 25.5 | 73 / 58 | 9 / 21 / 12 | 44 |  | NASA / ZUN - marchendreams.（BMS edit） [7key Grimoire] |
| 5.59 | 4.40 | 6.39 | 5.91 / 5.68 / 5.20 | <0.6x | 0.60x | stream | 210 | 137 | 19.8 | 1.86 | 31.0 / 26.5 | 88 / 82 | 24 / 30 / 2 | 74 |  | ZUN remixed by LeaF - Armageddon -Luna- |
| 5.92 | 4.69 | 6.62 | 6.13 / 5.88 / 5.39 | <0.6x | 0.60x | stream +tech | 220 | 131 | 17.8 | 1.93 | 31.0 / 27.0 | 86 / 82 | 26 / 31 / 3 | 52 |  | Cataclysmic Order - VENDeTTA [INSANE] |
| 5.96 | 4.72 | 6.75 | 6.26 / 6.01 / 5.52 | <0.6x | 0.60x | stream | 230 | 136 | 18.4 | 1.70 | 32.0 / 27.0 | 74 / 65 | 17 / 33 / 1 | 65 |  | 3034 / obj.siokaze - NS18 [ANOTHER+] |
| 6.18 | 4.85 | 6.88 | 6.35 / 6.08 / 5.55 | <0.6x | 0.60x | stream +tech | 193 | 115 | 15.0 | 1.47 | 32.5 / 30.5 | 82 / 73 | 12 / 35 / 1 | 80 |  | 風鈴奏 - Rhadamanthys[7A] |
| 6.26 | 5.05 | 7.06 | 6.58 / 6.34 / 5.85 | <0.6x | 0.55x | stream | 250 | 135 | 17.7 | 1.69 | 33.0 / 27.0 | 83 / 77 | 10 / 39 / 0 | 63 |  | 11.Soccer Team - ドキッ！けふぃーとひ・み・つｖのサッカータイム☆☆ニャホニャホしても、いいんですよ･･･？　～KEFIFAワールドカップ編 We love 汚滝健太郎～ |
| 5.98 | 4.68 | 6.78 | 6.26 / 6.00 / 5.48 | <0.6x | 0.55x | stream | 228 | 122 | 17.3 | 2.02 | 33.0 / 30.0 | 67 / 58 | 19 / 21 / 0 | 60 |  | 激辛マニア /差分赤い人 - Deublithick[HARDEST] |
| 6.27 | 4.94 | 6.97 | 6.44 / 6.17 / 5.64 | <0.6x | 0.55x | stream +tech | 90 | 133 | 16.4 | 1.76 | 34.5 / 31.5 | 85 / 81 | 9 / 24 / 6 | 60 |  | w_tre - mom [サレン] |
| 6.08 | 4.81 | 6.78 | 6.27 / 6.02 / 5.51 | <0.6x | 0.55x | stream +tech | 1 | 145 | 15.1 | 1.81 | 35.0 / 29.5 | 85 / 77 | 2 / 4 / 2 | 57 |  | 紅蓮月影 - Andro [F] |
| 6.15 | 5.08 | 6.95 | 6.52 / 6.31 / 5.88 | <0.6x | 0.50x | stream | 200 | 105 | 19.5 | 1.90 | 36.5 / 29.0 | 86 / 76 | 25 / 38 / 0 | 75 |  | wa. / 百舌谷 obj:kuro - Black Lotus [SP CHALLENGER+] |
| 6.67 | 5.25 | 7.37 | 6.80 / 6.52 / 5.96 | <0.6x | 0.50x | stream +tech | 185 | 127 | 16.6 | 1.49 | 37.5 / 32.5 | 79 / 66 | 18 / 33 / 0 | 84 |  | Jun Kuroda - Terpsichore [Li] |

### Chordstream: never played, lowest eSR

The first chordstream charts to reach at 0.85–0.9x as C rises. Sorted by eSR.

| SR | HT SR | eSR | eSR at 0.9 / 0.85 / 0.75x | Rate → C | Wall rate | Type | BPM | Len s | nps | Chord | Peak / p90 | ≥16 / ≥19 % | CS / S / JK % | Thumb/min | Best / now | Chart |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4.10 | 3.30 | 4.80 | 4.48 / 4.32 / 4.00 | 0.75x | 1.0x | chordstream +tech | 130 | 118 | 14.8 | 2.06 | 19.5 / 18.0 | 69 / 3 | 67 / 17 / 0 | 24 |  | 七草くりむ mov.都森れん obj.Mary_Sue - IDOLL [DOLLISH] |
| 4.90 | 3.98 | 4.90 | 4.53 / 4.35 / 3.98 | 0.75x | 0.70x | chordstream | 123 | 142 | 16.8 | 2.18 | 27.5 / 22.0 | 81 / 31 | 67 / 6 / 5 | 41 |  | 38k - レトロモダンの玩具工場 [INSANE] |
| 5.12 | 4.07 | 5.12 | 4.70 / 4.48 / 4.06 | 0.75x | 0.75x | chordstream | 128 | 136 | 17.6 | 2.17 | 26.0 / 23.5 | 80 / 67 | 45 / 1 / 14 | 48 |  | crossworld / obj. Lennon - Zero Feet [INSANE] |
| 5.27 | 4.17 | 5.27 | 4.83 / 4.61 / 4.17 | 0.70x | 0.70x | chordstream | 134 | 128 | 14.8 | 2.29 | 26.5 / 24.5 | 78 / 73 | 52 / 0 / 0 | 30 |  | 哀愁マニア / obj.siokaze - the lost dedicated [nostalgia] |
| 5.28 | 4.22 | 5.28 | 4.86 / 4.64 / 4.22 | 0.70x | 0.65x | chordstream +tech | 162 | 142 | 14.5 | 2.19 | 29.0 / 26.5 | 84 / 73 | 40 / 6 / 6 | 34 |  | eicateve - Vorota Collapse -Hopeless- |
| 5.30 | 4.17 | 5.30 | 4.85 / 4.63 / 4.18 | 0.70x | 0.65x | chordstream | 150 | 132 | 20.7 | 2.07 | 29.5 / 25.5 | 94 / 88 | 65 / 15 / 0 | 63 |  | Sterrite - Σnergy -яevolution-[Steяrite] |
| 5.34 | 4.23 | 5.34 | 4.89 / 4.67 / 4.22 | 0.70x | 0.75x | chordstream | 208 | 115 | 16.1 | 2.06 | 26.0 / 22.5 | 82 / 67 | 37 / 15 / 7 | 25 |  | ETIA. vs MM Sequence - DISCHARGE RUSH [metallic] |
| 5.38 | 4.32 | 5.38 | 4.95 / 4.74 / 4.32 | 0.65x | 0.70x | chordstream | 148 | 123 | 17.7 | 2.03 | 27.5 / 24.0 | 81 / 68 | 50 / 1 / 10 | 56 |  | P.E. / D - Central GRAY [Crazy] |
| 5.40 | 4.32 | 5.40 | 4.97 / 4.75 / 4.32 | 0.65x | 0.65x | chordstream +tech | 200 | 154 | 16.9 | 1.78 | 28.0 / 23.5 | 78 / 52 | 35 / 28 / 8 | 67 |  | ああああ茶漬け - さよならコスモノート [Another+] |
| 5.42 | 4.29 | 5.42 | 4.97 / 4.74 / 4.28 | 0.70x | 0.65x | chordstream +tech | 165 | 128 | 19.3 | 2.05 | 30.0 / 27.0 | 91 / 82 | 40 / 27 / 7 | 68 |  | LisicA - イナリッチ [MONEY] |
| 5.43 | 4.37 | 5.43 | 5.01 / 4.79 / 4.37 | 0.65x | 0.65x | chordstream | 160 | 110 | 19.9 | 2.09 | 28.0 / 24.5 | 90 / 83 | 71 / 1 / 0 | 82 |  | Sakamiya feat.一花 - Impulse of destruction [Insane] |
| 5.48 | 4.34 | 5.48 | 5.03 / 4.80 / 4.34 | 0.65x | 0.65x | chordstream | 173 | 147 | 19.9 | 2.30 | 28.0 / 26.0 | 93 / 77 | 60 / 6 / 6 | 62 |  | yukitani / DKN - Amusing Reflection Rag. [F] |
| 5.48 | 4.29 | 5.48 | 5.00 / 4.76 / 4.29 | 0.70x | 0.65x | chordstream +tech | 170 | 162 | 17.7 | 1.57 | 29.5 / 27.5 | 76 / 72 | 24 / 24 / 0 | 81 |  | ルゼ ☆ えみゅう。 ☆ 石王マサト - 運命論 [Atropos] |
| 5.49 | 4.43 | 5.49 | 5.07 / 4.86 / 4.44 | 0.65x | 0.70x | chordstream | 160 | 150 | 15.1 | 1.91 | 27.5 / 23.5 | 62 / 48 | 30 / 8 / 3 | 48 |  | nitro - [line-epsilon] -DriFter- |
| 5.50 | 4.38 | 5.50 | 5.05 / 4.82 / 4.38 | 0.65x | 0.65x | chordstream | 160 | 123 | 20.1 | 1.71 | 28.0 / 26.0 | 93 / 90 | 38 / 37 / 0 | 91 |  | Omnipotenx /差分　赤い人 - PEACE BREAKER[HARDEST] |
| 5.52 | 4.46 | 5.52 | 5.10 / 4.88 / 4.46 | 0.65x | 0.65x | chordstream | 199 | 125 | 16.9 | 2.19 | 28.0 / 24.0 | 77 / 61 | 48 / 3 / 5 | 47 |  | DENPA SAMPLER - NANI-KORE -はぁ?- |
| 5.52 | 4.40 | 5.52 | 5.07 / 4.85 / 4.40 | 0.65x | 0.65x | chordstream | 190 | 121 | 16.8 | 2.17 | 29.5 / 25.0 | 81 / 73 | 31 / 10 / 20 | 42 |  | EBIMAYO - GOODTEK [鷺梁津駅1番出口から徒歩10分] |
| 5.54 | 4.36 | 5.54 | 5.07 / 4.83 / 4.36 | 0.65x | 0.65x | chordstream | 190 | 132 | 16.1 | 1.87 | 29.5 / 26.0 | 73 / 51 | 30 / 13 / 3 | 52 |  | Micelle - PhonDrome![GALAPAGOS'] |
| 5.58 | 4.41 | 5.58 | 5.11 / 4.87 / 4.40 | 0.65x | 0.65x | chordstream | 170 | 119 | 18.2 | 1.85 | 30.0 / 28.0 | 87 / 66 | 28 / 24 / 0 | 76 |  | Is-m/steelyvibe - Fanciful False [Pain] |
| 5.58 | 4.44 | 5.58 | 5.12 / 4.89 / 4.43 | 0.65x | 0.60x | chordstream +tech | 162 | 109 | 13.7 | 1.81 | 32.0 / 26.0 | 71 / 51 | 22 / 22 / 1 | 50 |  | U.P. - Sylvie [Teaching Feeling] |
| 5.58 | 4.43 | 5.58 | 5.12 / 4.89 / 4.43 | 0.65x | 0.65x | chordstream | 130 | 146 | 18.1 | 2.47 | 28.5 / 26.5 | 87 / 84 | 60 / 0 / 0 | 39 |  | ridis /obj. laner - Rigel [laner] |
| 5.65 | 4.52 | 5.65 | 5.20 / 4.97 / 4.52 | 0.65x | 0.65x | chordstream +tech | 190 | 137 | 14.3 | 1.83 | 30.0 / 27.0 | 76 / 65 | 3 / 2 / 1 | 47 |  | MALVA. vs. Venstant - Spiritoso Killer[SP DEATH] |
| 5.66 | 4.49 | 5.66 | 5.19 / 4.96 / 4.49 | 0.65x | 0.55x | chordstream | 162 | 107 | 17.5 | 1.90 | 34.0 / 26.5 | 84 / 79 | 45 / 13 / 0 | 79 |  | enxel vs D.J.Nero - Misdirection[Black children] |
| 5.66 | 4.54 | 5.66 | 5.21 / 4.99 / 4.54 | 0.65x | 0.60x | chordstream +tech | 260 | 138 | 18.6 | 1.95 | 31.5 / 26.0 | 92 / 68 | 42 / 24 / 10 | 60 |  | 菊田研究所/lactate - Free Hand zero [ANOTHER*] |
| 5.67 | 4.41 | 5.67 | 5.16 / 4.91 / 4.41 | 0.65x | 0.65x | chordstream | 146 | 118 | 20.6 | 2.46 | 29.0 / 28.5 | 86 / 83 | 55 / 0 / 5 | 48 |  | Ithaca Chasma - Tethys -Odysseus- |

123 more match; filter the CSV.

### Tech: never played, tech flag, lowest eSR

Sorted by eSR.

| SR | HT SR | eSR | eSR at 0.9 / 0.85 / 0.75x | Rate → C | Wall rate | Type | BPM | Len s | nps | Chord | Peak / p90 | ≥16 / ≥19 % | CS / S / JK % | Thumb/min | Best / now | Chart |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4.10 | 3.30 | 4.80 | 4.48 / 4.32 / 4.00 | 0.75x | 1.0x | chordstream +tech | 130 | 118 | 14.8 | 2.06 | 19.5 / 18.0 | 69 / 3 | 67 / 17 / 0 | 24 |  | 七草くりむ mov.都森れん obj.Mary_Sue - IDOLL [DOLLISH] |
| 5.28 | 4.22 | 5.28 | 4.86 / 4.64 / 4.22 | 0.70x | 0.65x | chordstream +tech | 162 | 142 | 14.5 | 2.19 | 29.0 / 26.5 | 84 / 73 | 40 / 6 / 6 | 34 |  | eicateve - Vorota Collapse -Hopeless- |
| 5.40 | 4.32 | 5.40 | 4.97 / 4.75 / 4.32 | 0.65x | 0.65x | chordstream +tech | 200 | 154 | 16.9 | 1.78 | 28.0 / 23.5 | 78 / 52 | 35 / 28 / 8 | 67 |  | ああああ茶漬け - さよならコスモノート [Another+] |
| 5.42 | 4.29 | 5.42 | 4.97 / 4.74 / 4.28 | 0.70x | 0.65x | chordstream +tech | 165 | 128 | 19.3 | 2.05 | 30.0 / 27.0 | 91 / 82 | 40 / 27 / 7 | 68 |  | LisicA - イナリッチ [MONEY] |
| 5.48 | 4.29 | 5.48 | 5.00 / 4.76 / 4.29 | 0.70x | 0.65x | chordstream +tech | 170 | 162 | 17.7 | 1.57 | 29.5 / 27.5 | 76 / 72 | 24 / 24 / 0 | 81 |  | ルゼ ☆ えみゅう。 ☆ 石王マサト - 運命論 [Atropos] |
| 5.58 | 4.44 | 5.58 | 5.12 / 4.89 / 4.43 | 0.65x | 0.60x | chordstream +tech | 162 | 109 | 13.7 | 1.81 | 32.0 / 26.0 | 71 / 51 | 22 / 22 / 1 | 50 |  | U.P. - Sylvie [Teaching Feeling] |
| 5.65 | 4.52 | 5.65 | 5.20 / 4.97 / 4.52 | 0.65x | 0.65x | chordstream +tech | 190 | 137 | 14.3 | 1.83 | 30.0 / 27.0 | 76 / 65 | 3 / 2 / 1 | 47 |  | MALVA. vs. Venstant - Spiritoso Killer[SP DEATH] |
| 5.66 | 4.54 | 5.66 | 5.21 / 4.99 / 4.54 | 0.65x | 0.60x | chordstream +tech | 260 | 138 | 18.6 | 1.95 | 31.5 / 26.0 | 92 / 68 | 42 / 24 / 10 | 60 |  | 菊田研究所/lactate - Free Hand zero [ANOTHER*] |
| 5.84 | 4.71 | 5.84 | 5.39 / 5.16 / 4.70 | 0.60x | 0.60x | chordstream +tech | 145 | 142 | 15.0 | 2.15 | 30.5 / 27.5 | 76 / 65 | 19 / 6 / 17 | 55 |  | saaa - Time shrinker [INSANE] |
| 5.87 | 4.78 | 5.87 | 5.44 / 5.22 / 4.78 | <0.6x | 0.60x | chordstream +tech | 136 | 159 | 15.6 | 1.94 | 32.0 / 25.5 | 66 / 51 | 33 / 17 / 2 | 56 |  | MALVA. - Heilenwelt [SP N/A] |
| 5.89 | 4.63 | 5.89 | 5.39 / 5.13 / 4.63 | 0.60x | 0.60x | chordstream +tech | 160 | 129 | 19.4 | 2.12 | 31.0 / 28.5 | 94 / 87 | 34 / 10 / 9 | 64 |  | qfeileadh - シレノ [CATACLYSM] |
| 5.91 | 4.67 | 5.91 | 5.41 / 5.17 / 4.67 | 0.60x | 0.60x | chordstream +tech | 186 | 103 | 24.0 | 2.69 | 31.0 / 29.0 | 98 / 98 | 87 / 0 / 1 | 47 |  | Atomic Sphere / obj : Mary_Sue - Amaranth [SILLY] |
| 5.31 | 4.19 | 6.01 | 5.56 / 5.34 / 4.90 | <0.6x | 0.70x | stream +tech | 200 | 112 | 15.7 | 1.57 | 27.0 / 26.0 | 86 / 82 | 1 / 56 / 0 | 76 |  | uet / obj.rat + C4 - Anarchist [Autonomism] |
| 6.03 | 4.76 | 6.03 | 5.52 / 5.27 / 4.77 | 0.60x | 0.55x | chordstream +tech | 165 | 144 | 17.4 | 2.18 | 33.0 / 30.5 | 88 / 85 | 54 / 0 / 0 | 43 |  | NS-Factory / obj.siokaze - MASAMUNE [MANIAQ] |
| 5.36 | 4.30 | 6.06 | 5.64 / 5.43 / 5.00 | <0.6x | 0.65x | stream +tech | 158 | 112 | 16.1 | 1.52 | 29.0 / 24.0 | 74 / 55 | 13 / 44 / 0 | 86 |  | Sobrem feat.Sound piercer - HoneyButterBass [Toxic] |
| 6.08 | 4.79 | 6.08 | 5.56 / 5.31 / 4.79 | 0.60x | 0.60x | chordstream +tech | 203 | 125 | 17.3 | 1.83 | 32.0 / 29.0 | 83 / 77 | 28 / 20 / 3 | 64 |  | xi / selene. - Bad Elixir -Eclipse- |
| 5.39 | 4.28 | 6.09 | 5.65 / 5.42 / 4.98 | <0.6x | 0.65x | stream +tech | 96 | 142 | 17.3 | 1.53 | 28.5 / 25.0 | 75 / 67 | 1 / 43 / 1 | 102 |  | qfeileadh＆レゾナンスもえこ - Psalms ～魂の還るばしょ～ [SP INSANE] |
| 6.21 | 4.98 | 6.21 | 5.72 / 5.47 / 4.98 | <0.6x | 0.60x | chordstream +tech | 172 | 137 | 15.4 | 2.48 | 32.0 / 27.5 | 76 / 54 | 23 / 1 / 13 | 38 |  | plastic feat.サキト / obj:sarada - ひつぎとふたご [逝] |
| 5.52 | 4.45 | 6.22 | 5.79 / 5.58 / 5.15 | <0.6x | 0.65x | stream +tech | 210 | 93 | 18.8 | 1.84 | 29.5 / 26.0 | 88 / 64 | 26 / 37 / 18 | 59 |  | Se-U-Ra - LOSHAXI -Hopeless- |
| 5.52 | 4.39 | 6.22 | 5.77 / 5.54 / 5.09 | <0.6x | 0.65x | chordstream +tech | 315 | 134 | 19.5 | 2.38 | 28.5 / 25.5 | 92 / 81 | 61 / 2 / 6 | 35 |  | FALL feat. yufu_sekka - Goodbye My Phantasia [HAMUPOP] |

13 more match; filter the CSV.

<!-- END:ROLES -->

## 5. Every chart, by level

Sorted by SR within each level.

<!-- BEGIN:FULL -->
### sl7 (72 charts)

| SR | HT SR | eSR | eSR at 0.9 / 0.85 / 0.75x | Rate → C | Wall rate | Type | BPM | Len s | nps | Chord | Peak / p90 | ≥16 / ≥19 % | CS / S / JK % | Thumb/min | Best / now | Chart |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4.08 | 3.19 | 4.88 | 4.52 / 4.35 / 3.99 | 0.75x | 0.95x | stream | 190 | 141 | 15.6 | 1.08 | 20.5 / 19.5 | 87 / 78 | 0 / 75 / 0 | 153 |  | mitssi feat. SeeU obj:goe - あなた [Delay24] |
| 4.10 | 3.30 | 4.80 | 4.48 / 4.32 / 4.00 | 0.75x | 1.0x | chordstream +tech | 130 | 118 | 14.8 | 2.06 | 19.5 / 18.0 | 69 / 3 | 67 / 17 / 0 | 24 |  | 七草くりむ mov.都森れん obj.Mary_Sue - IDOLL [DOLLISH] |
| 4.89 | 3.97 | 4.89 | 4.52 / 4.33 / 3.96 | 0.75x | 0.75x | chordstream | 271 | 127 | 14.8 | 2.09 | 25.5 / 22.5 | 74 / 62 | 34 / 7 / 13 | 34 | 97.94 | 立秋 feat.ちょこ/obj:wak - プナイプナイせんそう[LITTLE DAEMON] |
| 5.16 | 4.13 | 5.86 | 5.45 / 5.25 / 4.84 | <0.6x | 0.65x | stream +tech | 212 | 139 | 16.7 | 1.92 | 29.0 / 23.5 | 78 / 61 | 29 / 34 / 3 | 50 | 97.28 | uma vs. モリモリあつし - Re:End of a Dream [Re:LAPITHER] |
| 5.24 | 4.13 | 5.24 | 4.80 / 4.58 / 4.14 | 0.70x | 0.70x | chordstream | 174 | 151 | 16.9 | 1.79 | 27.0 / 24.5 | 85 / 75 | 32 / 28 / 0 | 69 | 97.17 | Lipschitz - exists Uniquely [INSANE] |
| 5.27 | 4.17 | 5.27 | 4.83 / 4.61 / 4.17 | 0.70x | 0.70x | chordstream | 134 | 128 | 14.8 | 2.29 | 26.5 / 24.5 | 78 / 73 | 52 / 0 / 0 | 30 |  | 哀愁マニア / obj.siokaze - the lost dedicated [nostalgia] |
| 5.28 | 4.22 | 5.28 | 4.86 / 4.64 / 4.22 | 0.70x | 0.65x | chordstream +tech | 162 | 142 | 14.5 | 2.19 | 29.0 / 26.5 | 84 / 73 | 40 / 6 / 6 | 34 |  | eicateve - Vorota Collapse -Hopeless- |
| 5.30 | 4.17 | 5.30 | 4.85 / 4.63 / 4.18 | 0.70x | 0.65x | chordstream | 150 | 132 | 20.7 | 2.07 | 29.5 / 25.5 | 94 / 88 | 65 / 15 / 0 | 63 |  | Sterrite - Σnergy -яevolution-[Steяrite] |
| 5.31 | 4.19 | 6.01 | 5.56 / 5.34 / 4.90 | <0.6x | 0.70x | stream +tech | 200 | 112 | 15.7 | 1.57 | 27.0 / 26.0 | 86 / 82 | 1 / 56 / 0 | 76 |  | uet / obj.rat + C4 - Anarchist [Autonomism] |
| 5.32 | 4.23 | 5.32 | 4.89 / 4.67 / 4.23 | 0.70x | 0.65x | chordstream | 139 | 138 | 17.4 | 2.15 | 28.0 / 25.5 | 81 / 74 | 50 / 6 / 0 | 45 | 97.46 | 黄泉路テヂーモ / obj : LindBlum - エーデルワイス[Linther] |
| 5.34 | 4.21 | 5.34 | 4.89 / 4.67 / 4.22 | 0.70x | 0.65x | chordstream +tech | 214 | 127 | 17.7 | 1.90 | 28.0 / 25.0 | 79 / 59 | 34 / 15 / 1 | 63 | 96.86 | ccgc - satellite -EARTH- |
| 5.36 | 4.30 | 6.06 | 5.64 / 5.43 / 5.00 | <0.6x | 0.65x | stream +tech | 158 | 112 | 16.1 | 1.52 | 29.0 / 24.0 | 74 / 55 | 13 / 44 / 0 | 86 |  | Sobrem feat.Sound piercer - HoneyButterBass [Toxic] |
| 5.36 | 4.28 | 5.36 | 4.93 / 4.71 / 4.28 | 0.70x | 0.65x | chordstream | 157 | 118 | 16.5 | 2.11 | 29.5 / 25.0 | 86 / 71 | 30 / 23 / 11 | 50 | 96.68 | D.J.Nero / obj:Monsta - Quad Queens[Monsther+] |
| 5.37 | 4.28 | 6.17 | 5.73 / 5.51 / 5.07 | <0.6x | 0.65x | stream | 190 | 116 | 17.6 | 1.92 | 30.0 / 24.0 | 86 / 82 | 1 / 6 / 2 | 82 | 97.70 | NIKITA / misokabocha / 差分 赤い人 - 夢、幻。 [HARDEST] |
| 5.39 | 4.27 | 5.39 | 4.94 / 4.72 / 4.27 | 0.70x | 0.70x | chordstream | 222 | 136 | 16.2 | 2.44 | 27.5 / 25.0 | 83 / 80 | 3 / 0 / 2 | 25 | 97.54 | Alicia* / BGA:Fleeting Lovely/ 差分 赤い人 - 煌舞姫ベアトリクス[HARDEST] |
| 5.39 | 4.28 | 6.09 | 5.65 / 5.42 / 4.98 | <0.6x | 0.65x | stream +tech | 96 | 142 | 17.3 | 1.53 | 28.5 / 25.0 | 75 / 67 | 1 / 43 / 1 | 102 |  | qfeileadh＆レゾナンスもえこ - Psalms ～魂の還るばしょ～ [SP INSANE] |
| 5.40 | 4.28 | 5.40 | 4.95 / 4.73 / 4.29 | 0.70x | 0.65x | chordstream | 188 | 121 | 19.0 | 1.84 | 29.0 / 26.0 | 79 / 74 | 31 / 30 / 0 | 65 | 96.55 | 猫蟹丸 / obj: black train - 7SP:雪の少女-MorningDash!Mix-[MANIAQ] |
| 5.40 | 4.32 | 5.40 | 4.97 / 4.75 / 4.32 | 0.65x | 0.65x | chordstream +tech | 200 | 154 | 16.9 | 1.78 | 28.0 / 23.5 | 78 / 52 | 35 / 28 / 8 | 67 |  | ああああ茶漬け - さよならコスモノート [Another+] |
| 5.42 | 4.33 | 6.22 | 5.79 / 5.57 / 5.14 | <0.6x | 0.60x | stream | 150* | 125 | 12.6 | 1.48 | 31.0 / 28.0 | 71 / 51 | 0 / 28 / 0 | 60 |  | GUANA / LuCenT - Another Day [Another Delay] |
| 5.43 | 4.33 | 5.43 | 4.99 / 4.77 / 4.33 | 0.65x | 0.65x | chordstream +tech | 192 | 110 | 18.2 | 2.12 | 29.0 / 24.5 | 90 / 78 | 58 / 14 / 1 | 54 | 98.10 | wa. vs ETIA./さ - Akasagarbha -Sabother- [Sabother] |
| 5.45 | 4.32 | 5.45 | 5.00 / 4.77 / 4.32 | 0.70x | 0.70x | chordstream | 132 | 147 | 18.0 | 2.28 | 27.0 / 25.0 | 74 / 65 | 51 / 0 / 0 | 57 | 97.84 | ケットシー /obj:スノート - アレア→イデア [Snother] |
| 5.47 | 4.36 | 5.47 | 5.03 / 4.80 / 4.36 | 0.65x | 0.60x | chordstream | 140 | 118 | 19.6 | 2.21 | 30.5 / 26.0 | 89 / 82 | 68 / 1 / 0 | 63 | 95.95 | Linne X SCTL - WHIRLWIND [EXTRA] |
| 5.48 | 4.34 | 5.48 | 5.03 / 4.80 / 4.34 | 0.65x | 0.65x | chordstream | 173 | 147 | 19.9 | 2.30 | 28.0 / 26.0 | 93 / 77 | 60 / 6 / 6 | 62 |  | yukitani / DKN - Amusing Reflection Rag. [F] |
| 5.49 | 4.33 | 5.49 | 5.03 / 4.80 / 4.33 | 0.65x | 0.60x | chordstream | 120 | 128 | 18.5 | 2.20 | 30.5 / 29.5 | 86 / 73 | 54 / 6 / 4 | 56 | 97.20 | Yu^ta / obj:Azel - 現実をカットアップしてみた [Append+] |
| 5.49 | 4.39 | 6.29 | 5.85 / 5.63 / 5.18 | <0.6x | 0.65x | stream | 185 | 146 | 16.2 | 1.72 | 30.0 / 24.5 | 81 / 68 | 14 / 42 / 0 | 68 |  | Ark-Z  Illustration by 春雨 / obj:BAECON - Singing of Night birds [SKY] |
| 5.50 | 4.38 | 5.50 | 5.05 / 4.83 / 4.38 | 0.65x | 0.65x | chordstream | 168* | 113 | 19.3 | 2.31 | 30.0 / 26.0 | 90 / 73 | 51 / 4 / 10 | 39 | 94.71 | Rocky / obj.siokaze - 多重極展開 [MANIAQ] |
| 5.51 | 4.33 | 6.31 | 5.84 / 5.60 / 5.13 | <0.6x | 0.60x | stream | 175 | 107 | 13.3 | 1.46 | 30.5 / 26.5 | 60 / 51 | 16 / 23 / 0 | 53 | 95.11 | Nizikawa feat. nayuta - Babel [HARDEST] |
| 5.52 | 4.46 | 5.52 | 5.10 / 4.88 / 4.46 | 0.65x | 0.65x | chordstream | 199 | 125 | 16.9 | 2.19 | 28.0 / 24.0 | 77 / 61 | 48 / 3 / 5 | 47 |  | DENPA SAMPLER - NANI-KORE -はぁ?- |
| 5.52 | 4.34 | 6.32 | 5.85 / 5.62 / 5.15 | <0.6x | 0.65x | stream | 180 | 128 | 16.6 | 1.83 | 29.5 / 27.0 | 92 / 79 | 18 / 49 / 0 | 60 |  | Lian - Remembrance [INSANE] |
| 5.52 | 4.40 | 5.52 | 5.07 / 4.85 / 4.40 | 0.65x | 0.65x | chordstream | 190 | 121 | 16.8 | 2.17 | 29.5 / 25.0 | 81 / 73 | 31 / 10 / 20 | 42 |  | EBIMAYO - GOODTEK [鷺梁津駅1番出口から徒歩10分] |
| 5.52 | 4.45 | 6.22 | 5.79 / 5.58 / 5.15 | <0.6x | 0.65x | stream +tech | 210 | 93 | 18.8 | 1.84 | 29.5 / 26.0 | 88 / 64 | 26 / 37 / 18 | 59 |  | Se-U-Ra - LOSHAXI -Hopeless- |
| 5.53 | 4.39 | 5.53 | 5.07 / 4.84 / 4.39 | 0.65x | 0.60x | chordstream +tech | 198 | 126 | 14.3 | 1.88 | 31.5 / 26.0 | 77 / 65 | 26 / 20 / 1 | 39 | 97.13 | にっすぃー - dimension_wanderer [dreamer] |
| 5.53 | 4.36 | 6.33 | 5.86 / 5.63 / 5.16 | <0.6x | 0.65x | stream | 191 | 84 | 20.4 | 1.68 | 29.5 / 26.0 | 93 / 82 | 13 / 72 / 0 | 76 | 94.95 | WOOD - fuga(普通 Version) |
| 5.55 | 4.35 | 5.55 | 5.07 / 4.83 / 4.35 | 0.65x | 0.65x | chordstream | 180 | 97 | 20.3 | 2.00 | 30.0 / 28.5 | 86 / 81 | 53 / 11 / 0 | 64 | 97.33 | Yu^ta - Ninja Castle [Slayer] |
| 5.58 | 4.41 | 5.58 | 5.11 / 4.87 / 4.40 | 0.65x | 0.65x | chordstream | 170 | 119 | 18.2 | 1.85 | 30.0 / 28.0 | 87 / 66 | 28 / 24 / 0 | 76 |  | Is-m/steelyvibe - Fanciful False [Pain] |
| 5.58 | 4.44 | 5.58 | 5.12 / 4.89 / 4.43 | 0.65x | 0.60x | chordstream +tech | 162 | 109 | 13.7 | 1.81 | 32.0 / 26.0 | 71 / 51 | 22 / 22 / 1 | 50 |  | U.P. - Sylvie [Teaching Feeling] |
| 5.59 | 4.42 | 5.59 | 5.12 / 4.89 / 4.42 | 0.65x | 0.65x | chordstream | 200 | 130 | 18.0 | 1.95 | 30.0 / 27.5 | 81 / 77 | 48 / 5 / 1 | 59 | 96.41 | ZUN remixed by LeaF - Calamity Fortune [MASTER] |
| 5.61 | 4.55 | 6.01 | 5.58 / 5.37 / 4.94 | <0.6x | 0.65x | jack | 230 | 152 | 14.2 | 2.54 | 29.0 / 24.5 | 67 / 46 | 15 / 1 / 33 | 20 |  | しーけー - アトロポスと最果の探求者 [dilaceration] |
| 5.64 | 4.44 | 5.64 | 5.16 / 4.92 / 4.44 | 0.65x | 0.65x | chordstream | 175 | 91 | 20.5 | 1.83 | 30.0 / 26.5 | 83 / 79 | 53 / 9 / 0 | 90 | 97.93 | dj Extrose with Miku Hatsune - Synthesizer M.H. [消失] |
| 5.64 | 4.50 | 6.34 | 5.88 / 5.65 / 5.20 | <0.6x | 0.55x | stream +tech | 152* | 135 | 15.6 | 1.38 | 33.0 / 26.5 | 72 / 58 | 6 / 51 / 0 | 84 |  | Widowmaker - Giselle [Etude] |
| 5.69 | 4.53 | 5.69 | 5.22 / 4.99 / 4.53 | 0.65x | 0.60x | chordstream | 167 | 133 | 17.1 | 2.09 | 30.5 / 27.5 | 78 / 70 | 47 / 4 / 11 | 56 | 96.76 | er / obj:夢瑠 - スーパーイザナギオブジェクト [yumether] |
| 5.70 | 4.47 | 5.70 | 5.21 / 4.96 / 4.47 | 0.65x | 0.65x | chordstream | 148 | 130 | 20.1 | 2.55 | 29.0 / 25.5 | 93 / 76 | 58 / 0 / 8 | 45 | 98.54 | RYO/obj:980円の人+ - Sky is the Limit[BlackMax] |
| 5.72 | 4.55 | 5.72 | 5.25 / 5.02 / 4.55 | 0.65x | 0.60x | chordstream | 175 | 134 | 17.1 | 2.00 | 31.5 / 27.0 | 82 / 71 | 47 / 2 / 0 | 61 | 97.43 | Moses/ 差分 赤い人 - Exodus[HARDEST] |
| 5.74 | 4.69 | 5.74 | 5.32 / 5.11 / 4.69 | 0.60x | 0.60x | chordstream +tech | 145 | 156 | 18.1 | 2.02 | 32.0 / 24.0 | 87 / 68 | 39 / 21 / 9 | 59 | 97.21 | ぽんきち - ココナツ・アバンチュール [SP BLACKANOTHER] |
| 5.76 | 4.56 | 6.16 | 5.68 / 5.44 / 4.96 | <0.6x | 0.65x | jack | 150 | 131 | 15.5 | 2.63 | 28.5 / 25.5 | 73 / 49 | 26 / 0 / 37 | 18 |  | anubasu-anubasu - Materialize Anything [Almighty] |
| 5.77 | 4.60 | 5.77 | 5.30 / 5.07 / 4.60 | 0.60x | 0.60x | chordstream | 180 | 88 | 22.9 | 2.86 | 30.5 / 29.0 | 94 / 92 | 48 / 0 / 28 | 46 | 98.30 | Est/さ - cotton39% (EX) |
| 5.82 | 4.57 | 5.82 | 5.32 / 5.07 / 4.57 | 0.65x | 0.60x | chordstream | 150 | 136 | 17.4 | 2.24 | 32.5 / 29.5 | 78 / 75 | 43 / 6 / 2 | 42 | 98.38 | あとぅす feat.つゆり花鈴 - endemize[INSANE] |
| 5.84 | 4.58 | 5.84 | 5.34 / 5.08 / 4.58 | 0.65x | 0.55x | chordstream | 150 | 133 | 16.8 | 2.18 | 33.0 / 28.0 | 86 / 83 | 53 / 2 / 0 | 49 | 96.16 | daisan/ 差分 赤い人 - 平衡世界 Parallel World[HARDEST] |
| 5.84 | 4.71 | 5.84 | 5.39 / 5.16 / 4.70 | 0.60x | 0.60x | chordstream +tech | 145 | 142 | 15.0 | 2.15 | 30.5 / 27.5 | 76 / 65 | 19 / 6 / 17 | 55 |  | saaa - Time shrinker [INSANE] |
| 5.84 | 4.60 | 5.84 | 5.34 / 5.09 / 4.59 | 0.65x | 0.60x | chordstream | 150 | 103 | 16.1 | 1.86 | 31.5 / 29.0 | 83 / 72 | 35 / 21 / 0 | 59 | 93.60 | 麦コロッケ - すばらきしこのせかい |
| 5.89 | 4.67 | 5.89 | 5.40 / 5.16 / 4.67 | 0.60x | 0.60x | chordstream | 150 | 147 | 15.2 | 2.08 | 32.0 / 29.0 | 75 / 69 | 39 / 7 / 0 | 42 | 97.18 | ETIA. - Scaffold -Luna- |
| 5.90 | 4.76 | 5.90 | 5.44 / 5.22 / 4.76 | 0.60x | 0.60x | chordstream | 222 | 87 | 21.3 | 3.00 | 32.0 / 27.5 | 90 / 84 | 38 / 1 / 33 | 34 | 97.59 | Syatten / obj:BAECON - In The Wind -うままう- |
| 5.91 | 4.66 | 5.91 | 5.41 / 5.16 / 4.66 | 0.60x | 0.60x | chordstream | 160 | 111 | 18.9 | 2.09 | 32.0 / 28.5 | 81 / 70 | 45 / 3 / 0 | 76 | 97.48 | Yu^ta - Love-Colored Look of the Sky [SSUT] |
| 5.91 | 4.68 | 5.91 | 5.42 / 5.17 / 4.69 | 0.60x | 0.60x | chordstream | 186 | 93 | 19.3 | 1.88 | 30.5 / 28.0 | 79 / 71 | 39 / 20 / 4 | 57 | 96.58 | Yu^ta - シオカラ節 (Club & FM Remix) [S+30] |
| 5.91 | 4.66 | 5.91 | 5.41 / 5.16 / 4.66 | 0.60x | 0.60x | chordstream | 173* | 138 | 16.8 | 2.27 | 31.5 / 27.5 | 75 / 69 | 24 / 11 / 11 | 42 |  | Vanilla Flavor - Citrus Sunset *･゜ﾟ･*:.｡..｡.:*･'(*ﾟ▽ﾟ*)'･*:.｡. .｡.:*･゜ﾟ･* |
| 5.92 | 4.65 | 5.92 | 5.41 / 5.16 / 4.65 | 0.60x | 0.60x | chordstream | 148 | 143 | 14.9 | 2.09 | 32.5 / 27.5 | 79 / 66 | 40 / 5 / 0 | 50 | 96.34 | anubasu-anubasu/6UT3/SHU10/U-hey/Lafale/CELLON./Kankitsu - Astronomical Twilight [Sunrise] |
| 5.95 | 4.78 | 5.95 | 5.48 / 5.25 / 4.78 | 0.60x | 0.60x | chordstream | 200* | 148 | 15.8 | 2.00 | 31.5 / 28.0 | 79 / 69 | 40 / 6 / 2 | 54 |  | UnLimited (Ural vs. Lian) - Lebensumlauf [INSANE] |
| 5.97 | 4.72 | 5.97 | 5.47 / 5.22 / 4.72 | 0.60x | 0.60x | chordstream | 164 | 111 | 19.9 | 2.17 | 31.5 / 27.0 | 89 / 87 | 67 / 0 / 0 | 70 | 97.71 | +45 / obj:BAECON - B e l i - R[rebellion] |
| 6.01 | 4.76 | 6.01 | 5.51 / 5.26 / 4.76 | 0.60x | 0.55x | chordstream | 180 | 133 | 16.9 | 2.37 | 33.5 / 28.5 | 80 / 76 | 36 / 5 / 10 | 36 | 97.61 | DashRaver feat. RainbowColors - Taken The First Step -SILVER Edit- [yumether] |
| 6.04 | 4.78 | 6.04 | 5.54 / 5.29 / 4.78 | 0.60x | 0.55x | chordstream | 156 | 132 | 17.5 | 2.53 | 33.0 / 29.0 | 88 / 69 | 43 / 3 / 4 | 41 |  | KAH (BGA:自動車原付　イラスト:手鞠鈴) - energy night [JOY] |
| 6.08 | 4.82 | 6.08 | 5.58 / 5.33 / 4.82 | 0.60x | 0.55x | chordstream | 170 | 136 | 16.1 | 2.25 | 34.0 / 28.0 | 67 / 58 | 38 / 3 / 2 | 41 |  | nora2r 出前 - GO BACK 2 YOUR RAVE [EX] |
| 6.10 | 5.00 | 6.10 | 5.66 / 5.44 / 4.99 | <0.6x | 0.55x | chordstream | 138* | 111 | 19.4 | 2.40 | 33.0 / 27.5 | 82 / 69 | 52 / 2 / 6 | 40 | 95.77 | mommy /差分 赤い人/reobj : ?? - Funny Funky Freaky[HARD+] |
| 6.13 | 4.84 | 6.53 | 6.01 / 5.75 / 5.24 | <0.6x | 0.55x | jack | 170 | 135 | 16.3 | 2.47 | 33.5 / 29.0 | 79 / 71 | 16 / 17 / 19 | 36 | 98.87 | mossari - Coda [ZOI] |
| 6.17 | 4.91 | 6.57 | 6.07 / 5.82 / 5.32 | <0.6x | 0.60x | jack | 171 | 94 | 22.5 | 3.87 | 32.0 / 27.0 | 95 / 88 | 0 / 0 / 87 | 27 |  | カラフル・サウンズ・ポート / obj:Lennon - 村 [村 of a Bitch] |
| 6.21 | 5.00 | 6.21 | 5.72 / 5.48 / 5.00 | <0.6x | 0.55x | chordstream | 180 | 117 | 17.1 | 2.50 | 35.0 / 29.5 | 79 / 67 | 32 / 0 / 6 | 23 | 97.67 | nora2r - Memory Of Sunrise [Pfeil] |
| 6.27 | 5.17 | 6.27 | 5.83 / 5.61 / 5.16 | <0.6x | 0.60x | chordstream | 160 | 144 | 18.4 | 2.14 | 31.0 / 26.5 | 86 / 79 | 56 / 1 / 3 | 54 |  | siromaru + cranky // movie: iimo // - conflict [ZOI-EX] |
| 6.28 | 5.03 | 6.68 | 6.18 / 5.93 / 5.43 | <0.6x | 0.55x | jack | 191 | 132 | 17.9 | 2.80 | 33.0 / 29.0 | 85 / 77 | 8 / 2 / 42 | 33 | 96.94 | P4koo/つゆり花鈴/BlueArpeggio - カタリスト [Excitation] |
| 6.29 | 4.93 | 6.29 | 5.75 / 5.48 / 4.94 | <0.6x | 0.50x | chordstream | 165 | 124 | 19.2 | 2.24 | 35.5 / 32.5 | 79 / 77 | 43 / 6 / 2 | 50 | 95.12 | あとぅす feat.つゆり花鈴 - endemize[INSANE] |
| 6.57 | 5.22 | 6.97 | 6.43 / 6.16 / 5.62 | <0.6x | 0.55x | jack | 201 | 125 | 18.9 | 2.80 | 35.0 / 30.0 | 86 / 79 | 9 / 3 / 43 | 36 |  | P4koo/つゆり花鈴/BlueArpeggio - カタリスト [Excitation] |
| 6.64 | 5.23 | 6.64 | 6.07 / 5.79 / 5.23 | <0.6x | 0.50x | chordstream | 187 | 123 | 17.9 | 2.47 | 36.0 / 32.5 | 84 / 78 | 20 / 10 / 19 | 40 | 96.98 | mossari - Coda [ZOI] |
| 6.64 | 5.33 | 6.64 | 6.11 / 5.85 / 5.32 | <0.6x | 0.55x | chordstream | 195 | 108 | 18.6 | 2.50 | 35.0 / 30.5 | 81 / 69 | 33 / 1 / 7 | 26 |  | nora2r - Memory Of Sunrise [Pfeil] |
| 6.74 | 5.42 | 7.14 | 6.61 / 6.35 / 5.82 | <0.6x | 0.50x | jack | 210 | 120 | 19.7 | 2.80 | 37.0 / 33.5 | 89 / 83 | 9 / 3 / 43 | 39 | 94.08 | P4koo/つゆり花鈴/BlueArpeggio - カタリスト [Excitation] |

### sl8 (77 charts)

| SR | HT SR | eSR | eSR at 0.9 / 0.85 / 0.75x | Rate → C | Wall rate | Type | BPM | Len s | nps | Chord | Peak / p90 | ≥16 / ≥19 % | CS / S / JK % | Thumb/min | Best / now | Chart |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4.87 | 3.82 | 5.67 | 5.25 / 5.04 / 4.63 | 0.60x | 0.70x | stream | 450 | 126 | 19.2 | 1.65 | 26.5 / 24.5 | 87 / 79 | 8 / 70 / 0 | 110 | 95.66 | Irish Kappa / selene. - Death Opera -Luna- |
| 4.90 | 3.98 | 4.90 | 4.53 / 4.35 / 3.98 | 0.75x | 0.70x | chordstream | 123 | 142 | 16.8 | 2.18 | 27.5 / 22.0 | 81 / 31 | 67 / 6 / 5 | 41 |  | 38k - レトロモダンの玩具工場 [INSANE] |
| 5.01 | 3.95 | 5.81 | 5.39 / 5.18 / 4.75 | <0.6x | 0.75x | stream | 190* | 122 | 18.1 | 1.62 | 26.0 / 23.5 | 91 / 75 | 18 / 51 / 2 | 70 |  | うまるつふり/obj.sitoras - 和鸞 [紅翼鳥] |
| 5.22 | 4.12 | 6.02 | 5.58 / 5.36 / 4.91 | <0.6x | 0.65x | stream | 145 | 99 | 18.7 | 1.41 | 28.0 / 24.5 | 81 / 75 | 17 / 44 / 0 | 99 | 94.77 | -45/わなな・BANI / obj:発汗BMS - Empress of Raizze [ストレッチ] |
| 5.38 | 4.27 | 5.78 | 5.34 / 5.12 / 4.67 | 0.60x | 0.70x | jack | 130 | 118 | 14.8 | 2.30 | 26.5 / 25.0 | 65 / 54 | 18 / 0 / 19 | 24 |  | music:litmus* / bms: :Poin7less - Flashdance [#] |
| 5.38 | 4.26 | 6.18 | 5.73 / 5.51 / 5.06 | <0.6x | 0.70x | stream | 190 | 111 | 17.6 | 1.70 | 27.5 / 26.5 | 76 / 67 | 17 / 33 / 0 | 82 |  | しらいし - XIX [MM] |
| 5.43 | 4.37 | 5.43 | 5.01 / 4.79 / 4.37 | 0.65x | 0.65x | chordstream | 160 | 110 | 19.9 | 2.09 | 28.0 / 24.5 | 90 / 83 | 71 / 1 / 0 | 82 |  | Sakamiya feat.一花 - Impulse of destruction [Insane] |
| 5.46 | 4.34 | 5.46 | 5.01 / 4.79 / 4.34 | 0.65x | 0.65x | chordstream | 140 | 118 | 20.6 | 2.25 | 29.0 / 26.0 | 93 / 87 | 80 / 0 / 0 | 70 | 97.27 | Linne X SCTL - WHIRLWIND [Wind Rush] |
| 5.47 | 4.29 | 6.27 | 5.80 / 5.56 / 5.09 | <0.6x | 0.65x | stream | 192 | 120 | 19.6 | 1.81 | 28.5 / 25.5 | 88 / 85 | 24 / 45 / 0 | 88 | 95.20 | 痛男次郎 obj:C4 - 自強號 [333] |
| 5.48 | 4.36 | 5.48 | 5.03 / 4.81 / 4.36 | 0.65x | 0.65x | chordstream +tech | 110 | 122 | 19.0 | 2.68 | 29.0 / 26.0 | 86 / 77 | 60 / 0 / 0 | 40 | 97.80 | er/ 差分 - 午後のこいしちゃん [HARDEST] |
| 5.49 | 4.43 | 5.49 | 5.07 / 4.86 / 4.44 | 0.65x | 0.70x | chordstream | 160 | 150 | 15.1 | 1.91 | 27.5 / 23.5 | 62 / 48 | 30 / 8 / 3 | 48 |  | nitro - [line-epsilon] -DriFter- |
| 5.52 | 4.39 | 6.22 | 5.77 / 5.54 / 5.09 | <0.6x | 0.65x | chordstream +tech | 315 | 134 | 19.5 | 2.38 | 28.5 / 25.5 | 92 / 81 | 61 / 2 / 6 | 35 |  | FALL feat. yufu_sekka - Goodbye My Phantasia [HAMUPOP] |
| 5.54 | 4.36 | 6.24 | 5.77 / 5.53 / 5.06 | <0.6x | 0.65x | stream +tech | 140 | 138 | 16.2 | 1.72 | 29.5 / 27.0 | 85 / 71 | 20 / 27 / 0 | 65 | 94.12 | LeaF - MARENOL[HARDEST] |
| 5.54 | 4.36 | 5.54 | 5.07 / 4.83 / 4.36 | 0.65x | 0.65x | chordstream | 190 | 132 | 16.1 | 1.87 | 29.5 / 26.0 | 73 / 51 | 30 / 13 / 3 | 52 |  | Micelle - PhonDrome![GALAPAGOS'] |
| 5.57 | 4.44 | 6.37 | 5.92 / 5.69 / 5.24 | <0.6x | 0.65x | stream | 212 | 131 | 18.9 | 1.91 | 29.5 / 27.5 | 81 / 70 | 19 / 33 / 1 | 70 | 96.63 | QJITAI - Holiday Ocean Resort [SP HOLIDAY] |
| 5.62 | 4.45 | 5.62 | 5.15 / 4.92 / 4.45 | 0.65x | 0.65x | chordstream | 180 | 128 | 21.5 | 2.38 | 30.0 / 27.5 | 97 / 87 | 70 / 4 / 2 | 59 | 98.11 | EBIMAYO / obj:みっと - GOODBOUNCE [Hurry up!] |
| 5.64 | 4.44 | 5.64 | 5.16 / 4.92 / 4.44 | 0.65x | 0.65x | chordstream | 190 | 95 | 21.0 | 2.05 | 29.5 / 26.5 | 85 / 78 | 44 / 13 / 2 | 71 | 97.62 | S-10duck-TL12XD feat. re_you - JK★REVOLUTION!!!!!! -Hope- |
| 5.66 | 4.49 | 5.66 | 5.19 / 4.96 / 4.49 | 0.65x | 0.55x | chordstream | 162 | 107 | 17.5 | 1.90 | 34.0 / 26.5 | 84 / 79 | 45 / 13 / 0 | 79 |  | enxel vs D.J.Nero - Misdirection[Black children] |
| 5.67 | 4.46 | 5.67 | 5.19 / 4.95 / 4.47 | 0.65x | 0.60x | chordstream | 150 | 142 | 18.8 | 2.09 | 31.0 / 27.0 | 89 / 80 | 52 / 10 / 0 | 61 |  | R*uLuru / obj:C4 + monaka - Alitatrieb [Insanity] |
| 5.67 | 4.49 | 5.67 | 5.20 / 4.96 / 4.49 | 0.65x | 0.65x | chordstream | 188* | 144 | 18.1 | 2.12 | 29.5 / 27.0 | 87 / 85 | 53 / 3 / 3 | 46 | 96.22 | MONO/さ - Artemis　-SABOTHER- |
| 5.67 | 4.41 | 5.67 | 5.16 / 4.91 / 4.41 | 0.65x | 0.65x | chordstream | 146 | 118 | 20.6 | 2.46 | 29.0 / 28.5 | 86 / 83 | 55 / 0 / 5 | 48 |  | Ithaca Chasma - Tethys -Odysseus- |
| 5.69 | 4.65 | 6.49 | 6.07 / 5.86 / 5.45 | <0.6x | 0.60x | stream | 220 | 139 | 13.9 | 1.94 | 31.0 / 25.5 | 73 / 58 | 9 / 21 / 12 | 44 |  | NASA / ZUN - marchendreams.（BMS edit） [7key Grimoire] |
| 5.69 | 4.47 | 5.69 | 5.20 / 4.96 / 4.47 | 0.65x | 0.65x | chordstream | 158 | 110 | 22.5 | 2.42 | 30.0 / 27.5 | 94 / 91 | 82 / 0 / 0 | 54 | 96.29 | Chitose/仙人掌の人 - Hazy moon (SABOTHER) |
| 5.70 | 4.54 | 5.70 | 5.23 / 5.00 / 4.54 | 0.65x | 0.65x | chordstream | 200 | 126 | 19.1 | 2.04 | 30.0 / 27.0 | 77 / 67 | 34 / 15 / 2 | 72 | 97.13 | srask - Prog-M -PragMaTiC- |
| 5.72 | 4.64 | 5.72 | 5.29 / 5.07 / 4.64 | 0.60x | 0.60x | chordstream +tech | 135 | 153 | 12.7 | 2.24 | 31.5 / 27.0 | 74 / 67 | 27 / 0 / 4 | 27 | 96.08 | MALVA. - Trane [SP ELIXIR] |
| 5.72 | 4.49 | 5.72 | 5.23 / 4.98 / 4.49 | 0.65x | 0.65x | chordstream | 142* | 117 | 19.5 | 2.52 | 30.0 / 29.0 | 93 / 85 | 55 / 1 / 0 | 54 |  | SHIKI - Orfevre -Expert- |
| 5.73 | 4.55 | 6.43 | 5.96 / 5.72 / 5.25 | <0.6x | 0.55x | stream +tech | 160 | 121 | 18.3 | 1.71 | 33.0 / 26.0 | 82 / 64 | 23 / 26 / 0 | 95 | 96.87 | er - 年中夢中な好奇心 [ManiaK] |
| 5.74 | 4.49 | 5.74 | 5.24 / 4.99 / 4.49 | 0.65x | 0.65x | chordstream | 170 | 136 | 17.0 | 2.16 | 30.0 / 28.5 | 84 / 78 | 47 / 2 / 1 | 53 | 95.41 | be5moti / うまるつふり - Trahison [F] |
| 5.74 | 4.53 | 5.74 | 5.26 / 5.01 / 4.53 | 0.65x | 0.60x | chordstream | 141 | 122 | 18.9 | 2.30 | 31.5 / 27.5 | 88 / 82 | 65 / 0 / 0 | 55 |  | Ark-Z feat. かなえゆめ / ill:tachi mov:わっふゑ - I'M HERE NOW [Sink Down a Frozen Atlantis] |
| 5.74 | 4.65 | 6.14 | 5.70 / 5.48 / 5.05 | <0.6x | 0.65x | jack | 155 | 133 | 20.3 | 3.62 | 30.0 / 27.5 | 92 / 85 | 3 / 0 / 73 | 14 | 99.20 | ueotan / obj:秘密 - Mario Paint (Time Regression Mix for BMS) [Hi] |
| 5.75 | 4.58 | 5.75 | 5.28 / 5.04 / 4.57 | 0.60x | 0.60x | chordstream | 186* | 145 | 17.4 | 1.85 | 30.5 / 27.0 | 81 / 73 | 28 / 25 / 0 | 66 | 96.62 | ああああ + 翡乃イスカ - ha＠ppy s＠mmer v＠c＠tion!! [Eb] |
| 5.76 | 4.58 | 5.76 | 5.29 / 5.05 / 4.58 | 0.60x | 0.60x | chordstream | 170 | 116 | 18.9 | 2.44 | 30.5 / 27.5 | 81 / 74 | 42 / 0 / 10 | 45 | 97.22 | Kankitsu feat. Salita - 僕が見た世界 [Believe My Shine!!] |
| 5.76 | 4.53 | 5.76 | 5.27 / 5.02 / 4.53 | 0.65x | 0.60x | chordstream | 166 | 146 | 18.4 | 2.35 | 30.5 / 29.0 | 79 / 67 | 42 / 1 / 1 | 58 | 98.23 | ふぃるまーち！（CV：ちょこ＆藍月なくる＆山田じぇみ子） - バーチャルセラピー [物量セラピー] |
| 5.80 | 4.60 | 5.80 | 5.32 / 5.08 / 4.60 | 0.60x | 0.55x | chordstream | 180* | 155 | 16.1 | 1.85 | 33.0 / 28.0 | 80 / 50 | 26 / 12 / 0 | 41 |  | ikaruga_nex / obj:AMERIA - ReviXy [SP AMETHER-A] |
| 5.80 | 4.66 | 5.80 | 5.34 / 5.12 / 4.66 | 0.60x | 0.60x | chordstream | 186 | 138 | 18.0 | 2.04 | 32.0 / 27.0 | 93 / 89 | 45 / 25 / 1 | 48 |  | Lemi. - Number Y [INSANE] |
| 5.80 | 4.61 | 5.80 | 5.32 / 5.09 / 4.61 | 0.60x | 0.60x | chordstream | 196 | 115 | 18.2 | 2.03 | 32.0 / 27.5 | 90 / 70 | 37 / 20 / 3 | 63 | 96.20 | lazward / BGI:ミロ飲め夫 / obj:Sar - Stokesia [NEXT] |
| 5.81 | 4.58 | 5.81 | 5.32 / 5.07 / 4.58 | 0.65x | 0.60x | chordstream | 175 | 112 | 21.4 | 2.13 | 30.5 / 27.5 | 91 / 86 | 70 / 4 / 0 | 59 | 96.21 | カラフル・サウンズ・ポート/さ - Close the Lights (EX) |
| 5.81 | 4.59 | 5.81 | 5.32 / 5.07 / 4.59 | 0.65x | 0.60x | chordstream | 185 | 145 | 17.0 | 2.01 | 31.0 / 28.0 | 81 / 76 | 40 / 7 / 0 | 49 | 97.23 | Is-m - SAVE The World -starlight,more Colors- [Did you catch that?] |
| 5.82 | 4.57 | 5.82 | 5.32 / 5.07 / 4.57 | 0.65x | 0.60x | chordstream | 165 | 154 | 17.6 | 2.13 | 31.5 / 29.0 | 86 / 82 | 45 / 8 / 1 | 50 | 96.92 | Gun-SEKI feat.那珂 / U - 恋の2-4-11(BMS Edit) -改二- |
| 5.85 | 4.65 | 5.85 | 5.37 / 5.13 / 4.65 | 0.60x | 0.60x | chordstream | 145 | 132 | 20.3 | 2.40 | 30.5 / 27.5 | 90 / 83 | 71 / 2 / 1 | 58 | 95.26 | 結月ゆかり and Ark-Z obj:音ゲーマーゆかり - RE:START [純] |
| 5.86 | 4.69 | 6.26 | 5.79 / 5.56 / 5.09 | <0.6x | 0.55x | jack | 184* | 123 | 17.5 | 2.39 | 33.0 / 27.5 | 84 / 81 | 13 / 16 / 30 | 33 |  | SHIKI - Crystal palace [Mr. Blue Eyes] |
| 5.86 | 4.72 | 5.86 | 5.40 / 5.17 / 4.72 | 0.60x | 0.55x | chordstream | 200 | 125 | 18.7 | 2.15 | 34.5 / 27.0 | 91 / 85 | 66 / 3 / 1 | 72 | 97.38 | ルゼ - Titanomaquia [Capsule] |
| 5.87 | 4.78 | 5.87 | 5.44 / 5.22 / 4.78 | <0.6x | 0.60x | chordstream +tech | 136 | 159 | 15.6 | 1.94 | 32.0 / 25.5 | 66 / 51 | 33 / 17 / 2 | 56 |  | MALVA. - Heilenwelt [SP N/A] |
| 5.87 | 4.62 | 5.87 | 5.37 / 5.12 / 4.62 | 0.60x | 0.60x | chordstream | 180 | 109 | 20.1 | 2.11 | 31.5 / 28.5 | 90 / 80 | 55 / 2 / 0 | 70 | 95.35 | ZUN(Arr.sun3) /obj morio - 月時計　Last・Dial(morither+) |
| 5.88 | 4.61 | 5.88 | 5.37 / 5.12 / 4.61 | 0.65x | 0.60x | chordstream | 145 | 132 | 13.8 | 2.12 | 31.5 / 29.0 | 86 / 83 | 45 / 0 / 0 | 30 | 95.55 | 椎名まゆり / obj:Monsta - 星屑アポトーシス [Monsther+] |
| 5.91 | 4.66 | 5.91 | 5.41 / 5.16 / 4.66 | 0.60x | 0.55x | chordstream | 155 | 136 | 18.6 | 2.12 | 33.0 / 29.0 | 88 / 80 | 51 / 1 / 1 | 50 |  | Iriss-Frantzz - Upshift [Futabather] |
| 5.93 | 4.71 | 5.93 | 5.44 / 5.20 / 4.72 | 0.60x | 0.60x | chordstream | 155 | 114 | 20.2 | 2.33 | 30.5 / 28.0 | 83 / 81 | 59 / 0 / 1 | 51 | 96.61 | Sakamiya feat.a-m - Schwoeren of tears [Restraint] |
| 5.93 | 4.74 | 5.93 | 5.45 / 5.21 / 4.74 | 0.60x | 0.60x | chordstream | 148 | 119 | 17.3 | 2.43 | 31.5 / 27.0 | 91 / 87 | 48 / 1 / 4 | 45 |  | Arranged by Y.W bga:kotomi - 闘気に満ちた草原 |
| 5.93 | 4.62 | 5.93 | 5.41 / 5.14 / 4.62 | 0.65x | 0.55x | chordstream | 150 | 140 | 20.2 | 2.16 | 33.0 / 29.5 | 88 / 81 | 55 / 3 / 2 | 60 | 96.60 | HOLY SAMBA MASTER 佐藤 -SATOH- - ホーリーサンバランド [FIRST BOSS] |
| 5.94 | 4.73 | 5.94 | 5.46 / 5.22 / 4.74 | 0.60x | 0.60x | chordstream | 230 | 121 | 18.5 | 2.19 | 31.5 / 28.0 | 79 / 64 | 35 / 20 / 3 | 40 | 95.74 | しーけー - ラケシスと永遠の祈祷者 [Sanctuary] |
| 5.94 | 4.67 | 5.94 | 5.43 / 5.18 / 4.68 | 0.60x | 0.60x | chordstream | 198* | 137 | 19.0 | 2.12 | 32.0 / 28.0 | 90 / 86 | 55 / 3 / 2 | 49 |  | MONO/さ - Artemis　-SABOTHER- |
| 5.98 | 4.74 | 5.98 | 5.48 / 5.24 / 4.74 | 0.60x | 0.60x | chordstream | 193 | 144 | 18.7 | 2.38 | 31.5 / 27.0 | 84 / 78 | 37 / 5 / 14 | 42 | 96.18 | Sound-Box(feat.A.Dokuga) obj.はしたかさん - faRE:well[See you later] |
| 6.00 | 4.72 | 6.00 | 5.49 / 5.23 / 4.72 | 0.60x | 0.60x | chordstream | 175 | 145 | 18.2 | 2.34 | 30.5 / 28.0 | 75 / 70 | 42 / 1 / 8 | 32 | 98.36 | メアリ? obj.sialua - Artificial Rose [Replica] |
| 6.00 | 4.74 | 6.00 | 5.49 / 5.24 / 4.74 | 0.60x | 0.60x | chordstream | 192 | 120 | 18.6 | 1.80 | 31.5 / 28.0 | 87 / 82 | 32 / 16 / 4 | 72 | 96.24 | Yu^ta feat. みずにんじん - Strawberry Mint Chocolate [Mu] |
| 6.01 | 4.93 | 6.01 | 5.58 / 5.36 / 4.93 | <0.6x | 0.55x | chordstream | 150 | 140 | 20.9 | 2.34 | 33.5 / 27.5 | 94 / 85 | 57 / 8 / 13 | 73 | 97.13 | Lycoris vs. Pied d\'Alouette - Kaleidoscope [SP INSANE] |
| 6.03 | 4.76 | 6.43 | 5.93 / 5.67 / 5.17 | <0.6x | 0.60x | jack | 156 | 119 | 16.9 | 3.18 | 32.0 / 30.5 | 84 / 76 | 1 / 0 / 4 | 17 |  | るり / A - recollect [失われた思い出] |
| 6.05 | 4.76 | 6.05 | 5.53 / 5.27 / 4.75 | 0.60x | 0.60x | chordstream | 190 | 103 | 18.7 | 1.89 | 32.5 / 29.0 | 78 / 70 | 36 / 20 / 0 | 67 | 97.00 | こはのん(kohaxy+Hanon) - Blooming!! [Insane] |
| 6.06 | 4.73 | 6.06 | 5.53 / 5.26 / 4.73 | 0.60x | 0.60x | chordstream | 157 | 122 | 20.4 | 2.21 | 32.0 / 29.5 | 90 / 88 | 68 / 1 / 0 | 92 |  | -45 / obj;Nemes - EXILE -NEMESIS- |
| 6.08 | 4.80 | 6.08 | 5.57 / 5.31 / 4.80 | 0.60x | 0.60x | chordstream | 182* | 117 | 16.1 | 2.45 | 32.5 / 30.5 | 87 / 85 | 53 / 0 / 0 | 18 |  | SHIKI / air - Chariot -Miyabi style- [EX] |
| 6.12 | 4.82 | 6.12 | 5.60 / 5.34 / 4.82 | 0.60x | 0.60x | chordstream | 175 | 121 | 17.6 | 2.14 | 32.0 / 28.5 | 74 / 68 | 37 / 7 / 8 | 37 | 97.53 | ETIA. feat. Jenga - IKAROS [HARDEST] |
| 6.13 | 4.92 | 6.13 | 5.65 / 5.40 / 4.92 | <0.6x | 0.55x | chordstream +tech | 148 | 98 | 19.6 | 1.95 | 33.0 / 28.0 | 81 / 73 | 38 / 21 / 0 | 83 | 96.10 | BMS:Nego_tiator/Movie:Fiz/Object:K-SPIN - 空想都市トーキョー -TOKYO 2020- |
| 6.14 | 4.85 | 6.14 | 5.62 / 5.36 / 4.84 | 0.60x | 0.60x | chordstream | 162* | 144 | 16.8 | 2.27 | 31.0 / 28.5 | 88 / 83 | 52 / 2 / 0 | 60 |  | カラフル・サウンズ・ポート/mov:むらしん / selene. - 聖戦の輪舞 -Luna- |
| 6.15 | 4.85 | 6.15 | 5.63 / 5.37 / 4.86 | 0.60x | 0.55x | chordstream | 176* | 153 | 16.2 | 2.03 | 33.0 / 28.5 | 86 / 78 | 37 / 15 / 0 | 48 |  | Silentroom × 駿 - Nhelv [Ruina] |
| 6.16 | 4.89 | 6.16 | 5.65 / 5.40 / 4.89 | <0.6x | 0.55x | chordstream | 180* | 126 | 15.1 | 2.07 | 34.0 / 30.0 | 87 / 77 | 33 / 11 / 0 | 45 |  | AIV feat.Yossy/S obj:goe - Shade of Stars [★] |
| 6.18 | 4.96 | 6.18 | 5.69 / 5.45 / 4.96 | <0.6x | 0.55x | chordstream | 188 | 131 | 18.7 | 2.34 | 34.0 / 27.5 | 91 / 70 | 54 / 2 / 4 | 42 |  | DJ Nanigashi / obj:lime - 壽 [SPICY] |
| 6.21 | 4.89 | 6.21 | 5.68 / 5.42 / 4.89 | 0.60x | 0.55x | chordstream | 160 | 132 | 21.6 | 2.16 | 33.5 / 29.5 | 88 / 82 | 55 / 3 / 2 | 64 |  | HOLY SAMBA MASTER 佐藤 -SATOH- - ホーリーサンバランド [FIRST BOSS] |
| 6.22 | 5.00 | 6.22 | 5.74 / 5.49 / 5.01 | <0.6x | 0.60x | chordstream | 175 | 110 | 19.8 | 2.79 | 31.5 / 26.5 | 89 / 81 | 51 / 0 / 19 | 25 | 97.85 | P*Light / po - Poppin' Shower[ANOTHER+] |
| 6.24 | 4.94 | 6.24 | 5.72 / 5.46 / 4.94 | <0.6x | 0.60x | chordstream | 190 | 111 | 20.5 | 2.45 | 32.5 / 30.0 | 87 / 82 | 43 / 2 / 16 | 35 | 96.88 | SHIKI - Metatron [MANIAC] |
| 6.25 | 4.97 | 6.25 | 5.74 / 5.48 / 4.97 | <0.6x | 0.50x | chordstream | 165 | 128 | 18.8 | 1.99 | 36.0 / 30.0 | 83 / 79 | 41 / 13 / 0 | 57 | 97.38 | azu / obj:秘密 - Hybrid Galaxy [VACA] |
| 6.27 | 4.96 | 6.27 | 5.75 / 5.48 / 4.96 | <0.6x | 0.55x | chordstream | 175 | 130 | 16.1 | 2.17 | 33.5 / 29.5 | 66 / 61 | 34 / 1 / 0 | 28 | 96.37 | Duca/Scuderia K Remixed by Lemon beads - ネコイチ(Lemon beads Remix) -BMS edit- [Pollux] |
| 6.28 | 5.18 | 6.68 | 6.24 / 6.02 / 5.58 | <0.6x | 0.50x | jack | 230 | 134 | 15.8 | 2.84 | 36.0 / 26.5 | 75 / 66 | 15 / 0 / 28 | 13 | 95.88 | しーけー - クロートーと星の観測者 [MANIAC] |
| 6.34 | 4.97 | 6.34 | 5.79 / 5.52 / 4.98 | <0.6x | 0.55x | chordstream | 162 | 142 | 18.3 | 2.27 | 33.5 / 29.5 | 90 / 81 | 45 / 1 / 0 | 54 | 96.66 | P4koo/Thekara/obj:赤い人 - magia[HARDEST] |
| 6.35 | 5.05 | 6.35 | 5.83 / 5.57 / 5.04 | <0.6x | 0.50x | chordstream | 198 | 130 | 18.6 | 2.11 | 38.0 / 29.5 | 84 / 76 | 46 / 6 / 7 | 64 |  | Ym1024 feat. lamie* - sweet pop [Sugar Rush!!] |
| 6.56 | 5.19 | 6.56 | 6.01 / 5.74 / 5.19 | <0.6x | 0.50x | chordstream | 185 | 123 | 17.0 | 2.17 | 36.5 / 32.0 | 75 / 65 | 35 / 0 / 0 | 37 | 93.66 | Duca/Scuderia K Remixed by Lemon beads - ネコイチ(Lemon beads Remix) -BMS edit- [Pollux] |
| 6.61 | 5.32 | 6.61 | 6.10 / 5.84 / 5.32 | <0.6x | 0.55x | chordstream +tech | 163 | 89 | 21.5 | 1.95 | 35.0 / 31.0 | 86 / 78 | 37 / 20 / 0 | 95 | 91.75 | BMS:Nego_tiator/Movie:Fiz/Object:K-SPIN - 空想都市トーキョー -TOKYO 2020- |
| 6.67 | 5.39 | 6.67 | 6.16 / 5.90 / 5.39 | <0.6x | 0.55x | chordstream | 192 | 100 | 21.8 | 2.79 | 35.0 / 30.0 | 92 / 87 | 51 / 0 / 22 | 32 |  | P*Light / po - Poppin' Shower[ANOTHER+] |
| 6.86 | 5.38 | 6.86 | 6.27 / 5.97 / 5.38 | <0.6x | 0.50x | chordstream | 178 | 129 | 20.2 | 2.27 | 36.5 / 32.0 | 91 / 84 | 45 / 4 / 0 | 60 | 92.26 | P4koo/Thekara/obj:赤い人 - magia[HARDEST] |

### sl9 (56 charts)

| SR | HT SR | eSR | eSR at 0.9 / 0.85 / 0.75x | Rate → C | Wall rate | Type | BPM | Len s | nps | Chord | Peak / p90 | ≥16 / ≥19 % | CS / S / JK % | Thumb/min | Best / now | Chart |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5.11 | 4.05 | 5.91 | 5.48 / 5.27 / 4.85 | <0.6x | 0.70x | stream | 208 | 83 | 17.4 | 1.34 | 27.5 / 24.0 | 74 / 50 | 2 / 57 / 0 | 111 |  | DJ Ash Ketchum / obj : LindBlum - LOSTSILVER .EXE |
| 5.12 | 4.07 | 5.12 | 4.70 / 4.48 / 4.06 | 0.75x | 0.75x | chordstream | 128 | 136 | 17.6 | 2.17 | 26.0 / 23.5 | 80 / 67 | 45 / 1 / 14 | 48 |  | crossworld / obj. Lennon - Zero Feet [INSANE] |
| 5.34 | 4.23 | 5.34 | 4.89 / 4.67 / 4.22 | 0.70x | 0.75x | chordstream | 208 | 115 | 16.1 | 2.06 | 26.0 / 22.5 | 82 / 67 | 37 / 15 / 7 | 25 |  | ETIA. vs MM Sequence - DISCHARGE RUSH [metallic] |
| 5.42 | 4.29 | 5.42 | 4.97 / 4.74 / 4.28 | 0.70x | 0.65x | chordstream +tech | 165 | 128 | 19.3 | 2.05 | 30.0 / 27.0 | 91 / 82 | 40 / 27 / 7 | 68 |  | LisicA - イナリッチ [MONEY] |
| 5.44 | 4.33 | 5.44 | 5.00 / 4.77 / 4.33 | 0.65x | 0.65x | chordstream | 240 | 127 | 20.4 | 3.37 | 29.0 / 27.0 | 94 / 83 | 31 / 0 / 28 | 4 | 93.89 | Nurm/さ - Lonely Hina (-ω-) |
| 5.45 | 4.29 | 6.25 | 5.79 / 5.56 / 5.10 | <0.6x | 0.65x | stream | 220 | 140 | 17.5 | 1.79 | 28.5 / 26.0 | 86 / 75 | 25 / 31 / 1 | 63 |  | ROKINA - キミとボクへの葬送歌 [Requiem] |
| 5.53 | 4.34 | 6.23 | 5.75 / 5.52 / 5.04 | <0.6x | 0.65x | chordstream +tech | 122 | 110 | 19.8 | 2.62 | 30.0 / 28.5 | 85 / 79 | 41 / 0 / 14 | 35 |  | Yu^ta - CHAiNSAW [Educational Revolution] |
| 5.62 | 4.45 | 6.02 | 5.55 / 5.32 / 4.85 | <0.6x | 0.65x | jack +tech | 180 | 159 | 17.8 | 2.36 | 30.0 / 27.5 | 76 / 66 | 14 / 7 / 26 | 41 | 97.99 | COWBELL MASTER 心愛 -COCOA- - GET ON WiTH FUNKOT [SP UNKNOWN] |
| 5.66 | 4.54 | 5.66 | 5.21 / 4.99 / 4.54 | 0.65x | 0.60x | chordstream +tech | 260 | 138 | 18.6 | 1.95 | 31.5 / 26.0 | 92 / 68 | 42 / 24 / 10 | 60 |  | 菊田研究所/lactate - Free Hand zero [ANOTHER*] |
| 5.67 | 4.49 | 5.67 | 5.20 / 4.96 / 4.49 | 0.65x | 0.65x | chordstream | 189 | 122 | 17.0 | 2.01 | 30.0 / 26.0 | 81 / 66 | 34 / 5 / 11 | 48 | 97.27 | 69 de 74 / obj:C4 vs 天真 - 新たなる決意 -黎明- |
| 5.69 | 4.53 | 6.49 | 6.03 / 5.79 / 5.33 | <0.6x | 0.60x | stream | 196* | 140 | 18.4 | 1.81 | 32.5 / 27.5 | 90 / 85 | 25 / 38 / 1 | 70 |  | Luxion /差分 赤い人 - High-Priestess[HARDEST] |
| 5.73 | 4.52 | 5.73 | 5.25 / 5.00 / 4.52 | 0.65x | 0.60x | chordstream | 165 | 113 | 23.4 | 2.21 | 31.5 / 29.0 | 94 / 91 | 76 / 5 / 0 | 86 | 97.04 | NIKITA / obj: Lennon - DESPERATE -Last Battle- |
| 5.78 | 4.54 | 5.78 | 5.29 / 5.04 / 4.55 | 0.65x | 0.65x | chordstream | 145 | 155 | 17.2 | 2.14 | 30.0 / 28.0 | 77 / 73 | 45 / 0 / 0 | 30 |  | ohon - The Grinder [Lunatic] |
| 5.78 | 4.56 | 5.78 | 5.29 / 5.05 / 4.56 | 0.65x | 0.55x | chordstream | 180 | 119 | 19.4 | 2.13 | 33.0 / 27.5 | 86 / 75 | 49 / 6 / 7 | 68 |  | lixound - Chasing Stars [LIMITLESS] |
| 5.79 | 4.52 | 5.79 | 5.28 / 5.03 / 4.53 | 0.65x | 0.65x | chordstream | 130 | 133 | 19.2 | 2.74 | 30.0 / 28.5 | 89 / 88 | 57 / 0 / 0 | 27 |  | nmk remixed by litmus* / obj.綾地寧々 - 図書室のエルザ (litmus* Remix) [Middle] |
| 5.80 | 4.71 | 5.80 | 5.36 / 5.15 / 4.71 | 0.60x | 0.60x | chordstream | 190 | 123 | 15.9 | 2.29 | 32.5 / 26.0 | 79 / 63 | 50 / 5 / 0 | 46 |  | LeaF - Evanescent [Realitat] |
| 5.80 | 4.68 | 5.80 | 5.35 / 5.13 / 4.68 | 0.60x | 0.65x | chordstream | 130 | 138 | 18.9 | 2.73 | 30.0 / 26.5 | 89 / 85 | 55 / 0 / 12 | 43 | 96.19 | otoshi.b × みゅい × はしたかさん × BAECON - Cong＊Chu＊Jelly [strawberry flavor] |
| 5.83 | 4.59 | 5.83 | 5.33 / 5.09 / 4.59 | 0.65x | 0.60x | chordstream | 164 | 122 | 18.9 | 1.81 | 31.0 / 27.5 | 80 / 70 | 20 / 20 / 0 | 80 |  | 激辛マニア - Auston [ANOTHER+] |
| 5.85 | 4.66 | 5.85 | 5.38 / 5.14 / 4.66 | 0.60x | 0.60x | chordstream | 180* | 133 | 17.4 | 2.33 | 31.0 / 28.5 | 88 / 83 | 46 / 2 / 11 | 44 | 96.83 | kanoryo feat.Hanon - Justitia [Redemption] |
| 5.86 | 4.61 | 5.86 | 5.36 / 5.11 / 4.61 | 0.60x | 0.60x | chordstream | 166 | 106 | 21.8 | 2.49 | 32.5 / 30.0 | 89 / 84 | 63 / 0 / 3 | 43 |  | nmk/かなえゆめ - Childie Sharp [MANIAC(remake)] |
| 5.86 | 4.70 | 5.86 | 5.40 / 5.17 / 4.71 | 0.60x | 0.60x | chordstream | 180 | 88 | 20.9 | 2.00 | 32.0 / 29.0 | 88 / 83 | 49 / 19 / 0 | 89 | 95.72 | Yu^ta - Happycore☆Tightcore[ょぅι゛ょっょぃ] |
| 5.86 | 4.64 | 5.86 | 5.37 / 5.13 / 4.64 | 0.60x | 0.60x | chordstream | 175 | 132 | 18.4 | 1.87 | 31.5 / 27.0 | 87 / 70 | 27 / 21 / 10 | 63 | 97.11 | テヅカ x Aoi feat.桃雛なの / obj:夢瑠 - Sunset Toybox [yumether] |
| 5.87 | 4.65 | 5.87 | 5.38 / 5.14 / 4.65 | 0.60x | 0.65x | chordstream | 194 | 121 | 20.5 | 2.16 | 29.0 / 28.0 | 87 / 83 | 36 / 14 / 15 | 57 |  | ATEMAK - ロッカー  -Unlock- |
| 5.87 | 4.68 | 5.87 | 5.39 / 5.15 / 4.68 | 0.60x | 0.60x | chordstream | 172 | 112 | 17.5 | 2.27 | 31.0 / 27.5 | 80 / 70 | 32 / 5 / 16 | 33 | 96.33 | Aoi feat. Airi - Outernoid -Xe- |
| 5.92 | 4.65 | 6.32 | 5.81 / 5.56 / 5.05 | <0.6x | 0.55x | jack | 180 | 108 | 19.2 | 2.51 | 33.0 / 31.0 | 84 / 82 | 27 / 1 / 28 | 22 | 97.76 | 秋山 澪 - 水晶世界 ～Fracture～ [Quartz] |
| 5.95 | 4.70 | 5.95 | 5.45 / 5.20 / 4.71 | 0.60x | 0.55x | chordstream | 170 | 118 | 22.6 | 2.18 | 33.5 / 29.0 | 91 / 86 | 57 / 9 / 6 | 73 |  | LeaF / Movie:猫太郎 - MEPHISTO [FS] |
| 5.97 | 4.79 | 5.97 | 5.50 / 5.27 / 4.80 | 0.60x | 0.60x | chordstream +tech | 132* | 153 | 15.9 | 2.00 | 32.5 / 26.5 | 76 / 53 | 49 / 5 / 2 | 54 |  | Grand Thaw/差分 赤い人 - Aeventyr [HARDEST] |
| 5.97 | 4.73 | 5.97 | 5.47 / 5.23 / 4.73 | 0.60x | 0.60x | chordstream | 185 | 150 | 15.9 | 2.03 | 31.0 / 29.0 | 76 / 69 | 40 / 0 / 0 | 51 | 97.23 | ginkiha / obj:夢瑠 - The End of Yggdrasil |
| 5.97 | 4.69 | 5.97 | 5.46 / 5.20 / 4.69 | 0.60x | 0.60x | chordstream | 148 | 107 | 16.8 | 2.22 | 32.0 / 28.0 | 77 / 72 | 46 / 7 / 0 | 45 |  | DusK / И - Daybreak [AM 6:00] |
| 5.98 | 4.80 | 5.98 | 5.51 / 5.27 / 4.80 | 0.60x | 0.50x | chordstream | 186 | 133 | 20.2 | 2.25 | 36.0 / 28.0 | 94 / 85 | 53 / 8 / 10 | 60 |  | lixound - WE ARE HARDCORE[Gang] |
| 5.98 | 4.72 | 5.98 | 5.48 / 5.23 / 4.73 | 0.60x | 0.60x | chordstream | 180 | 97 | 21.8 | 2.36 | 32.0 / 30.0 | 93 / 86 | 50 / 8 / 12 | 51 |  | Cosmos remix by polysha / selene. - fragments J-CoreRemix -Luna- |
| 5.99 | 4.72 | 5.99 | 5.48 / 5.23 / 4.72 | 0.60x | 0.60x | chordstream | 180* | 110 | 17.1 | 2.22 | 32.0 / 30.5 | 83 / 81 | 34 / 0 / 8 | 33 |  | onoken / selene. - FELYS -Luna- |
| 5.99 | 4.76 | 5.99 | 5.50 / 5.25 / 4.76 | 0.60x | 0.60x | chordstream | 196 | 123 | 18.2 | 2.05 | 32.5 / 28.5 | 84 / 76 | 34 / 17 / 1 | 55 |  | pr.s - Lepontinia -THE LAST PLANET- |
| 5.99 | 4.74 | 6.39 | 5.89 / 5.64 / 5.14 | <0.6x | 0.60x | jack | 140 | 96 | 19.7 | 3.28 | 32.0 / 29.0 | 91 / 86 | 21 / 0 / 47 | 18 | 95.45 | roop × Mentalstock / selene. - Disco Balls -Eclipse- |
| 5.99 | 4.69 | 5.99 | 5.47 / 5.21 / 4.68 | 0.60x | 0.55x | chordstream | 150 | 127 | 24.7 | 2.51 | 33.5 / 30.5 | 98 / 95 | 74 / 4 / 0 | 56 |  | Silentroom × mommy × Nate / selene. - Implexrough -Luna- |
| 6.00 | 4.82 | 6.00 | 5.53 / 5.29 / 4.82 | <0.6x | 0.55x | chordstream | 120 | 130 | 15.4 | 2.38 | 35.0 / 28.5 | 88 / 85 | 55 / 0 / 3 | 30 |  | HaL feat. riri - Arcadia -幻眠る- |
| 6.04 | 4.75 | 6.04 | 5.52 / 5.27 / 4.75 | 0.60x | 0.60x | light |  | 141 | 14.7 | 2.18 | 31.5 / 29.0 | 83 / 78 | 0 / 0 / 0 | 40 |  | raii - Alcubierre Drive[INSANE] |
| 6.04 | 4.76 | 6.04 | 5.53 / 5.27 / 4.76 | 0.60x | 0.55x | chordstream | 186 | 128 | 20.7 | 2.00 | 34.5 / 30.0 | 89 / 82 | 39 / 15 / 9 | 87 |  | m108 - XIII Charlotte -Alcadiz Gear- |
| 6.04 | 4.82 | 6.44 | 5.95 / 5.70 / 5.21 | <0.6x | 0.65x | jack | 225 | 119 | 17.0 | 2.66 | 30.0 / 27.5 | 74 / 65 | 20 / 0 / 23 | 27 |  | CAELUS / obj:K-SPIN - Aloft -Montgolfier- |
| 6.06 | 4.78 | 6.06 | 5.55 / 5.29 / 4.78 | 0.60x | 0.60x | chordstream +tech | 174 | 132 | 16.3 | 2.23 | 32.0 / 29.0 | 76 / 65 | 27 / 7 / 4 | 39 | 95.36 | テヅカ × Qayo - ニニ - ニサシゴ - |
| 6.08 | 4.83 | 6.08 | 5.58 / 5.33 / 4.83 | 0.60x | 0.55x | chordstream | 165 | 140 | 18.6 | 2.52 | 33.0 / 30.0 | 87 / 83 | 46 / 0 / 9 | 43 | 96.23 | Airylic / obj:sagoo - Tears of the Sunrise [sagINSANE] |
| 6.08 | 4.76 | 6.08 | 5.55 / 5.29 / 4.76 | 0.60x | 0.55x | chordstream | 152 | 112 | 22.3 | 2.32 | 33.0 / 31.5 | 92 / 88 | 59 / 0 / 0 | 65 |  | ETIA. - Damnation 565 [F] |
| 6.08 | 4.81 | 6.78 | 6.27 / 6.02 / 5.51 | <0.6x | 0.55x | stream +tech | 1 | 145 | 15.1 | 1.81 | 35.0 / 29.5 | 85 / 77 | 2 / 4 / 2 | 57 |  | 紅蓮月影 - Andro [F] |
| 6.10 | 4.86 | 6.10 | 5.60 / 5.35 / 4.86 | <0.6x | 0.60x | chordstream | 178 | 129 | 20.5 | 2.07 | 31.5 / 27.5 | 89 / 80 | 39 / 18 / 7 | 70 | 94.29 | Lime - Replica [Decadent] |
| 6.15 | 4.85 | 6.15 | 5.63 / 5.37 / 4.85 | 0.60x | 0.55x | chordstream | 168 | 118 | 20.9 | 2.44 | 34.5 / 30.0 | 88 / 83 | 62 / 1 / 1 | 49 | 94.93 | nmk feat.橘花音 - 永劫綺譚の純潔葬花 -Red Lily- |
| 6.16 | 4.85 | 6.16 | 5.64 / 5.38 / 4.85 | 0.60x | 0.55x | chordstream | 180 | 132 | 18.5 | 1.98 | 33.5 / 30.5 | 89 / 80 | 47 / 8 / 0 | 59 |  | Is-m - 時架け -Luna- |
| 6.18 | 4.96 | 6.58 | 6.09 / 5.84 / 5.35 | <0.6x | 0.50x | jack | 120 | 150 | 21.6 | 3.60 | 36.0 / 29.0 | 99 / 78 | 0 / 0 / 65 | 22 | 98.54 | guna / obj. hplaner - 雪月夜鐘 [まだまだ走れます] |
| 6.18 | 4.90 | 6.18 | 5.67 / 5.41 / 4.90 | <0.6x | 0.55x | chordstream | 178 | 131 | 18.8 | 2.00 | 35.0 / 28.5 | 85 / 70 | 49 / 16 / 0 | 67 | 96.48 | tanacoro/BGA:musao,wars,M.Takezaki - Dark Sky [ManiaK] |
| 6.18 | 4.87 | 6.18 | 5.65 / 5.39 / 4.86 | 0.60x | 0.55x | chordstream | 156 | 149 | 15.7 | 2.29 | 34.0 / 30.5 | 83 / 80 | 44 / 0 / 0 | 39 | 96.15 | 削除 / うまい棒 / 差分 赤い人 - Kronos[HARDEST] |
| 6.19 | 4.85 | 6.19 | 5.66 / 5.39 / 4.86 | 0.60x | 0.55x | chordstream | 180 | 104 | 25.6 | 2.21 | 34.0 / 31.5 | 96 / 93 | 74 / 6 / 0 | 95 | 90.54 | NIKITA / obj: Lennon - DESPERATE -Last Battle- |
| 6.23 | 4.93 | 6.23 | 5.71 / 5.45 / 4.93 | <0.6x | 0.55x | chordstream | 189 | 112 | 20.0 | 2.02 | 34.5 / 28.5 | 85 / 71 | 51 / 10 / 0 | 91 |  | honey princess / obj:BAECON - LOVE★BEAM (orange summer mix)-MANIAC- |
| 6.23 | 4.92 | 6.23 | 5.71 / 5.44 / 4.92 | <0.6x | 0.55x | chordstream | 180 | 120 | 18.4 | 2.30 | 34.5 / 31.5 | 90 / 88 | 52 / 6 / 3 | 42 |  | 削除 / 石像くん - Neurotoxin |
| 6.25 | 4.91 | 6.25 | 5.72 / 5.45 / 4.91 | <0.6x | 0.55x | chordstream | 156 | 120 | 17.0 | 1.99 | 34.5 / 31.5 | 75 / 65 | 30 / 12 / 0 | 50 | 94.50 | void - Valedict -SA- |
| 6.27 | 4.93 | 6.27 | 5.74 / 5.47 / 4.93 | <0.6x | 0.50x | chordstream | 160 | 122 | 20.5 | 2.28 | 36.0 / 29.5 | 84 / 83 | 61 / 0 / 0 | 58 | 97.39 | Hayden / obj.rat - 桜花爛漫の墓標 [rather] |
| 6.46 | 5.10 | 6.46 | 5.91 / 5.64 / 5.10 | <0.6x | 0.50x | chordstream | 180 | 139 | 19.3 | 2.18 | 37.5 / 31.0 | 77 / 71 | 37 / 5 / 5 | 60 |  | Yu^ta - Pleasure of Being [Fuzzy navel] |
| 6.52 | 5.13 | 6.52 | 5.96 / 5.69 / 5.13 | <0.6x | 0.50x | chordstream | 166 | 140 | 16.8 | 2.29 | 36.5 / 33.0 | 84 / 81 | 42 / 0 / 0 | 42 |  | 削除 / うまい棒 / 差分 赤い人 - Kronos[HARDEST] |

### sl10 (71 charts)

| SR | HT SR | eSR | eSR at 0.9 / 0.85 / 0.75x | Rate → C | Wall rate | Type | BPM | Len s | nps | Chord | Peak / p90 | ≥16 / ≥19 % | CS / S / JK % | Thumb/min | Best / now | Chart |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5.17 | 4.12 | 5.57 | 5.15 / 4.94 / 4.53 | 0.60x | 0.75x | jack | 215 | 133 | 15.8 | 1.91 | 26.0 / 22.0 | 65 / 38 | 15 / 7 / 21 | 27 |  | 3034 - NS20 [7key CHAOSDEATH] |
| 5.30 | 4.21 | 5.30 | 4.86 / 4.64 / 4.21 | 0.70x | 0.70x | chordstream | 130 | 118 | 17.6 | 2.21 | 26.5 / 24.0 | 82 / 71 | 45 / 3 / 8 | 42 | 96.83 | music:litmus* / bms: :Poin7less - Flashdance [Crazy_Life] |
| 5.42 | 4.34 | 5.42 | 4.99 / 4.77 / 4.34 | 0.65x | 0.65x | chordstream | 138 | 97 | 20.1 | 2.49 | 29.5 / 26.0 | 95 / 79 | 72 / 0 / 9 | 41 | 94.00 | あきやまうに - 踊る水飛沫 [KF7] |
| 5.44 | 4.35 | 6.24 | 5.80 / 5.59 / 5.15 | <0.6x | 0.65x | stream | 242 | 125 | 18.7 | 1.89 | 29.5 / 26.0 | 93 / 72 | 24 / 25 / 14 | 69 |  | psi - EVERLASTING HAPPiNESS↑ [INSANE] |
| 5.48 | 4.29 | 5.48 | 5.00 / 4.76 / 4.29 | 0.70x | 0.65x | chordstream +tech | 170 | 162 | 17.7 | 1.57 | 29.5 / 27.5 | 76 / 72 | 24 / 24 / 0 | 81 |  | ルゼ ☆ えみゅう。 ☆ 石王マサト - 運命論 [Atropos] |
| 5.49 | 4.40 | 6.29 | 5.86 / 5.64 / 5.20 | <0.6x | 0.65x | stream | 500 | 106 | 18.6 | 1.77 | 28.0 / 25.0 | 84 / 73 | 26 / 34 / 8 | 63 | 94.35 | Iron Maiden Strength - Lolita Scaffold [sLUNATIC] |
| 5.50 | 4.38 | 5.50 | 5.05 / 4.82 / 4.38 | 0.65x | 0.65x | chordstream | 160 | 123 | 20.1 | 1.71 | 28.0 / 26.0 | 93 / 90 | 38 / 37 / 0 | 91 |  | Omnipotenx /差分　赤い人 - PEACE BREAKER[HARDEST] |
| 5.59 | 4.40 | 6.39 | 5.91 / 5.68 / 5.20 | <0.6x | 0.60x | stream | 210 | 137 | 19.8 | 1.86 | 31.0 / 26.5 | 88 / 82 | 24 / 30 / 2 | 74 |  | ZUN remixed by LeaF - Armageddon -Luna- |
| 5.62 | 4.50 | 5.62 | 5.17 / 4.95 / 4.50 | 0.65x | 0.60x | chordstream | 135 | 146 | 18.6 | 2.39 | 31.0 / 27.5 | 84 / 81 | 61 / 0 / 0 | 51 | 95.14 | Sakamiya feat.mirina - A-chasing-Y [Pain] |
| 5.65 | 4.49 | 6.45 | 5.99 / 5.76 / 5.29 | <0.6x | 0.65x | stream | 232 | 118 | 19.3 | 1.76 | 30.0 / 26.0 | 89 / 82 | 12 / 36 / 9 | 87 | 93.69 | sak feat.みゅい - Unleashed World -Luna- |
| 5.65 | 4.52 | 5.65 | 5.20 / 4.97 / 4.52 | 0.65x | 0.65x | chordstream +tech | 190 | 137 | 14.3 | 1.83 | 30.0 / 27.0 | 76 / 65 | 3 / 2 / 1 | 47 |  | MALVA. vs. Venstant - Spiritoso Killer[SP DEATH] |
| 5.67 | 4.44 | 5.67 | 5.18 / 4.93 / 4.44 | 0.65x | 0.65x | chordstream | 185 | 119 | 19.5 | 2.06 | 29.0 / 28.5 | 87 / 84 | 42 / 19 / 0 | 58 | 96.88 | goangra/さ - Fantasy (-ω-) |
| 5.69 | 4.43 | 5.69 | 5.19 / 4.94 / 4.43 | 0.65x | 0.60x | chordstream | 150 | 134 | 21.9 | 2.39 | 31.0 / 29.0 | 93 / 92 | 73 / 1 / 0 | 51 |  | kanone / mov:deadblue238 - Cross Galaxy [microcosmos] |
| 5.76 | 4.53 | 5.76 | 5.27 / 5.02 / 4.53 | 0.65x | 0.55x | chordstream | 180 | 139 | 15.9 | 1.94 | 33.5 / 28.0 | 71 / 63 | 29 / 16 / 2 | 57 |  | 鹿目まどか /差分　赤い人 - 円環の理 [HARDEST] |
| 5.78 | 4.70 | 6.58 | 6.15 / 5.93 / 5.50 | <0.6x | 0.60x | stream | 234* | 142 | 15.7 | 1.77 | 32.5 / 26.0 | 74 / 61 | 19 / 24 / 1 | 54 |  | S.S.H / utakichi / obj:sarada - The Decisive Battle [DECISIVE DEATH] |
| 5.79 | 4.61 | 5.79 | 5.32 / 5.08 / 4.61 | 0.60x | 0.55x | chordstream | 210 | 157 | 16.5 | 2.01 | 33.0 / 27.0 | 85 / 73 | 40 / 13 / 1 | 47 | 96.93 | otoshi.b × みゅい & tolz × はしたかさん - 玉響サーチライト [SP INSANE] |
| 5.82 | 4.59 | 5.82 | 5.33 / 5.09 / 4.60 | 0.60x | 0.55x | chordstream | 167 | 134 | 23.5 | 2.06 | 34.0 / 27.5 | 99 / 95 | 69 / 15 / 0 | 77 |  | orangentle / deadblue238/さ - HAELEQUIN (-ω-) |
| 5.83 | 4.65 | 5.83 | 5.36 / 5.12 / 4.65 | 0.60x | 0.60x | chordstream | 142 | 132 | 19.7 | 2.26 | 31.5 / 26.5 | 90 / 76 | 65 / 4 / 0 | 61 | 97.35 | ポロロッカ - 蒼く爽昧な夢のようで[BlackAnother] |
| 5.83 | 4.63 | 5.83 | 5.35 / 5.11 / 4.63 | 0.60x | 0.60x | chordstream | 132 | 134 | 20.3 | 2.20 | 30.5 / 27.0 | 87 / 77 | 52 / 5 / 1 | 62 | 95.20 | qfeileadh feat. レゾナンスもえこ / obj:C4 - サカサマの空に在ったのは [SP XANADU] |
| 5.83 | 4.60 | 5.83 | 5.34 / 5.09 / 4.60 | 0.60x | 0.60x | chordstream | 146 | 119 | 18.8 | 2.41 | 31.0 / 27.5 | 82 / 79 | 52 / 0 / 0 | 44 |  | SHIKI - Lapis [World Extend] |
| 5.86 | 4.62 | 5.86 | 5.36 / 5.12 / 4.62 | 0.60x | 0.65x | chordstream | 162 | 134 | 19.4 | 1.93 | 30.0 / 27.0 | 88 / 75 | 47 / 12 / 1 | 63 | 93.35 | HARD RENAISSAMBA MASTER 佐藤 -SATOH- - ハードルネッサンバ [ANOTHER BOSS] |
| 5.88 | 4.66 | 5.88 | 5.39 / 5.15 / 4.66 | 0.60x | 0.60x | chordstream | 156 | 134 | 19.4 | 2.22 | 31.5 / 28.5 | 85 / 76 | 49 / 6 / 4 | 53 | 96.42 | Ponchi♪ feat.はぁち - ハッピーフェイクショー[SP INSANE] |
| 5.88 | 4.67 | 5.88 | 5.40 / 5.15 / 4.67 | 0.60x | 0.60x | chordstream +tech | 227* | 144 | 19.2 | 2.09 | 31.5 / 28.0 | 87 / 83 | 32 / 17 / 12 | 54 |  | Lime - Luminaria [INSANE7] |
| 5.88 | 4.58 | 5.88 | 5.36 / 5.10 / 4.58 | 0.65x | 0.60x | chordstream | 144 | 133 | 17.8 | 2.51 | 30.5 / 28.5 | 93 / 89 | 57 / 1 / 0 | 40 |  | imario - Tribute [Black Another] |
| 5.89 | 4.68 | 5.89 | 5.41 / 5.16 / 4.68 | 0.60x | 0.60x | chordstream | 178 | 132 | 20.0 | 2.10 | 30.5 / 27.5 | 88 / 79 | 52 / 7 / 0 | 69 |  | Lime - Aurora [Northern Frontier] |
| 5.89 | 4.63 | 5.89 | 5.39 / 5.13 / 4.63 | 0.60x | 0.60x | chordstream +tech | 160 | 129 | 19.4 | 2.12 | 31.0 / 28.5 | 94 / 87 | 34 / 10 / 9 | 64 |  | qfeileadh - シレノ [CATACLYSM] |
| 5.92 | 4.66 | 5.92 | 5.42 / 5.16 / 4.66 | 0.60x | 0.60x | chordstream | 192 | 122 | 23.2 | 2.36 | 31.0 / 28.5 | 96 / 92 | 74 / 2 / 5 | 69 | 96.16 | Ester - Dizzolve -Eclipse- |
| 5.93 | 4.69 | 6.63 | 6.13 / 5.89 / 5.39 | <0.6x | 0.60x | chordstream +tech | 130 | 110 | 22.0 | 2.50 | 32.5 / 29.5 | 94 / 93 | 71 / 2 / 2 | 45 | 94.12 | BACO feat. るぜ - 白と臙脂のオモチャバコ [Dead] |
| 5.94 | 4.70 | 5.94 | 5.45 / 5.20 / 4.71 | 0.60x | 0.55x | chordstream | 168 | 102 | 21.3 | 2.30 | 33.0 / 28.5 | 93 / 86 | 61 / 8 / 3 | 53 | 96.07 | ねこみりん feat.まるもこ - ぱぴぽ？ -でぃすぺあ- |
| 5.94 | 4.66 | 5.94 | 5.43 / 5.18 / 4.67 | 0.60x | 0.60x | chordstream | 170 | 122 | 22.6 | 2.26 | 32.0 / 29.5 | 94 / 93 | 70 / 0 / 0 | 71 | 96.14 | Sakamiya feat.A.Dokuga - Epic Bellum -universum- [Stardust] |
| 5.97 | 4.82 | 5.97 | 5.51 / 5.28 / 4.82 | <0.6x | 0.55x | chordstream | 180 | 139 | 18.6 | 2.09 | 33.0 / 27.5 | 87 / 70 | 38 / 8 / 5 | 53 |  | witch\'s slave - disperagioia [†] |
| 5.97 | 4.76 | 5.97 | 5.48 / 5.24 / 4.76 | 0.60x | 0.55x | chordstream | 212 | 130 | 19.7 | 2.36 | 33.5 / 28.5 | 90 / 80 | 51 / 6 / 11 | 44 |  | mommy - SupersonicdiverS -Xe- |
| 5.98 | 4.70 | 5.98 | 5.47 / 5.21 / 4.70 | 0.60x | 0.60x | chordstream | 185 | 128 | 15.8 | 1.96 | 32.0 / 29.0 | 83 / 79 | 40 / 2 / 0 | 69 | 96.17 | 2TORI / obj:numuto - Stellar Blue [Aesthetics] |
| 6.01 | 4.72 | 6.01 | 5.49 / 5.24 / 4.72 | 0.60x | 0.55x | chordstream | 271 | 165 | 13.2 | 1.98 | 34.0 / 31.5 | 80 / 75 | 32 / 7 / 0 | 38 |  | アニヨコーズ / obj:ctc - ビミョーなPOSITION(Mince-Saw Zoo of Cocaine Bootleg) |
| 6.02 | 4.68 | 6.02 | 5.48 / 5.21 / 4.67 | 0.60x | 0.60x | chordstream | 208 | 128 | 15.1 | 1.88 | 31.0 / 30.0 | 73 / 65 | 33 / 5 / 0 | 56 | 95.90 | ZUN Remixed by NoKANY / obj.rat - 禁忌と緋色幻想 -The Primary Plasm- [rather] |
| 6.03 | 4.74 | 6.03 | 5.52 / 5.26 / 4.75 | 0.60x | 0.60x | chordstream | 162 | 103 | 22.1 | 2.35 | 32.0 / 28.0 | 95 / 93 | 67 / 1 / 0 | 62 | 94.62 | Sakamiya feat.mirina - sitosoym -lyra- [Verus amor] |
| 6.04 | 4.71 | 6.04 | 5.51 / 5.24 / 4.71 | 0.60x | 0.60x | chordstream | 145 | 139 | 20.3 | 2.54 | 31.5 / 30.0 | 84 / 83 | 56 / 0 / 0 | 44 | 96.39 | Xacla feat. Kate Lesing - Affection [Appreciation] |
| 6.04 | 4.75 | 6.04 | 5.52 / 5.27 / 4.75 | 0.60x | 0.55x | chordstream | 150 | 134 | 16.6 | 2.47 | 33.0 / 31.0 | 86 / 85 | 47 / 0 / 1 | 45 |  | 44teru-k remixed wa. / 差分 赤い人 - 異説彼岸花 第一 -原初のアマリリス-[HARDEST] |
| 6.04 | 4.86 | 6.04 | 5.57 / 5.33 / 4.86 | <0.6x | 0.55x | chordstream | 158 | 100 | 24.3 | 2.29 | 33.0 / 27.0 | 100 / 97 | 78 / 12 / 3 | 50 | 94.85 | 6yen / G / 、/さ - Cynic(THE hyper) |
| 6.07 | 4.82 | 6.77 | 6.27 / 6.02 / 5.53 | <0.6x | 0.60x | chordstream +tech | 256 | 138 | 21.2 | 3.10 | 31.5 / 30.0 | 90 / 86 | 39 / 0 / 22 | 31 | 95.56 | 梅干茶漬け/obj:赤い人 - Stray Toy's Adventure!![HARDEST] |
| 6.09 | 4.85 | 6.09 | 5.59 / 5.35 / 4.85 | <0.6x | 0.50x | chordstream | 220 | 131 | 19.9 | 1.99 | 36.5 / 29.0 | 84 / 76 | 35 / 18 / 2 | 50 | 96.58 | KA-KU feat.春歌ナナ - ハートマークとエンドロール [Coeur] |
| 6.10 | 4.84 | 6.10 | 5.60 / 5.34 / 4.84 | 0.60x | 0.60x | chordstream | 172 | 81 | 17.0 | 2.20 | 32.5 / 30.0 | 82 / 71 | 39 / 0 / 0 | 73 |  | POM - Angel(IR Battle edition) |
| 6.11 | 4.86 | 6.51 | 6.01 / 5.76 / 5.26 | <0.6x | 0.50x | jack | 118 | 146 | 17.7 | 2.53 | 35.5 / 27.0 | 81 / 73 | 24 / 3 / 31 | 42 | 96.20 | litmus* / obj.7zs - All is fair in Rage [Toasty Fatality] |
| 6.12 | 4.80 | 6.12 | 5.59 / 5.33 / 4.80 | 0.60x | 0.60x | chordstream | 178 | 131 | 16.6 | 2.17 | 31.0 / 29.0 | 71 / 63 | 37 / 1 / 0 | 46 |  | Arkplot（mov：NekoX） - Decompozer [Resolution] |
| 6.13 | 4.81 | 6.13 | 5.60 / 5.34 / 4.81 | 0.60x | 0.55x | chordstream | 185 | 127 | 19.9 | 2.55 | 33.0 / 30.0 | 93 / 91 | 62 / 2 / 6 | 33 | 95.99 | ETIA. feat.Jenga/ 差分 赤い人 - Say A Vengeance [HARDEST] |
| 6.15 | 4.83 | 6.15 | 5.62 / 5.36 / 4.84 | 0.60x | 0.60x | chordstream | 145 | 159 | 16.9 | 2.60 | 31.0 / 30.0 | 88 / 87 | 48 / 0 / 0 | 23 |  | canonball mukai - island dream [lunatic] |
| 6.15 | 4.89 | 6.55 | 6.05 / 5.80 / 5.29 | <0.6x | 0.60x | jack | 174 | 98 | 21.1 | 3.72 | 31.5 / 27.5 | 89 / 86 | 1 / 0 / 64 | 9 | 98.57 | Sakamiya feat.一花 - 煉情ミスティフィリア [Purgatory] |
| 6.16 | 4.85 | 6.16 | 5.64 / 5.38 / 4.86 | 0.60x | 0.60x | chordstream | 146 | 135 | 20.6 | 2.25 | 31.0 / 29.5 | 72 / 65 | 42 / 0 / 0 | 60 |  | カラフル・サウンズ・ポート/さ - KISS CANDY FLAVOR(EX) |
| 6.19 | 4.89 | 6.19 | 5.67 / 5.41 / 4.89 | <0.6x | 0.60x | chordstream | 175 | 111 | 21.5 | 2.47 | 32.0 / 28.5 | 84 / 76 | 45 / 5 / 14 | 61 |  | Freezer feat. 妃苺/obj:赤い人 - Berry Go!! [HARDEST] |
| 6.24 | 4.93 | 6.24 | 5.72 / 5.46 / 4.93 | <0.6x | 0.55x | chordstream | 188* | 135 | 15.6 | 1.79 | 34.0 / 30.0 | 80 / 75 | 30 / 13 / 0 | 71 |  | m108 / obj:夢瑠 - * Crow Solace * [yumether] |
| 6.26 | 4.92 | 6.26 | 5.73 / 5.46 / 4.93 | <0.6x | 0.55x | chordstream | 190 | 110 | 19.3 | 2.21 | 33.5 / 30.0 | 92 / 89 | 58 / 1 / 4 | 60 | 95.83 | Getty vs. DJ DiA - Grayed Out -Antifront- [Luna] |
| 6.26 | 4.97 | 6.26 | 5.74 / 5.49 / 4.97 | <0.6x | 0.55x | chordstream | 180 | 131 | 19.6 | 2.08 | 33.5 / 30.5 | 88 / 80 | 41 / 10 / 0 | 61 |  | void / Gt. HAKKYOU-KUN - Never Escape -Eclipse- |
| 6.26 | 4.94 | 6.66 | 6.13 / 5.87 / 5.34 | <0.6x | 0.55x | jack +tech | 167 | 91 | 22.3 | 3.20 | 34.0 / 30.0 | 94 / 92 | 3 / 0 / 64 | 27 | 96.97 | Kuwagata feat.つゆり花鈴 / obj:七海千秋 - 夢の地図と僕らの旅 -To The Future- |
| 6.27 | 5.03 | 6.27 | 5.78 / 5.53 / 5.03 | <0.6x | 0.50x | chordstream +tech | 212 | 134 | 16.6 | 1.70 | 35.5 / 30.0 | 74 / 64 | 25 / 15 / 2 | 76 |  | RearDawn - T'Suramic [SP RUNOTHER] |
| 6.27 | 4.96 | 6.27 | 5.75 / 5.49 / 4.97 | <0.6x | 0.55x | chordstream | 180 | 128 | 22.6 | 2.56 | 34.5 / 30.5 | 93 / 90 | 56 / 2 / 8 | 51 | 96.38 | EBIMAYO - GOODBOUNCE [LUNATIC] |
| 6.27 | 4.96 | 6.27 | 5.75 / 5.49 / 4.96 | <0.6x | 0.50x | chordstream | 190 | 131 | 18.7 | 2.09 | 35.5 / 28.5 | 86 / 75 | 50 / 1 / 0 | 53 |  | EXCITECH / obj:みっと - Hypertext Transfer Protocol (C++) |
| 6.30 | 4.99 | 6.30 | 5.78 / 5.51 / 4.99 | <0.6x | 0.55x | chordstream | 176 | 131 | 18.8 | 2.44 | 33.0 / 30.0 | 84 / 74 | 30 / 5 / 22 | 37 | 97.71 | P4koo (Vocal : ToRuCHi) - Hot Heart is Sprinting Love~!! [地球最後の日] |
| 6.30 | 5.01 | 6.30 | 5.78 / 5.52 / 5.01 | <0.6x | 0.55x | chordstream | 188 | 144 | 14.8 | 2.06 | 35.0 / 29.0 | 68 / 55 | 28 / 3 / 7 | 43 | 95.80 | kanoryo - Seiren [Siren] |
| 6.30 | 4.92 | 6.30 | 5.75 / 5.47 / 4.92 | 0.60x | 0.60x | chordstream | 149 | 103 | 20.0 | 2.80 | 32.0 / 30.5 | 94 / 79 | 41 / 0 / 9 | 20 |  | ken ;bgaparty / obj:kinoko - night starter [DARK NIGHT] |
| 6.31 | 4.98 | 6.31 | 5.78 / 5.51 / 4.98 | <0.6x | 0.60x | chordstream | 179 | 121 | 19.2 | 2.35 | 32.0 / 29.0 | 77 / 68 | 46 / 2 / 0 | 52 | 96.25 | sound piercer /差分　赤い人 - Candy & Baguette [HARDEST] |
| 6.31 | 5.01 | 6.31 | 5.79 / 5.53 / 5.00 | <0.6x | 0.55x | chordstream | 193 | 127 | 22.5 | 2.40 | 33.0 / 30.0 | 88 / 86 | 39 / 4 / 16 | 62 | 95.51 | hurirai - Andromeda [yumether] |
| 6.32 | 5.00 | 6.32 | 5.79 / 5.53 / 5.01 | <0.6x | 0.55x | chordstream | 175 | 111 | 23.4 | 2.50 | 35.0 / 28.5 | 93 / 89 | 73 / 2 / 0 | 42 | 95.84 | yuki.s - Colorful Dream[虹] |
| 6.33 | 4.98 | 6.33 | 5.79 / 5.52 / 4.98 | <0.6x | 0.55x | chordstream +tech | 219 | 139 | 16.3 | 2.34 | 34.0 / 30.5 | 73 / 69 | 38 / 1 / 11 | 19 | 96.67 | 立秋 feat.ちょこ / obj:七海 / support:LuvTek - 竹 -LAST BOSS- |
| 6.34 | 5.00 | 6.34 | 5.80 / 5.54 / 5.00 | <0.6x | 0.55x | chordstream | 175 | 113 | 21.2 | 2.33 | 34.5 / 29.5 | 85 / 78 | 51 / 4 / 8 | 53 | 96.84 | uma feat. ましろ / selene. - Love☆Spellcard -Luna- |
| 6.35 | 5.00 | 6.35 | 5.81 / 5.54 / 4.99 | <0.6x | 0.55x | chordstream | 175 | 112 | 17.5 | 2.08 | 33.0 / 30.0 | 74 / 70 | 38 / 0 / 5 | 44 |  | 田井中 律 / obj: かに - 異説彼岸花 第二 -終世のリコリス- -死人花- |
| 6.42 | 5.05 | 6.42 | 5.87 / 5.60 / 5.05 | <0.6x | 0.55x | chordstream | 175 | 122 | 19.4 | 2.32 | 33.5 / 31.0 | 85 / 80 | 39 / 7 / 5 | 51 |  | vorbis / obj:marquee - Ravers Rave Anthem II [Fever] |
| 6.43 | 5.11 | 6.43 | 5.90 / 5.64 / 5.11 | <0.6x | 0.55x | chordstream +tech | 138 | 108 | 18.2 | 1.78 | 34.5 / 29.0 | 83 / 73 | 24 / 19 / 6 | 68 |  | saaa - 1516 [SAETHER] |
| 6.55 | 5.12 | 6.55 | 5.98 / 5.69 / 5.12 | <0.6x | 0.50x | chordstream +tech | 158* | 132 | 17.6 | 2.09 | 35.5 / 31.5 | 88 / 83 | 39 / 10 / 0 | 50 |  | 8284 / 差分 赤い人 - Central Nucleus [INFERNO] |
| 6.56 | 5.10 | 6.56 | 5.98 / 5.69 / 5.11 | <0.6x | 0.55x | chordstream | 160 | 126 | 22.3 | 2.54 | 34.5 / 33.0 | 91 / 84 | 56 / 0 / 0 | 50 |  | Xacla feat. Kate Lesing - Affection [Appreciation] |
| 6.60 | 5.17 | 6.60 | 6.03 / 5.74 / 5.17 | <0.6x | 0.50x | chordstream | 114* | 138 | 18.5 | 2.43 | 35.5 / 33.5 | 83 / 81 | 20 / 0 / 0 | 42 | 94.66 | あとぅす feat.つゆり花鈴 - REZIDUAL MiND[CONNECT] |
| 6.68 | 5.35 | 7.08 | 6.55 / 6.28 / 5.75 | <0.6x | 0.55x | jack | 96 | 140 | 19.9 | 3.59 | 34.0 / 32.0 | 94 / 93 | 0 / 0 / 48 | 9 |  | Syatten / obj:sagoo - The sinking world [sagINSANE] |

### sl11 (74 charts)

| SR | HT SR | eSR | eSR at 0.9 / 0.85 / 0.75x | Rate → C | Wall rate | Type | BPM | Len s | nps | Chord | Peak / p90 | ≥16 / ≥19 % | CS / S / JK % | Thumb/min | Best / now | Chart |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5.38 | 4.32 | 5.38 | 4.95 / 4.74 / 4.32 | 0.65x | 0.70x | chordstream | 148 | 123 | 17.7 | 2.03 | 27.5 / 24.0 | 81 / 68 | 50 / 1 / 10 | 56 |  | P.E. / D - Central GRAY [Crazy] |
| 5.58 | 4.44 | 5.58 | 5.12 / 4.90 / 4.44 | 0.65x | 0.65x | chordstream | 148* | 121 | 14.3 | 2.33 | 29.0 / 25.0 | 84 / 71 | 50 / 0 / 2 | 19 | 92.14 | shimizushi - LIGHTNING STAIRWAY [SPIRAL++] |
| 5.63 | 4.42 | 6.43 | 5.95 / 5.70 / 5.22 | <0.6x | 0.65x | stream | 290 | 95 | 18.7 | 1.57 | 30.0 / 29.0 | 80 / 75 | 11 / 38 / 0 | 117 | 92.21 | beta / 差分 赤い人 - Blue-White Crazystars[HARDEST] |
| 5.72 | 4.58 | 6.12 | 5.66 / 5.43 / 4.98 | <0.6x | 0.65x | jack | 224* | 135 | 20.2 | 2.95 | 29.0 / 26.5 | 90 / 90 | 35 / 2 / 36 | 12 | 92.69 | 秋月アキラ feat. 保堂 京 - 黄昏のメロディア [トワイライト] |
| 5.74 | 4.55 | 5.74 | 5.26 / 5.03 / 4.55 | 0.65x | 0.60x | chordstream | 200 | 96 | 21.9 | 2.23 | 30.5 / 27.5 | 93 / 82 | 43 / 15 / 12 | 45 | 96.21 | BMS Sound Team"DJ 筆箱" / BMS Designers"VJ 牛乳パック" - DEATH†TENGOQ ～怒りの天地合体野郎～ -Dystopia- |
| 5.83 | 4.58 | 6.53 | 6.03 / 5.78 / 5.28 | <0.6x | 0.60x | stream +tech | 168 | 86 | 19.2 | 1.39 | 32.5 / 29.0 | 84 / 75 | 1 / 55 / 0 | 103 | 95.56 | TAK / 差分　赤い人 - Trinity [DELAYMASTER] |
| 5.86 | 4.62 | 6.66 | 6.17 / 5.92 / 5.43 | <0.6x | 0.65x | stream | 218 | 121 | 21.4 | 1.97 | 30.0 / 27.0 | 90 / 86 | 25 / 36 / 9 | 77 | 94.34 | nmk / わっふゑ / selene. - Celestial Axes -Luna- |
| 5.86 | 4.63 | 5.86 | 5.37 / 5.13 / 4.64 | 0.60x | 0.60x | chordstream | 248 | 118 | 18.0 | 2.00 | 32.0 / 28.0 | 90 / 81 | 41 / 15 / 3 | 46 | 93.75 | ptar124 - PANIC! BOUNCE!! ATTACK!!! [SP UNKNOWN] |
| 5.87 | 4.72 | 5.87 | 5.41 / 5.18 / 4.72 | 0.60x | 0.55x | chordstream | 200 | 139 | 19.9 | 1.97 | 33.0 / 27.0 | 86 / 75 | 28 / 10 / 21 | 62 | 96.48 | kei_iwata - フロンティア↑↑エクスプローラー [EARTH] |
| 5.88 | 4.63 | 5.88 | 5.38 / 5.13 / 4.63 | 0.60x | 0.60x | chordstream | 153* | 113 | 23.8 | 2.78 | 31.5 / 29.5 | 98 / 97 | 74 / 0 / 12 | 54 |  | keyc / obj : lemon_aided - Wondering Fortune [Lucky] |
| 5.90 | 4.69 | 6.70 | 6.22 / 5.97 / 5.49 | <0.6x | 0.65x | stream | 208 | 166 | 18.1 | 1.97 | 28.5 / 26.0 | 82 / 78 | 9 / 31 / 11 | 56 |  | SP-# - tinnitus -7 Minether- |
| 5.92 | 4.69 | 6.62 | 6.13 / 5.88 / 5.39 | <0.6x | 0.60x | stream +tech | 220 | 131 | 17.8 | 1.93 | 31.0 / 27.0 | 86 / 82 | 26 / 31 / 3 | 52 |  | Cataclysmic Order - VENDeTTA [INSANE] |
| 5.96 | 4.72 | 6.75 | 6.26 / 6.01 / 5.52 | <0.6x | 0.60x | stream | 230 | 136 | 18.4 | 1.70 | 32.0 / 27.0 | 74 / 65 | 17 / 33 / 1 | 65 |  | 3034 / obj.siokaze - NS18 [ANOTHER+] |
| 5.97 | 4.75 | 6.67 | 6.18 / 5.94 / 5.45 | <0.6x | 0.60x | chordstream +tech | 128 | 149 | 18.3 | 1.99 | 31.5 / 28.0 | 84 / 83 | 46 / 4 / 1 | 59 | 94.19 | * (Asterisk) / obj:スノート - Lonely Cat [雨] |
| 5.99 | 4.71 | 5.99 | 5.48 / 5.22 / 4.71 | 0.60x | 0.60x | chordstream | 222 | 117 | 21.6 | 2.35 | 31.5 / 27.5 | 95 / 82 | 45 / 5 / 22 | 67 | 95.62 | EBIMAYO / obj.7zs - GOODRAGE [#MAGiCVL_R4G3] |
| 5.99 | 4.78 | 6.79 | 6.30 / 6.06 / 5.58 | <0.6x | 0.60x | stream | 194 | 141 | 16.3 | 1.72 | 32.5 / 26.0 | 73 / 51 | 19 / 25 / 0 | 56 | 95.94 | ZUN remixed by翡乃イスカ - Bloody Scarlet Nightmare [Li] |
| 6.00 | 4.70 | 6.00 | 5.48 / 5.22 / 4.71 | 0.60x | 0.60x | chordstream | 175 | 99 | 24.1 | 2.87 | 30.5 / 29.0 | 91 / 85 | 62 / 0 / 9 | 56 | 96.84 | DJ TAKUAN 及び 白羽美依 / obj:AMERIA - HAPPY☆LUCKY☆BABY [SP AMETHER-A] |
| 6.03 | 4.76 | 6.03 | 5.52 / 5.27 / 4.77 | 0.60x | 0.55x | chordstream +tech | 165 | 144 | 17.4 | 2.18 | 33.0 / 30.5 | 88 / 85 | 54 / 0 / 0 | 43 |  | NS-Factory / obj.siokaze - MASAMUNE [MANIAQ] |
| 6.04 | 4.79 | 6.44 | 5.94 / 5.70 / 5.20 | <0.6x | 0.60x | jack | 112 | 158 | 17.0 | 2.71 | 30.5 / 28.5 | 87 / 81 | 24 / 0 / 27 | 18 | 95.16 | Frums / obj :Lennon - Wavetapper[ATHLETIC] |
| 6.05 | 4.78 | 6.05 | 5.54 / 5.29 / 4.78 | 0.60x | 0.60x | chordstream | 172 | 80 | 25.9 | 3.12 | 32.0 / 28.5 | 100 / 99 | 51 / 0 / 36 | 27 |  | fen/obj:BOKKI - Ready to Go (^ω^;) |
| 6.08 | 4.79 | 6.08 | 5.57 / 5.31 / 4.80 | 0.60x | 0.60x | chordstream | 230 | 145 | 17.9 | 2.30 | 32.5 / 27.5 | 85 / 79 | 28 / 10 / 13 | 53 | 95.10 | MisomyL - Amnehilesie [Etude] |
| 6.08 | 4.85 | 6.08 | 5.59 / 5.34 / 4.85 | <0.6x | 0.60x | chordstream | 144 | 113 | 21.0 | 2.33 | 31.0 / 28.5 | 88 / 78 | 59 / 1 / 2 | 56 |  | noal /obj.z - Demagogie[EX] |
| 6.09 | 4.81 | 6.09 | 5.58 / 5.32 / 4.81 | 0.60x | 0.55x | chordstream | 190 | 143 | 17.5 | 1.83 | 35.0 / 29.0 | 83 / 71 | 30 / 21 / 0 | 60 | 95.48 | 翡乃イスカ × otoshi.b - Twin☆kle Galaxies [Fortunate Groove] |
| 6.10 | 4.88 | 6.10 | 5.61 / 5.37 / 4.89 | <0.6x | 0.55x | chordstream | 200 | 130 | 19.6 | 1.96 | 34.5 / 29.5 | 81 / 75 | 42 / 11 / 0 | 72 |  | ZUN remixed by LeaF/ 差分 赤い人 - Calamity Fortune[HARDEST] |
| 6.10 | 4.80 | 6.10 | 5.58 / 5.32 / 4.80 | 0.60x | 0.55x | chordstream | 200 | 155 | 18.8 | 2.07 | 33.5 / 28.5 | 90 / 83 | 42 / 11 / 7 | 57 |  | Is-m // あまね（COOL&CREATE） - 虹夜パレッド |
| 6.11 | 4.84 | 6.11 | 5.60 / 5.35 / 4.84 | 0.60x | 0.55x | chordstream | 173 | 133 | 20.3 | 2.38 | 33.0 / 30.0 | 86 / 79 | 61 / 2 / 3 | 43 |  | nmk feat.一花 - 神様の恋心 [KANITHER] |
| 6.12 | 4.85 | 6.82 | 6.31 / 6.06 / 5.56 | <0.6x | 0.55x | chordstream +tech | 226 | 125 | 18.5 | 2.52 | 34.0 / 28.5 | 87 / 78 | 36 / 6 / 20 | 53 | 94.94 | yukitani / DKN  /差分 赤い人 - Amusing Colorful Pudding. [HARDEST] |
| 6.13 | 4.86 | 6.13 | 5.62 / 5.36 / 4.85 | 0.60x | 0.60x | chordstream | 205 | 118 | 19.3 | 2.36 | 32.0 / 27.5 | 80 / 61 | 53 / 6 / 2 | 67 |  | Freezer feat. 妃苺 - 温泉大作戦 [温泉名人] |
| 6.16 | 4.94 | 6.86 | 6.37 / 6.13 / 5.64 | <0.6x | 0.60x | chordstream +tech | 96 | 120 | 17.5 | 2.40 | 31.5 / 29.5 | 70 / 66 | 41 / 0 / 0 | 39 | 95.92 | 宮水 三葉 / obj. Tristan97 - 結ばれる奇跡の願い [Shining] |
| 6.16 | 4.89 | 6.16 | 5.65 / 5.40 / 4.89 | <0.6x | 0.55x | chordstream | 185 | 126 | 22.8 | 2.07 | 35.0 / 29.5 | 91 / 85 | 63 / 3 / 0 | 92 | 95.27 | ROKINA / C4 vs selene. - emergency call: Xeno [Unknown Encountered] |
| 6.16 | 4.83 | 6.16 | 5.62 / 5.36 / 4.82 | 0.60x | 0.55x | chordstream | 154 | 137 | 21.9 | 2.52 | 33.5 / 31.0 | 91 / 88 | 66 / 0 / 0 | 53 | 95.76 | sukuramu42 - Final examination -Luna- |
| 6.17 | 4.95 | 6.97 | 6.48 / 6.24 / 5.75 | <0.6x | 0.55x | stream | 450 | 126 | 19.3 | 1.78 | 34.5 / 28.0 | 91 / 79 | 18 / 41 / 3 | 72 | 94.20 | Irish Kappa - Death Opera [The Phantom] |
| 6.18 | 4.85 | 6.88 | 6.35 / 6.08 / 5.55 | <0.6x | 0.60x | stream +tech | 193 | 115 | 15.0 | 1.47 | 32.5 / 30.5 | 82 / 73 | 12 / 35 / 1 | 80 |  | 風鈴奏 - Rhadamanthys[7A] |
| 6.18 | 4.88 | 6.18 | 5.66 / 5.40 / 4.87 | 0.60x | 0.55x | chordstream | 196 | 116 | 19.9 | 2.11 | 34.0 / 29.5 | 83 / 78 | 41 / 9 / 5 | 60 |  | lazward - Re*incarnacion [MANIAQ] |
| 6.21 | 5.00 | 6.21 | 5.72 / 5.48 / 5.00 | <0.6x | 0.55x | chordstream | 175 | 136 | 19.8 | 2.20 | 33.0 / 27.5 | 90 / 74 | 51 / 9 / 5 | 59 |  | siqlo /obj:Block - wholeheartedly[lightray] |
| 6.21 | 4.93 | 6.21 | 5.70 / 5.44 / 4.93 | <0.6x | 0.60x | chordstream | 207 | 114 | 21.5 | 2.30 | 32.5 / 28.5 | 94 / 92 | 30 / 24 / 16 | 63 | 95.68 | Sakamiya / obj.fuko - Valkyrie Revolutia [Blossom] |
| 6.23 | 4.92 | 6.23 | 5.71 / 5.45 / 4.92 | <0.6x | 0.55x | chordstream | 172 | 123 | 21.4 | 2.24 | 34.0 / 29.0 | 90 / 84 | 53 / 9 / 3 | 82 | 94.23 | みーに feat. 音街ウナ / obj:夢瑠 - インフィニット・パラダイムシフト [yumether] |
| 6.25 | 4.89 | 6.25 | 5.71 / 5.43 / 4.89 | 0.60x | 0.50x | chordstream | 150 | 136 | 19.1 | 2.39 | 35.5 / 32.5 | 82 / 78 | 44 / 3 / 6 | 37 | 95.06 | あとぅす feat.つゆり花鈴 - endemize[RE:RIZE] |
| 6.25 | 4.91 | 6.25 | 5.71 / 5.44 / 4.91 | <0.6x | 0.55x | chordstream | 190* | 125 | 19.3 | 2.25 | 33.0 / 29.5 | 91 / 90 | 60 / 0 / 0 | 40 |  | DOMINATOR VS SHREDDER - EXORCIST -Despair- |
| 6.25 | 4.95 | 6.25 | 5.73 / 5.46 / 4.94 | <0.6x | 0.50x | chordstream | 170 | 167 | 18.4 | 2.43 | 36.0 / 29.0 | 81 / 80 | 50 / 0 / 3 | 54 | 96.59 | Flat:nique Dolls Orchestra - Pure White † Crimson Coffin -Luna- |
| 6.29 | 4.99 | 6.69 | 6.17 / 5.91 / 5.40 | <0.6x | 0.55x | jack | 184 | 133 | 19.0 | 3.25 | 34.0 / 30.0 | 92 / 90 | 7 / 0 / 59 | 11 | 97.99 | Ym1024 feat. lamie* - 7 colors* -To The Future- |
| 6.29 | 5.01 | 6.29 | 5.78 / 5.52 / 5.01 | <0.6x | 0.55x | chordstream | 220* | 137 | 17.4 | 1.99 | 33.5 / 28.5 | 86 / 75 | 18 / 12 / 14 | 46 |  | TJ.hangneil vs Jackz - ozma [World-atom-o-sphere] |
| 6.30 | 5.00 | 6.30 | 5.78 / 5.52 / 5.01 | <0.6x | 0.50x | chordstream | 153 | 138 | 25.1 | 2.61 | 36.0 / 31.5 | 93 / 92 | 73 / 0 / 0 | 34 | 92.67 | 455 / *8284* / obj:秘密 - G e n g a o z o GOD⇒Side |
| 6.30 | 5.01 | 7.10 | 6.58 / 6.32 / 5.80 | <0.6x | 0.55x | stream | 196 | 136 | 15.3 | 1.65 | 34.0 / 30.0 | 73 / 61 | 9 / 35 / 0 | 53 | 96.15 | 黒皇帝 / obj.Ovnize - Chronostasis [INSANE] |
| 6.30 | 4.97 | 6.30 | 5.77 / 5.50 / 4.97 | <0.6x | 0.55x | chordstream | 150 | 155 | 20.2 | 2.55 | 34.0 / 32.5 | 92 / 90 | 56 / 0 / 0 | 31 |  | CELLON. (anubasu-anubasu)/さ - The island of albatross -8bit Style RMX-[EX] |
| 6.32 | 5.06 | 6.32 | 5.82 / 5.56 / 5.06 | <0.6x | 0.55x | chordstream | 185 | 146 | 17.7 | 1.85 | 34.0 / 29.0 | 79 / 68 | 27 / 19 / 1 | 63 | 93.72 | Ark-Z  Illustration by 春雨 / obj:夢瑠 - Singing of Night birds [yumether] |
| 6.34 | 5.01 | 6.34 | 5.81 / 5.55 / 5.02 | <0.6x | 0.55x | chordstream | 180 | 149 | 21.6 | 2.25 | 34.5 / 31.5 | 86 / 82 | 21 / 14 / 16 | 61 | 98.08 | itaojirou / obj.fuko - ラストワード [Deflation world] |
| 6.34 | 5.05 | 6.34 | 5.83 / 5.57 / 5.05 | <0.6x | 0.60x | chordstream | 290 | 81 | 20.6 | 2.35 | 32.5 / 29.5 | 88 / 81 | 61 / 1 / 3 | 35 |  | mommy / いい靴 - Poisonous Peach[Eb] |
| 6.36 | 5.00 | 6.36 | 5.82 / 5.54 / 5.00 | <0.6x | 0.55x | chordstream | 198 | 121 | 19.2 | 2.11 | 34.0 / 30.5 | 86 / 82 | 44 / 13 / 4 | 72 |  | 69 de 74 - 確固たる意志[HARDEST] |
| 6.37 | 5.00 | 6.37 | 5.82 / 5.55 / 5.00 | <0.6x | 0.55x | chordstream | 180 | 117 | 18.6 | 2.06 | 35.0 / 33.0 | 81 / 77 | 40 / 5 / 0 | 58 | 96.22 | hard / obj:marquee - EMOTIONAL POLARIZATION [EX] |
| 6.39 | 5.04 | 6.39 | 5.85 / 5.58 / 5.04 | <0.6x | 0.55x | chordstream | 188 | 166 | 19.5 | 2.22 | 33.0 / 31.5 | 91 / 87 | 24 / 20 / 23 | 56 |  | DJ TECHNORCH Remixed by tpa:pbr / obj:夢瑠 - Gothic System -C.H.S_NRG Mix- [yumether] |
| 6.39 | 5.01 | 6.39 | 5.84 / 5.56 / 5.01 | <0.6x | 0.55x | chordstream | 167* | 152 | 24.8 | 2.82 | 34.5 / 31.5 | 94 / 91 | 58 / 0 / 16 | 41 | 96.74 | ZUN / BMS:average BGA:のりろー / selene. - Romantic Children -Eclipse- |
| 6.39 | 5.04 | 6.39 | 5.85 / 5.58 / 5.04 | <0.6x | 0.55x | chordstream | 185 | 134 | 16.6 | 2.31 | 34.0 / 31.5 | 86 / 79 | 34 / 9 / 4 | 43 |  | Negentropy - ouroVoros [Judgment] |
| 6.41 | 5.03 | 6.41 | 5.86 / 5.58 / 5.02 | <0.6x | 0.55x | chordstream | 184 | 90 | 20.8 | 2.14 | 35.0 / 32.5 | 86 / 81 | 59 / 0 / 0 | 66 | 95.91 | NEKI←T / obj.siokaze - GaRaKuTic Dream [Maniac+] |
| 6.43 | 5.07 | 6.43 | 5.89 / 5.62 / 5.07 | <0.6x | 0.55x | chordstream | 170 | 133 | 18.9 | 2.18 | 35.0 / 31.0 | 85 / 79 | 46 / 4 / 0 | 46 | 94.85 | kas_0120 vs hard / obj:七海 - Chainsaw NINJA vs ALIEN -Despair- |
| 6.46 | 5.13 | 6.46 | 5.93 / 5.66 / 5.13 | <0.6x | 0.50x | chordstream | 155 | 119 | 24.5 | 2.22 | 37.0 / 31.5 | 96 / 86 | 68 / 4 / 0 | 106 |  | D.J.Nero /差分 赤い人 - S[HARDEST] |
| 6.46 | 5.10 | 6.46 | 5.92 / 5.64 / 5.10 | <0.6x | 0.55x | chordstream | 164 | 149 | 18.6 | 2.41 | 33.5 / 31.0 | 91 / 86 | 46 / 6 / 3 | 42 |  | あとぅす / obj.fuko - LiVEMeTAL [HEROIC] |
| 6.47 | 5.08 | 6.47 | 5.92 / 5.64 / 5.08 | <0.6x | 0.55x | chordstream | 192 | 140 | 18.0 | 2.62 | 34.0 / 30.0 | 86 / 85 | 40 / 1 / 12 | 30 |  | eicateve - R.I.P. [GOD] |
| 6.47 | 5.10 | 6.47 | 5.92 / 5.64 / 5.09 | <0.6x | 0.55x | chordstream | 164 | 119 | 21.9 | 2.41 | 33.0 / 30.5 | 86 / 79 | 52 / 0 / 0 | 52 | 95.35 | uma feat. ましろ - Brave My Soul [B.M.S.] |
| 6.49 | 5.15 | 6.49 | 5.96 / 5.69 / 5.15 | <0.6x | 0.55x | chordstream | 184 | 115 | 22.1 | 2.87 | 34.5 / 32.0 | 92 / 90 | 37 / 0 / 27 | 39 | 96.02 | Sakamiya feat.前野 - 翼の折れた天使たちのレクイエム [Despair] |
| 6.54 | 5.15 | 6.54 | 5.99 / 5.71 / 5.15 | <0.6x | 0.50x | chordstream | 185 | 145 | 18.9 | 2.23 | 35.5 / 32.5 | 83 / 81 | 43 / 0 / 0 | 43 | 95.06 | Is-m - SAVE The World -starlight,more Colors- [You've Come Far...] |
| 6.57 | 5.22 | 6.57 | 6.03 / 5.76 / 5.23 | <0.6x | 0.50x | chordstream | 200 | 111 | 17.8 | 2.01 | 36.5 / 30.5 | 83 / 72 | 36 / 7 / 0 | 57 |  | callasoiled - FUELBLOODS [SP INSANE] |
| 6.57 | 5.17 | 6.57 | 6.01 / 5.73 / 5.17 | <0.6x | 0.50x | chordstream | 140 | 125 | 22.4 | 2.66 | 37.0 / 31.0 | 91 / 90 | 69 / 0 / 0 | 25 | 95.33 | white crystal / selene. - sensitive -GOD- |
| 6.58 | 5.22 | 6.98 | 6.44 / 6.16 / 5.62 | <0.6x | 0.50x | jack | 170 | 158 | 23.3 | 3.03 | 36.5 / 30.0 | 94 / 89 | 27 / 0 / 45 | 33 | 96.19 | Trinity / obj. Tristan97 - char fleuri [Dewero] |
| 6.60 | 5.11 | 6.60 | 6.01 / 5.71 / 5.12 | <0.6x | 0.55x | chordstream | 175 | 118 | 19.8 | 2.22 | 34.5 / 34.0 | 85 / 78 | 38 / 5 / 14 | 49 | 92.35 | paraneumann / obj:夢瑠 - CRUSH THE PARTY [yumether] |
| 6.61 | 5.29 | 7.01 | 6.48 / 6.22 / 5.69 | <0.6x | 0.55x | jack | 176 | 91 | 26.0 | 3.82 | 33.5 / 29.5 | 100 / 95 | 1 / 0 / 91 | 20 |  | Hate × Ritsu × Salita/さ - 架空ユリカゴ　[EX] |
| 6.63 | 5.22 | 6.63 | 6.07 / 5.78 / 5.22 | <0.6x | 0.50x | chordstream | 180 | 106 | 19.3 | 2.42 | 37.5 / 34.0 | 82 / 79 | 40 / 0 / 11 | 33 |  | 8-Run-A / obj:ELIGOS - Run Away [ELITHER] |
| 6.67 | 5.32 | 6.67 | 6.13 / 5.86 / 5.32 | <0.6x | 0.50x | chordstream +tech | 191* | 144 | 20.5 | 2.54 | 36.0 / 30.5 | 91 / 84 | 38 / 2 / 23 | 47 | 95.66 | ねこかぶりサイクロン(xi+ねこみりん) feat.えみゅう。 - After Burner [SKY HIGH] |
| 6.70 | 5.37 | 7.10 | 6.57 / 6.30 / 5.77 | <0.6x | 0.55x | jack | 100 | 137 | 21.7 | 3.54 | 35.0 / 30.0 | 90 / 90 | 0 / 0 / 69 | 16 |  | Sakamiya feat.toz - 空 |
| 6.74 | 5.35 | 7.14 | 6.58 / 6.31 / 5.75 | <0.6x | 0.50x | jack | 116 | 91 | 16.2 | 2.97 | 37.5 / 30.5 | 78 / 77 | 2 / 0 / 39 | 10 |  | ETIA. feat.Jenga - Love Blood [BLOODY] |
| 6.75 | 5.36 | 6.75 | 6.19 / 5.91 / 5.36 | <0.6x | 0.50x | chordstream | 175 | 132 | 18.8 | 2.22 | 37.0 / 31.0 | 85 / 83 | 52 / 0 / 0 | 59 |  | polysha/ 差分 赤い人 - It's "alice" dream[HARDEST] |
| 6.83 | 5.34 | 6.83 | 6.23 / 5.93 / 5.34 | <0.6x | 0.50x | chordstream | 175 | 109 | 21.1 | 2.58 | 36.0 / 33.0 | 80 / 72 | 43 / 0 / 8 | 28 |  | jet:tones / Obj.Triforce - Romancecar (Kukan Junkyu Edit) [Nemesis] |
| 6.86 | 5.49 | 7.26 | 6.71 / 6.44 / 5.89 | <0.6x | 0.50x | jack | 200* | 147 | 16.6 | 3.00 | 35.5 / 31.0 | 80 / 79 | 0 / 0 / 45 | 6 |  | sasakure.UK / Obj.Triforce - 海神寓拝[Nemesis] |
| 7.13 | 5.80 | 7.53 | 7.00 / 6.73 / 6.20 | <0.6x | 0.40x | jack | 200* | 120 | 23.4 | 3.42 | 44.0 / 30.5 | 95 / 90 | 6 / 1 / 62 | 36 |  | TRIAL / obj:C4 - G-SHOCK [C4A] |

### sl12 (97 charts)

| SR | HT SR | eSR | eSR at 0.9 / 0.85 / 0.75x | Rate → C | Wall rate | Type | BPM | Len s | nps | Chord | Peak / p90 | ≥16 / ≥19 % | CS / S / JK % | Thumb/min | Best / now | Chart |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5.37 | 4.20 | 6.17 | 5.70 / 5.47 / 5.01 | <0.6x | 0.65x | stream | 149 | 114 | 21.3 | 1.29 | 28.5 / 25.0 | 86 / 77 | 0 / 67 / 0 | 164 | 91.46 | カラフル・サウンズ・ポート / 差分　赤い人 - ETERNAL DRAIN(ETERNAL DELAY |
| 5.52 | 4.41 | 5.52 | 5.08 / 4.85 / 4.41 | 0.65x | 0.65x | chordstream | 124 | 112 | 17.3 | 2.14 | 29.0 / 24.5 | 80 / 63 | 51 / 5 / 10 | 35 | 94.85 | mommy / obj:lime - Metropolis[7key,BITTER] |
| 5.56 | 4.38 | 6.26 | 5.79 / 5.55 / 5.08 | <0.6x | 0.60x | stream +tech | 135 | 120 | 17.3 | 1.36 | 30.5 / 27.5 | 75 / 55 | 0 / 34 / 1 | 100 | 89.15 | sa10/さ - Drop! [SABOTHER] |
| 5.58 | 4.43 | 5.58 | 5.12 / 4.89 / 4.43 | 0.65x | 0.65x | chordstream | 130 | 146 | 18.1 | 2.47 | 28.5 / 26.5 | 87 / 84 | 60 / 0 / 0 | 39 |  | ridis /obj. laner - Rigel [laner] |
| 5.65 | 4.43 | 6.45 | 5.96 / 5.72 / 5.23 | <0.6x | 0.60x | stream | 135 | 100 | 22.8 | 1.45 | 31.0 / 28.5 | 95 / 90 | 22 / 50 / 0 | 121 | 92.41 | Yu^ta - Sunny [ディレイ&物量] |
| 5.74 | 4.49 | 5.74 | 5.24 / 4.99 / 4.49 | 0.65x | 0.65x | chordstream | 190 | 141 | 18.6 | 2.00 | 30.0 / 28.5 | 84 / 77 | 43 / 11 / 0 | 93 | 96.99 | ZUN Remixed by NoKANY - 禁忌と緋色幻想 -The Primary Plasm- [SP ANOTHER] |
| 5.75 | 4.60 | 5.75 | 5.29 / 5.06 / 4.60 | 0.60x | 0.60x | chordstream | 120 | 128 | 14.8 | 2.34 | 30.5 / 29.0 | 84 / 83 | 45 / 0 / 5 | 23 |  | uet - Suppress and Oppress |
| 5.80 | 4.65 | 5.80 | 5.34 / 5.11 / 4.65 | 0.60x | 0.60x | chordstream +tech | 231 | 104 | 19.1 | 1.97 | 32.0 / 27.0 | 88 / 86 | 38 / 21 / 5 | 56 | 88.11 | うまるつふり - 天海原～あまみはら～【天穹】 |
| 5.82 | 4.59 | 6.22 | 5.73 / 5.48 / 4.99 | <0.6x | 0.60x | jack | 120* | 138 | 17.6 | 2.50 | 32.0 / 30.0 | 87 / 78 | 8 / 0 / 41 | 25 |  | RAY - 哀の羽音色 [Maryther] |
| 5.84 | 4.65 | 6.64 | 6.17 / 5.93 / 5.46 | <0.6x | 0.60x | stream | 196* | 140 | 19.7 | 1.91 | 31.5 / 27.0 | 89 / 82 | 31 / 36 / 1 | 57 | 94.47 | Luxion mixed by lemon - 煉獄-Priestess -Hopeless- |
| 5.87 | 4.69 | 6.67 | 6.20 / 5.96 / 5.49 | <0.6x | 0.60x | stream | 232 | 118 | 18.2 | 1.79 | 32.5 / 25.5 | 85 / 76 | 18 / 28 / 4 | 93 | 93.41 | sak feat.みゅい - Unleashed World [EXTRA] |
| 5.90 | 4.68 | 5.90 | 5.41 / 5.17 / 4.68 | 0.60x | 0.60x | chordstream | 174 | 121 | 19.4 | 1.88 | 31.0 / 27.5 | 82 / 75 | 42 / 18 / 0 | 60 | 96.46 | Aoi - c.s.q.n. -Modus ponens- |
| 5.91 | 4.67 | 5.91 | 5.41 / 5.17 / 4.67 | 0.60x | 0.60x | chordstream +tech | 186 | 103 | 24.0 | 2.69 | 31.0 / 29.0 | 98 / 98 | 87 / 0 / 1 | 47 |  | Atomic Sphere / obj : Mary_Sue - Amaranth [SILLY] |
| 5.92 | 4.79 | 6.32 | 5.87 / 5.64 / 5.19 | <0.6x | 0.60x | jack | 132 | 145 | 20.6 | 3.42 | 30.5 / 26.5 | 99 / 95 | 30 / 0 / 54 | 21 | 99.21 | ブースター / obj. hplaner - tightrope city [taxy] |
| 5.97 | 4.72 | 5.97 | 5.47 / 5.22 / 4.73 | 0.60x | 0.60x | chordstream | 176 | 120 | 21.8 | 2.17 | 31.0 / 26.5 | 96 / 84 | 68 / 16 / 2 | 73 | 96.59 | しらいし - 硬核機動 -Assault 01- |
| 5.98 | 4.68 | 6.78 | 6.26 / 6.00 / 5.48 | <0.6x | 0.55x | stream | 228 | 122 | 17.3 | 2.02 | 33.0 / 30.0 | 67 / 58 | 19 / 21 / 0 | 60 |  | 激辛マニア /差分赤い人 - Deublithick[HARDEST] |
| 5.99 | 4.74 | 5.99 | 5.49 / 5.24 / 4.74 | 0.60x | 0.50x | chordstream | 150 | 133 | 21.4 | 2.34 | 35.5 / 30.0 | 94 / 91 | 67 / 0 / 0 | 61 |  | kanone/差分　赤い人 - Cross Galaxy[INFELNO] |
| 6.02 | 4.79 | 6.72 | 6.23 / 5.98 / 5.49 | <0.6x | 0.60x | chordstream +tech | 120 | 114 | 21.6 | 2.08 | 31.0 / 29.0 | 91 / 86 | 54 / 3 / 2 | 73 | 93.17 | utzbo - Kiss in the dark [入って来るのは自由だけど 出るのは出来ない] |
| 6.02 | 4.75 | 6.42 | 5.91 / 5.65 / 5.14 | <0.6x | 0.60x | jack | 215 | 132 | 25.3 | 3.21 | 31.5 / 30.0 | 98 / 97 | 40 / 0 / 50 | 13 |  | Hidingpast/さ - 非徘徊主義 (-ω-) |
| 6.05 | 4.74 | 6.05 | 5.53 / 5.26 / 4.74 | 0.60x | 0.60x | chordstream | 220 | 112 | 21.1 | 1.93 | 32.5 / 29.5 | 92 / 77 | 49 / 23 / 0 | 82 |  | LeaF/さ - 失望Choco (-ω-) |
| 6.08 | 4.79 | 6.08 | 5.56 / 5.31 / 4.79 | 0.60x | 0.60x | chordstream +tech | 203 | 125 | 17.3 | 1.83 | 32.0 / 29.0 | 83 / 77 | 28 / 20 / 3 | 64 |  | xi / selene. - Bad Elixir -Eclipse- |
| 6.09 | 4.83 | 6.09 | 5.59 / 5.33 / 4.83 | 0.60x | 0.55x | chordstream | 180 | 123 | 23.0 | 2.52 | 35.0 / 30.5 | 95 / 94 | 65 / 3 / 3 | 58 |  | でぱみぃ vs utzbo - Psychedelic Ritual -Despair- |
| 6.10 | 4.85 | 6.10 | 5.60 / 5.35 / 4.85 | <0.6x | 0.55x | chordstream | 275 | 108 | 17.7 | 2.19 | 33.0 / 29.5 | 86 / 82 | 35 / 8 / 9 | 54 | 93.89 | sak feat.みゅい - ハニエルのうた [EXTRA] |
| 6.14 | 4.82 | 6.14 | 5.61 / 5.35 / 4.82 | 0.60x | 0.55x | chordstream | 145 | 121 | 16.5 | 1.95 | 34.5 / 29.5 | 76 / 74 | 32 / 10 / 0 | 64 | 94.47 | 巴マミとキュゥべえ　/差分　赤い人 - Tiro finale [ティロティロMASTER] |
| 6.15 | 4.91 | 6.55 | 6.05 / 5.81 / 5.31 | <0.6x | 0.60x | jack | 136 | 127 | 22.9 | 3.36 | 31.0 / 26.0 | 99 / 85 | 17 / 0 / 56 | 58 |  | maki / obj. hplaner vs. 関西マヨ会 - sunken azure world [マヨマヨ] |
| 6.15 | 5.08 | 6.95 | 6.52 / 6.31 / 5.88 | <0.6x | 0.50x | stream | 200 | 105 | 19.5 | 1.90 | 36.5 / 29.0 | 86 / 76 | 25 / 38 / 0 | 75 |  | wa. / 百舌谷 obj:kuro - Black Lotus [SP CHALLENGER+] |
| 6.16 | 4.85 | 6.16 | 5.64 / 5.37 / 4.85 | 0.60x | 0.55x | chordstream | 172 | 139 | 22.1 | 2.18 | 33.0 / 28.5 | 94 / 91 | 67 / 8 / 0 | 108 | 93.27 | 髭姫 feat.しゆ＆橘花音/ 差分 赤い人 - しぇる☆どっきんぐ ～だめ！このままじゃ溢れちゃう！～[HARDEST] |
| 6.16 | 4.94 | 6.16 | 5.67 / 5.43 / 4.94 | <0.6x | 0.60x | chordstream | 145 | 122 | 21.6 | 2.44 | 31.5 / 28.0 | 87 / 79 | 55 / 1 / 3 | 51 | 94.32 | Sakamiya feat.遊左 未 - Suffering of screw [chaotic world] |
| 6.18 | 4.84 | 6.18 | 5.64 / 5.38 / 4.84 | 0.60x | 0.55x | chordstream | 142 | 171 | 23.4 | 2.69 | 34.0 / 29.5 | 92 / 91 | 77 / 0 / 0 | 49 | 96.38 | SB_YUNE feat. 初音ミク/さ - Rosario -輪廻幻想譚- (EX) |
| 6.19 | 4.87 | 6.19 | 5.66 / 5.40 / 4.87 | 0.60x | 0.60x | chordstream | 159 | 120 | 24.6 | 2.59 | 31.5 / 31.0 | 90 / 88 | 77 / 0 / 0 | 54 |  | えびです - DANCING KIWI [WARK] |
| 6.19 | 4.91 | 6.99 | 6.48 / 6.22 / 5.70 | <0.6x | 0.55x | stream | 185 | 146 | 21.5 | 1.62 | 33.5 / 28.5 | 93 / 83 | 22 / 39 / 5 | 116 | 92.94 | NASA - Chocomint Mille-feuille [Jammed] |
| 6.20 | 4.88 | 6.20 | 5.67 / 5.41 / 4.88 | 0.60x | 0.60x | chordstream | 170* | 136 | 19.5 | 2.46 | 32.5 / 31.5 | 83 / 75 | 36 / 3 / 11 | 35 |  | ZUN(Arranged by kinoco nyokki) - We Are CrazyBackDancerz!!!!! [Dance Evolution] |
| 6.20 | 4.84 | 6.20 | 5.66 / 5.39 / 4.84 | 0.60x | 0.55x | chordstream | 165 | 130 | 23.6 | 2.01 | 34.5 / 31.0 | 98 / 95 | 62 / 19 / 0 | 84 | 92.80 | LisicA - タマモッチ [Snother] |
| 6.21 | 4.86 | 6.21 | 5.67 / 5.40 / 4.86 | 0.60x | 0.55x | chordstream | 155 | 131 | 19.2 | 2.22 | 33.5 / 30.0 | 83 / 74 | 50 / 0 / 0 | 47 |  | xelloscope / obj:Monsta - Apollo [Monsther+] |
| 6.21 | 4.98 | 6.21 | 5.72 / 5.47 / 4.98 | <0.6x | 0.60x | chordstream +tech | 172 | 137 | 15.4 | 2.48 | 32.0 / 27.5 | 76 / 54 | 23 / 1 / 13 | 38 |  | plastic feat.サキト / obj:sarada - ひつぎとふたご [逝] |
| 6.22 | 4.86 | 6.22 | 5.68 / 5.40 / 4.86 | 0.60x | 0.60x | chordstream | 208 | 129 | 20.4 | 2.00 | 32.0 / 30.5 | 85 / 79 | 43 / 13 / 1 | 102 |  | ZUN Remixed by NoKANY - 禁忌と緋色幻想 -The Primary Plasm- [SP ANOTHER] |
| 6.25 | 4.94 | 6.25 | 5.73 / 5.46 / 4.94 | <0.6x | 0.55x | chordstream | 196 | 123 | 20.7 | 2.38 | 33.5 / 31.5 | 89 / 82 | 49 / 2 / 8 | 65 | 92.55 | LiA / obj.swa - 星少女ステラユニオン -叛逆の物語- |
| 6.25 | 5.11 | 6.25 | 5.80 / 5.57 / 5.11 | <0.6x | 0.50x | chordstream | 120 | 132 | 23.0 | 3.04 | 35.5 / 30.5 | 95 / 94 | 5 / 0 / 2 | 39 | 95.06 | -45 / selene. - Total Eclipse of the Sun -Nightmare- |
| 6.25 | 4.96 | 6.25 | 5.73 / 5.48 / 4.96 | <0.6x | 0.55x | chordstream +tech | 160 | 115 | 16.6 | 1.89 | 33.5 / 30.5 | 78 / 72 | 32 / 14 / 0 | 61 |  | Magic Mash Man / New Genuine Magicial Girl / obj:BAECON - AXION [αχιον] |
| 6.26 | 5.05 | 7.06 | 6.58 / 6.34 / 5.85 | <0.6x | 0.55x | stream | 250 | 135 | 17.7 | 1.69 | 33.0 / 27.0 | 83 / 77 | 10 / 39 / 0 | 63 |  | 11.Soccer Team - ドキッ！けふぃーとひ・み・つｖのサッカータイム☆☆ニャホニャホしても、いいんですよ･･･？　～KEFIFAワールドカップ編 We love 汚滝健太郎～ |
| 6.26 | 4.94 | 6.26 | 5.73 / 5.47 / 4.94 | <0.6x | 0.50x | chordstream | 195 | 121 | 22.8 | 1.88 | 36.0 / 31.0 | 90 / 87 | 46 / 19 / 0 | 113 | 95.10 | bbangsami feat.Sugar Reactor / Haping,SMIN/ 差分　赤い人 - kkotipari Hangaduk[HARDEST] |
| 6.27 | 4.96 | 6.27 | 5.75 / 5.49 / 4.97 | <0.6x | 0.60x | chordstream | 134 | 128 | 20.2 | 2.83 | 32.0 / 28.5 | 93 / 87 | 66 / 0 / 0 | 32 |  | 哀愁マニア - the lost dedicated [memory] |
| 6.27 | 4.94 | 6.97 | 6.44 / 6.17 / 5.64 | <0.6x | 0.55x | stream +tech | 90 | 133 | 16.4 | 1.76 | 34.5 / 31.5 | 85 / 81 | 9 / 24 / 6 | 60 |  | w_tre - mom [サレン] |
| 6.27 | 4.92 | 6.27 | 5.73 / 5.46 / 4.92 | <0.6x | 0.60x | chordstream | 188 | 121 | 22.6 | 2.18 | 32.5 / 32.0 | 84 / 81 | 60 / 0 / 0 | 56 | 94.39 | 猫蟹丸 / obj: black train - 7SP:雪の少女-MorningDash!Mix-[EXTREME] |
| 6.27 | 4.97 | 6.27 | 5.75 / 5.49 / 4.96 | <0.6x | 0.50x | chordstream | 172* | 114 | 14.2 | 2.30 | 35.5 / 30.0 | 81 / 78 | 34 / 1 / 7 | 28 |  | parakeet 41 obj:goe - wilis [G2] |
| 6.29 | 4.93 | 6.29 | 5.74 / 5.47 / 4.93 | <0.6x | 0.55x | chordstream | 170 | 110 | 23.2 | 2.35 | 33.5 / 31.5 | 93 / 86 | 46 / 0 / 0 | 66 |  | HOUJIROU / obj:marquee - MOREЯAVES [EX] |
| 6.30 | 4.96 | 6.30 | 5.76 / 5.49 / 4.96 | <0.6x | 0.55x | chordstream | 155* | 115 | 20.5 | 2.53 | 34.5 / 31.0 | 93 / 86 | 37 / 0 / 16 | 46 |  | Sakamiya feat.小宮真央 - Luna Express 2032 [銀河鉄道999] |
| 6.32 | 4.97 | 6.32 | 5.78 / 5.51 / 4.97 | <0.6x | 0.55x | chordstream | 155 | 127 | 26.2 | 2.87 | 33.5 / 32.5 | 98 / 96 | 87 / 0 / 0 | 44 | 96.55 | 源屋feat.ユスラ - Magical Love Words [フィジカル横認識] |
| 6.33 | 4.94 | 6.33 | 5.78 / 5.50 / 4.94 | <0.6x | 0.55x | chordstream | 166 | 112 | 21.7 | 1.93 | 35.0 / 32.0 | 91 / 82 | 41 / 9 / 0 | 91 |  | LUNEの右手と悠里おねぇちゃんの左脚 /差分　赤い人 - どうか私を殺して下さい [INFERNO] |
| 6.34 | 4.94 | 6.34 | 5.78 / 5.50 / 4.94 | 0.60x | 0.60x | chordstream | 175 | 153 | 15.2 | 2.48 | 32.5 / 31.5 | 76 / 67 | 25 / 0 / 3 | 28 |  | tokiwa/obj:dfsty - Abyssal sky of Indicolite [Fallen] |
| 6.36 | 5.12 | 6.76 | 6.26 / 6.02 / 5.52 | <0.6x | 0.55x | jack | 240 | 132 | 17.5 | 2.54 | 33.5 / 32.0 | 82 / 80 | 10 / 2 / 38 | 14 |  | tetorimino - Megalovania HardRockArrange [決意] |
| 6.37 | 5.01 | 6.37 | 5.83 / 5.56 / 5.01 | <0.6x | 0.55x | chordstream +tech | 214 | 127 | 19.8 | 2.12 | 35.0 / 30.0 | 86 / 72 | 34 / 13 / 2 | 62 |  | ccgc - satellite -MOON- |
| 6.37 | 5.00 | 6.37 | 5.82 / 5.55 / 5.00 | <0.6x | 0.55x | chordstream | 170 | 111 | 21.2 | 2.34 | 35.0 / 32.0 | 89 / 83 | 60 / 0 / 0 | 65 | 95.94 | ノクティス・江口・チェラム - ヒメタイプ [LAPITHER] |
| 6.39 | 5.04 | 6.39 | 5.85 / 5.58 / 5.03 | <0.6x | 0.60x | chordstream | 174 | 93 | 24.8 | 2.71 | 32.5 / 30.5 | 96 / 91 | 56 / 0 / 15 | 77 |  | knot / И - cold planet (HOT COCOA) |
| 6.39 | 5.03 | 6.39 | 5.84 / 5.57 / 5.02 | <0.6x | 0.55x | chordstream | 210 | 135 | 17.8 | 2.18 | 35.0 / 32.5 | 87 / 77 | 39 / 5 / 4 | 50 | 94.82 | otoshi.b BGI:はしたかさん - Sparkling☆Sunshine!! [INSANE] |
| 6.40 | 5.05 | 6.40 | 5.86 / 5.59 / 5.06 | <0.6x | 0.50x | chordstream | 142 | 152 | 24.6 | 2.98 | 36.0 / 30.5 | 98 / 97 | 64 / 0 / 9 | 20 |  | xarva / obj:LeaF - Forty-Four[INSANE] |
| 6.42 | 5.07 | 6.42 | 5.88 / 5.61 / 5.07 | <0.6x | 0.55x | chordstream +tech | 155 | 143 | 19.9 | 2.54 | 34.0 / 32.5 | 83 / 73 | 37 / 0 / 9 | 49 | 94.88 | nekomimi_STRaw / obj:七海 - わるいコ -絶望- |
| 6.42 | 5.01 | 6.42 | 5.86 / 5.57 / 5.01 | <0.6x | 0.55x | chordstream | 177 | 110 | 25.9 | 2.65 | 33.5 / 30.5 | 94 / 91 | 70 / 0 / 10 | 66 | 97.38 | Lime / Roaring Flame/さ - Daydreamer [EX] |
| 6.44 | 5.23 | 6.44 | 5.96 / 5.71 / 5.23 | <0.6x | 0.55x | chordstream | 125 | 102 | 20.2 | 2.53 | 34.0 / 28.5 | 82 / 78 | 46 / 0 / 16 | 44 | 94.35 | ZUN RMX By 44teru-k/差分 赤い人 - ハルトマンの妖怪少女～VirusⅤ [INFERNO] |
| 6.44 | 5.13 | 6.44 | 5.92 / 5.65 / 5.13 | <0.6x | 0.55x | chordstream | 155 | 112 | 18.9 | 2.33 | 34.0 / 31.5 | 82 / 75 | 48 / 0 / 0 | 56 |  | Kuwagata - シグナルほっぴんぐ[Yakther] |
| 6.45 | 5.06 | 6.45 | 5.89 / 5.62 / 5.06 | <0.6x | 0.55x | chordstream +tech | 314 | 139 | 19.7 | 2.03 | 35.0 / 31.5 | 84 / 70 | 32 / 17 / 4 | 78 | 92.65 | Sound piercer & Sobrem / obj.siokaze - ロスト：ユートピアと真理と純粋の極彩世界 [Heroic] |
| 6.46 | 5.12 | 6.46 | 5.93 / 5.66 / 5.13 | <0.6x | 0.55x | chordstream | 212 | 137 | 19.4 | 2.20 | 35.0 / 32.0 | 87 / 81 | 27 / 11 / 15 | 53 | 91.43 | litmus* feat. 薛南 - アジサイ -Xe- |
| 6.46 | 5.14 | 6.46 | 5.93 / 5.67 / 5.15 | <0.6x | 0.50x | chordstream | 190 | 122 | 20.9 | 2.21 | 37.5 / 29.0 | 95 / 88 | 58 / 3 / 1 | 72 |  | polysha - Endkraft -END- |
| 6.46 | 5.17 | 6.46 | 5.94 / 5.68 / 5.16 | <0.6x | 0.50x | chordstream | 192 | 110 | 18.8 | 2.41 | 36.0 / 30.5 | 82 / 77 | 40 / 2 / 8 | 42 | 94.53 | wa. vs ETIA. / obj:夢瑠 - Akasagarbha [yumether] |
| 6.50 | 5.14 | 6.50 | 5.96 / 5.69 / 5.15 | <0.6x | 0.50x | chordstream +tech | 189* | 121 | 17.0 | 1.91 | 36.0 / 31.5 | 80 / 69 | 24 / 17 / 2 | 67 |  | Yosk! / И - Modern Times [1936.02.05] |
| 6.51 | 5.18 | 6.51 | 5.98 / 5.71 / 5.18 | <0.6x | 0.50x | chordstream | 143 | 138 | 24.5 | 2.59 | 36.5 / 30.5 | 89 / 87 | 71 / 0 / 0 | 43 |  | DJ TAKUAN 及び 佐倉アヤキ 　及　び obj:BAECON - 織姫 -EX- |
| 6.52 | 5.12 | 6.52 | 5.96 / 5.68 / 5.12 | <0.6x | 0.50x | chordstream | 172 | 112 | 19.4 | 2.14 | 36.0 / 32.5 | 88 / 81 | 45 / 0 / 0 | 60 |  | sinku* / BGI:作者文 - hemorrhoids |
| 6.52 | 5.16 | 6.52 | 5.97 / 5.70 / 5.16 | <0.6x | 0.50x | chordstream +tech | 160 | 178 | 18.1 | 2.11 | 36.0 / 31.5 | 86 / 82 | 50 / 1 / 2 | 46 | 92.59 | 黒皇帝 - Faurie [unmeasured] |
| 6.53 | 5.13 | 6.53 | 5.97 / 5.69 / 5.14 | <0.6x | 0.55x | chordstream | 186 | 134 | 23.3 | 2.62 | 35.0 / 31.5 | 95 / 88 | 51 / 2 / 17 | 64 | 93.93 | kohaxy - DEATH SENTENCE [Eliminator] |
| 6.55 | 5.15 | 6.55 | 5.99 / 5.71 / 5.16 | <0.6x | 0.50x | chordstream | 180 | 111 | 21.4 | 2.40 | 36.0 / 33.5 | 91 / 90 | 60 / 0 / 0 | 55 |  | Music : Lunatic Sounds / BGA : Photonskyto - DataErr0r [EXCEED GEAR -LIGHTNING MODEL-] |
| 6.55 | 5.11 | 6.55 | 5.98 / 5.69 / 5.11 | <0.6x | 0.50x | chordstream | 167 | 117 | 21.7 | 2.61 | 36.0 / 34.0 | 87 / 85 | 57 / 0 / 0 | 40 |  | 陳 正平 - ting ting [belong] |
| 6.56 | 5.12 | 6.56 | 5.99 / 5.70 / 5.12 | <0.6x | 0.55x | chordstream | 161 | 127 | 23.3 | 2.55 | 35.0 / 32.0 | 85 / 82 | 58 / 0 / 0 | 48 |  | 篠螺悠那 feat. 鯛の小骨 / selene. - Imperishable Night 2006 -Heaven- |
| 6.56 | 5.17 | 6.56 | 6.00 / 5.72 / 5.16 | <0.6x | 0.50x | chordstream | 154 | 134 | 21.7 | 2.46 | 36.0 / 33.5 | 91 / 86 | 46 / 1 / 4 | 50 |  | keyc / obj.ejl6 - blue traces [Capture] |
| 6.57 | 5.22 | 6.97 | 6.43 / 6.16 / 5.62 | <0.6x | 0.55x | jack | 205 | 120 | 24.6 | 3.61 | 33.0 / 29.5 | 93 / 87 | 2 / 1 / 70 | 21 | 92.32 | Kuwagata - Charlotte, -To The Future- |
| 6.57 | 5.14 | 6.57 | 6.00 / 5.71 / 5.14 | <0.6x | 0.50x | chordstream | 167 | 109 | 28.0 | 2.51 | 36.5 / 33.0 | 99 / 98 | 88 / 0 / 0 | 54 |  | L-Mys / M.H - Lucifuge Rofocale [EX+] |
| 6.58 | 5.15 | 6.58 | 6.01 / 5.72 / 5.15 | <0.6x | 0.50x | chordstream | 182 | 118 | 18.8 | 2.16 | 37.0 / 34.0 | 69 / 65 | 33 / 0 / 0 | 36 |  | syatten remixed celas / reku/差分　赤い人 - Bird Sprite -Awakening of Light-[HARDEST] |
| 6.60 | 5.19 | 7.00 | 6.44 / 6.16 / 5.59 | <0.6x | 0.55x | jack | 182 | 128 | 22.7 | 3.11 | 35.0 / 34.0 | 94 / 93 | 14 / 0 / 48 | 30 |  | でぱみぃ - なんかたのしいことないかな -Hopeless- |
| 6.60 | 5.25 | 6.60 | 6.06 / 5.79 / 5.25 | <0.6x | 0.50x | chordstream | 200 | 148 | 16.0 | 1.87 | 36.5 / 30.5 | 80 / 76 | 24 / 15 / 6 | 56 |  | ZUN remixed by LeaF / obj:けろささ - Wizdomiot[Kerother] |
| 6.63 | 5.22 | 6.63 | 6.07 / 5.79 / 5.23 | <0.6x | 0.50x | chordstream | 178 | 132 | 22.8 | 2.33 | 35.5 / 31.0 | 89 / 86 | 61 / 1 / 0 | 67 | 96.81 | Lime - Aurora [Shine] |
| 6.63 | 5.20 | 6.63 | 6.06 / 5.77 / 5.20 | <0.6x | 0.50x | chordstream | 185 | 148 | 19.5 | 2.14 | 37.5 / 33.0 | 83 / 81 | 52 / 1 / 0 | 44 |  | くっちー Movie:HEART CREATE obj_jakko - 秩序の秋桜 [OVERHEAT] |
| 6.65 | 5.21 | 6.65 | 6.07 / 5.78 / 5.20 | <0.6x | 0.50x | chordstream | 155 | 157 | 27.0 | 2.67 | 37.5 / 33.0 | 98 / 95 | 78 / 0 / 0 | 54 | 94.43 | - 4 5 /  s e l e n e . - A D D i c T i O N 4 5 0 0 0 0 0 -L u N A- |
| 6.66 | 5.25 | 6.66 | 6.10 / 5.82 / 5.25 | <0.6x | 0.45x | chordstream | 180 | 139 | 17.1 | 2.13 | 39.5 / 33.0 | 72 / 66 | 36 / 1 / 2 | 53 |  | 鹿目まどか /差分　赤い人 - 円環の理 [ＱＢTHER] |
| 6.67 | 5.25 | 7.37 | 6.80 / 6.52 / 5.96 | <0.6x | 0.50x | stream +tech | 185 | 127 | 16.6 | 1.49 | 37.5 / 32.5 | 79 / 66 | 18 / 33 / 0 | 84 |  | Jun Kuroda - Terpsichore [Li] |
| 6.70 | 5.33 | 6.70 | 6.15 / 5.88 / 5.33 | <0.6x | 0.50x | chordstream +tech | 186 | 135 | 17.5 | 2.04 | 38.0 / 32.5 | 73 / 66 | 18 / 13 / 4 | 54 | 96.08 | sound piercer obj:goe - Castorpollux [G2] |
| 6.74 | 5.24 | 6.74 | 6.14 / 5.84 / 5.24 | <0.6x | 0.50x | chordstream | 190 | 101 | 18.5 | 2.22 | 35.5 / 34.0 | 82 / 74 | 38 / 2 / 1 | 55 | 92.45 | Yu^ta feat. みずにんじん - Sigmoid [Analytic] |
| 6.75 | 5.34 | 6.75 | 6.19 / 5.91 / 5.35 | <0.6x | 0.50x | chordstream | 200 | 143 | 19.2 | 2.30 | 36.5 / 32.5 | 83 / 73 | 22 / 7 / 17 | 56 | 96.36 | 翡乃イスカ / A - Cosmogazer[2844.10.10] |
| 6.79 | 5.42 | 6.79 | 6.24 / 5.97 / 5.42 | <0.6x | 0.50x | chordstream +tech | 212 | 129 | 16.0 | 2.25 | 38.5 / 32.5 | 78 / 72 | 5 / 0 / 2 | 49 |  | MALVA. - Strahlzwerg[AromaMateria] |
| 6.81 | 5.34 | 6.81 | 6.22 / 5.93 / 5.35 | <0.6x | 0.50x | chordstream | 175 | 124 | 16.5 | 2.40 | 36.0 / 32.5 | 82 / 79 | 36 / 0 / 0 | 35 |  | BMS: Nego_tiator / Movie: Fiz - 夢/あるいは在りし日の ［usual days'］ |
| 6.83 | 5.37 | 6.83 | 6.25 / 5.96 / 5.38 | <0.6x | 0.50x | chordstream | 186 | 126 | 21.4 | 2.98 | 37.5 / 34.0 | 86 / 82 | 4 / 0 / 3 | 43 | 95.13 | イヴ / obj:夢瑠 - 絵空事の世界と私 -aletheia- |
| 6.83 | 5.47 | 6.83 | 6.29 / 6.02 / 5.48 | <0.6x | 0.45x | chordstream +tech | 304 | 119 | 19.7 | 2.14 | 39.5 / 32.0 | 89 / 84 | 33 / 13 / 11 | 63 |  | hugepulse obj.qfeileadh - クォークの海を泳いで [SP NEUTRINO] |
| 6.83 | 5.48 | 7.23 | 6.69 / 6.42 / 5.88 | <0.6x | 0.50x | jack +tech | 105 | 133 | 24.4 | 4.84 | 38.5 / 31.5 | 98 / 96 | 0 / 0 / 76 | 9 | 97.43 | Kanata.S feat.Salita - 片翼のライカ -BMS Remaster- [超越者] |
| 6.85 | 5.38 | 6.85 | 6.26 / 5.97 / 5.38 | <0.6x | 0.50x | chordstream | 90 | 117 | 17.6 | 2.30 | 38.0 / 36.5 | 88 / 77 | 34 / 0 / 0 | 49 |  | 雑味蔵 / obj. mawie - format0 [0x82D] |
| 6.86 | 5.36 | 6.86 | 6.26 / 5.96 / 5.36 | <0.6x | 0.50x | chordstream | 172 | 130 | 21.1 | 2.70 | 37.5 / 34.5 | 92 / 90 | 61 / 0 / 0 | 42 |  | wint - Red-rize "B172 mix" // 7keys GOD |
| 6.86 | 5.45 | 6.86 | 6.29 / 6.01 / 5.44 | <0.6x | 0.50x | chordstream +tech | 185 | 122 | 17.9 | 2.16 | 38.5 / 32.0 | 83 / 75 | 31 / 9 / 8 | 48 |  | daisan/さ - -+　-EX- |
| 6.90 | 5.43 | 6.90 | 6.31 / 6.02 / 5.43 | <0.6x | 0.50x | chordstream | 184 | 146 | 17.2 | 2.36 | 38.0 / 34.5 | 89 / 83 | 31 / 0 / 4 | 37 |  | 8284 / BGA: FleetingLovely /obj:BAECON - Orbital Period[INFINITY] |
| 6.91 | 5.42 | 6.91 | 6.32 / 6.02 / 5.43 | <0.6x | 0.50x | chordstream | 180 | 97 | 22.4 | 2.34 | 39.0 / 35.5 | 91 / 86 | 60 / 1 / 0 | 51 |  | Yu^ta / obj:Azel - My Little Sweet Kitty [Append+] |
| 7.03 | 5.55 | 7.03 | 6.44 / 6.14 / 5.55 | <0.6x | 0.45x | chordstream | 150 | 140 | 23.0 | 2.83 | 41.0 / 32.0 | 92 / 90 | 63 / 0 / 11 | 45 | 95.09 | HOLY SAMBA MASTER 佐藤 -SATOH- - ホーリーサンバランド -Training7- |

<!-- END:FULL -->
