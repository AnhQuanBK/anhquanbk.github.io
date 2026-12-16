# 10: The Sea of Stars collection (Stella st0–st4), chart analysis with rates

**[local]** Measured on 2026-12-11 from the player's own files: `F:\osu!\collection.db` (collection `3|  The Sea of Stars`), the `.osu` charts in `Songs/`, `osu!.db` (SR at NoMod, HT and DT) and `scores.db`. The collection lists 757 charts. 756 are analysed here: Stella st0–st4 converts, plus one sl12. The missing one is a rate copy whose file isn't on disk: Dandelion Sparkle!! st3 0.9x. None has more than 10% LNs. Same method and rate columns as [09-orbital-space-charts.md](09-orbital-space-charts.md).

- **Every metric, one row per chart:** [research_notes/sea-of-stars-charts.csv](research_notes/sea-of-stars-charts.csv).
- **Refresh**, from `.claude/tools/`:
  1. `python -I collscan.py "F:/osu!" "Sea of Stars" ../research/research_notes/sea-of-stars-charts.csv`
  2. `python -I colldoc.py ../research/research_notes/sea-of-stars-charts.csv ../research/10-sea-of-stars-charts.md --rates --C 4.1`

  Step 2 rewrites only the tables between the `BEGIN`/`END` markers; re-check the prose numbers by hand. Pass the current C with `--C`.

## How to read the tables

- The base columns are explained in [08-stratosphere-charts.md](08-stratosphere-charts.md#how-to-read-the-tables).
- The rate columns (HT SR, eSR at 0.9 / 0.85 / 0.75x, Rate → C, Wall rate, Peak / p90) and the notes on using rates are explained in [09-orbital-space-charts.md](09-orbital-space-charts.md#how-to-read-the-tables).
- In short: SR at a rate is a straight line between the HT and NoMod ratings (checked: mean error 0.014★). HT is the only rate built into osu!; others need rate-edited copies.
- At these SRs, each 0.05x slower lowers eSR by about 0.30 (median).
- **31 charts here are already rate-edited copies** (e.g. Materialize Anything [Grand Fissure] 0.85x). Their SR is the copy's own, so their eSR-at-rate columns compound the two rates.

## 1. The collection by level

<!-- BEGIN:STATS -->
| Level | Charts | Never played | Median SR | Median eSR | Type mix (CS / stream / jack) | Tech flag | Median peak | Notes ≥16 nps | Played, median best NoMod |
|---|---|---|---|---|---|---|---|---|---|
| sl12 | 1 | 0 | 6.42 | 6.42 | 1 / 0 / 0 | 1 | 34.0 | 83% | 1, 94.88% |
| st0 | 120 | 44 | 6.63 | 6.72 | 92 / 13 / 15 | 17 | 36.0 | 88% | 74, 93.71% |
| st1 | 167 | 59 | 6.74 | 6.79 | 138 / 14 / 15 | 22 | 36.5 | 90% | 105, 92.91% |
| st2 | 154 | 102 | 7.01 | 7.04 | 121 / 11 / 22 | 25 | 37.5 | 90% | 49, 91.27% |
| st3 | 170 | 132 | 7.22 | 7.29 | 135 / 12 / 23 | 22 | 39.5 | 92% | 32, 89.47% |
| st4 | 144 | 128 | 7.38 | 7.49 | 102 / 15 / 27 | 26 | 40.0 | 92% | 11, 89.09% |
| **All** | 756 | 465 | 6.97 | 7.04 | 589 / 65 / 102 | 113 | 38.0 | 91% | 272, 92.57% |
<!-- END:STATS -->

- **This is the densest collection:** the median peak is 36–40 notes/s, and about 90% of notes sit in ≥16 notes/s windows. The median wall rate is 0.50x and the highest is 0.70x, so no chart becomes a 16–19 notes/s speed drill even at HT. Use Stratosphere for speed.
- **It is the jack collection.** 102 charts are jack-led, and **152 spend ≥20% of their time in jack/chordjack bars** (102 never played). Their eSR quartiles are 6.95 / 7.39 / 7.89, which is high.
- **The pre-break record shows the push zone:** median best 93.7% at st0, 91.3% at st2 and 89.1–89.5% at st3–st4. 272 charts have a NoMod pass; 465 were never played.
- **No post-break plays yet** (Section 2).

## 2. Post-break plays

<!-- BEGIN:POST -->
No NoMod pass since the return yet.
<!-- END:POST -->

## 3. When this collection becomes usable

Never-played charts without BPM changes (395), counted by how many land in the consolidation band (eSR C−0.3 to C) at each rate:

| C | 1.0x | 0.95x | 0.9x | 0.85x | 0.8x | 0.75x (HT) |
|---|---|---|---|---|---|---|
| **4.1 (now)** | 0 | 0 | 0 | 0 | 0 | 0 |
| 4.5 | 0 | 0 | 0 | 0 | 0 | 1 |
| 5.0 | 0 | 0 | 1 | 1 | 4 | 15 |
| 5.5 | 1 | 1 | 4 | 10 | 49 | 92 |
| 5.9 (pre-break) | 1 | 7 | 24 | 62 | 104 | 102 |

- **At the current C (≈4.1), not one chart reaches consolidation, even at HT.** Push material is limited to HT: **77 never-played charts land in the push band (eSR 4.9–5.3) at 0.75x**, 4 at 0.85x and 1 at 0.9x.
- **It becomes consolidation material at C ≈ 5.5 with 0.75–0.8x**, and at the pre-break level (5.9) with 0.8–0.9x. That is the point where its jack charts become the main jack supply.
- **Jack now:** 13 jack charts land in the push band at HT and 4 at 0.8x. They are possible Day A knock targets, but [Orbital Space](09-orbital-space-charts.md) has more jack charts at a gentler rate (16 at HT, 7 at 0.85x). For jack consolidation at the current level, keep using the Jack dan practice pack and the `7k Jack Maps` sets.

## 4. Practice-role lists (C = 4.1)

Never-played charts unless a list says otherwise, and no charts with BPM changes. At C = 4.1 the first list (consolidation at HT) is empty. Read the rate for any band off the eSR-at-rate column, and use the lists below as the later supply.

<!-- BEGIN:ROLES -->
### Consolidation at HT (0.75x, built into osu!): never played, eSR at 0.75x 3.8–4.1

No rate tool needed. Sorted by type, then eSR at 0.75x.

| SR | HT SR | eSR | eSR at 0.9 / 0.85 / 0.75x | Rate → C | Wall rate | Type | BPM | Len s | nps | Chord | Peak / p90 | ≥16 / ≥19 % | CS / S / JK % | Thumb/min | Best / now | Chart |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|


### Push at 1.0x: never played, eSR 4.9–5.3

The plan's push band (C+0.8 to C+1.2) without a rate. The 8 lowest-eSR charts of each type.

| SR | HT SR | eSR | eSR at 0.9 / 0.85 / 0.75x | Rate → C | Wall rate | Type | BPM | Len s | nps | Chord | Peak / p90 | ≥16 / ≥19 % | CS / S / JK % | Thumb/min | Best / now | Chart |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|


### Jack: jack-led, or ≥20% of the time in jack/chordjack bars

Played charts included. Sorted by eSR, lowest first. Read the rate off the eSR-at-rate column for the band you need.

| SR | HT SR | eSR | eSR at 0.9 / 0.85 / 0.75x | Rate → C | Wall rate | Type | BPM | Len s | nps | Chord | Peak / p90 | ≥16 / ≥19 % | CS / S / JK % | Thumb/min | Best / now | Chart |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 6.16 | 4.86 | 6.16 | 5.64 / 5.38 / 4.86 | 0.60x | 0.55x | chordstream | 137 | 140 | 23.3 | 2.55 | 33.0 / 31.0 | 94 / 92 | 55 / 0 / 20 | 30 |  | Nami Haven - Save the Water [Refrain From Swilling Water] |
| 6.26 | 5.01 | 6.26 | 5.76 / 5.50 / 5.00 | <0.6x | 0.60x | chordstream | 135 | 129 | 25.1 | 3.45 | 32.5 / 30.0 | 99 / 94 | 48 / 0 / 34 | 34 |  | SHK/さ - Reality [EX] |
| 6.34 | 5.03 | 6.34 | 5.81 / 5.55 / 5.02 | <0.6x | 0.55x | chordstream | 144 | 137 | 17.8 | 2.31 | 33.0 / 28.5 | 91 / 78 | 32 / 0 / 29 | 49 |  | Junk / obj:KCOOL - The Formula [連打の原理] |
| 6.34 | 5.03 | 6.34 | 5.82 / 5.55 / 5.03 | <0.6x | 0.60x | chordstream | 130 | 146 | 20.8 | 2.84 | 32.5 / 30.0 | 94 / 92 | 40 / 0 / 23 | 28 |  | ridis /obj. laner - Rigel [mayones] |
| 5.96 | 4.73 | 6.36 | 5.87 / 5.62 / 5.13 | <0.6x | 0.60x | jack | 120 | 82 | 21.7 | 3.49 | 31.5 / 30.5 | 90 / 88 | 0 / 0 / 77 | 18 | 95.12 | morigasigeru - 情熱の大阪 |
| 5.99 | 4.79 | 6.39 | 5.91 / 5.67 / 5.19 | <0.6x | 0.60x | jack | 120 | 130 | 19.0 | 2.91 | 32.0 / 30.0 | 83 / 80 | 5 / 0 / 53 | 24 | 93.51 | music:litmus* / bms: :Poin7less - Flashdance [Hexagon] |
| 6.48 | 5.27 | 6.48 | 5.99 / 5.75 / 5.27 | <0.6x | 0.50x | chordstream | 160 | 123 | 21.4 | 2.40 | 38.0 / 29.0 | 91 / 88 | 44 / 5 / 24 | 53 |  | Abel & Kamisys - Kafka [Epikos] |
| 6.51 | 5.16 | 6.51 | 5.97 / 5.70 / 5.16 | <0.6x | 0.55x | chordstream | 122 | 133 | 26.1 | 3.34 | 35.0 / 32.5 | 98 / 98 | 56 / 0 / 33 | 29 |  | ridis(Rai) / obj. laner - Dilapidated city [おにぎり] |
| 6.51 | 5.19 | 6.51 | 5.98 / 5.72 / 5.19 | <0.6x | 0.60x | chordstream | 117 | 153 | 21.3 | 3.19 | 32.0 / 29.0 | 92 / 89 | 42 / 0 / 23 | 31 |  | otoshi.b × みゅい × はしたかさん × BAECON - Cong＊Chu＊Jelly [mint flavor] |
| 6.56 | 5.29 | 6.56 | 6.06 / 5.80 / 5.30 | <0.6x | 0.50x | chordstream | 149 | 119 | 20.5 | 2.39 | 36.0 / 30.5 | 87 / 72 | 28 / 7 / 22 | 47 |  | Y.W / A - ふゆいろ ドリーマー [凍る夢] |
| 6.58 | 5.24 | 6.58 | 6.05 / 5.78 / 5.24 | <0.6x | 0.55x | chordstream | 252 | 110 | 17.9 | 2.23 | 35.0 / 31.0 | 88 / 75 | 30 / 6 / 26 | 48 |  | 38k/obj：双六 - Blizzard[Fierce] |
| 6.59 | 5.23 | 6.59 | 6.04 / 5.77 / 5.23 | <0.6x | 0.50x | chordstream | 120 | 116 | 20.5 | 3.16 | 36.5 / 34.0 | 95 / 94 | 39 / 0 / 26 | 23 | 92.73 | Naukorin - Luv of Magical Synth [サテラ×ステラ] |
| 6.60 | 5.18 | 6.60 | 6.03 / 5.75 / 5.18 | <0.6x | 0.55x | chordstream | 288 | 133 | 25.7 | 2.87 | 33.0 / 31.5 | 95 / 91 | 41 / 0 / 30 | 56 |  | mommy / REИ - La Fontaine [7key,Allegro] |
| 6.22 | 4.95 | 6.62 | 6.11 / 5.86 / 5.35 | <0.6x | 0.60x | jack | 145 | 155 | 17.9 | 2.19 | 31.0 / 29.5 | 79 / 75 | 12 / 0 / 33 | 31 |  | ohon - The Grinder [God] |
| 6.29 | 4.99 | 6.69 | 6.17 / 5.91 / 5.39 | <0.6x | 0.55x | jack | 150 | 106 | 19.7 | 2.17 | 34.0 / 31.0 | 86 / 81 | 19 / 10 / 21 | 46 |  | nmk feat.橘花音/obj.もにもに - 私のヒトミ [miracle] |
| 6.70 | 5.27 | 6.70 | 6.13 / 5.84 / 5.27 | <0.6x | 0.50x | chordstream | 172 | 139 | 22.3 | 2.92 | 36.5 / 31.0 | 90 / 85 | 39 / 0 / 23 | 41 | 96.46 | HEXAHEDRA / obj morio - KRAKEN -Poseidon- |
| 6.32 | 5.07 | 6.72 | 6.22 / 5.97 / 5.47 | <0.6x | 0.60x | jack | 200 | 134 | 17.6 | 3.01 | 31.5 / 27.5 | 83 / 73 | 18 / 1 / 40 | 12 | 98.63 | uma obj:kinoko - Angel Wing [LEGEND] |
| 6.36 | 5.08 | 6.76 | 6.25 / 5.99 / 5.48 | <0.6x | 0.55x | jack | 128 | 120 | 19.8 | 2.69 | 34.0 / 30.5 | 87 / 80 | 26 / 2 / 27 | 39 |  | XD / LuvTek - Highly Responsive to Penor Stimulation [魔界入門] |
| 6.76 | 5.40 | 6.76 | 6.21 / 5.94 / 5.39 | <0.6x | 0.50x | chordstream | 150 | 108 | 19.7 | 2.62 | 39.0 / 31.0 | 88 / 81 | 25 / 1 / 24 | 37 |  | 竜。 feat.結月ゆかり obj:音ゲーマーゆかり - あのね、涙は。[凛] |
| 6.76 | 5.33 | 6.76 | 6.19 / 5.90 / 5.33 | <0.6x | 0.55x | chordstream | 146 | 131 | 20.7 | 2.61 | 34.5 / 31.0 | 88 / 86 | 33 / 0 / 28 | 57 |  | DJ Eye - SEKIDO [Catastrophe] |
| 6.38 | 5.08 | 6.78 | 6.26 / 6.00 / 5.48 | <0.6x | 0.60x | jack | 130 | 120 | 20.6 | 2.91 | 32.5 / 30.0 | 84 / 80 | 3 / 0 / 54 | 26 | 91.93 | music:litmus* / bms: :Poin7less - Flashdance [Hexagon] |
| 6.79 | 5.34 | 6.79 | 6.21 / 5.92 / 5.34 | <0.6x | 0.55x | chordstream | 178 | 132 | 26.9 | 2.76 | 34.0 / 32.5 | 94 / 92 | 49 / 0 / 20 | 50 | 91.29 | 薄荷堂 龍 - 薄雲 [六角形的] |
| 6.42 | 5.13 | 6.82 | 6.30 / 6.04 / 5.53 | <0.6x | 0.50x | jack | 150 | 140 | 21.0 | 2.48 | 35.5 / 31.0 | 87 / 84 | 26 / 1 / 34 | 39 |  | Lycoris vs. Pied d\'Alouette / obj:speiegelbeeld - Kaleidoscope [FLOURESCENT] |
| 6.85 | 5.44 | 6.85 | 6.29 / 6.00 / 5.44 | <0.6x | 0.50x | chordstream | 172 | 168 | 24.9 | 3.03 | 38.5 / 31.5 | 98 / 94 | 41 / 0 / 30 | 39 | 96.94 | H2SO4/DiodeP/Polymath9 feat. Mo - C.T.C. [c.t.c.] |
| 6.45 | 5.25 | 6.85 | 6.37 / 6.13 / 5.65 | <0.6x | 0.60x | jack | 220 | 139 | 18.6 | 3.28 | 31.5 / 26.5 | 85 / 62 | 4 / 0 / 56 | 20 | 94.94 | Nurm - Lonely Hina |
| 6.45 | 5.18 | 6.85 | 6.34 / 6.09 / 5.58 | <0.6x | 0.55x | jack +tech | 155 | 133 | 23.4 | 3.10 | 34.5 / 31.0 | 94 / 90 | 11 / 0 / 70 | 36 |  | ueotan / obj:KOOPA - Mario Paint (Time Regression Mix for BMS) [MANIAC] |
| 6.46 | 5.09 | 6.86 | 6.31 / 6.03 / 5.48 | <0.6x | 0.55x | jack | 160 | 156 | 19.4 | 3.13 | 34.0 / 32.0 | 91 / 83 | 28 / 0 / 31 | 22 | 97.40 | みーに feat. 初音ミク - Edge of bravery[Persist in Devastation] |
| 6.48 | 5.17 | 6.88 | 6.36 / 6.09 / 5.57 | <0.6x | 0.50x | jack | 230 | 152 | 18.1 | 2.93 | 35.5 / 28.0 | 83 / 79 | 24 / 2 / 30 | 27 | 93.77 | しーけー - アトロポスと最果の探求者 -Despair & Hope- |
| 6.88 | 5.45 | 6.88 | 6.31 / 6.02 / 5.44 | <0.6x | 0.50x | chordstream +tech | 170 | 117 | 18.3 | 2.39 | 39.0 / 33.5 | 86 / 80 | 25 / 9 / 22 | 62 | 91.75 | ETIA. feat. Jenga - On And On!! [Initiator] |
| 6.50 | 5.21 | 6.90 | 6.39 / 6.13 / 5.62 | <0.6x | 0.55x | jack | 131 | 117 | 22.8 | 4.37 | 34.0 / 29.0 | 95 / 93 | 0 / 0 / 85 | 9 | 93.23 | sweet smeller / obj:ランダ - サクライロフワリ(puncture) |
| 6.93 | 5.57 | 6.93 | 6.38 / 6.11 / 5.57 | <0.6x | 0.45x | chordstream | 200 | 139 | 22.8 | 2.17 | 41.5 / 32.0 | 89 / 85 | 30 / 10 / 22 | 60 | 94.38 | kei_iwata - フロンティア↑↑エクスプローラー [GALAXY] |
| 6.55 | 5.18 | 6.95 | 6.40 / 6.12 / 5.57 | <0.6x | 0.55x | jack | 140 | 112 | 19.8 | 2.38 | 34.5 / 32.0 | 89 / 87 | 15 / 9 / 27 | 40 |  | qfeileadh - スピカ [Supernova] |
| 6.95 | 5.64 | 6.95 | 6.42 / 6.16 / 5.64 | <0.6x | 0.50x | chordstream | 274 | 133 | 19.9 | 2.35 | 38.5 / 30.5 | 89 / 80 | 27 / 7 / 24 | 57 |  | sound piercer feat.Ritsu / Limite - 愛と煩悩と輪廻と常識の極彩世界 [地力向上についての同時押しと縦連の極彩世界] |
| 6.96 | 5.47 | 6.96 | 6.36 / 6.06 / 5.46 | <0.6x | 0.50x | chordstream | 180 | 141 | 22.3 | 2.51 | 38.0 / 36.0 | 87 / 80 | 24 / 2 / 22 | 48 | 93.82 | er - いじわるプリンセス [どたばた] |
| 6.56 | 5.25 | 6.96 | 6.44 / 6.18 / 5.66 | <0.6x | 0.50x | jack +tech | 100 | 142 | 19.1 | 3.35 | 36.0 / 30.0 | 94 / 92 | 14 / 0 / 49 | 28 |  | Kyuzo Sameura feat. a-m - Don't Make Me One -To The Future- |
| 6.58 | 5.23 | 6.98 | 6.44 / 6.17 / 5.63 | <0.6x | 0.55x | jack | 158 | 125 | 18.7 | 2.34 | 33.5 / 30.0 | 85 / 81 | 22 / 3 / 28 | 38 |  | Venstant - Pesante Killer[DEATH] |
| 7.00 | 5.57 | 7.00 | 6.43 / 6.14 / 5.57 | <0.6x | 0.50x | chordstream | 134 | 125 | 22.1 | 2.82 | 36.5 / 31.0 | 93 / 84 | 30 / 0 / 21 | 36 |  | yassu / 小宮真央 - Midnight Driving |
| 7.03 | 5.54 | 7.03 | 6.44 / 6.14 / 5.54 | <0.6x | 0.50x | chordstream | 167 | 135 | 26.9 | 3.16 | 38.5 / 34.0 | 97 / 94 | 43 / 0 / 32 | 53 |  | BMS：Ｆ／Ａ１８　MIDI：た人　/ さ - 神さびた古戦場　～ Suwa Foughten Field　(HYPER) [[st_0]] |
| 6.66 | 5.31 | 7.06 | 6.52 / 6.25 / 5.71 | <0.6x | 0.50x | jack | 152 | 126 | 21.7 | 3.40 | 35.5 / 30.0 | 97 / 96 | 20 / 0 / 49 | 17 | 92.50 | maki / obj.hplaner - stairway to the universe [laner] |
| 7.07 | 5.57 | 7.07 | 6.47 / 6.17 / 5.58 | <0.6x | 0.50x | chordstream | 190 | 151 | 21.0 | 2.34 | 37.5 / 35.0 | 84 / 81 | 27 / 0 / 23 | 55 |  | KA-KU feat.春歌ナナ / obj.fuko - ハートマークとエンドロール [Finale] |

93 more match; filter the CSV.

### Speed: never played, stream-led

Sorted by peak, lowest first. At the wall rate the densest moment drops to ≤19.5 notes/s, so the chart becomes a drill on the 16–19 wall (check that its p90 × rate is still ≥ ~15).

| SR | HT SR | eSR | eSR at 0.9 / 0.85 / 0.75x | Rate → C | Wall rate | Type | BPM | Len s | nps | Chord | Peak / p90 | ≥16 / ≥19 % | CS / S / JK % | Thumb/min | Best / now | Chart |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5.12 | 4.05 | 5.42 | 4.99 / 4.77 / 4.34 | 0.65x | 0.70x | stream | 166 | 140 | 15.4 | 1.64 | 27.5 / 25.5 | 84 / 71 | 7 / 32 / 12 | 72 |  | 甘党マニア - antilife |
| 5.76 | 4.55 | 6.06 | 5.57 / 5.33 / 4.84 | <0.6x | 0.60x | stream | 162 | 203 | 17.0 | 1.59 | 31.0 / 27.0 | 80 / 65 | 8 / 31 / 5 | 100 |  | zun / yuyuko - 感情の摩天楼 ～ Cosmic Mind [PHANTASM] [[st_1]] |
| 6.04 | 4.67 | 6.34 | 5.79 / 5.51 / 4.96 | <0.6x | 0.60x | stream | 155 | 85 | 24.0 | 1.00 | 32.5 / 31.5 | 98 / 94 | 0 / 74 / 0 | 205 |  | ueotan - Mario Paint (Time Regression Mix for BMS) [D-ANOTHER] |
| 5.99 | 4.70 | 6.29 | 5.77 / 5.51 / 5.00 | <0.6x | 0.55x | stream +tech | 153 | 112 | 18.5 | 1.33 | 33.0 / 29.5 | 79 / 69 | 0 / 49 / 0 | 131 |  | Queen P.A.L. / Lintevia - JULIAN "for B.O.F. 2009" [[st_2]] |
| 6.45 | 5.12 | 6.75 | 6.22 / 5.96 / 5.42 | <0.6x | 0.55x | stream +tech | 194 | 126 | 21.1 | 2.04 | 33.5 / 29.0 | 94 / 91 | 27 / 29 / 3 | 78 |  | Caerula - ブラーブルー [Etude] |
| 6.23 | 4.94 | 6.93 | 6.41 / 6.15 / 5.64 | <0.6x | 0.55x | stream +tech | 130 | 149 | 16.7 | 1.72 | 33.5 / 30.0 | 89 / 72 | 19 / 19 / 0 | 52 |  | qfeileadh - whither [Nemesis] |
| 6.60 | 5.17 | 6.90 | 6.33 / 6.04 / 5.47 | <0.6x | 0.55x | stream | 142 | 149 | 21.0 | 1.55 | 34.0 / 32.0 | 90 / 88 | 0 / 58 / 0 | 132 |  | 2X - TENTEN |
| 6.37 | 5.08 | 6.67 | 6.15 / 5.90 / 5.38 | <0.6x | 0.55x | stream +tech | 160 | 149 | 17.1 | 2.12 | 34.5 / 31.5 | 83 / 77 | 16 / 18 / 12 | 56 |  | ああああ / A - carnation [for expert] |
| 6.52 | 5.27 | 6.82 | 6.32 / 6.07 / 5.57 | <0.6x | 0.55x | stream +tech | 153 | 154 | 16.8 | 1.68 | 34.5 / 31.0 | 86 / 75 | 15 / 21 / 1 | 64 |  | 45Is-m - G e n g a o z o -Screen music- -SP MANIAQ- |
| 6.67 | 5.26 | 7.37 | 6.80 / 6.52 / 5.95 | <0.6x | 0.55x | stream +tech | 145 | 149 | 22.3 | 1.65 | 34.5 / 32.0 | 90 / 85 | 9 / 48 / 0 | 107 |  | Nakaiankow - Smudge |
| 6.48 | 5.12 | 6.78 | 6.23 / 5.96 / 5.41 | <0.6x | 0.55x | stream | 230 | 130 | 19.4 | 2.13 | 35.0 / 30.0 | 81 / 79 | 25 / 25 / 0 | 82 |  | saaa / obj:スノート - INSANER [Snother] |
| 6.58 | 5.17 | 6.88 | 6.32 / 6.03 / 5.47 | <0.6x | 0.55x | stream | 260 | 138 | 22.7 | 1.97 | 35.0 / 32.5 | 90 / 88 | 23 / 37 / 1 | 69 |  | TamaDo  / obj : LindBlum - Triumphal Return -Xe- |
| 6.62 | 5.19 | 6.92 | 6.35 / 6.06 / 5.49 | <0.6x | 0.50x | stream | 256 | 120 | 20.5 | 1.65 | 35.5 / 33.0 | 92 / 86 | 12 / 36 / 7 | 96 |  | kanone(BGI:TAKA.S) - Apocalypse Nemesis -Meteor Noise- [Disaster] |
| 6.50 | 5.11 | 6.80 | 6.24 / 5.96 / 5.40 | <0.6x | 0.50x | stream +tech | 190 | 132 | 21.5 | 1.62 | 35.5 / 32.5 | 90 / 87 | 27 / 28 / 3 | 105 |  | かむちゃうらる / qtp13 - Crazy Watermelon [HyperSuika] [[st_4]] |
| 6.42 | 5.12 | 6.72 | 6.20 / 5.94 / 5.41 | <0.6x | 0.50x | stream | 150 | 87 | 18.5 | 1.52 | 36.0 / 32.0 | 84 / 76 | 29 / 38 / 2 | 111 |  | Nankumo / BGA：Cube3 / obj：LeaF - DRAGONLADY (DRAGONDERAY) |
| 6.49 | 5.16 | 6.79 | 6.26 / 5.99 / 5.46 | <0.6x | 0.50x | stream +tech | 175 | 153 | 15.7 | 1.45 | 36.0 / 30.0 | 74 / 62 | 4 / 31 / 1 | 78 |  | Shinji Hirano / obj:Rian - OR [issue] [Insane] |
| 6.53 | 5.13 | 6.83 | 6.27 / 5.99 / 5.43 | <0.6x | 0.50x | stream | 203 | 124 | 22.7 | 1.67 | 36.5 / 31.0 | 88 / 84 | 25 / 33 / 5 | 116 |  | さかみりと - 八大地獄邪魂転生狂葬散火歌 [HARDEST] |
| 6.77 | 5.32 | 7.07 | 6.49 / 6.20 / 5.62 | <0.6x | 0.50x | stream | 167 | 121 | 24.1 | 1.48 | 36.5 / 34.0 | 91 / 85 | 1 / 47 / 11 | 125 |  | Yu^ta - Planisphere [Hexagon] |
| 6.81 | 5.33 | 7.11 | 6.52 / 6.22 / 5.63 | <0.6x | 0.50x | stream | 185 | 135 | 24.4 | 1.63 | 36.5 / 34.0 | 97 / 95 | 34 / 39 / 0 | 118 |  | 養土卵 光 / 浜 柔好 / air / SHARLES. - electric butterfly/side:A |
| 6.71 | 5.27 | 7.01 | 6.43 / 6.14 / 5.56 | <0.6x | 0.50x | stream | 145 | 113 | 27.0 | 1.43 | 36.5 / 33.5 | 98 / 97 | 0 / 72 / 0 | 202 |  | -45/わなな・BANI / obj:発汗BMS - Empress of Raizze [フルマラソン] |
| 6.75 | 5.34 | 7.05 | 6.49 / 6.21 / 5.64 | <0.6x | 0.50x | stream | 182 | 132 | 25.2 | 1.44 | 36.5 / 34.0 | 94 / 94 | 21 / 50 / 0 | 152 |  | ProjectG - FAKE LIFE [Nihilism] |
| 6.70 | 5.23 | 7.00 | 6.41 / 6.12 / 5.53 | <0.6x | 0.50x | stream +tech | 96 | 142 | 20.2 | 1.72 | 37.0 / 33.0 | 89 / 83 | 19 / 28 / 0 | 93 |  | qfeileadh＆レゾナンスもえこ - Psalms ～魂の還るばしょ～ [ANGELUS] |
| 6.47 | 5.25 | 6.77 | 6.28 / 6.03 / 5.54 | <0.6x | 0.50x | stream +tech | 94 | 139 | 14.7 | 1.32 | 37.0 / 31.5 | 61 / 54 | 0 / 51 / 0 | 95 |  | tarolabo × 月雫 /差分　赤い人 - 地球塔デヴォーション[DERAYMASTER] |
| 6.91 | 5.41 | 7.21 | 6.61 / 6.31 / 5.71 | <0.6x | 0.50x | stream | 175 | 100 | 21.9 | 1.75 | 37.0 / 34.5 | 90 / 86 | 20 / 30 / 0 | 107 |  | wa. remixed celas / obj:BAECON - 銀の風邪 |
| 7.00 | 5.51 | 7.29 | 6.70 / 6.40 / 5.81 | <0.6x | 0.50x | stream +tech | 150 | 117 | 22.9 | 1.54 | 37.5 / 35.5 | 92 / 88 | 15 / 41 / 0 | 111 |  | w_tre - FIONA [DREAM] |
| 6.76 | 5.28 | 7.46 | 6.87 / 6.57 / 5.98 | <0.6x | 0.50x | stream +tech | 180 | 107 | 22.1 | 1.34 | 37.5 / 34.5 | 88 / 87 | 0 / 63 / 0 | 177 |  | しらいし / obj:夢瑠 - 天叢雲剣 |
| 6.81 | 5.33 | 7.11 | 6.52 / 6.22 / 5.63 | <0.6x | 0.50x | stream | 175 | 114 | 19.7 | 1.68 | 38.0 / 33.5 | 81 / 78 | 8 / 38 / 0 | 101 |  | syzfonics - BLAST [Radiation+] |
| 7.11 | 5.47 | 7.41 | 6.75 / 6.43 / 5.77 | <0.6x | 0.50x | stream | 140 | 137 | 19.2 | 1.73 | 38.0 / 37.0 | 86 / 86 | 19 / 23 / 0 | 93 |  | syatten + 140 / selene. respect for 発汗BMS - Evangelize (Radio Edit) -Long Distance race- |
| 6.82 | 5.38 | 7.12 | 6.54 / 6.26 / 5.68 | <0.6x | 0.50x | stream +tech | 160 | 121 | 20.8 | 1.50 | 38.5 / 32.0 | 85 / 80 | 15 / 34 / 0 | 98 |  | er/ 差分 赤い人 - 年中夢中な好奇心[INFERNO] |
| 7.21 | 5.58 | 7.51 | 6.86 / 6.53 / 5.88 | <0.6x | 0.50x | stream | 148 | 133 | 22.2 | 1.75 | 38.5 / 37.0 | 84 / 75 | 0 / 48 / 0 | 84 |  | Shaman Cure-All - Tuk Tuk Boshi [Hexagon] |

10 more match; filter the CSV.

### Chordstream: never played, lowest eSR

The first chordstream charts to reach at 0.85–0.9x as C rises. Sorted by eSR.

| SR | HT SR | eSR | eSR at 0.9 / 0.85 / 0.75x | Rate → C | Wall rate | Type | BPM | Len s | nps | Chord | Peak / p90 | ≥16 / ≥19 % | CS / S / JK % | Thumb/min | Best / now | Chart |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5.83 | 4.64 | 5.83 | 5.35 / 5.11 / 4.63 | 0.60x | 0.60x | chordstream | 140 | 110 | 19.6 | 2.44 | 31.0 / 27.5 | 92 / 90 | 62 / 0 / 9 | 37 |  | tarolabo / obj:七海千秋 - ！？-Despair- |
| 5.91 | 4.73 | 5.91 | 5.44 / 5.20 / 4.73 | 0.60x | 0.60x | chordstream +tech | 186 | 114 | 16.9 | 1.99 | 32.0 / 28.0 | 83 / 73 | 28 / 9 / 4 | 46 |  | 鈎兎(KagiUsagi) - Physical damage -Past Scars-[Intense] |
| 5.92 | 4.63 | 5.92 | 5.40 / 5.14 / 4.63 | 0.60x | 0.60x | chordstream | 175 | 125 | 20.3 | 2.19 | 31.0 / 29.0 | 88 / 85 | 52 / 11 / 0 | 54 |  | goangra/さ - Fantasy (・ω・) |
| 5.96 | 4.75 | 5.96 | 5.48 / 5.23 / 4.75 | 0.60x | 0.60x | chordstream | 120 | 136 | 20.4 | 2.76 | 32.0 / 29.0 | 91 / 82 | 52 / 0 / 7 | 27 |  | Ras - TURNDOWN [Hexagon] |
| 6.07 | 4.93 | 6.07 | 5.61 / 5.38 / 4.92 | <0.6x | 0.55x | chordstream +tech | 177 | 132 | 19.0 | 2.11 | 34.0 / 26.0 | 92 / 76 | 50 / 12 / 5 | 46 |  | かたぎり - Angel's Salad [REALISM] |
| 6.10 | 4.92 | 6.10 | 5.63 / 5.40 / 4.93 | <0.6x | 0.60x | chordstream | 145 | 134 | 17.2 | 2.38 | 31.0 / 27.0 | 76 / 72 | 33 / 0 / 17 | 29 |  | 美樹さやか with 美樹さやか / Hitler von Xeckendolff / obj:Rian - Mazy Mermaid -Dead End- |
| 6.16 | 4.86 | 6.16 | 5.64 / 5.38 / 4.86 | 0.60x | 0.55x | chordstream | 137 | 140 | 23.3 | 2.55 | 33.0 / 31.0 | 94 / 92 | 55 / 0 / 20 | 30 |  | Nami Haven - Save the Water [Refrain From Swilling Water] |
| 6.21 | 4.94 | 6.21 | 5.70 / 5.45 / 4.95 | <0.6x | 0.60x | chordstream | 134 | 138 | 19.1 | 2.72 | 31.0 / 28.5 | 88 / 86 | 52 / 1 / 8 | 31 |  | Aliesrite* (Ym1024 feat. lamie*) / 鰐 - Juliet [Wander] [[st_0]] |
| 6.25 | 4.96 | 6.25 | 5.73 / 5.47 / 4.96 | <0.6x | 0.55x | chordstream | 123 | 84 | 26.4 | 3.18 | 34.0 / 30.5 | 99 / 97 | 82 / 0 / 9 | 34 |  | paraoka - L9 -Heaven- |
| 6.26 | 5.01 | 6.26 | 5.76 / 5.50 / 5.00 | <0.6x | 0.60x | chordstream | 135 | 129 | 25.1 | 3.45 | 32.5 / 30.0 | 99 / 94 | 48 / 0 / 34 | 34 |  | SHK/さ - Reality [EX] |
| 6.27 | 4.91 | 6.27 | 5.73 / 5.45 / 4.91 | 0.60x | 0.55x | chordstream +tech | 161 | 104 | 25.5 | 2.46 | 34.5 / 31.5 | 98 / 94 | 63 / 0 / 15 | 58 |  | scamp / obj : Mary_Sue - R-9 [R-18] |
| 6.30 | 5.00 | 6.30 | 5.78 / 5.52 / 5.00 | <0.6x | 0.50x | chordstream +tech | 120 | 128 | 22.1 | 2.16 | 37.5 / 30.5 | 94 / 89 | 67 / 3 / 0 | 78 |  | Squar / 差分 赤い人 - Elina (feat. Reislaufer)[INFERNO] |
| 6.31 | 4.92 | 6.31 | 5.75 / 5.48 / 4.92 | 0.60x | 0.55x | chordstream | 175 | 121 | 23.4 | 1.87 | 33.0 / 31.0 | 92 / 85 | 40 / 27 / 0 | 84 |  | ARMYTOM - ΩXIII [GOD] |
| 6.31 | 4.99 | 6.31 | 5.78 / 5.52 / 4.99 | <0.6x | 0.55x | chordstream | 360 | 121 | 23.8 | 2.07 | 33.0 / 31.5 | 95 / 93 | 65 / 10 / 2 | 79 |  | TiS underground - XROSS DIMENSION (相互交差) |
| 6.32 | 5.00 | 6.32 | 5.79 / 5.53 / 5.01 | <0.6x | 0.55x | chordstream +tech | 145 | 122 | 23.1 | 2.18 | 33.0 / 30.0 | 94 / 89 | 27 / 25 / 19 | 63 |  | kei_iwata - ゼイタクするまで抱きしめて [SEXY] |
| 6.32 | 4.97 | 6.32 | 5.78 / 5.52 / 4.98 | <0.6x | 0.60x | chordstream | 140 | 137 | 22.8 | 2.72 | 32.5 / 30.5 | 89 / 83 | 63 / 1 / 1 | 43 |  | STR ALL STARS / obj : 0samil0 - CHAIN REACTION -LAST BOSS- |
| 6.32 | 4.99 | 6.32 | 5.79 / 5.52 / 4.99 | <0.6x | 0.55x | chordstream | 136 | 155 | 15.6 | 2.22 | 33.5 / 32.5 | 71 / 71 | 32 / 0 / 3 | 17 |  | fmy. × TrioStaR × Lylica* × ｂ - 虚空グラデーション [CLEAR] |
| 6.34 | 5.03 | 6.34 | 5.81 / 5.55 / 5.03 | <0.6x | 0.55x | chordstream | 195 | 126 | 22.3 | 2.17 | 34.0 / 31.0 | 89 / 81 | 49 / 6 / 2 | 91 |  | メスクラ (エヴァたん＆メコたん) / selene. - アズール リミックス -Eclipse- |
| 6.34 | 5.03 | 6.34 | 5.81 / 5.55 / 5.02 | <0.6x | 0.55x | chordstream | 144 | 137 | 17.8 | 2.31 | 33.0 / 28.5 | 91 / 78 | 32 / 0 / 29 | 49 |  | Junk / obj:KCOOL - The Formula [連打の原理] |
| 6.34 | 5.03 | 6.34 | 5.82 / 5.55 / 5.03 | <0.6x | 0.60x | chordstream | 130 | 146 | 20.8 | 2.84 | 32.5 / 30.0 | 94 / 92 | 40 / 0 / 23 | 28 |  | ridis /obj. laner - Rigel [mayones] |
| 6.37 | 5.01 | 6.37 | 5.83 / 5.55 / 5.01 | <0.6x | 0.50x | chordstream | 145 | 110 | 16.8 | 1.82 | 38.0 / 30.5 | 91 / 90 | 33 / 15 / 0 | 68 |  | LaValse - marine snow |
| 6.39 | 5.06 | 6.39 | 5.86 / 5.59 / 5.06 | <0.6x | 0.55x | chordstream | 166 | 127 | 23.9 | 2.45 | 34.5 / 32.5 | 96 / 90 | 72 / 1 / 0 | 49 |  | しらいし / obj.siokaze - 硬核機動 [Maniac] |
| 6.39 | 5.11 | 6.39 | 5.88 / 5.62 / 5.11 | <0.6x | 0.55x | chordstream | 135 | 146 | 20.6 | 2.57 | 33.5 / 30.5 | 86 / 84 | 55 / 0 / 6 | 51 |  | Sakamiya feat.mirina - A-chasing-Y [Madness] |
| 6.40 | 5.04 | 6.40 | 5.86 / 5.59 / 5.04 | <0.6x | 0.50x | chordstream | 186 | 128 | 19.7 | 1.78 | 35.5 / 31.0 | 80 / 75 | 26 / 23 / 1 | 95 |  | m108 - XIII Charlotte [Rasalhague] |
| 6.40 | 5.04 | 6.40 | 5.85 / 5.58 / 5.03 | <0.6x | 0.50x | chordstream | 165 | 163 | 19.3 | 2.55 | 35.5 / 31.0 | 91 / 87 | 47 / 0 / 8 | 22 |  | ROKINA - VEIN - Phantom Punisher [AWOKEN] |

274 more match; filter the CSV.

### Tech: never played, tech flag, lowest eSR

Sorted by eSR.

| SR | HT SR | eSR | eSR at 0.9 / 0.85 / 0.75x | Rate → C | Wall rate | Type | BPM | Len s | nps | Chord | Peak / p90 | ≥16 / ≥19 % | CS / S / JK % | Thumb/min | Best / now | Chart |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5.91 | 4.73 | 5.91 | 5.44 / 5.20 / 4.73 | 0.60x | 0.60x | chordstream +tech | 186 | 114 | 16.9 | 1.99 | 32.0 / 28.0 | 83 / 73 | 28 / 9 / 4 | 46 |  | 鈎兎(KagiUsagi) - Physical damage -Past Scars-[Intense] |
| 6.07 | 4.93 | 6.07 | 5.61 / 5.38 / 4.92 | <0.6x | 0.55x | chordstream +tech | 177 | 132 | 19.0 | 2.11 | 34.0 / 26.0 | 92 / 76 | 50 / 12 / 5 | 46 |  | かたぎり - Angel's Salad [REALISM] |
| 6.27 | 4.91 | 6.27 | 5.73 / 5.45 / 4.91 | 0.60x | 0.55x | chordstream +tech | 161 | 104 | 25.5 | 2.46 | 34.5 / 31.5 | 98 / 94 | 63 / 0 / 15 | 58 |  | scamp / obj : Mary_Sue - R-9 [R-18] |
| 5.99 | 4.70 | 6.29 | 5.77 / 5.51 / 5.00 | <0.6x | 0.55x | stream +tech | 153 | 112 | 18.5 | 1.33 | 33.0 / 29.5 | 79 / 69 | 0 / 49 / 0 | 131 |  | Queen P.A.L. / Lintevia - JULIAN "for B.O.F. 2009" [[st_2]] |
| 6.30 | 5.00 | 6.30 | 5.78 / 5.52 / 5.00 | <0.6x | 0.50x | chordstream +tech | 120 | 128 | 22.1 | 2.16 | 37.5 / 30.5 | 94 / 89 | 67 / 3 / 0 | 78 |  | Squar / 差分 赤い人 - Elina (feat. Reislaufer)[INFERNO] |
| 6.32 | 5.00 | 6.32 | 5.79 / 5.53 / 5.01 | <0.6x | 0.55x | chordstream +tech | 145 | 122 | 23.1 | 2.18 | 33.0 / 30.0 | 94 / 89 | 27 / 25 / 19 | 63 |  | kei_iwata - ゼイタクするまで抱きしめて [SEXY] |
| 6.49 | 5.11 | 6.49 | 5.94 / 5.66 / 5.11 | <0.6x | 0.55x | chordstream +tech | 174 | 132 | 17.9 | 2.19 | 34.0 / 32.0 | 79 / 68 | 28 / 4 / 0 | 48 |  | テヅカ × Qayo - ニニ [Etude] |
| 6.50 | 5.15 | 6.50 | 5.96 / 5.69 / 5.15 | <0.6x | 0.55x | chordstream +tech | 152 | 142 | 21.9 | 2.36 | 34.5 / 32.5 | 87 / 86 | 47 / 2 / 9 | 47 |  | litmus* feat. Conyabata obj:LindBlum - Caffeine Overdose Girl [-Xe-] |
| 6.58 | 5.21 | 6.58 | 6.03 / 5.76 / 5.21 | <0.6x | 0.50x | chordstream +tech | 186 | 155 | 19.6 | 2.17 | 36.5 / 30.0 | 90 / 76 | 29 / 5 / 9 | 52 |  | Rave Cyanide [BMS Edit R.W.R] - Palette Of The Life [Leggenderia] |
| 6.66 | 5.34 | 6.66 | 6.13 / 5.87 / 5.34 | <0.6x | 0.50x | chordstream +tech | 212 | 139 | 20.2 | 2.20 | 38.5 / 32.0 | 86 / 79 | 39 / 6 / 12 | 49 |  | uma vs. モリモリあつし - Re:End of a Dream [Fw:Life] |
| 6.37 | 5.08 | 6.67 | 6.15 / 5.90 / 5.38 | <0.6x | 0.55x | stream +tech | 160 | 149 | 17.1 | 2.12 | 34.5 / 31.5 | 83 / 77 | 16 / 18 / 12 | 56 |  | ああああ / A - carnation [for expert] |
| 6.67 | 5.29 | 6.67 | 6.12 / 5.85 / 5.30 | <0.6x | 0.50x | chordstream +tech | 175 | 130 | 22.7 | 2.49 | 37.0 / 33.0 | 90 / 82 | 39 / 7 / 7 | 66 |  | ikaruga_nex - I wanna be strongeeeer[Kill them All!] |
| 6.69 | 5.25 | 6.69 | 6.11 / 5.82 / 5.25 | <0.6x | 0.50x | chordstream +tech | 162 | 138 | 23.7 | 2.02 | 37.0 / 33.0 | 92 / 84 | 37 / 18 / 9 | 70 |  | horoscope / selene. - Leonids -Eclipse- |
| 6.45 | 5.12 | 6.75 | 6.22 / 5.96 / 5.42 | <0.6x | 0.55x | stream +tech | 194 | 126 | 21.1 | 2.04 | 33.5 / 29.0 | 94 / 91 | 27 / 29 / 3 | 78 |  | Caerula - ブラーブルー [Etude] |
| 6.47 | 5.25 | 6.77 | 6.28 / 6.03 / 5.54 | <0.6x | 0.50x | stream +tech | 94 | 139 | 14.7 | 1.32 | 37.0 / 31.5 | 61 / 54 | 0 / 51 / 0 | 95 |  | tarolabo × 月雫 /差分　赤い人 - 地球塔デヴォーション[DERAYMASTER] |
| 6.49 | 5.16 | 6.79 | 6.26 / 5.99 / 5.46 | <0.6x | 0.50x | stream +tech | 175 | 153 | 15.7 | 1.45 | 36.0 / 30.0 | 74 / 62 | 4 / 31 / 1 | 78 |  | Shinji Hirano / obj:Rian - OR [issue] [Insane] |
| 6.50 | 5.11 | 6.80 | 6.24 / 5.96 / 5.40 | <0.6x | 0.50x | stream +tech | 190 | 132 | 21.5 | 1.62 | 35.5 / 32.5 | 90 / 87 | 27 / 28 / 3 | 105 |  | かむちゃうらる / qtp13 - Crazy Watermelon [HyperSuika] [[st_4]] |
| 6.52 | 5.27 | 6.82 | 6.32 / 6.07 / 5.57 | <0.6x | 0.55x | stream +tech | 153 | 154 | 16.8 | 1.68 | 34.5 / 31.0 | 86 / 75 | 15 / 21 / 1 | 64 |  | 45Is-m - G e n g a o z o -Screen music- -SP MANIAQ- |
| 6.83 | 5.42 | 6.83 | 6.27 / 5.98 / 5.42 | <0.6x | 0.45x | chordstream +tech | 1 | 145 | 19.2 | 2.34 | 39.5 / 33.5 | 92 / 84 | 6 / 1 / 1 | 48 |  | 紅蓮月影 - Andro -Despair- |
| 6.45 | 5.18 | 6.85 | 6.34 / 6.09 / 5.58 | <0.6x | 0.55x | jack +tech | 155 | 133 | 23.4 | 3.10 | 34.5 / 31.0 | 94 / 90 | 11 / 0 / 70 | 36 |  | ueotan / obj:KOOPA - Mario Paint (Time Regression Mix for BMS) [MANIAC] |

48 more match; filter the CSV.

<!-- END:ROLES -->

## 5. Every chart, by level

Sorted by SR within each level.

<!-- BEGIN:FULL -->
### sl12 (1 charts)

| SR | HT SR | eSR | eSR at 0.9 / 0.85 / 0.75x | Rate → C | Wall rate | Type | BPM | Len s | nps | Chord | Peak / p90 | ≥16 / ≥19 % | CS / S / JK % | Thumb/min | Best / now | Chart |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 6.42 | 5.07 | 6.42 | 5.88 / 5.61 / 5.07 | <0.6x | 0.55x | chordstream +tech | 155 | 143 | 19.9 | 2.54 | 34.0 / 32.5 | 83 / 73 | 37 / 0 / 9 | 49 | 94.88 | nekomimi_STRaw / obj:七海 - わるいコ -絶望- |

### st0 (120 charts)

| SR | HT SR | eSR | eSR at 0.9 / 0.85 / 0.75x | Rate → C | Wall rate | Type | BPM | Len s | nps | Chord | Peak / p90 | ≥16 / ≥19 % | CS / S / JK % | Thumb/min | Best / now | Chart |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5.30 | 4.27 | 5.30 | 4.89 / 4.68 / 4.27 | 0.70x | 0.70x | chordstream | 110 | 168 | 15.7 | 2.72 | 27.5 / 25.0 | 85 / 74 | 47 / 3 / 9 | 25 | 98.30 | Aliesrite* (Ym1024 feat. lamie*) - Juliet [Wander] |
| 5.88 | 4.71 | 6.58 | 6.11 / 5.88 / 5.41 | <0.6x | 0.60x | chordstream +tech | 139* | 110 | 20.4 | 2.13 | 30.5 / 26.5 | 93 / 81 | 32 / 15 / 25 | 60 |  | Hate / obj:C4 - duty [act out of "duty"] |
| 5.91 | 4.73 | 5.91 | 5.44 / 5.20 / 4.73 | 0.60x | 0.60x | chordstream +tech | 186 | 114 | 16.9 | 1.99 | 32.0 / 28.0 | 83 / 73 | 28 / 9 / 4 | 46 |  | 鈎兎(KagiUsagi) - Physical damage -Past Scars-[Intense] |
| 5.92 | 4.63 | 5.92 | 5.40 / 5.14 / 4.63 | 0.60x | 0.60x | chordstream | 175 | 125 | 20.3 | 2.19 | 31.0 / 29.0 | 88 / 85 | 52 / 11 / 0 | 54 |  | goangra/さ - Fantasy (・ω・) |
| 5.95 | 4.80 | 6.25 | 5.79 / 5.56 / 5.09 | <0.6x | 0.55x | stream | 240 | 125 | 16.3 | 1.69 | 33.0 / 29.5 | 87 / 75 | 24 / 27 / 3 | 73 | 92.53 | Laur - SERIOUS ERROR [#DIV/0!] |
| 5.96 | 4.73 | 6.36 | 5.87 / 5.62 / 5.13 | <0.6x | 0.60x | jack | 120 | 82 | 21.7 | 3.49 | 31.5 / 30.5 | 90 / 88 | 0 / 0 / 77 | 18 | 95.12 | morigasigeru - 情熱の大阪 |
| 6.04 | 4.76 | 6.04 | 5.53 / 5.27 / 4.76 | 0.60x | 0.60x | chordstream | 160 | 134 | 20.7 | 2.29 | 31.0 / 29.0 | 94 / 88 | 63 / 7 / 1 | 76 | 95.00 | Felisica / obj: Lennon vs mega - So Fluffy!! [snuggly] |
| 6.12 | 4.92 | 6.52 | 6.04 / 5.80 / 5.32 | <0.6x | 0.60x | jack | 128* | 154 | 17.6 | 3.46 | 32.5 / 28.0 | 87 / 80 | 4 / 0 / 58 | 12 | 98.62 | anubasu-anubasu / obj.7zs - Materialize Anything [Ground Fissure] |
| 6.21 | 4.94 | 6.21 | 5.70 / 5.45 / 4.95 | <0.6x | 0.60x | chordstream | 134 | 138 | 19.1 | 2.72 | 31.0 / 28.5 | 88 / 86 | 52 / 1 / 8 | 31 |  | Aliesrite* (Ym1024 feat. lamie*) / 鰐 - Juliet [Wander] [[st_0]] |
| 6.21 | 4.85 | 6.21 | 5.66 / 5.39 / 4.85 | 0.60x | 0.55x | chordstream | 185 | 119 | 21.5 | 2.19 | 33.0 / 31.5 | 89 / 87 | 51 / 11 / 0 | 57 | 94.18 | goangra/さ - Fantasy (・ω・) |
| 6.21 | 4.89 | 6.21 | 5.68 / 5.42 / 4.89 | 0.60x | 0.55x | chordstream | 151 | 153 | 19.3 | 2.56 | 34.0 / 32.0 | 88 / 86 | 47 / 1 / 8 | 26 | 94.14 | ZUN - 佐渡の二ッ岩 [LUNATIC] |
| 6.22 | 4.96 | 6.22 | 5.71 / 5.46 / 4.95 | <0.6x | 0.60x | chordstream | 134 | 138 | 19.1 | 2.72 | 31.0 / 28.5 | 88 / 86 | 51 / 1 / 8 | 31 | 93.30 | Aliesrite* (Ym1024 feat. lamie*) - Juliet [Wander] |
| 6.23 | 4.94 | 6.53 | 6.01 / 5.76 / 5.24 | <0.6x | 0.55x | stream | 155 | 112 | 15.6 | 1.39 | 35.0 / 29.5 | 66 / 63 | 0 / 37 / 0 | 83 | 93.19 | Kuwagata / obj:MineC24 - シグナルほっぴんぐ [Delay] |
| 6.25 | 4.96 | 6.25 | 5.73 / 5.47 / 4.96 | <0.6x | 0.55x | chordstream | 123 | 84 | 26.4 | 3.18 | 34.0 / 30.5 | 99 / 97 | 82 / 0 / 9 | 34 |  | paraoka - L9 -Heaven- |
| 6.26 | 4.97 | 6.26 | 5.74 / 5.48 / 4.97 | <0.6x | 0.55x | chordstream | 200 | 167 | 16.6 | 2.01 | 33.0 / 29.0 | 81 / 75 | 26 / 12 / 10 | 65 | 92.69 | Silentroom × iimo / selene. - Finixe -Eclipse- |
| 6.27 | 4.91 | 6.27 | 5.72 / 5.45 / 4.91 | 0.60x | 0.55x | chordstream | 170 | 126 | 21.9 | 2.52 | 33.5 / 31.5 | 90 / 88 | 68 / 0 / 0 | 50 | 94.70 | MONO / obj:夢瑠 - Harder Experience [yumether] |
| 6.30 | 5.00 | 6.30 | 5.78 / 5.52 / 5.00 | <0.6x | 0.50x | chordstream +tech | 120 | 128 | 22.1 | 2.16 | 37.5 / 30.5 | 94 / 89 | 67 / 3 / 0 | 78 |  | Squar / 差分 赤い人 - Elina (feat. Reislaufer)[INFERNO] |
| 6.30 | 5.09 | 6.30 | 5.81 / 5.57 / 5.09 | <0.6x | 0.50x | chordstream | 180 | 131 | 20.6 | 2.33 | 35.5 / 29.5 | 86 / 81 | 48 / 5 / 7 | 56 | 93.91 | 黒木鳴海 - Be More Sadistic! (BMS Edit) [MASTER] |
| 6.31 | 4.99 | 6.31 | 5.78 / 5.52 / 4.99 | <0.6x | 0.55x | chordstream | 360 | 121 | 23.8 | 2.07 | 33.0 / 31.5 | 95 / 93 | 65 / 10 / 2 | 79 |  | TiS underground - XROSS DIMENSION (相互交差) |
| 6.31 | 4.99 | 6.31 | 5.78 / 5.52 / 4.99 | <0.6x | 0.55x | chordstream | 230 | 150 | 15.4 | 1.91 | 35.0 / 30.5 | 76 / 71 | 25 / 9 / 2 | 47 | 90.19 | MisomyL - Catalinesie[Lunatic] |
| 6.31 | 4.92 | 6.31 | 5.75 / 5.48 / 4.92 | 0.60x | 0.55x | chordstream | 175 | 121 | 23.4 | 1.87 | 33.0 / 31.0 | 92 / 85 | 40 / 27 / 0 | 84 |  | ARMYTOM - ΩXIII [GOD] |
| 6.31 | 5.05 | 6.31 | 5.80 / 5.55 / 5.04 | <0.6x | 0.60x | chordstream | 128 | 128 | 20.2 | 2.75 | 32.0 / 29.5 | 84 / 83 | 39 / 0 / 19 | 30 | 88.72 | T2o Feat 盧静 - Disco☆Girl -踊る少女- |
| 6.32 | 5.07 | 6.72 | 6.22 / 5.97 / 5.47 | <0.6x | 0.60x | jack | 200 | 134 | 17.6 | 3.01 | 31.5 / 27.5 | 83 / 73 | 18 / 1 / 40 | 12 | 98.63 | uma obj:kinoko - Angel Wing [LEGEND] |
| 6.33 | 5.06 | 7.03 | 6.52 / 6.27 / 5.76 | <0.6x | 0.60x | jack +tech | 170* | 141 | 22.9 | 3.81 | 31.0 / 28.0 | 94 / 92 | 6 / 0 / 75 | 15 |  | くっちー / Ds - ちんこ音頭2012 |
| 6.33 | 4.99 | 6.33 | 5.79 / 5.52 / 4.98 | <0.6x | 0.55x | chordstream | 155 | 140 | 17.8 | 2.25 | 34.5 / 31.5 | 91 / 83 | 46 / 1 / 1 | 28 | 91.47 | DJ Aye^2 - Spherescense |
| 6.34 | 5.01 | 6.34 | 5.81 / 5.55 / 5.02 | <0.6x | 0.55x | chordstream | 155 | 111 | 19.1 | 2.42 | 34.0 / 31.5 | 90 / 88 | 59 / 0 / 3 | 42 | 91.17 | sound piercer x ginkiha (mov : 1B) - BLAZE YOUR SOUL [SP INSANE+] |
| 6.34 | 5.03 | 6.34 | 5.81 / 5.55 / 5.03 | <0.6x | 0.55x | chordstream | 195 | 126 | 22.3 | 2.17 | 34.0 / 31.0 | 89 / 81 | 49 / 6 / 2 | 91 |  | メスクラ (エヴァたん＆メコたん) / selene. - アズール リミックス -Eclipse- |
| 6.37 | 5.05 | 6.37 | 5.84 / 5.58 / 5.05 | <0.6x | 0.50x | chordstream | 190 | 117 | 19.4 | 1.93 | 36.0 / 28.5 | 82 / 70 | 41 / 4 / 0 | 65 | 94.66 | ZUN(Arr.sun3) / 差分　赤い人 - 風塵少女-Wind Rush-[INFELNO] |
| 6.38 | 5.03 | 6.67 | 6.13 / 5.86 / 5.33 | <0.6x | 0.50x | stream | 135 | 130 | 18.0 | 1.85 | 38.0 / 31.0 | 91 / 78 | 15 / 28 / 0 | 76 | 92.29 | 彩音 / 小宮真央 / 差分　赤い人 - 夜桜[DERAYMASTER] |
| 6.38 | 5.08 | 6.68 | 6.16 / 5.90 / 5.37 | <0.6x | 0.45x | stream | 170* | 135 | 13.3 | 1.22 | 40.5 / 28.5 | 91 / 84 | 7 / 35 / 0 | 103 |  | Cres/*8284* - End Time A⇒Side [Deadly End] |
| 6.39 | 5.06 | 6.39 | 5.86 / 5.59 / 5.06 | <0.6x | 0.55x | chordstream | 166 | 127 | 23.9 | 2.45 | 34.5 / 32.5 | 96 / 90 | 72 / 1 / 0 | 49 |  | しらいし / obj.siokaze - 硬核機動 [Maniac] |
| 6.40 | 5.04 | 6.40 | 5.86 / 5.59 / 5.04 | <0.6x | 0.50x | chordstream | 186 | 128 | 19.7 | 1.78 | 35.5 / 31.0 | 80 / 75 | 26 / 23 / 1 | 95 |  | m108 - XIII Charlotte [Rasalhague] |
| 6.41 | 5.06 | 6.41 | 5.87 / 5.61 / 5.07 | <0.6x | 0.55x | chordstream | 227 | 141 | 19.4 | 2.20 | 34.5 / 31.5 | 92 / 87 | 36 / 12 / 10 | 63 | 93.65 | Lime / inukoro - Chronomia [Presea] |
| 6.42 | 5.01 | 6.42 | 5.86 / 5.58 / 5.01 | <0.6x | 0.55x | chordstream | 201 | 142 | 20.9 | 2.08 | 34.5 / 32.0 | 81 / 76 | 35 / 0 / 13 | 61 |  | sasakure.∩K/ 差分 赤い人 - 精霊幻想[INFELNO] |
| 6.42 | 5.12 | 6.72 | 6.20 / 5.94 / 5.41 | <0.6x | 0.50x | stream | 150 | 87 | 18.5 | 1.52 | 36.0 / 32.0 | 84 / 76 | 29 / 38 / 2 | 111 |  | Nankumo / BGA：Cube3 / obj：LeaF - DRAGONLADY (DRAGONDERAY) |
| 6.42 | 5.04 | 6.42 | 5.87 / 5.59 / 5.04 | <0.6x | 0.55x | chordstream | 172 | 124 | 22.3 | 2.29 | 34.0 / 31.5 | 95 / 91 | 63 / 8 / 0 | 83 | 95.70 | Felisica / obj: Lennon vs mega - So Fluffy!! [snuggly] |
| 6.44 | 5.08 | 6.44 | 5.89 / 5.62 / 5.07 | <0.6x | 0.50x | chordstream | 195* | 148 | 19.1 | 2.18 | 35.5 / 30.5 | 76 / 72 | 33 / 7 / 2 | 49 |  | uet (mov:いかお) - Batrachotoxin -ADVANCED- |
| 6.45 | 5.09 | 6.75 | 6.21 / 5.94 / 5.39 | <0.6x | 0.50x | stream | 177 | 110 | 19.2 | 1.40 | 36.0 / 29.5 | 89 / 77 | 0 / 56 / 0 | 117 | 92.77 | Seichi Yumeno / obj. laner - ぽっぷる！[delay party] |
| 6.45 | 5.12 | 6.75 | 6.22 / 5.96 / 5.42 | <0.6x | 0.55x | stream +tech | 194 | 126 | 21.1 | 2.04 | 33.5 / 29.0 | 94 / 91 | 27 / 29 / 3 | 78 |  | Caerula - ブラーブルー [Etude] |
| 6.47 | 5.08 | 6.47 | 5.92 / 5.64 / 5.08 | <0.6x | 0.55x | chordstream | 190* | 110 | 21.8 | 2.45 | 35.0 / 31.5 | 92 / 91 | 58 / 1 / 8 | 56 | 90.95 | SHIKI / 差分 赤い人 - BABYLON [HARDEST] |
| 6.47 | 5.14 | 6.47 | 5.94 / 5.67 / 5.14 | <0.6x | 0.55x | chordstream | 160 | 123 | 18.7 | 2.20 | 34.5 / 31.0 | 85 / 81 | 48 / 2 / 0 | 37 | 92.88 | はがね bgi.ばんぶー - YAKUI [SA] |
| 6.48 | 5.13 | 6.48 | 5.94 / 5.67 / 5.13 | <0.6x | 0.50x | chordstream | 210 | 150 | 22.4 | 2.69 | 35.5 / 31.5 | 91 / 86 | 54 / 0 / 9 | 45 | 95.00 | qfeileadh&のあ - HEXPERUS [NEXTAGE] |
| 6.48 | 5.13 | 6.78 | 6.24 / 5.97 / 5.43 | <0.6x | 0.50x | stream +tech | 220 | 140 | 18.8 | 1.82 | 35.5 / 30.5 | 88 / 83 | 21 / 30 / 2 | 68 | no NM pass | ROKINA - キミとボクへの葬送歌 [Dirge] |
| 6.48 | 5.17 | 6.88 | 6.36 / 6.09 / 5.57 | <0.6x | 0.50x | jack | 230 | 152 | 18.1 | 2.93 | 35.5 / 28.0 | 83 / 79 | 24 / 2 / 30 | 27 | 93.77 | しーけー - アトロポスと最果の探求者 -Despair & Hope- |
| 6.48 | 5.11 | 6.48 | 5.93 / 5.66 / 5.11 | <0.6x | 0.55x | chordstream +tech | 176 | 142 | 18.6 | 2.16 | 34.5 / 31.5 | 90 / 80 | 25 / 21 / 17 | 54 | no NM pass | LiA - 世界殺戮ブラッドローズ -LiALIZE- |
| 6.48 | 5.12 | 6.78 | 6.23 / 5.96 / 5.41 | <0.6x | 0.55x | stream | 230 | 130 | 19.4 | 2.13 | 35.0 / 30.0 | 81 / 79 | 25 / 25 / 0 | 82 |  | saaa / obj:スノート - INSANER [Snother] |
| 6.50 | 5.09 | 6.50 | 5.94 / 5.65 / 5.09 | <0.6x | 0.50x | chordstream | 170 | 130 | 25.2 | 2.64 | 35.5 / 32.0 | 96 / 89 | 62 / 0 / 1 | 66 |  | EXCALIpUR / obj:muscleMEN - MIGHTY OBSTACLE |
| 6.51 | 5.13 | 6.51 | 5.96 / 5.68 / 5.13 | <0.6x | 0.55x | chordstream | 175 | 154 | 19.9 | 2.02 | 35.0 / 31.5 | 90 / 85 | 52 / 2 / 1 | 57 |  | uet vs Neun_jack / mov:Roaring Flame / obj:BAECON - U.F.O. [A.H.O.] |
| 6.52 | 5.10 | 6.52 | 5.95 / 5.67 / 5.10 | <0.6x | 0.55x | chordstream | 192 | 120 | 20.7 | 1.97 | 34.0 / 31.0 | 83 / 74 | 42 / 8 / 2 | 82 | 94.23 | 痛男次郎 - 自強號 [EMU100] |
| 6.53 | 5.11 | 6.53 | 5.96 / 5.68 / 5.11 | <0.6x | 0.55x | chordstream | 178 | 108 | 25.3 | 2.65 | 33.5 / 31.0 | 92 / 89 | 48 / 0 / 10 | 49 | 91.12 | 瑞原柚莉×空見沢佳奈 - ボクらの優しい共依存 [Maryther] |
| 6.53 | 5.11 | 6.53 | 5.96 / 5.67 / 5.10 | <0.6x | 0.55x | chordstream | 162 | 134 | 23.6 | 2.48 | 34.0 / 32.0 | 88 / 86 | 56 / 1 / 1 | 54 | 93.92 | 篠螺悠那 - x-Aria -frenzy mix- [Hexagon] |
| 6.54 | 5.11 | 6.54 | 5.97 / 5.69 / 5.12 | <0.6x | 0.55x | chordstream | 160 | 126 | 28.2 | 2.69 | 35.0 / 32.0 | 98 / 98 | 86 / 0 / 0 | 55 |  | dj sept-em / obj:muscleMEN - OAA-γ [過労死] |
| 6.55 | 5.15 | 6.55 | 5.99 / 5.71 / 5.15 | <0.6x | 0.50x | chordstream | 161 | 143 | 20.6 | 2.56 | 35.5 / 32.5 | 89 / 86 | 51 / 1 / 4 | 28 | 94.57 | ZUN - 佐渡の二ッ岩 [LUNATIC] |
| 6.56 | 5.29 | 6.56 | 6.06 / 5.80 / 5.30 | <0.6x | 0.50x | chordstream | 149 | 119 | 20.5 | 2.39 | 36.0 / 30.5 | 87 / 72 | 28 / 7 / 22 | 47 |  | Y.W / A - ふゆいろ ドリーマー [凍る夢] |
| 6.57 | 5.19 | 6.87 | 6.32 / 6.04 / 5.49 | <0.6x | 0.50x | stream +tech | 167* | 134 | 17.8 | 1.74 | 37.5 / 32.0 | 79 / 72 | 16 / 22 / 5 | 78 |  | orangentle / deadblue238 / obj:夢瑠 - HAELEQUIN -aletheia- |
| 6.60 | 5.28 | 6.60 | 6.07 / 5.81 / 5.28 | <0.6x | 0.55x | chordstream | 200 | 130 | 20.8 | 1.95 | 34.5 / 31.5 | 89 / 80 | 45 / 10 / 3 | 76 | 91.27 | ZUN remixed by LeaF - Calamity Fortune[SERPENT] |
| 6.61 | 5.31 | 6.91 | 6.39 / 6.13 / 5.62 | <0.6x | 0.45x | stream | 193 | 88 | 24.6 | 1.01 | 42.0 / 28.0 | 97 / 97 | 0 / 86 / 0 | 207 |  | しらいし / 32 / obj:firi. - 超絶速鍵練習曲第一番「銀世界」 |
| 6.62 | 5.22 | 6.62 | 6.06 / 5.78 / 5.23 | <0.6x | 0.50x | chordstream | 200 | 144 | 22.6 | 2.44 | 35.5 / 32.0 | 89 / 80 | 37 / 0 / 1 | 61 | 92.15 | sentire/さ - 滝行Lv28 [全白になりました] |
| 6.62 | 5.18 | 6.62 | 6.04 / 5.76 / 5.18 | <0.6x | 0.50x | chordstream | 165 | 128 | 23.4 | 2.42 | 37.0 / 34.0 | 88 / 87 | 65 / 0 / 0 | 62 | 94.00 | ねこみりん /差分　赤い人 - NO NIGHT MORE SOUL! [INFERNO] |
| 6.63 | 5.29 | 6.63 | 6.09 / 5.83 / 5.29 | <0.6x | 0.50x | chordstream | 205 | 112 | 17.7 | 2.26 | 35.5 / 30.5 | 78 / 71 | 31 / 3 / 8 | 60 |  | saaa - Gang Riots [INSANE] |
| 6.64 | 5.21 | 6.64 | 6.07 / 5.79 / 5.22 | <0.6x | 0.50x | chordstream | 180* | 155 | 20.4 | 2.27 | 36.5 / 32.0 | 88 / 83 | 43 / 1 / 12 | 62 | 91.77 | ikaruga_nex / obj.2RLZ - ReviXy [CraZy] |
| 6.64 | 5.18 | 6.64 | 6.05 / 5.76 / 5.18 | <0.6x | 0.50x | chordstream | 166 | 146 | 20.9 | 2.63 | 36.0 / 35.0 | 83 / 72 | 44 / 0 / 0 | 46 | 95.53 | ふぃるまーち！（CV：ちょこ＆藍月なくる＆山田じぇみ子） - バーチャルセラピー [超物量セラピー] |
| 6.66 | 5.31 | 7.06 | 6.52 / 6.25 / 5.71 | <0.6x | 0.50x | jack | 152 | 126 | 21.7 | 3.40 | 35.5 / 30.0 | 97 / 96 | 20 / 0 / 49 | 17 | 92.50 | maki / obj.hplaner - stairway to the universe [laner] |
| 6.67 | 5.24 | 6.67 | 6.10 / 5.81 / 5.24 | <0.6x | 0.50x | chordstream | 155 | 157 | 25.1 | 2.62 | 37.0 / 33.0 | 94 / 86 | 63 / 0 / 5 | 48 |  | - 4 5 /obj:赤い人 - A D D i c T i O N 4 5 0 0 0 0 0[INFERNO] |
| 6.67 | 5.26 | 7.37 | 6.81 / 6.53 / 5.97 | <0.6x | 0.50x | chordstream +tech | 118 | 144 | 19.1 | 2.65 | 36.0 / 30.0 | 83 / 74 | 32 / 0 / 19 | 27 | 91.29 | Ym1024 feat. lamie* - holy night celebration -Despair & Hope- |
| 6.68 | 5.27 | 6.68 | 6.12 / 5.84 / 5.27 | <0.6x | 0.55x | chordstream | 174 | 103 | 23.9 | 2.64 | 34.5 / 32.5 | 95 / 91 | 61 / 0 / 4 | 42 |  | Micelle / obj:七海 - Al-raune -Despair- |
| 6.69 | 5.27 | 6.69 | 6.12 / 5.83 / 5.26 | <0.6x | 0.50x | chordstream | 197 | 124 | 20.9 | 2.46 | 36.0 / 32.5 | 87 / 82 | 41 / 2 / 13 | 30 |  | Micelle feat.Yshida / obj:七海 - 俗物フェスティバル -Despair- |
| 6.69 | 5.23 | 6.69 | 6.10 / 5.81 / 5.23 | <0.6x | 0.50x | chordstream | 180 | 151 | 22.4 | 2.41 | 36.5 / 35.5 | 87 / 86 | 57 / 0 / 0 | 52 | 91.86 | nao/雪仁/水城新人 remixed by Lemon beads - タイヨウパラダイス(Lemon beads J-core bootleg) [R-18] |
| 6.70 | 5.27 | 6.70 | 6.13 / 5.84 / 5.27 | <0.6x | 0.50x | chordstream | 172 | 139 | 22.3 | 2.92 | 36.5 / 31.0 | 90 / 85 | 39 / 0 / 23 | 41 | 96.46 | HEXAHEDRA / obj morio - KRAKEN -Poseidon- |
| 6.72 | 5.31 | 6.72 | 6.16 / 5.87 / 5.31 | <0.6x | 0.50x | chordstream | 176 | 120 | 25.3 | 2.45 | 36.0 / 32.5 | 96 / 91 | 76 / 2 / 0 | 52 | 93.88 | しらいし / obj.siokaze - 硬核機動 [Maniac] |
| 6.72 | 5.33 | 7.02 | 6.46 / 6.18 / 5.63 | <0.6x | 0.45x | stream | 180* | 127 | 14.1 | 1.22 | 43.0 / 31.0 | 93 / 86 | 7 / 35 / 0 | 110 | 90.22 | Cres/*8284* - End Time A⇒Side [Deadly End] |
| 6.73 | 5.31 | 6.73 | 6.16 / 5.88 / 5.31 | <0.6x | 0.50x | chordstream | 175 | 137 | 21.7 | 2.42 | 37.0 / 31.5 | 93 / 90 | 62 / 1 / 0 | 63 | 94.21 | 篠螺悠那 / obj:BAECON - Demystify Burst[BLAST] |
| 6.73 | 5.30 | 6.73 | 6.16 / 5.87 / 5.30 | <0.6x | 0.55x | chordstream | 178 | 129 | 23.1 | 2.44 | 35.0 / 31.5 | 88 / 85 | 37 / 2 / 19 | 54 |  | Lime / A - Replica [侵蝕] |
| 6.75 | 5.29 | 6.75 | 6.16 / 5.87 / 5.28 | <0.6x | 0.50x | chordstream | 180 | 155 | 20.5 | 2.49 | 37.5 / 34.0 | 87 / 82 | 39 / 2 / 6 | 52 | 94.56 | DashRaver feat. RainbowColors - Taken The First Step -CRYSTAL Edit- [yumether] |
| 6.76 | 5.32 | 7.16 | 6.59 / 6.30 / 5.72 | <0.6x | 0.50x | jack | 160 | 150 | 20.7 | 3.57 | 36.0 / 34.0 | 82 / 80 | 2 / 0 / 47 | 22 |  | hapi⇒ with 緋藤レイル - KIRBY-CHAN'D CANYON [NR-TEMP] [SUPER STAR] |
| 6.76 | 5.46 | 7.16 | 6.64 / 6.38 / 5.86 | <0.6x | 0.45x | jack +tech | 120 | 121 | 20.9 | 2.62 | 39.5 / 30.5 | 91 / 85 | 35 / 0 / 39 | 49 |  | LeaF - Poison AND÷OR Affection -PANDORA- |
| 6.77 | 5.38 | 7.47 | 6.92 / 6.64 / 6.08 | <0.6x | 0.50x | chordstream +tech | 222 | 116 | 19.9 | 2.53 | 37.5 / 31.5 | 81 / 74 | 27 / 3 / 18 | 41 | 94.28 | ROKINA on schwarzekugel - Fiore Tempesta [百花繚乱] |
| 6.79 | 5.39 | 7.09 | 6.53 / 6.25 / 5.69 | <0.6x | 0.50x | stream +tech | 178 | 121 | 21.0 | 1.79 | 38.0 / 30.5 | 86 / 81 | 9 / 46 / 0 | 77 | 93.34 | ROKINA - YUKINA [Maryther] |
| 6.80 | 5.27 | 6.80 | 6.19 / 5.88 / 5.27 | <0.6x | 0.50x | chordstream | 175 | 145 | 22.0 | 2.46 | 35.5 / 34.5 | 83 / 73 | 36 / 0 / 9 | 64 | 93.25 | ginkiha / PING - EOS -PING- |
| 6.80 | 5.49 | 6.80 | 6.28 / 6.01 / 5.49 | <0.6x | 0.50x | chordstream | 200 | 118 | 22.9 | 2.33 | 37.5 / 31.5 | 87 / 82 | 50 / 5 / 8 | 62 | 94.88 | 黒木鳴海 - Be More Sadistic! (BMS Edit) [MASTER] |
| 6.80 | 5.31 | 6.80 | 6.20 / 5.90 / 5.30 | <0.6x | 0.50x | chordstream | 170 | 144 | 22.1 | 2.32 | 37.5 / 34.5 | 88 / 81 | 40 / 4 / 7 | 54 | 93.16 | ヲルバ＝田中・ヴァニラ / obj:夢瑠 - Y [yumether] |
| 6.81 | 5.37 | 6.81 | 6.23 / 5.95 / 5.37 | <0.6x | 0.55x | chordstream | 222 | 151 | 18.5 | 2.01 | 35.0 / 31.5 | 89 / 79 | 25 / 13 / 11 | 72 | 88.81 | Silentroom × iimo / selene. - Finixe -Eclipse- |
| 6.81 | 5.34 | 6.81 | 6.22 / 5.93 / 5.34 | <0.6x | 0.50x | chordstream | 172 | 133 | 20.0 | 2.36 | 36.0 / 34.0 | 93 / 89 | 51 / 1 / 0 | 50 |  | Lime / 温泉の力 - Harmony [PACIFISM] |
| 6.81 | 5.31 | 6.81 | 6.21 / 5.91 / 5.31 | <0.6x | 0.50x | chordstream | 180* | 110 | 20.1 | 2.45 | 38.0 / 35.5 | 88 / 87 | 37 / 0 / 6 | 35 |  | onoken / selene. - FELYS -Genocide- |
| 6.81 | 5.40 | 6.81 | 6.25 / 5.96 / 5.40 | <0.6x | 0.50x | chordstream | 181 | 127 | 22.7 | 2.17 | 38.0 / 34.0 | 93 / 92 | 54 / 5 / 0 | 73 | 87.06 | daiji&sa10 / obj：mitsuba - onion ring -7Key Clover- |
| 6.82 | 5.34 | 6.82 | 6.23 / 5.94 / 5.35 | <0.6x | 0.50x | chordstream | 186 | 132 | 22.1 | 2.38 | 36.5 / 33.0 | 93 / 84 | 48 / 6 / 3 | 54 |  | 立秋 feat.ちょこ / obj:七海 - 田中 -中々- |
| 6.83 | 5.42 | 6.83 | 6.27 / 5.98 / 5.42 | <0.6x | 0.45x | chordstream +tech | 1 | 145 | 19.2 | 2.34 | 39.5 / 33.5 | 92 / 84 | 6 / 1 / 1 | 48 |  | 紅蓮月影 - Andro -Despair- |
| 6.83 | 5.37 | 6.83 | 6.25 / 5.95 / 5.37 | <0.6x | 0.50x | chordstream | 187 | 123 | 20.4 | 2.02 | 38.5 / 32.5 | 86 / 77 | 35 / 16 / 1 | 40 |  | loz - Cinderella Cage -Trancecore Mix- [ANOTHER] |
| 6.87 | 5.41 | 6.87 | 6.28 / 5.99 / 5.41 | <0.6x | 0.45x | chordstream | 182 | 117 | 20.2 | 2.03 | 39.5 / 34.5 | 87 / 84 | 49 / 11 / 0 | 73 | 93.82 | Lime / Roaring Flame - Gleam of Aigis (超地獄級) |
| 6.88 | 5.35 | 6.88 | 6.27 / 5.96 / 5.34 | <0.6x | 0.50x | chordstream | 164 | 117 | 21.2 | 2.46 | 36.5 / 33.5 | 82 / 80 | 49 / 0 / 0 | 54 |  | るるりえーる / selene. - First Creation -Restart- |
| 6.89 | 5.50 | 6.89 | 6.33 / 6.05 / 5.50 | <0.6x | 0.50x | chordstream | 190 | 128 | 17.2 | 1.92 | 38.5 / 33.5 | 74 / 70 | 26 / 13 / 5 | 52 | 93.21 | Rune Caster - TYR [Nemesis] |
| 6.90 | 5.45 | 6.90 | 6.32 / 6.03 / 5.45 | <0.6x | 0.50x | chordstream | 182 | 156 | 21.1 | 2.67 | 38.5 / 34.5 | 87 / 84 | 33 / 0 / 16 | 39 | 94.67 | 黄泉路テヂーモ / 出前×篠乃ちよ / A - ロリキート |
| 6.90 | 5.54 | 6.90 | 6.36 / 6.08 / 5.54 | <0.6x | 0.50x | chordstream +tech | 200 | 109 | 20.6 | 2.07 | 38.5 / 33.0 | 89 / 82 | 30 / 8 / 15 | 68 |  | Cassius - ぼくらの惑星創造計画 -流星の双子- |
| 6.90 | 5.43 | 7.30 | 6.71 / 6.42 / 5.83 | <0.6x | 0.50x | jack +tech | 187 | 164 | 20.6 | 2.95 | 37.0 / 33.0 | 89 / 85 | 18 / 2 / 31 | 32 | 96.16 | Sound piercer feat.DAZBEE - 花たちに希望を -To the Future- |
| 6.90 | 5.43 | 6.90 | 6.31 / 6.02 / 5.43 | <0.6x | 0.50x | chordstream | 175 | 111 | 21.9 | 2.41 | 36.5 / 33.5 | 92 / 86 | 46 / 9 / 10 | 54 | 93.82 | void / obj:Tristan97 - Caelumize [Elah] |
| 6.92 | 5.39 | 6.92 | 6.31 / 6.00 / 5.39 | <0.6x | 0.50x | chordstream +tech | 250 | 115 | 18.7 | 2.65 | 38.0 / 34.5 | 87 / 84 | 33 / 1 / 3 | 23 |  | LeaF - Aleph-0 [Ω] |
| 6.92 | 5.41 | 6.92 | 6.31 / 6.01 / 5.41 | <0.6x | 0.50x | chordstream | 170* | 142 | 21.0 | 2.83 | 37.5 / 35.5 | 84 / 79 | 34 / 0 / 15 | 29 | 93.76 | ピヨスケ / air / selene. - P-ChicK-ParK(・◇・) -Not "ChickeN"!!!- |
| 6.97 | 5.52 | 7.37 | 6.79 / 6.50 / 5.92 | <0.6x | 0.50x | jack +tech | 120 | 136 | 17.5 | 2.78 | 38.0 / 34.0 | 88 / 82 | 23 / 1 / 26 | 23 | 86.32 | オカ研 - オカ研 [Four-Dimensional Space] |
| 6.98 | 5.48 | 6.98 | 6.38 / 6.08 / 5.48 | <0.6x | 0.50x | chordstream | 175 | 121 | 22.9 | 2.67 | 38.0 / 34.0 | 90 / 88 | 52 / 1 / 9 | 45 | 90.38 | ETIA. feat. Jenga - IKAROS [Q.E.D.] |
| 7.00 | 5.57 | 7.40 | 6.83 / 6.54 / 5.97 | <0.6x | 0.50x | jack | 150* | 131 | 20.8 | 3.46 | 36.5 / 31.5 | 89 / 84 | 5 / 0 / 57 | 17 | 94.32 | anubasu-anubasu / obj.7zs - Materialize Anything [Ground Fissure] |
| 7.00 | 5.52 | 7.00 | 6.41 / 6.12 / 5.53 | <0.6x | 0.50x | chordstream | 176 | 119 | 20.7 | 2.15 | 37.5 / 34.0 | 79 / 75 | 40 / 6 / 3 | 67 | 91.55 | ねこみりん feat.小宮真央×みゆ×えみゅう。 - オトゲラヴ！ [yumether] |
| 7.00 | 5.48 | 7.00 | 6.39 / 6.09 / 5.48 | <0.6x | 0.45x | chordstream | 165 | 128 | 21.4 | 2.76 | 40.0 / 35.0 | 92 / 87 | 50 / 0 / 8 | 36 |  | -45 obj.m - The ArcticLight[M] |
| 7.00 | 5.49 | 7.40 | 6.79 / 6.49 / 5.89 | <0.6x | 0.50x | jack | 191 | 124 | 22.7 | 3.22 | 36.5 / 34.5 | 95 / 86 | 30 / 0 / 33 | 27 | 96.60 | Feryquitous / obj:七海 - Strahv -Despair & Hope- |
| 7.03 | 5.54 | 7.03 | 6.44 / 6.14 / 5.54 | <0.6x | 0.50x | chordstream | 167 | 135 | 26.9 | 3.16 | 38.5 / 34.0 | 97 / 94 | 43 / 0 / 32 | 53 |  | BMS：Ｆ／Ａ１８　MIDI：た人　/ さ - 神さびた古戦場　～ Suwa Foughten Field　(HYPER) [[st_0]] |
| 7.05 | 5.50 | 7.05 | 6.43 / 6.12 / 5.50 | <0.6x | 0.50x | chordstream | 184 | 109 | 22.6 | 2.48 | 38.5 / 36.0 | 92 / 88 | 57 / 0 / 0 | 50 | 92.85 | sky_delta - Cryonix [Assault_fix] |
| 7.06 | 5.54 | 7.06 | 6.45 / 6.15 / 5.54 | <0.6x | 0.50x | chordstream | 187 | 123 | 22.0 | 2.40 | 38.5 / 33.0 | 88 / 82 | 49 / 0 / 8 | 46 |  | loz - Cinderella Cage -Trancecore Mix- [G] |
| 7.06 | 5.61 | 7.06 | 6.48 / 6.19 / 5.60 | <0.6x | 0.50x | chordstream | 200 | 109 | 17.8 | 1.78 | 39.0 / 34.0 | 82 / 77 | 29 / 18 / 0 | 74 | 91.59 | Arishima_Caprico + うまるつふり - 天ノ火～あめのひ～[天破壌砕] |
| 7.10 | 5.58 | 7.10 | 6.49 / 6.19 / 5.58 | <0.6x | 0.50x | chordstream | 164* | 149 | 18.0 | 2.41 | 36.5 / 34.0 | 74 / 70 | 36 / 0 / 1 | 42 | 91.19 | あとぅす - LiVEMeTAL[IRREGULAR] |
| 7.11 | 5.62 | 7.11 | 6.52 / 6.22 / 5.62 | <0.6x | 0.45x | chordstream | 182 | 153 | 20.7 | 2.29 | 40.0 / 35.0 | 86 / 78 | 48 / 0 / 0 | 58 | 94.70 | 篠螺悠那　obj:C4 - 物怪舞踏[土蜘蛛] |
| 7.13 | 5.57 | 7.13 | 6.50 / 6.19 / 5.57 | <0.6x | 0.50x | chordstream | 187 | 113 | 18.9 | 2.50 | 39.0 / 35.5 | 83 / 73 | 33 / 0 / 0 | 49 | 93.17 | NIKITA / obj:BAECON - RAPID STRIKE -Destroy them all!- |
| 7.13 | 5.57 | 7.13 | 6.50 / 6.19 / 5.57 | <0.6x | 0.50x | chordstream | 187* | 113 | 18.9 | 2.50 | 39.0 / 35.5 | 83 / 73 | 32 / 0 / 0 | 49 |  | NIKITA / obj:BAECON - RAPID STRIKE -Destroy them all!- |
| 7.16 | 5.55 | 7.16 | 6.52 / 6.19 / 5.55 | <0.6x | 0.50x | chordstream | 192 | 91 | 22.6 | 2.21 | 37.5 / 35.0 | 86 / 83 | 55 / 0 / 0 | 55 |  | Yu^ta - GREENS 2012 [Real Dark Matter] |
| 7.16 | 5.70 | 7.16 | 6.58 / 6.29 / 5.70 | <0.6x | 0.40x | chordstream | 210 | 151 | 17.7 | 2.29 | 44.5 / 33.0 | 87 / 80 | 29 / 1 / 11 | 37 | 94.13 | hapi⇒ / mute - Theme of "ULTIMATE IRIS" [FINAL-BATTLE] [[st_0]] |
| 7.16 | 5.63 | 7.16 | 6.54 / 6.24 / 5.62 | <0.6x | 0.50x | chordstream | 190 | 81 | 22.7 | 2.47 | 38.0 / 35.5 | 87 / 79 | 34 / 3 / 18 | 54 | 93.89 | ああああ / A - カウガールとおもちゃの拳銃 |
| 7.20 | 5.72 | 7.20 | 6.61 / 6.31 / 5.72 | <0.6x | 0.40x | chordstream | 210 | 151 | 17.7 | 2.29 | 44.5 / 33.0 | 87 / 80 | 31 / 0 / 9 | 37 | 92.20 | hapi - Theme of "ULTIMATE IRIS" (type-C edit) [FINAL-BATTLE] [[st_0] (NoSV)] |
| 7.20 | 5.72 | 7.20 | 6.61 / 6.31 / 5.72 | <0.6x | 0.40x | chordstream | 210* | 151 | 17.7 | 2.29 | 44.5 / 33.0 | 87 / 80 | 31 / 0 / 9 | 37 | 92.17 | hapi⇒ - Theme of "ULTIMATE IRIS" (type-C edit) [FINAL-BATTLE] |
| 7.21 | 5.71 | 7.61 | 7.01 / 6.71 / 6.11 | <0.6x | 0.50x | jack | 100 | 144 | 21.4 | 4.23 | 37.0 / 34.5 | 87 / 83 | 2 / 0 / 54 | 12 | 96.87 | Silentroom - NULCTRL [NUL] |
| 7.25 | 5.68 | 7.65 | 7.02 / 6.71 / 6.08 | <0.6x | 0.50x | jack | 190 | 101 | 19.2 | 3.20 | 38.0 / 36.0 | 89 / 86 | 6 / 0 / 41 | 23 | 94.88 | Est / A - macaron [わさび味] |
| 7.39 | 5.87 | 7.79 | 7.18 / 6.87 / 6.26 | <0.6x | 0.45x | jack | 244 | 110 | 21.5 | 3.01 | 41.5 / 35.0 | 88 / 84 | 14 / 1 / 44 | 18 | 88.58 | uma obj:kinoko - Angel Wing [LEGEND] |
| 7.49 | 5.91 | 7.49 | 6.86 / 6.54 / 5.91 | <0.6x | 0.45x | chordstream | 175 | 121 | 21.6 | 2.53 | 43.0 / 35.0 | 80 / 78 | 40 / 2 / 7 | 37 | 93.81 | ETIA. feat. Jenga - IKAROS [INFERNO] |

### st1 (167 charts)

| SR | HT SR | eSR | eSR at 0.9 / 0.85 / 0.75x | Rate → C | Wall rate | Type | BPM | Len s | nps | Chord | Peak / p90 | ≥16 / ≥19 % | CS / S / JK % | Thumb/min | Best / now | Chart |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5.12 | 4.05 | 5.42 | 4.99 / 4.77 / 4.34 | 0.65x | 0.70x | stream | 166 | 140 | 15.4 | 1.64 | 27.5 / 25.5 | 84 / 71 | 7 / 32 / 12 | 72 |  | 甘党マニア - antilife |
| 5.76 | 4.55 | 6.06 | 5.57 / 5.33 / 4.84 | <0.6x | 0.60x | stream | 162 | 203 | 17.0 | 1.59 | 31.0 / 27.0 | 80 / 65 | 8 / 31 / 5 | 100 |  | zun / yuyuko - 感情の摩天楼 ～ Cosmic Mind [PHANTASM] [[st_1]] |
| 5.79 | 4.53 | 6.09 | 5.59 / 5.34 / 4.83 | 0.60x | 0.60x | stream +tech | 244* | 128 | 18.4 | 1.18 | 31.5 / 28.5 | 84 / 74 | 0 / 59 / 0 | 126 |  | tarolabo/さ - Fireball [SABOTHER] |
| 5.83 | 4.64 | 5.83 | 5.35 / 5.11 / 4.63 | 0.60x | 0.60x | chordstream | 140 | 110 | 19.6 | 2.44 | 31.0 / 27.5 | 92 / 90 | 62 / 0 / 9 | 37 |  | tarolabo / obj:七海千秋 - ！？-Despair- |
| 5.91 | 4.64 | 6.21 | 5.70 / 5.45 / 4.94 | <0.6x | 0.60x | stream | 145 | 132 | 15.7 | 1.37 | 31.0 / 28.5 | 80 / 78 | 1 / 42 / 0 | 112 | 90.48 | 上杉うた with 星明 / obj:n - Canon (blazing summer mix) [mildelay] |
| 5.95 | 4.72 | 5.95 | 5.46 / 5.21 / 4.73 | 0.60x | 0.65x | chordstream | 147 | 111 | 22.2 | 2.46 | 30.0 / 27.0 | 91 / 88 | 74 / 0 / 1 | 57 | 90.73 | Ras / И - TURNDOWN [Excelsior] |
| 5.97 | 4.71 | 6.27 | 5.77 / 5.52 / 5.01 | <0.6x | 0.55x | stream | 450 | 126 | 23.0 | 1.96 | 34.0 / 29.0 | 93 / 89 | 36 / 38 / 0 | 102 | 92.37 | Irish Kappa / selene. - Death Opera -Eclipse- |
| 5.99 | 4.79 | 6.39 | 5.91 / 5.67 / 5.19 | <0.6x | 0.60x | jack | 120 | 130 | 19.0 | 2.91 | 32.0 / 30.0 | 83 / 80 | 5 / 0 / 53 | 24 | 93.51 | music:litmus* / bms: :Poin7less - Flashdance [Hexagon] |
| 6.00 | 4.76 | 6.00 | 5.50 / 5.25 / 4.75 | 0.60x | 0.60x | chordstream | 130 | 142 | 17.3 | 2.30 | 31.5 / 27.5 | 78 / 66 | 38 / 5 / 5 | 33 | 94.47 | shimizushi - BRILLIANT STAR ～煌星の雫～[SUPERNOVA] |
| 6.03 | 4.76 | 6.03 | 5.52 / 5.27 / 4.76 | 0.60x | 0.60x | chordstream | 144 | 160 | 20.8 | 2.49 | 31.0 / 28.5 | 93 / 92 | 69 / 1 / 0 | 39 | 92.82 | Is-m / obj. laner - adolescent person [depressive] |
| 6.11 | 4.76 | 6.11 | 5.57 / 5.30 / 4.77 | 0.60x | 0.55x | chordstream | 180 | 140 | 18.3 | 1.93 | 33.0 / 30.5 | 86 / 81 | 52 / 4 / 0 | 48 | 95.83 | ルゼ - ZEUS † 666 [Fatality] |
| 6.12 | 4.82 | 6.12 | 5.60 / 5.34 / 4.82 | 0.60x | 0.55x | chordstream | 150 | 154 | 21.1 | 2.39 | 33.5 / 31.5 | 90 / 82 | 58 / 0 / 0 | 61 | 92.91 | おみー / qtp13 - Fleeing Sunlight [Sunset] [[st_1]] |
| 6.12 | 4.82 | 6.12 | 5.60 / 5.34 / 4.82 | 0.60x | 0.55x | chordstream | 165 | 143 | 18.4 | 2.20 | 35.0 / 29.5 | 85 / 81 | 38 / 8 / 4 | 65 | 95.60 | Tetra≠Elemental / obj:BAECON - Ultimate Weapon [LAST BOSS] |
| 6.13 | 4.88 | 6.13 | 5.63 / 5.38 / 4.88 | <0.6x | 0.60x | chordstream | 120 | 106 | 18.6 | 2.77 | 30.5 / 27.0 | 92 / 86 | 51 / 2 / 18 | 38 | 94.64 | Manaka Takane feat.Nananao / obj:sbt - Once in my life [Kaiden House] |
| 6.16 | 4.88 | 6.46 | 5.95 / 5.70 / 5.19 | <0.6x | 0.55x | stream | 150 | 90 | 20.0 | 1.65 | 33.5 / 30.5 | 88 / 86 | 2 / 53 / 8 | 93 | 89.34 | momo★yama　(BGA:アカツキユウ) - JUMMER -Delayed- |
| 6.16 | 4.87 | 6.16 | 5.65 / 5.39 / 4.87 | <0.6x | 0.55x | chordstream | 138 | 116 | 20.9 | 2.56 | 33.5 / 30.0 | 91 / 89 | 57 / 0 / 12 | 48 | 92.02 | TiS feat. maho / obj. laner - Lucid Dreaming[キャワ] |
| 6.17 | 4.94 | 6.46 | 5.97 / 5.72 / 5.23 | <0.6x | 0.60x | stream +tech | 266* | 139 | 15.2 | 1.51 | 32.0 / 27.0 | 87 / 76 | 5 / 32 / 1 | 77 |  | NASA respekt for F. Chopin - 夜騒曲 op.Q-ν [Lapid Bullet] |
| 6.21 | 4.87 | 6.21 | 5.67 / 5.40 / 4.87 | 0.60x | 0.60x | chordstream | 190 | 114 | 18.5 | 2.06 | 32.0 / 29.5 | 82 / 75 | 47 / 0 / 0 | 80 | 95.14 | 諸星きらり/緒方智絵里 - 諸星きらりのハピハピ☆恋愛論だにぃ [SR] |
| 6.25 | 5.01 | 6.25 | 5.75 / 5.50 / 5.00 | <0.6x | 0.50x | chordstream | 271 | 126 | 17.7 | 2.25 | 36.0 / 28.5 | 75 / 71 | 34 / 6 / 10 | 36 | 92.99 | 立秋 feat.ちょこ / obj:七海千秋 - プナイプナイせんそう -LAST BOSS- |
| 6.26 | 4.99 | 6.26 | 5.75 / 5.50 / 4.99 | <0.6x | 0.65x | chordstream | 115 | 152 | 21.1 | 2.87 | 30.0 / 28.5 | 93 / 91 | 48 / 1 / 18 | 20 | 90.28 | Utuka - Puckish Angel [Gachimuchi] [[st_1]] |
| 6.26 | 5.01 | 6.26 | 5.76 / 5.50 / 5.00 | <0.6x | 0.60x | chordstream | 135 | 129 | 25.1 | 3.45 | 32.5 / 30.0 | 99 / 94 | 48 / 0 / 34 | 34 |  | SHK/さ - Reality [EX] |
| 6.27 | 4.93 | 6.27 | 5.74 / 5.47 / 4.94 | <0.6x | 0.60x | chordstream | 160 | 129 | 21.8 | 2.50 | 32.5 / 30.5 | 94 / 93 | 62 / 0 / 0 | 61 | 92.61 | Sakamiya feat.A.Dokuga - Epic Bellum -universum- [BattleGalaxy] |
| 6.29 | 5.01 | 6.29 | 5.78 / 5.53 / 5.02 | <0.6x | 0.55x | chordstream +tech | 271 | 128 | 18.4 | 2.56 | 34.0 / 30.0 | 82 / 78 | 33 / 3 / 18 | 23 | 92.73 | 立秋 feat.ちょこ / obj:七海 - プナイプナイげんそう～５人の並行世界から来たてるやまたちが世界を救う！？　プナイプナイinワンダーランド～ -LAST BOSS- |
| 6.30 | 4.97 | 6.30 | 5.77 / 5.50 / 4.97 | <0.6x | 0.55x | chordstream | 160 | 156 | 17.8 | 1.79 | 35.0 / 31.0 | 87 / 85 | 35 / 17 / 0 | 50 | 94.37 | Nakaiankow vs. Nakaith vs. suna / obj:NASA - The deepest place cannot be above the sky [loud scream] |
| 6.32 | 5.00 | 6.32 | 5.79 / 5.53 / 5.01 | <0.6x | 0.55x | chordstream +tech | 145 | 122 | 23.1 | 2.18 | 33.0 / 30.0 | 94 / 89 | 27 / 25 / 19 | 63 |  | kei_iwata - ゼイタクするまで抱きしめて [SEXY] |
| 6.35 | 5.03 | 6.35 | 5.82 / 5.56 / 5.03 | <0.6x | 0.55x | chordstream +tech | 170* | 128 | 17.7 | 2.22 | 33.5 / 30.5 | 85 / 80 | 35 / 6 / 2 | 50 | 91.97 | Yosk! / SubAtrist / И - FUTURE 1999 [FUTURE 2020] |
| 6.36 | 5.10 | 6.36 | 5.86 / 5.61 / 5.10 | <0.6x | 0.60x | chordstream +tech | 186* | 124 | 25.0 | 2.21 | 32.0 / 29.5 | 98 / 94 | 44 / 20 / 17 | 77 |  | MR Cannon - EAST GOLD (東金) |
| 6.37 | 5.01 | 6.37 | 5.83 / 5.55 / 5.01 | <0.6x | 0.50x | chordstream | 145 | 110 | 16.8 | 1.82 | 38.0 / 30.5 | 91 / 90 | 33 / 15 / 0 | 68 |  | LaValse - marine snow |
| 6.37 | 5.08 | 6.67 | 6.15 / 5.90 / 5.38 | <0.6x | 0.55x | stream +tech | 160 | 149 | 17.1 | 2.12 | 34.5 / 31.5 | 83 / 77 | 16 / 18 / 12 | 56 |  | ああああ / A - carnation [for expert] |
| 6.37 | 5.15 | 7.07 | 6.58 / 6.34 / 5.85 | <0.6x | 0.50x | stream +tech | 200 | 158 | 18.7 | 1.82 | 35.5 / 28.0 | 79 / 71 | 28 / 30 / 1 | 71 | 93.41 | bakamin / AAAAAAAA - Heart Melting Color [ ] |
| 6.38 | 4.99 | 6.38 | 5.82 / 5.55 / 4.99 | <0.6x | 0.60x | chordstream | 163* | 141 | 21.9 | 2.45 | 32.5 / 30.0 | 90 / 87 | 50 / 0 / 5 | 49 | 92.91 | witch\'s slave a.k.a. gmtn. / obj. AXION - 絶対なる殷賑の因果律 -the causality melody- [迷宮アルケミア] |
| 6.38 | 5.08 | 6.78 | 6.26 / 6.00 / 5.48 | <0.6x | 0.60x | jack | 130 | 120 | 20.6 | 2.91 | 32.5 / 30.0 | 84 / 80 | 3 / 0 / 54 | 26 | 91.93 | music:litmus* / bms: :Poin7less - Flashdance [Hexagon] |
| 6.38 | 5.12 | 6.38 | 5.88 / 5.62 / 5.12 | <0.6x | 0.50x | chordstream | 271 | 105 | 13.8 | 2.12 | 38.5 / 30.0 | 74 / 61 | 20 / 2 / 8 | 25 | no NM pass | 立秋 feat.ちょこ - プナイプナイたいそう [SP LAST BOSS] |
| 6.38 | 5.09 | 6.38 | 5.86 / 5.60 / 5.08 | <0.6x | 0.55x | chordstream | 140 | 132 | 18.6 | 2.30 | 33.5 / 31.0 | 82 / 70 | 37 / 4 / 5 | 37 | 93.63 | shimizushi - BRILLIANT STAR ～煌星の雫～[SUPERNOVA] |
| 6.39 | 5.11 | 6.39 | 5.88 / 5.62 / 5.11 | <0.6x | 0.55x | chordstream | 135 | 146 | 20.6 | 2.57 | 33.5 / 30.5 | 86 / 84 | 55 / 0 / 6 | 51 |  | Sakamiya feat.mirina - A-chasing-Y [Madness] |
| 6.40 | 5.04 | 6.40 | 5.86 / 5.58 / 5.04 | <0.6x | 0.55x | chordstream | 214* | 113 | 19.5 | 1.96 | 33.5 / 32.0 | 88 / 82 | 38 / 13 / 4 | 47 | 93.36 | MA$AKI /obj.z - Bangin' Dumpin' Rumble Bomber[OVERHEAT--] |
| 6.40 | 5.05 | 6.70 | 6.16 / 5.89 / 5.36 | <0.6x | 0.55x | stream +tech | 158* | 124 | 18.5 | 1.86 | 35.0 / 30.0 | 79 / 73 | 22 / 25 / 1 | 64 |  | xi　/差分　赤い人 - Parousia[ANOTHER＋] |
| 6.40 | 5.01 | 6.70 | 6.15 / 5.87 / 5.31 | <0.6x | 0.50x | stream | 175 | 121 | 20.1 | 1.67 | 37.5 / 30.5 | 90 / 74 | 21 / 31 / 0 | 100 | 95.07 | ESTi remixed by bbangsami / LeaH & SMIN / 差分　赤い人 - Ladymade corestar[DELAYMASTER] |
| 6.40 | 5.04 | 6.40 | 5.85 / 5.58 / 5.03 | <0.6x | 0.50x | chordstream | 165 | 163 | 19.3 | 2.55 | 35.5 / 31.0 | 91 / 87 | 47 / 0 / 8 | 22 |  | ROKINA - VEIN - Phantom Punisher [AWOKEN] |
| 6.45 | 5.25 | 6.85 | 6.37 / 6.13 / 5.65 | <0.6x | 0.60x | jack | 220 | 139 | 18.6 | 3.28 | 31.5 / 26.5 | 85 / 62 | 4 / 0 / 56 | 20 | 94.94 | Nurm - Lonely Hina |
| 6.46 | 5.12 | 6.46 | 5.92 / 5.66 / 5.12 | <0.6x | 0.50x | chordstream | 162 | 141 | 14.4 | 2.44 | 37.0 / 30.5 | 83 / 81 | 31 / 0 / 12 | 30 |  | eicateve - Vorota Collapse [Catastrophe] |
| 6.46 | 5.11 | 6.46 | 5.92 / 5.65 / 5.11 | <0.6x | 0.50x | chordstream | 146 | 107 | 16.1 | 2.32 | 39.0 / 30.0 | 76 / 62 | 31 / 0 / 3 | 32 |  | MILK / И - RAY (EXCELSIOR) |
| 6.46 | 5.03 | 6.46 | 5.89 / 5.60 / 5.03 | <0.6x | 0.55x | chordstream | 196 | 135 | 19.2 | 1.79 | 35.0 / 32.5 | 83 / 77 | 31 / 9 / 7 | 81 | 91.60 | 黒皇帝 - Chronostasis [Futabather] |
| 6.46 | 5.12 | 6.46 | 5.92 / 5.66 / 5.12 | <0.6x | 0.50x | chordstream +tech | 180 | 166 | 20.1 | 2.62 | 36.5 / 32.5 | 86 / 77 | 37 / 1 / 11 | 43 | 94.99 | ああああ / A - ひよっ子サンタと雪の街 [クリスマスの悪夢] |
| 6.47 | 5.09 | 6.47 | 5.92 / 5.65 / 5.10 | <0.6x | 0.50x | chordstream | 190 | 115 | 19.9 | 2.19 | 35.5 / 30.0 | 87 / 69 | 51 / 10 / 4 | 43 |  | LeaF / obj:Monsta - Arcanum Guardian[Monsther] |
| 6.47 | 5.17 | 6.47 | 5.95 / 5.69 / 5.17 | <0.6x | 0.50x | chordstream +tech | 250 | 122 | 20.6 | 2.09 | 35.5 / 31.0 | 91 / 89 | 31 / 28 / 2 | 50 | 88.69 | NIKITA / Optie - SCARY BANQUET -Extrication- |
| 6.48 | 5.14 | 6.78 | 6.24 / 5.98 / 5.44 | <0.6x | 0.50x | stream | 489 | 127 | 21.1 | 1.71 | 35.5 / 30.5 | 92 / 88 | 25 / 34 / 2 | 97 | 91.42 | 403 ERROR - FORBIDDEN -ANNIHILATION- |
| 6.48 | 5.05 | 6.48 | 5.91 / 5.63 / 5.06 | <0.6x | 0.50x | chordstream | 165 | 134 | 22.8 | 2.50 | 36.0 / 33.0 | 89 / 80 | 44 / 4 / 10 | 52 | 96.43 | sa10 / 少名 針妙丸 - VII  「輝く針の小人族~Little Princess」 |
| 6.48 | 5.01 | 6.48 | 5.89 / 5.60 / 5.01 | <0.6x | 0.55x | chordstream | 155 | 114 | 25.7 | 2.54 | 34.5 / 34.5 | 90 / 86 | 58 / 0 / 0 | 43 | 93.75 | Sakura Shinohara + Yuki Uchimura - Subjection Method [人を怒らせる方法] |
| 6.49 | 5.09 | 6.49 | 5.93 / 5.65 / 5.09 | <0.6x | 0.50x | chordstream | 152 | 112 | 24.6 | 2.53 | 36.5 / 33.0 | 96 / 95 | 81 / 1 / 1 | 52 |  | ETIA. / obj.fhyu - Damnation 565 [BWV] |
| 6.49 | 5.08 | 6.49 | 5.93 / 5.65 / 5.08 | <0.6x | 0.55x | chordstream | 176 | 128 | 21.5 | 1.99 | 35.0 / 31.0 | 86 / 78 | 45 / 4 / 0 | 93 | 93.39 | lixound - Break Through The Barrier [LIMITLESS] |
| 6.49 | 5.11 | 6.49 | 5.94 / 5.66 / 5.11 | <0.6x | 0.55x | chordstream +tech | 174 | 132 | 17.9 | 2.19 | 34.0 / 32.0 | 79 / 68 | 28 / 4 / 0 | 48 |  | テヅカ × Qayo - ニニ [Etude] |
| 6.50 | 5.21 | 6.90 | 6.39 / 6.13 / 5.62 | <0.6x | 0.55x | jack | 131 | 117 | 22.8 | 4.37 | 34.0 / 29.0 | 95 / 93 | 0 / 0 / 85 | 9 | 93.23 | sweet smeller / obj:ランダ - サクライロフワリ(puncture) |
| 6.51 | 5.17 | 6.51 | 5.97 / 5.71 / 5.17 | <0.6x | 0.55x | chordstream | 208 | 137 | 18.9 | 2.02 | 34.5 / 29.5 | 86 / 83 | 36 / 15 / 1 | 71 | 94.71 | otoshi.b × みゅい × はしたかさん × BAECON - Shiny☆Strike!!! [Oath to the Future] |
| 6.52 | 5.18 | 6.52 | 5.99 / 5.72 / 5.18 | <0.6x | 0.50x | chordstream | 160 | 123 | 23.7 | 2.01 | 35.5 / 31.5 | 95 / 93 | 49 / 23 / 0 | 77 |  | Omnipotenx /差分　赤い人 - PEACE BREAKER[INFELNO] |
| 6.53 | 5.20 | 6.53 | 6.00 / 5.74 / 5.21 | <0.6x | 0.50x | chordstream | 118* | 148 | 23.7 | 2.86 | 36.0 / 28.5 | 99 / 98 | 79 / 1 / 0 | 44 |  | sasakure.UK/さ - Pangaea[EX] |
| 6.53 | 5.12 | 6.53 | 5.97 / 5.69 / 5.12 | <0.6x | 0.55x | chordstream | 158 | 111 | 23.2 | 2.64 | 34.0 / 32.5 | 89 / 87 | 56 / 0 / 5 | 44 | 93.53 | SOMON - BRAIN HACKER [IMMORTAL] |
| 6.53 | 5.13 | 6.83 | 6.27 / 5.99 / 5.43 | <0.6x | 0.50x | stream | 265* | 132 | 19.8 | 1.97 | 37.0 / 31.0 | 92 / 83 | 16 / 27 / 2 | 64 | 91.41 | otoshi.b - Journey to the ∞BIT World [Celeritas] |
| 6.55 | 5.18 | 6.95 | 6.40 / 6.12 / 5.57 | <0.6x | 0.55x | jack | 140 | 112 | 19.8 | 2.38 | 34.5 / 32.0 | 89 / 87 | 15 / 9 / 27 | 40 |  | qfeileadh - スピカ [Supernova] |
| 6.55 | 5.22 | 6.55 | 6.02 / 5.75 / 5.22 | <0.6x | 0.55x | chordstream | 158 | 110 | 21.0 | 2.43 | 34.0 / 31.5 | 86 / 82 | 53 / 1 / 3 | 33 | no NM pass | Chitose / obj:Rian - Hazy moon[雷雨] |
| 6.56 | 5.25 | 6.96 | 6.44 / 6.18 / 5.66 | <0.6x | 0.50x | jack +tech | 100 | 142 | 19.1 | 3.35 | 36.0 / 30.0 | 94 / 92 | 14 / 0 / 49 | 28 |  | Kyuzo Sameura feat. a-m - Don't Make Me One -To The Future- |
| 6.58 | 5.24 | 6.58 | 6.05 / 5.78 / 5.24 | <0.6x | 0.55x | chordstream | 252 | 110 | 17.9 | 2.23 | 35.0 / 31.0 | 88 / 75 | 30 / 6 / 26 | 48 |  | 38k/obj：双六 - Blizzard[Fierce] |
| 6.58 | 5.23 | 6.98 | 6.44 / 6.17 / 5.63 | <0.6x | 0.55x | jack | 158 | 125 | 18.7 | 2.34 | 33.5 / 30.0 | 85 / 81 | 22 / 3 / 28 | 38 |  | Venstant - Pesante Killer[DEATH] |
| 6.59 | 5.18 | 6.59 | 6.03 / 5.74 / 5.18 | <0.6x | 0.55x | chordstream | 155* | 115 | 23.9 | 2.33 | 35.0 / 32.5 | 94 / 92 | 51 / 13 / 4 | 77 | 91.85 | Sakamiya feat.小宮真央 - Luna Express 2032 -Heaven- |
| 6.59 | 5.19 | 6.59 | 6.03 / 5.75 / 5.19 | <0.6x | 0.55x | chordstream | 148 | 143 | 20.6 | 2.74 | 34.0 / 31.0 | 83 / 83 | 53 / 0 / 0 | 30 | 93.09 | Syatten / obj:BAECON - beyond the limit -limit7- |
| 6.59 | 5.23 | 6.59 | 6.04 / 5.77 / 5.23 | <0.6x | 0.50x | chordstream | 120 | 116 | 20.5 | 3.16 | 36.5 / 34.0 | 95 / 94 | 39 / 0 / 26 | 23 | 92.73 | Naukorin - Luv of Magical Synth [サテラ×ステラ] |
| 6.59 | 5.20 | 6.59 | 6.03 / 5.76 / 5.20 | <0.6x | 0.50x | chordstream | 155 | 149 | 28.3 | 2.99 | 36.5 / 32.0 | 99 / 98 | 83 / 0 / 8 | 64 |  | beatMARIO / obj:muscleMEN - 少女の檻 "Last Night, Last Dancing." |
| 6.61 | 5.44 | 6.61 | 6.14 / 5.91 / 5.44 | <0.6x | 0.55x | chordstream +tech | 160 | 129 | 23.1 | 2.29 | 35.0 / 31.5 | 96 / 94 | 36 / 18 / 15 | 69 | 93.59 | qfeileadh - シレノ [DILUVIAL] |
| 6.62 | 5.18 | 6.62 | 6.04 / 5.76 / 5.18 | <0.6x | 0.55x | chordstream | 170 | 122 | 23.2 | 2.50 | 35.0 / 33.5 | 94 / 94 | 62 / 0 / 0 | 65 | 92.57 | Sakamiya feat.A.Dokuga - Epic Bellum -universum- [BattleGalaxy] |
| 6.64 | 5.33 | 6.64 | 6.11 / 5.85 / 5.32 | <0.6x | 0.50x | chordstream | 136 | 115 | 21.6 | 2.84 | 38.5 / 31.5 | 88 / 82 | 47 / 0 / 9 | 33 | 92.59 | qfeileadh feat.レゾナンスもえこ - Prismrose [SP CATACLYSM] |
| 6.66 | 5.20 | 6.66 | 6.08 / 5.78 / 5.20 | <0.6x | 0.50x | chordstream | 166 | 149 | 25.0 | 2.81 | 35.5 / 35.0 | 96 / 95 | 72 / 0 / 0 | 47 | 92.77 | MiKaDo feat.GUMI obj:EGRET. - R.I.P My Pudding! [フィジカル横プリン式] |
| 6.66 | 5.34 | 6.66 | 6.13 / 5.87 / 5.34 | <0.6x | 0.50x | chordstream +tech | 212 | 139 | 20.2 | 2.20 | 38.5 / 32.0 | 86 / 79 | 39 / 6 / 12 | 49 |  | uma vs. モリモリあつし - Re:End of a Dream [Fw:Life] |
| 6.66 | 5.27 | 6.66 | 6.10 / 5.82 / 5.27 | <0.6x | 0.50x | chordstream +tech | 126* | 137 | 20.6 | 1.91 | 37.0 / 30.5 | 89 / 81 | 28 / 27 / 0 | 79 |  | BOKKEN PINK / 差分 赤い人 - eth剣[INFELNO] |
| 6.67 | 5.24 | 6.67 | 6.10 / 5.81 / 5.24 | <0.6x | 0.50x | chordstream | 158 | 134 | 27.3 | 2.55 | 36.5 / 33.0 | 100 / 99 | 71 / 1 / 9 | 60 |  | Chino / obj;NoName - Espresso Shots (ぴょんぴょん) |
| 6.67 | 5.20 | 6.67 | 6.08 / 5.79 / 5.20 | <0.6x | 0.55x | chordstream | 206 | 105 | 20.1 | 2.06 | 34.5 / 31.5 | 82 / 75 | 47 / 0 / 0 | 87 | 87.55 | 諸星きらり/緒方智絵里 - 諸星きらりのハピハピ☆恋愛論だにぃ [SR] |
| 6.67 | 5.30 | 6.67 | 6.12 / 5.84 / 5.29 | <0.6x | 0.55x | chordstream | 133 | 96 | 20.7 | 2.77 | 34.0 / 30.5 | 93 / 90 | 51 / 2 / 18 | 44 | 92.99 | Manaka Takane feat.Nananao / obj:sbt - Once in my life [Kaiden House] |
| 6.68 | 5.33 | 6.68 | 6.14 / 5.87 / 5.33 | <0.6x | 0.50x | chordstream | 173 | 151 | 15.4 | 2.66 | 37.5 / 31.5 | 78 / 68 | 23 / 0 / 10 | 25 |  | bj.HaLo / obj:夢瑠 - 撃墜-HELL AIR FORCE- [EXTRA] |
| 6.68 | 5.30 | 7.08 | 6.53 / 6.25 / 5.70 | <0.6x | 0.55x | jack | 252 | 114 | 18.7 | 2.67 | 34.5 / 31.5 | 87 / 83 | 9 / 0 / 43 | 37 |  | Roy Mikelate - Everybody Pumc Kin Jump! [ATLANTIC GIANT] |
| 6.70 | 5.26 | 6.70 | 6.13 / 5.84 / 5.27 | <0.6x | 0.50x | chordstream | 170 | 114 | 21.6 | 2.28 | 37.0 / 33.5 | 90 / 85 | 55 / 1 / 2 | 76 | 92.72 | 髭姫 feat.しゆ＆橘花音＆えみゅう。 - 私たちの恋は観音開き (†れじぇんだりあ) |
| 6.73 | 5.31 | 6.73 | 6.16 / 5.88 / 5.31 | <0.6x | 0.55x | chordstream | 239 | 113 | 17.9 | 2.32 | 35.0 / 29.0 | 81 / 76 | 26 / 1 / 14 | 40 |  | ZUMMER - Tavatar Of Darkness -fw. MC TUMMER- [Nemesis_fix] |
| 6.73 | 5.31 | 6.73 | 6.16 / 5.88 / 5.31 | <0.6x | 0.50x | chordstream | 175 | 113 | 22.2 | 2.05 | 38.5 / 30.5 | 87 / 76 | 44 / 12 / 1 | 79 | 93.55 | zest:rave / obj:BAECON - H.S : Hadron Strike[7key EXTEND] |
| 6.73 | 5.30 | 6.73 | 6.16 / 5.87 / 5.30 | <0.6x | 0.50x | chordstream | 175 | 153 | 20.5 | 2.55 | 36.5 / 31.0 | 91 / 87 | 46 / 0 / 9 | 24 | 92.18 | ROKINA - VEIN - Phantom Punisher [AWOKEN] |
| 6.74 | 5.29 | 6.74 | 6.16 / 5.87 / 5.29 | <0.6x | 0.50x | chordstream | 170 | 124 | 28.5 | 2.52 | 37.0 / 33.0 | 99 / 99 | 93 / 0 / 0 | 72 | 91.83 | DJ.Deplorer with DJ.EmeralD / obj:夢瑠 - Surfacing Ship -SpeedRush RMX- [EXTRA] |
| 6.74 | 5.28 | 6.74 | 6.15 / 5.86 / 5.28 | <0.6x | 0.50x | chordstream | 165 | 143 | 26.8 | 2.42 | 37.5 / 34.5 | 97 / 96 | 71 / 1 / 0 | 69 | 90.59 | Kinato - T.S : Terminal Strike[GOD] |
| 6.74 | 5.34 | 7.14 | 6.58 / 6.30 / 5.74 | <0.6x | 0.50x | jack | 172 | 109 | 22.9 | 2.48 | 37.5 / 31.5 | 85 / 78 | 21 / 2 / 31 | 59 | 95.36 | 山蝙蝠ホールディングス - ほしぞら遊覧飛行 [Andromeda] |
| 6.75 | 5.30 | 6.75 | 6.17 / 5.88 / 5.29 | <0.6x | 0.50x | chordstream | 210 | 140 | 21.6 | 2.25 | 37.5 / 35.0 | 93 / 87 | 31 / 7 / 14 | 60 | 90.52 | Cosmograph / yusi. - ELIMINATOR [Despair] |
| 6.76 | 5.40 | 6.76 | 6.22 / 5.95 / 5.41 | <0.6x | 0.50x | chordstream | 205 | 131 | 22.4 | 2.35 | 38.5 / 30.5 | 94 / 85 | 58 / 8 / 7 | 51 | 93.55 | 翡乃イスカ - ULTRA MEGA HAPPY PARTY!!! [Euphoric] |
| 6.76 | 5.30 | 6.76 | 6.18 / 5.89 / 5.30 | <0.6x | 0.50x | chordstream | 185 | 128 | 20.6 | 2.20 | 37.5 / 32.5 | 91 / 84 | 41 / 9 / 4 | 73 | 93.31 | Tetra≠Elemental / obj:BAECON - Ultimate Weapon [LAST BOSS] |
| 6.76 | 5.34 | 6.76 | 6.19 / 5.91 / 5.34 | <0.6x | 0.50x | chordstream | 224 | 146 | 20.6 | 1.96 | 36.5 / 31.0 | 85 / 76 | 37 / 15 / 0 | 77 | 92.11 | ああああ - ☆をかけるアドベンチャー ～ we are forever friends! ～ |
| 6.76 | 5.38 | 6.76 | 6.20 / 5.93 / 5.37 | <0.6x | 0.45x | chordstream | 144 | 123 | 23.2 | 2.64 | 40.0 / 31.5 | 93 / 89 | 70 / 0 / 1 | 70 |  | パンダ７７号 / obj.7zs - HOOKER [Gratte Ciel] |
| 6.78 | 5.36 | 6.78 | 6.21 / 5.93 / 5.36 | <0.6x | 0.50x | chordstream | 178 | 140 | 18.8 | 2.27 | 36.0 / 32.0 | 77 / 75 | 43 / 0 / 4 | 49 | 92.97 | nmk feat.橘花音 / obj:夢瑠 - Awaking Beat-From the next generation- [yumether] |
| 6.78 | 5.30 | 6.78 | 6.19 / 5.89 / 5.30 | <0.6x | 0.50x | chordstream | 200* | 114 | 20.6 | 1.86 | 36.5 / 35.0 | 89 / 82 | 38 / 13 / 0 | 84 | 90.14 | Yu^ta /obj.amirn - ShootingStar[MoonStrike!!] |
| 6.79 | 5.32 | 6.79 | 6.20 / 5.91 / 5.32 | <0.6x | 0.50x | chordstream | 170* | 137 | 26.6 | 2.47 | 37.0 / 32.5 | 97 / 95 | 62 / 2 / 13 | 69 | 95.04 | SioN / 篠乃ちよ - 心壊のアガルマトフィリア[despair] |
| 6.81 | 5.34 | 6.81 | 6.22 / 5.93 / 5.34 | <0.6x | 0.50x | chordstream | 170* | 164 | 25.2 | 2.62 | 36.5 / 34.0 | 93 / 87 | 53 / 0 / 14 | 56 | 92.05 | 鳩 / obj:muscleMEN - Alastor [Dead End] |
| 6.82 | 5.30 | 6.82 | 6.21 / 5.91 / 5.31 | <0.6x | 0.50x | chordstream | 165 | 123 | 25.5 | 2.94 | 38.0 / 36.0 | 94 / 91 | 61 / 0 / 0 | 43 |  | litmus* ft. ずんだもん & 春日部つむぎ / らんだもん - ZundaVPN [RandaVPN] [[st_1]] |
| 6.82 | 5.33 | 6.82 | 6.23 / 5.93 / 5.33 | <0.6x | 0.50x | chordstream | 170* | 130 | 25.9 | 3.01 | 39.0 / 34.0 | 97 / 91 | 46 / 0 / 24 | 38 |  | がむつ氏 + けえ氏/さ - dolorosa melodia　-EX- |
| 6.82 | 5.34 | 6.82 | 6.23 / 5.93 / 5.34 | <0.6x | 0.50x | chordstream | 190 | 116 | 22.6 | 2.47 | 36.5 / 33.0 | 90 / 89 | 6 / 0 / 2 | 56 | 93.59 | NIKITA / misokabocha / 差分 赤い人 - 夢、幻。 [INFERNO] |
| 6.83 | 5.49 | 6.83 | 6.29 / 6.02 / 5.49 | <0.6x | 0.50x | chordstream | 145 | 175 | 16.9 | 2.48 | 36.5 / 31.5 | 89 / 88 | 35 / 1 / 4 | 25 |  | narve arranged by FMN - the sorrow of the islands (melodious7) |
| 6.83 | 5.39 | 6.83 | 6.25 / 5.96 / 5.38 | <0.6x | 0.50x | chordstream +tech | 158 | 134 | 22.1 | 2.50 | 37.0 / 33.0 | 87 / 86 | 53 / 0 / 3 | 35 | 91.11 | Valentina G. - your gaze [nightscape] |
| 6.84 | 5.39 | 6.84 | 6.26 / 5.97 / 5.38 | <0.6x | 0.50x | chordstream | 192* | 133 | 19.7 | 2.24 | 36.0 / 32.5 | 87 / 81 | 40 / 5 / 4 | 49 |  | Mastermind(xi+nora2r) - Dreadnought [LastMoment] |
| 6.85 | 5.60 | 7.25 | 6.75 / 6.50 / 6.00 | <0.6x | 0.55x | jack | 240 | 127 | 20.3 | 3.28 | 35.0 / 29.5 | 94 / 86 | 4 / 0 / 56 | 23 | 92.69 | Nurm - Lonely Hina |
| 6.85 | 5.44 | 6.85 | 6.29 / 6.00 / 5.44 | <0.6x | 0.50x | chordstream | 172 | 168 | 24.9 | 3.03 | 38.5 / 31.5 | 98 / 94 | 41 / 0 / 30 | 39 | 96.94 | H2SO4/DiodeP/Polymath9 feat. Mo - C.T.C. [c.t.c.] |
| 6.86 | 5.42 | 6.86 | 6.28 / 6.00 / 5.42 | <0.6x | 0.50x | chordstream | 180 | 86 | 23.9 | 2.39 | 38.0 / 36.0 | 96 / 84 | 47 / 3 / 1 | 68 |  | ねこみりん feat.みゆ / obj:MineC24 - 先天性エゴサ依存症候群 [Twitch TV] |
| 6.86 | 5.34 | 6.86 | 6.25 / 5.95 / 5.34 | <0.6x | 0.50x | chordstream | 175 | 100 | 27.6 | 2.83 | 36.5 / 34.0 | 96 / 94 | 70 / 0 / 2 | 48 | 94.70 | beatMARIO / tomsfir / selene. - Last! Least! Regrets!! -Heaven- |
| 6.87 | 5.38 | 6.87 | 6.28 / 5.98 / 5.39 | <0.6x | 0.50x | chordstream | 178 | 114 | 24.2 | 2.45 | 36.5 / 32.5 | 92 / 87 | 64 / 2 / 3 | 50 | 93.90 | nmk feat.橘花音 - Electric Emotion -Negative Emotion- |
| 6.87 | 5.41 | 6.87 | 6.29 / 6.00 / 5.41 | <0.6x | 0.50x | chordstream | 162* | 132 | 21.4 | 2.48 | 37.0 / 32.5 | 94 / 93 | 62 / 1 / 3 | 43 |  | xenothium remixed by gmtn./差分　赤い人 - 幸なる旋律-the solitary melody-[INFERNO] |
| 6.87 | 5.37 | 6.87 | 6.27 / 5.97 / 5.37 | <0.6x | 0.50x | chordstream | 180* | 96 | 22.0 | 2.60 | 37.5 / 36.0 | 95 / 93 | 58 / 0 / 0 | 55 | 85.73 | LS (feat. eFeL / mov. masqerade) / obj:半熟 - Cassiopeia [7 穴座] |
| 6.87 | 5.45 | 6.87 | 6.30 / 6.02 / 5.45 | <0.6x | 0.50x | chordstream | 160 | 122 | 23.4 | 2.88 | 35.5 / 33.0 | 93 / 86 | 51 / 0 / 10 | 47 | 94.54 | Tanchiky / selene. - ENERGY SYNERGY MATRIX -REVOLUTIONS- |
| 6.87 | 5.37 | 6.87 | 6.27 / 5.97 / 5.37 | <0.6x | 0.50x | chordstream | 80 | 96 | 22.0 | 2.60 | 37.5 / 36.0 | 95 / 93 | 56 / 0 / 0 | 55 | 88.13 | LS (feat. eFeL / mov. masqerade) / obj: - Cassiopeia [7 ] |
| 6.87 | 5.42 | 6.87 | 6.29 / 6.00 / 5.42 | <0.6x | 0.50x | chordstream | 190* | 147 | 18.1 | 2.07 | 37.5 / 32.5 | 82 / 76 | 34 / 12 / 0 | 61 |  | 綾地寧々 - START-RESTART -O2therEX- |
| 6.87 | 5.37 | 6.87 | 6.27 / 5.97 / 5.36 | <0.6x | 0.50x | chordstream | 170 | 111 | 24.2 | 2.56 | 36.5 / 35.0 | 91 / 84 | 55 / 0 / 0 | 28 | 90.10 | ノクティス・江口・チェラム - ヒメタイプ [Excelsior_Fix] |
| 6.88 | 5.36 | 6.88 | 6.27 / 5.97 / 5.36 | <0.6x | 0.50x | chordstream | 180 | 112 | 23.0 | 2.45 | 39.0 / 36.0 | 95 / 93 | 59 / 1 / 0 | 60 | 93.72 | Nizikawa - Maxi -Heaven- |
| 6.88 | 5.38 | 6.88 | 6.28 / 5.98 / 5.37 | <0.6x | 0.50x | chordstream | 180 | 109 | 22.5 | 2.15 | 37.5 / 35.5 | 93 / 91 | 51 / 6 / 0 | 76 | 94.44 | tdef / ZUN - the moon as seen from the void (GOD) |
| 6.88 | 5.45 | 6.88 | 6.31 / 6.02 / 5.44 | <0.6x | 0.50x | chordstream +tech | 170 | 117 | 18.3 | 2.39 | 39.0 / 33.5 | 86 / 80 | 25 / 9 / 22 | 62 | 91.75 | ETIA. feat. Jenga - On And On!! [Initiator] |
| 6.88 | 5.48 | 6.88 | 6.32 / 6.04 / 5.48 | <0.6x | 0.50x | chordstream | 200 | 112 | 18.5 | 2.01 | 36.5 / 32.5 | 82 / 73 | 35 / 6 / 3 | 58 | 93.25 | callasoiled / obj. AXION - FUELBLOODS (KF) |
| 6.89 | 5.40 | 6.89 | 6.29 / 5.99 / 5.39 | <0.6x | 0.50x | chordstream | 168 | 118 | 22.9 | 2.66 | 37.0 / 35.5 | 88 / 85 | 56 / 1 / 1 | 37 | 92.16 | nmk feat.橘花音 - 永劫綺譚の純潔葬花 -Yellow Lily- |
| 6.92 | 5.44 | 6.92 | 6.33 / 6.03 / 5.44 | <0.6x | 0.50x | chordstream | 178 | 131 | 20.9 | 2.42 | 36.5 / 33.5 | 84 / 79 | 38 / 4 / 10 | 58 | 94.60 | tanacoro / BGA:musao,wars,M.Takezaki / obj:夢瑠 - Dark Sky [yumether] |
| 6.92 | 5.41 | 6.92 | 6.32 / 6.02 / 5.41 | <0.6x | 0.50x | chordstream | 170* | 123 | 17.5 | 2.57 | 38.5 / 35.0 | 75 / 71 | 34 / 2 / 0 | 40 | 92.68 | どうぶつビスケッツ×PPP×Kamisaka - ようこそジャパリパークへ -KCG Mix- [ゴリラのフレンズ] |
| 6.92 | 5.44 | 6.92 | 6.33 / 6.03 / 5.44 | <0.6x | 0.50x | chordstream | 170 | 136 | 21.9 | 2.11 | 37.5 / 34.5 | 95 / 91 | 47 / 8 / 1 | 78 |  | LV.4 - Angel dust -C17H25N- |
| 6.92 | 5.53 | 6.92 | 6.36 / 6.08 / 5.53 | <0.6x | 0.45x | chordstream | 275 | 108 | 19.6 | 2.36 | 40.0 / 32.0 | 88 / 87 | 33 / 6 / 16 | 53 | 89.86 | sak feat.みゅい - ハニエルのうた [EXTRA+] |
| 6.93 | 5.39 | 6.93 | 6.32 / 6.01 / 5.40 | <0.6x | 0.50x | chordstream | 180 | 96 | 25.9 | 2.63 | 39.0 / 37.0 | 91 / 89 | 59 / 0 / 4 | 38 | 87.73 | arranged by Yamajet - Lapis -The Heavens Remix- [Reminiscence] |
| 6.93 | 5.47 | 6.93 | 6.35 / 6.05 / 5.47 | <0.6x | 0.45x | chordstream | 184 | 139 | 15.7 | 2.38 | 39.5 / 35.0 | 90 / 86 | 40 / 1 / 4 | 34 | 94.06 | Venstant - Arioso Killer [Howling] |
| 6.93 | 5.42 | 6.93 | 6.33 / 6.02 / 5.42 | <0.6x | 0.50x | chordstream | 186 | 145 | 21.8 | 2.22 | 38.0 / 34.5 | 84 / 78 | 43 / 4 / 0 | 70 |  | ああああ + 翡乃イスカ / A - ha＠ppy s＠mmer v＠c＠tion!![unha＠ppy s＠mmer v＠c＠tion!!] |
| 6.93 | 5.57 | 6.93 | 6.38 / 6.11 / 5.57 | <0.6x | 0.45x | chordstream | 200 | 139 | 22.8 | 2.17 | 41.5 / 32.0 | 89 / 85 | 30 / 10 / 22 | 60 | 94.38 | kei_iwata - フロンティア↑↑エクスプローラー [GALAXY] |
| 6.93 | 5.45 | 6.93 | 6.34 / 6.04 / 5.45 | <0.6x | 0.50x | chordstream | 170 | 128 | 24.3 | 2.42 | 37.5 / 33.0 | 93 / 86 | 54 / 1 / 3 | 41 |  | sun3 vs EXCALIpUR / BGA:Johnny - Cross breed -Frozen Blaze- |
| 6.94 | 5.48 | 7.64 | 7.06 / 6.76 / 6.18 | <0.6x | 0.50x | jack +tech | 105 | 147 | 18.4 | 2.99 | 38.5 / 34.0 | 89 / 85 | 14 / 0 / 31 | 25 |  | Silentroom × 駿 / selene. - GAMEBOY -TO THE FUTURE- |
| 6.95 | 5.47 | 6.95 | 6.36 / 6.06 / 5.47 | <0.6x | 0.50x | chordstream | 188 | 119 | 21.4 | 2.15 | 39.0 / 33.5 | 94 / 85 | 46 / 7 / 3 | 81 |  | Ark-Z / BAECON - 幽雅に開け、青空の扉 -EXUSIA- |
| 6.95 | 5.43 | 6.95 | 6.34 / 6.04 / 5.43 | <0.6x | 0.50x | chordstream | 190 | 106 | 22.6 | 2.32 | 36.5 / 34.5 | 91 / 89 | 55 / 9 / 0 | 70 |  | BTB - Creamy Sky [はっぴぃ↑↑] |
| 6.96 | 5.47 | 6.96 | 6.36 / 6.06 / 5.46 | <0.6x | 0.50x | chordstream | 180 | 141 | 22.3 | 2.51 | 38.0 / 36.0 | 87 / 80 | 24 / 2 / 22 | 48 | 93.82 | er - いじわるプリンセス [どたばた] |
| 7.00 | 5.57 | 7.30 | 6.73 / 6.44 / 5.87 | <0.6x | 0.45x | stream +tech | 200 | 112 | 19.8 | 1.84 | 40.0 / 33.5 | 96 / 93 | 26 / 30 / 0 | 75 |  | uet / obj:C4 + rat - Anarchist [Libertarian] |
| 7.01 | 5.51 | 7.01 | 6.41 / 6.11 / 5.50 | <0.6x | 0.50x | chordstream | 175 | 111 | 28.7 | 2.71 | 39.0 / 33.0 | 97 / 96 | 88 / 0 / 0 | 55 | no NM pass | yuki.s/obj:飛脚 - Colorful Dream[紫外線] |
| 7.04 | 5.51 | 7.04 | 6.43 / 6.12 / 5.51 | <0.6x | 0.50x | chordstream | 178 | 116 | 23.3 | 2.90 | 36.5 / 34.0 | 94 / 93 | 43 / 2 / 9 | 51 | 94.11 | SHIKI / 真紅 - Pure Ruby [名なしの森] |
| 7.04 | 5.51 | 7.04 | 6.43 / 6.13 / 5.52 | <0.6x | 0.50x | chordstream | 175 | 118 | 23.6 | 2.88 | 37.5 / 34.5 | 92 / 90 | 47 / 0 / 17 | 45 |  | 五条下位＆仲村芽衣子 // movie: kagi55x - fragment of tears [dilacerant] |
| 7.04 | 5.50 | 7.04 | 6.43 / 6.12 / 5.50 | <0.6x | 0.50x | chordstream | 180 | 108 | 27.6 | 2.54 | 39.0 / 36.5 | 92 / 92 | 64 / 0 / 6 | 72 | 85.45 | 秋山 澪/obj:BAECON - 水晶世界 ～Fracture～ [MANIAC] |
| 7.05 | 5.50 | 7.05 | 6.43 / 6.12 / 5.51 | <0.6x | 0.45x | chordstream | 180 | 111 | 21.7 | 2.41 | 39.5 / 36.0 | 91 / 87 | 43 / 0 / 6 | 58 |  | wa. / deadblue238 / obj:秘密 - Lieselotte [Hi] |
| 7.05 | 5.54 | 7.05 | 6.44 / 6.14 / 5.53 | <0.6x | 0.45x | chordstream | 180 | 136 | 20.0 | 2.36 | 41.0 / 35.5 | 87 / 84 | 36 / 0 / 12 | 45 | 93.64 | 佐久間まゆ / 星輝子 / 遊佐こずえ - 恋愛シンドローム -ふしぎなちから- |
| 7.07 | 5.61 | 7.07 | 6.49 / 6.19 / 5.61 | <0.6x | 0.45x | chordstream +tech | 200 | 150 | 22.3 | 2.62 | 39.5 / 34.5 | 87 / 78 | 37 / 1 / 10 | 50 | 93.54 | ああああ / A - ひよっ子サンタと雪の街 [クリスマスの悪夢] |
| 7.07 | 5.63 | 7.07 | 6.50 / 6.21 / 5.63 | <0.6x | 0.45x | chordstream | 196 | 116 | 23.8 | 2.37 | 41.0 / 33.0 | 92 / 89 | 54 / 4 / 3 | 63 |  | lazward/obj:RAICA - Re*incarnacion[BLACK RAITHER] |
| 7.07 | 5.56 | 7.07 | 6.47 / 6.16 / 5.56 | <0.6x | 0.50x | chordstream | 185 | 145 | 21.6 | 2.55 | 39.0 / 34.0 | 92 / 90 | 46 / 0 / 9 | 26 | 93.17 | ROKINA - VEIN - Phantom Punisher [AWOKEN] |
| 7.08 | 5.58 | 7.08 | 6.48 / 6.18 / 5.58 | <0.6x | 0.50x | chordstream | 200 | 135 | 20.6 | 2.34 | 38.0 / 35.0 | 84 / 76 | 28 / 3 / 8 | 56 | 94.17 | otoshi.b - Absolute Future [Fortunately] |
| 7.08 | 5.62 | 7.49 | 6.91 / 6.61 / 6.03 | <0.6x | 0.45x | jack | 116 | 91 | 16.8 | 2.98 | 41.0 / 32.0 | 79 / 78 | 2 / 0 / 39 | 11 |  | ETIA. feat.Jenga - Love Blood [BLOODY+] |
| 7.11 | 5.55 | 7.11 | 6.49 / 6.17 / 5.55 | <0.6x | 0.50x | chordstream | 175 | 107 | 21.1 | 2.24 | 39.0 / 35.5 | 82 / 80 | 33 / 6 / 5 | 52 |  | Nizikawa feat. nayuta / selene. - Babel -The Tower- |
| 7.12 | 5.63 | 7.12 | 6.52 / 6.23 / 5.63 | <0.6x | 0.45x | chordstream | 195 | 125 | 23.2 | 2.33 | 40.5 / 35.5 | 92 / 85 | 50 / 4 / 0 | 66 | 91.35 | おみー(卯月) / U - Blooming Jump! [ケッコンカッコカリ] |
| 7.13 | 5.57 | 7.13 | 6.51 / 6.20 / 5.57 | <0.6x | 0.50x | chordstream | 185 | 145 | 20.4 | 2.32 | 39.0 / 36.0 | 84 / 83 | 39 / 0 / 0 | 54 | 94.69 | Is-m - SAVE The World -starlight,more Colors- [Who has lost his tail?] |
| 7.14 | 5.62 | 7.14 | 6.53 / 6.23 / 5.62 | <0.6x | 0.45x | chordstream | 195 | 130 | 22.5 | 2.12 | 41.0 / 34.0 | 90 / 78 | 33 / 7 / 2 | 65 |  | straw + Laf_R - ネレーヌの滝 -Fall of Nereene-[KORATHER！(`o´)] |
| 7.14 | 5.58 | 7.14 | 6.52 / 6.21 / 5.58 | <0.6x | 0.45x | chordstream | 185 | 119 | 25.5 | 2.50 | 39.5 / 36.5 | 96 / 88 | 45 / 4 / 11 | 58 | 94.35 | sa10 / 少名 針妙丸 - VII  「輝く針の小人族~Little Princess」 |
| 7.17 | 5.60 | 7.17 | 6.54 / 6.23 / 5.60 | <0.6x | 0.45x | chordstream | 180* | 112 | 25.8 | 2.90 | 39.5 / 38.5 | 92 / 90 | 60 / 0 / 7 | 58 |  | かおみりん feat.こもも×みゆ - ねぇ？メイドさんはみんな忠実だと思う？[殴り拷問] |
| 7.17 | 5.60 | 7.17 | 6.54 / 6.23 / 5.60 | <0.6x | 0.45x | chordstream | 120 | 112 | 25.8 | 2.90 | 39.5 / 38.5 | 92 / 90 | 59 / 0 / 5 | 58 | 93.44 | feat. - [] |
| 7.17 | 5.64 | 7.17 | 6.56 / 6.25 / 5.64 | <0.6x | 0.45x | chordstream | 176 | 120 | 29.5 | 2.74 | 41.0 / 33.5 | 100 / 98 | 87 / 0 / 0 | 50 | 91.96 | しらいし/さ - 硬核機動 [EX] |
| 7.19 | 5.70 | 7.19 | 6.59 / 6.30 / 5.70 | <0.6x | 0.40x | chordstream | 90 | 144 | 18.1 | 2.26 | 43.5 / 34.5 | 90 / 87 | 31 / 11 / 0 | 61 |  | 削除 feat. Nikki Simmons / obj:七海千秋 - Destr0yer -Last Song- |
| 7.19 | 5.64 | 7.19 | 6.57 / 6.26 / 5.65 | <0.6x | 0.50x | chordstream | 86 | 138 | 20.9 | 2.70 | 38.0 / 35.5 | 83 / 81 | 35 / 0 / 14 | 35 | 95.80 | / - Smiling [Hexagon] |
| 7.19 | 5.64 | 7.19 | 6.57 / 6.26 / 5.65 | <0.6x | 0.50x | chordstream | 172* | 138 | 20.9 | 2.70 | 38.0 / 35.5 | 83 / 81 | 30 / 0 / 14 | 35 |  | 櫟井唯 / 岡野佳 - Smiling [Hexagon] |
| 7.19 | 5.64 | 7.19 | 6.57 / 6.26 / 5.65 | <0.6x | 0.45x | chordstream | 190 | 123 | 19.9 | 2.45 | 39.5 / 35.5 | 92 / 90 | 5 / 1 / 1 | 39 | 91.89 | sak respect for Arata Iiyoshi - Reason of being[INFERNO] |
| 7.19 | 5.70 | 7.19 | 6.59 / 6.30 / 5.70 | <0.6x | 0.45x | chordstream | 200* | 119 | 24.6 | 2.68 | 40.5 / 33.0 | 97 / 93 | 36 / 7 / 20 | 33 |  | 立秋 feat. ちょこ / Mary_Sue - Twemoji [SP MARYTHER] [[st_1]] |
| 7.20 | 5.64 | 7.20 | 6.58 / 6.26 / 5.64 | <0.6x | 0.45x | chordstream | 184 | 114 | 22.9 | 2.60 | 39.5 / 36.5 | 85 / 81 | 45 / 0 / 8 | 46 | 89.26 | nmk/-if- / selene. - Ultimate Reunion -GENOCIDE- [[st_1]] |
| 7.22 | 5.61 | 7.22 | 6.58 / 6.26 / 5.61 | <0.6x | 0.50x | chordstream | 186 | 133 | 21.6 | 2.26 | 38.5 / 38.0 | 87 / 79 | 31 / 1 / 5 | 58 |  | lixound - WE ARE HARDCORE [ARE YOU READY?] |
| 7.24 | 5.71 | 7.24 | 6.63 / 6.32 / 5.71 | <0.6x | 0.45x | chordstream | 197 | 117 | 21.3 | 2.84 | 40.5 / 35.5 | 88 / 79 | 28 / 1 / 21 | 27 | 89.43 | いなくーず / obj:C4 - 雪原と少女の冒険 [Insane] |
| 7.27 | 5.68 | 7.27 | 6.63 / 6.32 / 5.68 | <0.6x | 0.45x | chordstream | 180 | 139 | 20.9 | 2.54 | 42.0 / 37.5 | 89 / 78 | 36 / 2 / 8 | 51 | 92.87 | 鹿目まどか - 円環の理 [ＱＢ] |
| 7.30 | 5.68 | 7.30 | 6.65 / 6.32 / 5.67 | <0.6x | 0.45x | chordstream | 175 | 113 | 24.0 | 2.54 | 39.5 / 36.0 | 85 / 78 | 44 / 1 / 8 | 42 | 90.92 | uma feat. ましろ / selene. - Love☆Spellcard -Last Word- |
| 7.30 | 5.72 | 7.30 | 6.67 / 6.35 / 5.71 | <0.6x | 0.45x | chordstream | 184 | 115 | 21.7 | 2.66 | 40.5 / 37.5 | 90 / 88 | 48 / 0 / 4 | 60 | 92.85 | q/stol / obj:秘密 - FUXXING YOUR BRAIN [鮭混じりおかか] |
| 7.37 | 5.90 | 7.37 | 6.78 / 6.49 / 5.90 | <0.6x | 0.45x | chordstream | 194 | 141 | 19.1 | 2.11 | 39.5 / 34.5 | 80 / 72 | 26 / 0 / 3 | 54 | 92.40 | ZUN remixed by翡乃イスカ / obj:夢瑠 - Bloody Scarlet Nightmare [yumether] |
| 7.42 | 5.88 | 7.42 | 6.81 / 6.50 / 5.89 | <0.6x | 0.45x | chordstream +tech | 185 | 122 | 18.3 | 2.22 | 42.0 / 37.0 | 84 / 70 | 29 / 8 / 1 | 41 |  | daisan /差分 赤い人 - -+[INFERNO] |
| 7.50 | 5.89 | 7.90 | 7.26 / 6.93 / 6.29 | <0.6x | 0.45x | jack | 199 | 128 | 22.0 | 2.98 | 40.5 / 37.0 | 88 / 86 | 11 / 0 / 40 | 24 |  | ああああ - rainbow [Black & White] |
| 7.54 | 5.94 | 7.54 | 6.90 / 6.58 / 5.94 | <0.6x | 0.45x | chordstream | 190 | 111 | 27.9 | 3.15 | 40.5 / 36.5 | 99 / 96 | 49 / 0 / 20 | 35 | 93.59 | SHIKI / Ds - Metatron[DX] |
| 7.55 | 5.98 | 7.95 | 7.32 / 7.01 / 6.38 | <0.6x | 0.45x | jack | 199 | 119 | 22.9 | 3.06 | 39.5 / 36.5 | 83 / 83 | 11 / 1 / 44 | 31 | 92.32 | Se-U-Ra - QSHELL -拒色のシェルル- [Hexagon] |
| 7.63 | 5.98 | 7.63 | 6.97 / 6.64 / 5.98 | <0.6x | 0.45x | chordstream | 180 | 105 | 27.2 | 3.78 | 42.5 / 40.5 | 97 / 89 | 28 / 0 / 21 | 31 | 93.98 | campanellina / obj:muscleMEN - 月と狼と砂糖菓子 [Lunatic] |
| 7.64 | 6.12 | 8.04 | 7.43 / 7.13 / 6.52 | <0.6x | 0.45x | jack | 110 | 122 | 24.3 | 3.85 | 42.5 / 35.5 | 92 / 91 | 0 / 0 / 64 | 26 | 86.84 | er/仙人掌の人 - 午後のこいしちゃん [EX] |

### st2 (154 charts)

| SR | HT SR | eSR | eSR at 0.9 / 0.85 / 0.75x | Rate → C | Wall rate | Type | BPM | Len s | nps | Chord | Peak / p90 | ≥16 / ≥19 % | CS / S / JK % | Thumb/min | Best / now | Chart |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5.82 | 4.54 | 6.12 | 5.61 / 5.35 / 4.84 | 0.60x | 0.60x | stream | 190 | 141 | 20.7 | 1.12 | 31.5 / 27.5 | 92 / 91 | 7 / 65 / 0 | 192 | 87.16 | mitssi feat. SeeU obj:goe - あなた [Delay32] |
| 5.99 | 4.70 | 6.29 | 5.77 / 5.51 / 5.00 | <0.6x | 0.55x | stream +tech | 153 | 112 | 18.5 | 1.33 | 33.0 / 29.5 | 79 / 69 | 0 / 49 / 0 | 131 |  | Queen P.A.L. / Lintevia - JULIAN "for B.O.F. 2009" [[st_2]] |
| 6.10 | 4.92 | 6.10 | 5.63 / 5.40 / 4.93 | <0.6x | 0.60x | chordstream | 145 | 134 | 17.2 | 2.38 | 31.0 / 27.0 | 76 / 72 | 33 / 0 / 17 | 29 |  | 美樹さやか with 美樹さやか / Hitler von Xeckendolff / obj:Rian - Mazy Mermaid -Dead End- |
| 6.22 | 4.95 | 6.62 | 6.11 / 5.86 / 5.35 | <0.6x | 0.60x | jack | 145 | 155 | 17.9 | 2.19 | 31.0 / 29.5 | 79 / 75 | 12 / 0 / 33 | 31 |  | ohon - The Grinder [God] |
| 6.23 | 4.94 | 6.93 | 6.41 / 6.15 / 5.64 | <0.6x | 0.55x | stream +tech | 130 | 149 | 16.7 | 1.72 | 33.5 / 30.0 | 89 / 72 | 19 / 19 / 0 | 52 |  | qfeileadh - whither [Nemesis] |
| 6.27 | 4.91 | 6.27 | 5.73 / 5.45 / 4.91 | 0.60x | 0.55x | chordstream +tech | 161 | 104 | 25.5 | 2.46 | 34.5 / 31.5 | 98 / 94 | 63 / 0 / 15 | 58 |  | scamp / obj : Mary_Sue - R-9 [R-18] |
| 6.29 | 4.99 | 6.69 | 6.17 / 5.91 / 5.39 | <0.6x | 0.55x | jack | 150 | 106 | 19.7 | 2.17 | 34.0 / 31.0 | 86 / 81 | 19 / 10 / 21 | 46 |  | nmk feat.橘花音/obj.もにもに - 私のヒトミ [miracle] |
| 6.32 | 4.97 | 6.32 | 5.78 / 5.52 / 4.98 | <0.6x | 0.60x | chordstream | 140 | 137 | 22.8 | 2.72 | 32.5 / 30.5 | 89 / 83 | 63 / 1 / 1 | 43 |  | STR ALL STARS / obj : 0samil0 - CHAIN REACTION -LAST BOSS- |
| 6.32 | 4.99 | 6.32 | 5.79 / 5.52 / 4.99 | <0.6x | 0.55x | chordstream | 136 | 155 | 15.6 | 2.22 | 33.5 / 32.5 | 71 / 71 | 32 / 0 / 3 | 17 |  | fmy. × TrioStaR × Lylica* × ｂ - 虚空グラデーション [CLEAR] |
| 6.36 | 5.08 | 6.76 | 6.25 / 5.99 / 5.48 | <0.6x | 0.55x | jack | 128 | 120 | 19.8 | 2.69 | 34.0 / 30.5 | 87 / 80 | 26 / 2 / 27 | 39 |  | XD / LuvTek - Highly Responsive to Penor Stimulation [魔界入門] |
| 6.41 | 5.07 | 6.41 | 5.87 / 5.61 / 5.07 | <0.6x | 0.50x | chordstream | 165* | 152 | 21.5 | 2.51 | 35.5 / 31.5 | 94 / 93 | 54 / 0 / 18 | 45 |  | P4koo / obj:BAECON - INFINITE BEATS [EXHAUST] |
| 6.45 | 5.10 | 6.45 | 5.91 / 5.64 / 5.10 | <0.6x | 0.60x | chordstream | 239 | 123 | 20.3 | 2.29 | 32.5 / 30.0 | 84 / 79 | 37 / 5 / 9 | 42 |  | 96ZUMMER - Angel Of Darkness -2016ReEdit- [for some reason] |
| 6.45 | 5.18 | 6.85 | 6.34 / 6.09 / 5.58 | <0.6x | 0.55x | jack +tech | 155 | 133 | 23.4 | 3.10 | 34.5 / 31.0 | 94 / 90 | 11 / 0 / 70 | 36 |  | ueotan / obj:KOOPA - Mario Paint (Time Regression Mix for BMS) [MANIAC] |
| 6.47 | 5.19 | 6.47 | 5.96 / 5.70 / 5.19 | <0.6x | 0.50x | chordstream | 270 | 123 | 14.0 | 2.03 | 37.0 / 32.0 | 66 / 53 | 21 / 7 / 12 | 30 |  | るいまる - 僕らの希望は大空を渡る [firmament] |
| 6.47 | 5.25 | 6.77 | 6.28 / 6.03 / 5.54 | <0.6x | 0.50x | stream +tech | 94 | 139 | 14.7 | 1.32 | 37.0 / 31.5 | 61 / 54 | 0 / 51 / 0 | 95 |  | tarolabo × 月雫 /差分　赤い人 - 地球塔デヴォーション[DERAYMASTER] |
| 6.48 | 5.11 | 6.48 | 5.93 / 5.66 / 5.11 | <0.6x | 0.55x | chordstream | 133 | 123 | 23.9 | 3.05 | 33.0 / 30.5 | 95 / 94 | 76 / 0 / 3 | 32 | 89.49 | Junk - Life is PIANO [Wander] |
| 6.48 | 5.10 | 6.48 | 5.93 / 5.65 / 5.10 | <0.6x | 0.50x | chordstream | 191 | 141 | 21.9 | 1.86 | 36.0 / 31.0 | 93 / 89 | 41 / 22 / 2 | 100 |  | BMS:くっちー / BGA:あっきー / 差分　赤い人 - Satori ～3rd EyEs[DELAY] |
| 6.48 | 5.27 | 6.48 | 5.99 / 5.75 / 5.27 | <0.6x | 0.50x | chordstream | 160 | 123 | 21.4 | 2.40 | 38.0 / 29.0 | 91 / 88 | 44 / 5 / 24 | 53 |  | Abel & Kamisys - Kafka [Epikos] |
| 6.50 | 5.21 | 6.50 | 5.99 / 5.73 / 5.22 | <0.6x | 0.50x | chordstream | 160 | 126 | 20.8 | 2.16 | 36.0 / 31.0 | 93 / 82 | 47 / 11 / 1 | 81 |  | KAH - boxiv! on! fight! [or! flight!] |
| 6.50 | 5.15 | 6.50 | 5.96 / 5.69 / 5.15 | <0.6x | 0.55x | chordstream +tech | 152 | 142 | 21.9 | 2.36 | 34.5 / 32.5 | 87 / 86 | 47 / 2 / 9 | 47 |  | litmus* feat. Conyabata obj:LindBlum - Caffeine Overdose Girl [-Xe-] |
| 6.52 | 5.27 | 6.82 | 6.32 / 6.07 / 5.57 | <0.6x | 0.55x | stream +tech | 153 | 154 | 16.8 | 1.68 | 34.5 / 31.0 | 86 / 75 | 15 / 21 / 1 | 64 |  | 45Is-m - G e n g a o z o -Screen music- -SP MANIAQ- |
| 6.52 | 5.10 | 6.52 | 5.95 / 5.66 / 5.09 | <0.6x | 0.50x | chordstream | 153 | 157 | 26.5 | 2.90 | 35.5 / 33.5 | 98 / 97 | 76 / 0 / 0 | 41 |  | 455 / rio /差分 赤い人 - G e n g a o z o _ [INFERNO] |
| 6.52 | 5.14 | 6.52 | 5.97 / 5.69 / 5.13 | <0.6x | 0.55x | chordstream | 150 | 123 | 21.5 | 2.52 | 33.5 / 32.5 | 91 / 86 | 41 / 0 / 15 | 42 | 89.27 | isocosa - Booboo Bounce! [7k LT's Insane] |
| 6.53 | 5.13 | 6.83 | 6.27 / 5.99 / 5.43 | <0.6x | 0.50x | stream | 203 | 124 | 22.7 | 1.67 | 36.5 / 31.0 | 88 / 84 | 25 / 33 / 5 | 116 |  | さかみりと - 八大地獄邪魂転生狂葬散火歌 [HARDEST] |
| 6.58 | 5.21 | 6.58 | 6.03 / 5.76 / 5.21 | <0.6x | 0.50x | chordstream +tech | 186 | 155 | 19.6 | 2.17 | 36.5 / 30.0 | 90 / 76 | 29 / 5 / 9 | 52 |  | Rave Cyanide [BMS Edit R.W.R] - Palette Of The Life [Leggenderia] |
| 6.58 | 5.17 | 6.88 | 6.32 / 6.03 / 5.47 | <0.6x | 0.55x | stream | 260 | 138 | 22.7 | 1.97 | 35.0 / 32.5 | 90 / 88 | 23 / 37 / 1 | 69 |  | TamaDo  / obj : LindBlum - Triumphal Return -Xe- |
| 6.59 | 5.16 | 6.59 | 6.02 / 5.73 / 5.16 | <0.6x | 0.50x | chordstream | 159 | 120 | 21.8 | 2.33 | 36.5 / 33.0 | 87 / 85 | 57 / 0 / 1 | 58 |  | Lunatic Sounds / Yusi. - ZERODAY [Heartbleed] |
| 6.59 | 5.15 | 6.59 | 6.02 / 5.73 / 5.16 | <0.6x | 0.50x | chordstream | 153 | 138 | 23.3 | 2.06 | 36.5 / 32.5 | 90 / 88 | 51 / 22 / 0 | 100 |  | しらいし / obj:スノート - 王位継承 [伝承] |
| 6.59 | 5.22 | 6.59 | 6.04 / 5.77 / 5.22 | <0.6x | 0.50x | chordstream | 133 | 144 | 18.2 | 2.44 | 36.0 / 30.0 | 85 / 71 | 42 / 1 / 1 | 36 | 91.12 | adumac / obj:羽藤桂 - Cinderella Story  -Starlight stage- |
| 6.59 | 5.19 | 6.59 | 6.03 / 5.75 / 5.19 | <0.6x | 0.50x | chordstream | 170 | 152 | 24.9 | 2.61 | 36.5 / 32.5 | 95 / 92 | 72 / 0 / 3 | 51 | 93.36 | remixed celas feat.ARU/さ - BlythE:ExtenD [SABOTHER] |
| 6.61 | 5.22 | 6.61 | 6.05 / 5.78 / 5.22 | <0.6x | 0.50x | chordstream | 135 | 130 | 19.0 | 2.32 | 37.0 / 31.0 | 72 / 61 | 21 / 2 / 16 | 46 |  | DJ LATI - The World of Cyber [ANCIENT] |
| 6.62 | 5.16 | 6.62 | 6.04 / 5.74 / 5.16 | <0.6x | 0.55x | chordstream | 200 | 115 | 28.1 | 2.41 | 34.5 / 34.0 | 96 / 94 | 61 / 0 / 0 | 81 |  | TAK vs General / Jeff - black opal [Pentagon] |
| 6.62 | 5.19 | 6.92 | 6.35 / 6.06 / 5.49 | <0.6x | 0.50x | stream | 256 | 120 | 20.5 | 1.65 | 35.5 / 33.0 | 92 / 86 | 12 / 36 / 7 | 96 |  | kanone(BGI:TAKA.S) - Apocalypse Nemesis -Meteor Noise- [Disaster] |
| 6.64 | 5.25 | 6.64 | 6.09 / 5.81 / 5.25 | <0.6x | 0.50x | chordstream | 162 | 111 | 21.9 | 2.28 | 37.5 / 31.0 | 88 / 78 | 48 / 6 / 2 | 65 |  | kunzite - You are a liar. [for some reason] |
| 6.65 | 5.21 | 6.65 | 6.07 / 5.79 / 5.21 | <0.6x | 0.50x | chordstream | 165 | 150 | 19.0 | 2.30 | 37.5 / 34.0 | 85 / 80 | 26 / 1 / 15 | 48 | 90.17 | あとぅす feat.橘花音 - 杪冬の願い[CONNECT] |
| 6.66 | 5.23 | 6.66 | 6.09 / 5.80 / 5.22 | <0.6x | 0.55x | chordstream | 222 | 144 | 24.3 | 1.94 | 35.0 / 32.0 | 94 / 92 | 48 / 20 / 1 | 101 |  | 3034 obj:スノート - NS22 [Snother] |
| 6.67 | 5.27 | 6.67 | 6.11 / 5.83 / 5.28 | <0.6x | 0.50x | chordstream | 165 | 128 | 18.7 | 2.38 | 37.0 / 33.5 | 89 / 87 | 52 / 1 / 1 | 39 |  | おみー - Girl's Heart ～人形少女 [Dishonest] |
| 6.67 | 5.29 | 6.67 | 6.12 / 5.85 / 5.30 | <0.6x | 0.50x | chordstream +tech | 175 | 130 | 22.7 | 2.49 | 37.0 / 33.0 | 90 / 82 | 39 / 7 / 7 | 66 |  | ikaruga_nex - I wanna be strongeeeer[Kill them All!] |
| 6.67 | 5.23 | 6.67 | 6.09 / 5.80 / 5.23 | <0.6x | 0.50x | chordstream | 210 | 137 | 25.5 | 2.17 | 37.5 / 34.0 | 97 / 93 | 51 / 7 / 4 | 79 | 88.85 | ZUN remixed by LeaF - Armageddon -Eclipse- |
| 6.69 | 5.27 | 6.69 | 6.12 / 5.84 / 5.27 | <0.6x | 0.50x | chordstream | 150 | 125 | 19.2 | 2.39 | 38.0 / 34.5 | 78 / 74 | 38 / 0 / 5 | 36 |  | あとぅす feat.つゆり花鈴 - FIRST PROMIZE[REZOLVE] |
| 6.70 | 5.23 | 7.00 | 6.41 / 6.12 / 5.53 | <0.6x | 0.50x | stream +tech | 96 | 142 | 20.2 | 1.72 | 37.0 / 33.0 | 89 / 83 | 19 / 28 / 0 | 93 |  | qfeileadh＆レゾナンスもえこ - Psalms ～魂の還るばしょ～ [ANGELUS] |
| 6.70 | 5.28 | 7.00 | 6.43 / 6.14 / 5.57 | <0.6x | 0.50x | stream +tech | 170 | 162 | 22.2 | 1.74 | 37.0 / 32.5 | 97 / 95 | 20 / 28 / 3 | 105 | 90.56 | ルゼ ☆ えみゅう。 ☆ 石王マサト obj:sharo - 運命論[Predict] |
| 6.72 | 5.26 | 6.72 | 6.13 / 5.84 / 5.25 | <0.6x | 0.55x | chordstream | 157 | 118 | 25.0 | 2.62 | 35.0 / 33.5 | 94 / 90 | 41 / 0 / 4 | 43 |  | D.J.Nero / Ds - Quad Queens[EX] |
| 6.72 | 5.33 | 6.72 | 6.16 / 5.89 / 5.33 | <0.6x | 0.50x | chordstream | 186 | 95 | 25.1 | 2.38 | 37.5 / 32.5 | 94 / 87 | 67 / 0 / 7 | 56 | 93.93 | sun3/ds - Ultimate radiation |
| 6.76 | 5.32 | 6.76 | 6.18 / 5.90 / 5.32 | <0.6x | 0.50x | chordstream | 220 | 129 | 21.2 | 1.98 | 37.5 / 32.5 | 96 / 79 | 30 / 8 / 0 | 76 |  | 69 de 74 - マッドメチャクチャニズム[INSANE] |
| 6.77 | 5.33 | 6.77 | 6.19 / 5.90 / 5.33 | <0.6x | 0.50x | chordstream +tech | 158 | 112 | 21.2 | 1.89 | 37.0 / 32.5 | 85 / 78 | 40 / 8 / 0 | 84 | 92.10 | Sobrem feat.Sound piercer - HoneyButterBass [SuperSweet] |
| 6.78 | 5.32 | 6.78 | 6.20 / 5.91 / 5.33 | <0.6x | 0.55x | chordstream +tech | 199 | 119 | 19.5 | 2.25 | 35.0 / 33.0 | 83 / 80 | 37 / 7 / 12 | 45 | 92.65 | Se-U-Ra - QSHELL -拒色のシェルル- (QPython) |
| 6.78 | 5.31 | 6.78 | 6.19 / 5.90 / 5.31 | <0.6x | 0.50x | chordstream | 185 | 112 | 25.6 | 2.24 | 36.5 / 34.0 | 94 / 91 | 64 / 4 / 0 | 70 |  | Micelle / obj:Lian - 乖離領域のグリヴェール[DOMINION] |
| 6.79 | 5.29 | 6.79 | 6.19 / 5.89 / 5.29 | <0.6x | 0.50x | chordstream | 162 | 107 | 22.6 | 2.49 | 36.5 / 33.0 | 92 / 91 | 66 / 0 / 0 | 39 |  | enxel vs D.J.Nero / selene. - Misdirection -Genocide- [[st_2]] |
| 6.79 | 5.34 | 6.79 | 6.21 / 5.92 / 5.34 | <0.6x | 0.55x | chordstream | 178 | 132 | 26.9 | 2.76 | 34.0 / 32.5 | 94 / 92 | 49 / 0 / 20 | 50 | 91.29 | 薄荷堂 龍 - 薄雲 [六角形的] |
| 6.79 | 5.36 | 6.79 | 6.22 / 5.93 / 5.36 | <0.6x | 0.50x | chordstream | 155 | 136 | 19.7 | 2.47 | 37.5 / 33.0 | 93 / 89 | 49 / 3 / 1 | 46 |  | Iriss-Frantzz / obj:七海 - Upshift -Despair & Hope- |
| 6.82 | 5.44 | 6.82 | 6.27 / 5.99 / 5.44 | <0.6x | 0.50x | chordstream | 260* | 108 | 28.1 | 3.00 | 36.0 / 32.5 | 98 / 96 | 61 / 0 / 30 | 38 |  | ikaruga_nex / potechang - ultimer [Intense] [[st_2]] |
| 6.82 | 5.38 | 6.82 | 6.24 / 5.95 / 5.37 | <0.6x | 0.50x | chordstream | 218 | 121 | 25.0 | 2.24 | 36.5 / 32.5 | 93 / 91 | 40 / 16 / 12 | 67 | no NM pass | nmk / わっふゑ / selene. - Celestial Axes -Eclipse- |
| 6.83 | 5.39 | 7.13 | 6.55 / 6.27 / 5.69 | <0.6x | 0.45x | stream | 210 | 119 | 21.3 | 2.02 | 39.5 / 33.5 | 97 / 87 | 24 / 39 / 8 | 66 |  | 潮音きつねH / obj:LuvTek - sampleX [SP Xpert] |
| 6.83 | 5.43 | 6.83 | 6.27 / 5.99 / 5.43 | <0.6x | 0.50x | chordstream +tech | 147* | 151 | 18.3 | 2.55 | 38.0 / 32.0 | 83 / 73 | 27 / 4 / 22 | 33 |  | kei_iwata 監督：KeiuO 美術監督：内村徹 - アフェクション・ラヴ [超絶技巧] |
| 6.84 | 5.42 | 6.84 | 6.27 / 5.99 / 5.42 | <0.6x | 0.50x | chordstream | 190* | 118 | 23.8 | 2.47 | 38.5 / 32.5 | 91 / 85 | 42 / 3 / 9 | 71 |  | Limstella - Anima Mundi -Incipiens Finis- [EX] |
| 6.84 | 5.35 | 6.84 | 6.25 / 5.95 / 5.35 | <0.6x | 0.50x | chordstream | 160* | 126 | 31.4 | 3.15 | 35.5 / 34.5 | 99 / 99 | 69 / 0 / 7 | 51 |  | Kyuu/Yossy - Snowflakes [Pentagon] |
| 6.84 | 5.38 | 6.84 | 6.26 / 5.96 / 5.38 | <0.6x | 0.50x | chordstream | 150 | 134 | 25.7 | 2.81 | 39.0 / 34.5 | 94 / 94 | 74 / 0 / 0 | 49 |  | kanone / mov:deadblue238 - Cross Galaxy [macrocosmos] |
| 6.85 | 5.38 | 6.85 | 6.26 / 5.97 / 5.38 | <0.6x | 0.50x | chordstream | 190 | 131 | 25.5 | 2.31 | 37.0 / 33.5 | 96 / 91 | 57 / 4 / 3 | 68 |  | SEPHID - Critical Cannonball -Xe- |
| 6.87 | 5.35 | 6.87 | 6.26 / 5.96 / 5.35 | <0.6x | 0.50x | chordstream | 161 | 110 | 26.1 | 2.42 | 36.5 / 33.5 | 95 / 92 | 70 / 5 / 3 | 68 |  | うまるつふり / selene. - 魂姫～たまひめ～ -虐- |
| 6.87 | 5.48 | 7.27 | 6.72 / 6.44 / 5.88 | <0.6x | 0.55x | jack | 134* | 131 | 19.6 | 2.97 | 34.0 / 31.5 | 84 / 78 | 15 / 0 / 36 | 22 |  | Zris feat. Kri - Can't it be true [so true...] |
| 6.87 | 5.49 | 7.27 | 6.72 / 6.44 / 5.88 | <0.6x | 0.50x | jack +tech | 150 | 102 | 23.0 | 3.95 | 37.5 / 34.0 | 96 / 78 | 1 / 0 / 45 | 20 |  | RiraN - Unshakable -Zen- |
| 6.88 | 5.43 | 6.88 | 6.30 / 6.01 / 5.43 | <0.6x | 0.50x | chordstream | 200 | 110 | 23.8 | 1.96 | 37.0 / 34.5 | 90 / 81 | 44 / 6 / 0 | 97 | 88.72 | フロン / ラズベリル / obj:夢瑠 - Love & Justice [7KEYS 修羅BEGINNER] |
| 6.88 | 5.53 | 7.28 | 6.74 / 6.47 / 5.93 | <0.6x | 0.50x | jack +tech | 145 | 151 | 24.5 | 2.68 | 36.0 / 31.0 | 97 / 92 | 30 / 6 / 35 | 55 | 90.62 | ぽんきち - ココナツ・アバンチュール [Hexagon] |
| 6.89 | 5.41 | 6.89 | 6.30 / 6.00 / 5.40 | <0.6x | 0.50x | chordstream | 176 | 119 | 23.5 | 2.16 | 37.5 / 33.5 | 86 / 79 | 42 / 6 / 2 | 89 | 91.37 | ねこみりん feat.小宮真央×みゆ×えみゅう。 - オトゲラヴ！ [オタクキモ！] |
| 6.89 | 5.45 | 6.89 | 6.31 / 6.02 / 5.45 | <0.6x | 0.50x | chordstream | 149 | 143 | 19.5 | 2.37 | 37.0 / 31.5 | 83 / 75 | 46 / 1 / 0 | 28 |  | Ninja Action Team / selene. - Born -彼岸- |
| 6.93 | 5.48 | 6.93 | 6.35 / 6.06 / 5.48 | <0.6x | 0.50x | chordstream | 155 | 140 | 21.0 | 2.59 | 37.5 / 34.0 | 83 / 79 | 48 / 0 / 1 | 43 |  | あとぅす / obj:Rian - Crossion[X-TREME] |
| 6.93 | 5.41 | 6.93 | 6.32 / 6.02 / 5.41 | <0.6x | 0.45x | chordstream | 186 | 127 | 22.8 | 1.90 | 39.5 / 34.5 | 86 / 77 | 32 / 9 / 8 | 92 |  | m108 - XIII Charlotte [yumether] |
| 6.94 | 5.49 | 6.94 | 6.36 / 6.07 / 5.48 | <0.6x | 0.45x | chordstream | 240 | 125 | 17.4 | 1.71 | 39.5 / 35.5 | 85 / 75 | 29 / 13 / 1 | 62 | 86.88 | Laur - SERIOUS ERROR[INSANE] |
| 6.95 | 5.64 | 6.95 | 6.42 / 6.16 / 5.64 | <0.6x | 0.50x | chordstream | 274 | 133 | 19.9 | 2.35 | 38.5 / 30.5 | 89 / 80 | 27 / 7 / 24 | 57 |  | sound piercer feat.Ritsu / Limite - 愛と煩悩と輪廻と常識の極彩世界 [地力向上についての同時押しと縦連の極彩世界] |
| 6.96 | 5.68 | 7.66 | 7.15 / 6.89 / 6.38 | <0.6x | 0.55x | chordstream +tech | 130 | 133 | 17.6 | 2.60 | 34.5 / 29.5 | 84 / 81 | 32 / 0 / 24 | 38 |  | rilym / BGA:8 to 7 - Black Rainbow -Prism- |
| 6.96 | 5.47 | 6.96 | 6.36 / 6.06 / 5.47 | <0.6x | 0.50x | chordstream | 184* | 124 | 23.8 | 2.72 | 38.0 / 34.5 | 95 / 93 | 47 / 0 / 19 | 51 |  | D.J.Nero - Joker [Arcana] |
| 6.97 | 5.44 | 6.97 | 6.36 / 6.06 / 5.45 | <0.6x | 0.50x | chordstream | 168* | 157 | 22.4 | 2.45 | 39.0 / 35.5 | 94 / 92 | 55 / 1 / 0 | 52 |  | kbwnk max / obj:uet - ★So SweeT LittlE HearT★ (GOD) |
| 6.97 | 5.49 | 6.97 | 6.38 / 6.08 / 5.49 | <0.6x | 0.50x | chordstream | 172 | 134 | 23.4 | 2.22 | 36.5 / 35.0 | 88 / 83 | 57 / 0 / 2 | 65 |  | EBIMAYO - GOODDRILL [GOODHAMMER] |
| 6.99 | 5.54 | 6.99 | 6.41 / 6.12 / 5.54 | <0.6x | 0.50x | chordstream | 173* | 143 | 21.7 | 2.69 | 36.5 / 34.0 | 84 / 81 | 5 / 0 / 1 | 51 |  | Black Lotus / U - Suffruti [SILENCER] |
| 7.00 | 5.56 | 7.00 | 6.42 / 6.14 / 5.56 | <0.6x | 0.50x | chordstream | 149 | 169 | 18.8 | 2.76 | 35.5 / 30.5 | 89 / 83 | 50 / 0 / 7 | 33 |  | ZUN - 虎柄の毘沙門天 [LUNATIC] |
| 7.01 | 5.53 | 7.41 | 6.82 / 6.53 / 5.94 | <0.6x | 0.50x | jack | 113 | 117 | 21.5 | 3.13 | 37.0 / 33.5 | 93 / 79 | 4 / 0 / 39 | 34 |  | 囚 - YOMi [Maryther] |
| 7.01 | 5.56 | 7.01 | 6.43 / 6.14 / 5.55 | <0.6x | 0.50x | chordstream | 155 | 114 | 22.1 | 2.57 | 37.5 / 33.0 | 84 / 82 | 49 / 0 / 9 | 53 |  | Sakamiya feat.a-m - Schwoeren of tears [Liberation] |
| 7.01 | 5.51 | 7.01 | 6.41 / 6.11 / 5.50 | <0.6x | 0.45x | chordstream | 182 | 142 | 26.6 | 2.61 | 39.5 / 35.5 | 97 / 95 | 72 / 0 / 3 | 55 | 93.49 | remixed celas feat.ARU/さ - BlythE:ExtenD [SABOTHER] |
| 7.01 | 5.47 | 7.01 | 6.39 / 6.09 / 5.47 | <0.6x | 0.50x | chordstream | 178* | 131 | 20.9 | 2.61 | 36.5 / 34.0 | 87 / 74 | 41 / 0 / 5 | 44 | 94.10 | Arkplot（mov：NekoX） - Decompozer [Decryption] |
| 7.02 | 5.45 | 7.02 | 6.39 / 6.08 / 5.46 | <0.6x | 0.50x | chordstream | 164 | 111 | 31.1 | 2.86 | 36.0 / 34.5 | 95 / 93 | 82 / 0 / 0 | 60 |  | +45 / obj: white train - B e l i - R - G O D |
| 7.02 | 5.55 | 7.42 | 6.83 / 6.54 / 5.95 | <0.6x | 0.45x | jack +tech | 170* | 128 | 17.4 | 2.40 | 39.5 / 34.0 | 80 / 72 | 6 / 2 / 28 | 41 |  | Yosk! / A - FUTURE 1999 [2299.06.15] |
| 7.02 | 5.52 | 7.02 | 6.42 / 6.12 / 5.52 | <0.6x | 0.50x | chordstream | 220 | 140 | 20.7 | 2.34 | 38.0 / 34.5 | 84 / 76 | 37 / 5 / 2 | 63 | 92.87 | Columba(Daily vs. Roon_kun) / obj: Mary_Sue - Poppy [Opium] |
| 7.03 | 5.49 | 7.03 | 6.42 / 6.11 / 5.50 | <0.6x | 0.50x | chordstream | 190 | 121 | 21.8 | 2.30 | 36.5 / 35.5 | 87 / 86 | 49 / 0 / 0 | 52 |  | Ice Plumes - 壊廊 [Pentagon] |
| 7.04 | 5.47 | 7.04 | 6.41 / 6.10 / 5.47 | <0.6x | 0.50x | chordstream | 185 | 148 | 26.1 | 2.39 | 37.0 / 35.5 | 94 / 93 | 75 / 2 / 0 | 74 |  | くっちー obj:yutaka - 秩序の秋桜 [ありがたや+] |
| 7.04 | 5.61 | 7.44 | 6.87 / 6.58 / 6.01 | <0.6x | 0.50x | jack | 156 | 158 | 19.5 | 3.23 | 35.5 / 31.5 | 95 / 93 | 4 / 0 / 58 | 29 |  | guna - Miaplacidus [Beta Carinae] |
| 7.04 | 5.53 | 7.04 | 6.44 / 6.13 / 5.53 | <0.6x | 0.50x | chordstream | 190 | 134 | 23.3 | 2.21 | 38.0 / 35.0 | 90 / 87 | 49 / 8 / 3 | 68 | 88.56 | 翡乃イスカ - #be_fortunate [unfortunate] |
| 7.05 | 5.60 | 7.45 | 6.87 / 6.58 / 6.00 | <0.6x | 0.50x | jack | 125 | 161 | 24.1 | 3.05 | 37.0 / 34.5 | 94 / 92 | 30 / 0 / 34 | 30 |  | nmk feat.かなえゆめ - 東風谷早苗が悲しい顔をする理由。 [Hexagon] |
| 7.06 | 5.49 | 7.06 | 6.43 / 6.12 / 5.49 | <0.6x | 0.50x | chordstream | 192 | 120 | 22.5 | 2.19 | 37.0 / 36.0 | 90 / 86 | 28 / 13 / 11 | 60 | 90.28 | Yu^ta feat. みずにんじん - Strawberry Mint Chocolate [さいこうのともだち！] |
| 7.06 | 5.53 | 7.06 | 6.45 / 6.14 / 5.52 | <0.6x | 0.45x | chordstream | 166 | 116 | 27.2 | 2.64 | 41.0 / 35.5 | 97 / 85 | 69 / 0 / 0 | 63 |  | wa. /差分　赤い人 - モリオンの姫[INFERNO] |
| 7.07 | 5.58 | 7.07 | 6.47 / 6.18 / 5.58 | <0.6x | 0.50x | chordstream +tech | 176 | 150 | 21.4 | 2.18 | 38.0 / 33.5 | 89 / 84 | 36 / 12 / 9 | 67 |  | qfeileadh × Mr.Faine - showers [SQUALL] |
| 7.09 | 5.56 | 7.09 | 6.48 / 6.17 / 5.56 | <0.6x | 0.50x | chordstream | 197 | 116 | 22.1 | 2.36 | 38.0 / 36.5 | 89 / 80 | 40 / 1 / 9 | 73 | 89.90 | Lime / Frantzz - 8bit Adventurer [Epilogue] |
| 7.09 | 5.52 | 7.09 | 6.46 / 6.15 / 5.52 | <0.6x | 0.45x | chordstream | 180 | 118 | 26.6 | 2.54 | 39.5 / 37.5 | 96 / 93 | 8 / 0 / 0 | 54 | 92.94 | Ωμεγα / BANZAI - dolor∞peccatum[fantasy7] |
| 7.10 | 5.55 | 7.10 | 6.48 / 6.17 / 5.55 | <0.6x | 0.50x | chordstream | 170 | 121 | 31.6 | 3.19 | 37.5 / 36.5 | 98 / 98 | 60 / 0 / 20 | 62 |  | TamaDo - 雨 [Hexagon] |
| 7.10 | 5.62 | 7.10 | 6.51 / 6.22 / 5.63 | <0.6x | 0.50x | chordstream | 142 | 132 | 26.3 | 2.79 | 38.5 / 32.5 | 95 / 93 | 72 / 1 / 2 | 52 |  | ポロロッカ / obj:ころねすきー - 蒼く爽昧な夢のようで [-最凶天災-] |
| 7.11 | 5.66 | 7.11 | 6.53 / 6.24 / 5.66 | <0.6x | 0.45x | chordstream | 200 | 105 | 21.8 | 2.37 | 40.0 / 35.0 | 86 / 78 | 26 / 7 / 16 | 53 |  | wa. / 百舌谷 - Black Lotus -PUNISHMENT- |
| 7.11 | 5.56 | 7.11 | 6.49 / 6.18 / 5.56 | <0.6x | 0.50x | chordstream | 190 | 97 | 27.0 | 2.70 | 37.5 / 35.5 | 94 / 86 | 56 / 1 / 0 | 62 | 92.59 | tcheb - イノリ [Hexagon] |
| 7.11 | 5.70 | 7.11 | 6.54 / 6.26 / 5.70 | <0.6x | 0.45x | chordstream | 215 | 100 | 24.7 | 2.88 | 39.5 / 32.0 | 99 / 93 | 40 / 0 / 28 | 49 |  | o.s.gateと重音テト姫とUnK-nowと37X - 直角スライド:CrazyGirl |
| 7.12 | 5.56 | 7.12 | 6.49 / 6.18 / 5.55 | <0.6x | 0.50x | chordstream | 175 | 133 | 25.2 | 2.34 | 38.0 / 35.0 | 93 / 92 | 70 / 0 / 1 | 70 | 90.11 | KaKi / obj:mezna - Big Wave [SINKER] |
| 7.13 | 5.56 | 7.13 | 6.50 / 6.19 / 5.56 | <0.6x | 0.50x | chordstream | 173 | 136 | 21.6 | 2.46 | 37.5 / 35.5 | 91 / 88 | 52 / 0 / 0 | 60 | 91.64 | urimu - Snowdrop -Eclipse- |
| 7.13 | 5.62 | 7.13 | 6.52 / 6.22 / 5.61 | <0.6x | 0.45x | chordstream +tech | 234 | 124 | 18.8 | 2.09 | 40.0 / 35.0 | 74 / 70 | 31 / 4 / 1 | 65 |  | 戒 + テオン - 摩訶幻想マジトリク [SP INSANE] |
| 7.14 | 5.58 | 7.14 | 6.52 / 6.20 / 5.58 | <0.6x | 0.45x | chordstream | 180* | 127 | 20.4 | 2.08 | 40.5 / 36.5 | 97 / 93 | 42 / 8 / 0 | 66 |  | Cres / *8284* / hex - End Time A⇒Side [Hexagon] |
| 7.15 | 5.61 | 7.15 | 6.54 / 6.23 / 5.61 | <0.6x | 0.50x | chordstream | 178 | 146 | 23.4 | 2.33 | 39.0 / 34.0 | 86 / 82 | 52 / 1 / 1 | 68 |  | BLACKTIGER - BADSECRET [BADEXPOSURE] |
| 7.15 | 5.63 | 7.15 | 6.55 / 6.24 / 5.64 | <0.6x | 0.45x | chordstream +tech | 162 | 125 | 19.6 | 2.17 | 40.5 / 35.0 | 82 / 77 | 20 / 11 / 16 | 61 | 90.27 | 立花 瀧 - ある星降る夜空の下 [skyfall] |
| 7.15 | 5.55 | 7.15 | 6.51 / 6.19 / 5.55 | <0.6x | 0.50x | chordstream | 167* | 152 | 21.5 | 2.86 | 38.5 / 38.0 | 80 / 76 | 44 / 0 / 0 | 28 |  | ZUN /  BMS:average BGA:のりろー - Romantic Children [魔界] |
| 7.15 | 5.60 | 7.15 | 6.53 / 6.22 / 5.60 | <0.6x | 0.50x | chordstream | 175 | 110 | 29.3 | 3.11 | 39.0 / 34.5 | 98 / 97 | 55 / 0 / 30 | 30 |  | しらいし/さ - horizon[Ex] |
| 7.15 | 5.68 | 7.15 | 6.56 / 6.27 / 5.68 | <0.6x | 0.50x | chordstream | 200 | 112 | 24.0 | 2.64 | 38.5 / 34.0 | 92 / 88 | 39 / 3 / 25 | 46 | 92.58 | U-ske feat. 利香 - KiraKira‥Explorer [ぽに！] |
| 7.16 | 5.67 | 7.16 | 6.57 / 6.27 / 5.67 | <0.6x | 0.45x | chordstream | 158 | 138 | 18.9 | 2.27 | 41.0 / 34.0 | 82 / 79 | 40 / 1 / 6 | 39 |  | litmus* + Sound Souler / obj.7zs - TwoPhace [Double Dealer] |
| 7.16 | 5.62 | 7.16 | 6.54 / 6.23 / 5.61 | <0.6x | 0.50x | chordstream | 193 | 129 | 23.3 | 2.78 | 36.5 / 35.0 | 94 / 93 | 49 / 0 / 18 | 45 |  | HyuN - Disorder -Despair- |
| 7.19 | 5.77 | 7.19 | 6.62 / 6.34 / 5.78 | <0.6x | 0.45x | chordstream +tech | 175 | 109 | 26.3 | 1.73 | 39.5 / 33.0 | 97 / 92 | 43 / 27 / 5 | 115 |  | w_tre / obj. AXION - Cybenko's Theorem [Machine Learning] |
| 7.19 | 5.69 | 7.19 | 6.59 / 6.29 / 5.68 | <0.6x | 0.45x | chordstream | 200 | 120 | 24.0 | 2.21 | 42.0 / 34.5 | 93 / 90 | 63 / 2 / 3 | 62 | no NM pass | 翡翠茶漬け / obj : LindBlum - Ultra Happy Miracle Bazoooooka!! -Marmalade- |
| 7.20 | 5.66 | 7.60 | 6.98 / 6.68 / 6.06 | <0.6x | 0.50x | jack | 87 | 143 | 26.3 | 5.31 | 35.5 / 33.0 | 97 / 95 | 0 / 0 / 76 | 0 |  | Lime / Mega - Stargazer [Simultaneous] |
| 7.21 | 5.61 | 7.21 | 6.57 / 6.25 / 5.61 | <0.6x | 0.45x | chordstream | 180 | 141 | 26.4 | 2.51 | 39.5 / 38.5 | 91 / 90 | 61 / 0 / 0 | 55 | 88.95 | SHIKI / po - Air -HADES- |
| 7.22 | 5.65 | 7.22 | 6.59 / 6.28 / 5.65 | <0.6x | 0.50x | chordstream | 207 | 114 | 23.6 | 2.60 | 38.0 / 35.0 | 92 / 90 | 42 / 3 / 15 | 67 | no NM pass | Sakamiya - Valkyrie Revolutia [Hexagon] |
| 7.22 | 5.72 | 7.22 | 6.62 / 6.32 / 5.72 | <0.6x | 0.45x | chordstream | 360 | 121 | 25.5 | 2.21 | 41.0 / 36.0 | 99 / 99 | 55 / 1 / 0 | 87 |  | TiS underground/差分　赤い人 - XROSS DIMENSION[INFELNO] |
| 7.22 | 5.69 | 7.22 | 6.61 / 6.30 / 5.69 | <0.6x | 0.50x | chordstream | 192 | 140 | 20.2 | 2.15 | 38.0 / 35.0 | 87 / 86 | 26 / 13 / 14 | 56 | 91.27 | eicateve - R.I.P. |
| 7.22 | 5.71 | 7.22 | 6.62 / 6.31 / 5.71 | <0.6x | 0.50x | chordstream | 170 | 121 | 25.0 | 2.74 | 39.0 / 35.5 | 91 / 88 | 55 / 0 / 0 | 66 | 93.67 | Kankitsu feat. Salita / obj. Tristan97 - 僕が見た世界 [Finale] |
| 7.23 | 5.64 | 7.23 | 6.59 / 6.27 / 5.64 | <0.6x | 0.45x | chordstream | 175* | 153 | 21.9 | 2.61 | 39.5 / 35.5 | 87 / 84 | 41 / 0 / 3 | 36 |  | Y.W / obj. ejl6 - S t r a i n<7key stressor+> |
| 7.25 | 5.71 | 7.25 | 6.63 / 6.33 / 5.71 | <0.6x | 0.50x | chordstream | 162 | 112 | 26.0 | 2.45 | 38.0 / 34.0 | 92 / 88 | 75 / 0 / 0 | 62 | 87.70 | Yu^ta / アド / obj:.ctc - Ninja Territory [Abusive] |
| 7.25 | 5.82 | 7.25 | 6.68 / 6.39 / 5.82 | <0.6x | 0.45x | chordstream | 172 | 136 | 17.5 | 2.20 | 41.5 / 33.0 | 81 / 74 | 28 / 10 / 2 | 51 |  | 櫟井唯 / 岡野佳 - Smiling [Epilogue] |
| 7.26 | 5.70 | 7.26 | 6.64 / 6.33 / 5.70 | <0.6x | 0.45x | chordstream | 180* | 127 | 21.5 | 2.66 | 41.0 / 36.5 | 87 / 82 | 39 / 0 / 2 | 47 |  | Qayo feat.杠葉えりか - コモリヌ -Despair & Hope- |
| 7.27 | 5.77 | 7.67 | 7.07 / 6.77 / 6.17 | <0.6x | 0.50x | jack | 130 | 131 | 23.0 | 3.64 | 38.0 / 33.5 | 94 / 94 | 4 / 0 / 45 | 18 | 90.77 | koushirou（卑屈P）/さ - ハローワールド (EX) |
| 7.28 | 5.77 | 7.68 | 7.08 / 6.77 / 6.17 | <0.6x | 0.45x | jack | 200 | 123 | 23.4 | 3.61 | 40.0 / 34.5 | 92 / 85 | 3 / 0 / 59 | 20 | 94.84 | corok-Bb - Signager (mania7) |
| 7.28 | 5.67 | 7.28 | 6.63 / 6.31 / 5.67 | <0.6x | 0.45x | chordstream | 182 | 117 | 20.9 | 2.13 | 41.0 / 37.5 | 90 / 86 | 45 / 4 / 0 | 61 | 90.88 | Lime / Roaring Flame - Gleam of Aigis [DESTRUCTIVE7] |
| 7.31 | 5.77 | 7.31 | 6.70 / 6.39 / 5.78 | <0.6x | 0.45x | chordstream | 200 | 118 | 21.8 | 2.38 | 41.5 / 35.5 | 87 / 85 | 47 / 2 / 7 | 46 | 92.95 | あとぅす / obj.fuko - Bad Beat! [EXTREME] |
| 7.31 | 5.72 | 7.31 | 6.67 / 6.36 / 5.72 | <0.6x | 0.45x | chordstream | 170 | 134 | 21.8 | 2.38 | 40.0 / 37.0 | 88 / 87 | 43 / 1 / 0 | 62 |  | punchhh / obj. Tristan97 - the scenery [Magical] |
| 7.32 | 5.80 | 7.32 | 6.71 / 6.41 / 5.81 | <0.6x | 0.45x | chordstream | 212 | 138 | 22.2 | 2.47 | 42.5 / 36.0 | 90 / 83 | 36 / 1 / 16 | 70 | 90.48 | kooridori feat. 猫柳なぎ / BAECON - Primo Magic [Sparkle] [[st_2]] |
| 7.33 | 5.73 | 7.33 | 6.69 / 6.37 / 5.74 | <0.6x | 0.45x | chordstream | 210* | 119 | 17.6 | 2.22 | 40.0 / 38.0 | 77 / 71 | 24 / 0 / 3 | 52 |  | saaa - Anosognosia [SOBER] |
| 7.33 | 5.73 | 7.33 | 6.69 / 6.37 / 5.73 | <0.6x | 0.50x | chordstream | 170 | 124 | 29.2 | 3.40 | 39.0 / 36.0 | 95 / 90 | 43 / 0 / 24 | 46 | 94.75 | er - Ten Desires. [Hexagon] |
| 7.34 | 5.79 | 7.34 | 6.72 / 6.41 / 5.79 | <0.6x | 0.45x | chordstream | 176 | 153 | 22.3 | 2.52 | 40.5 / 35.5 | 94 / 93 | 60 / 0 / 0 | 60 |  | Silentroom × 駿 - Nhelv -Genocide- |
| 7.35 | 5.72 | 7.35 | 6.70 / 6.37 / 5.72 | <0.6x | 0.50x | chordstream | 186 | 93 | 25.8 | 2.43 | 39.0 / 37.5 | 89 / 82 | 50 / 0 / 3 | 64 | 91.53 | Yu^ta - シオカラ節 (Club & FM Remix) [S+99] |
| 7.36 | 5.71 | 7.36 | 6.70 / 6.37 / 5.71 | <0.6x | 0.50x | chordstream | 176 | 98 | 28.2 | 2.74 | 39.0 / 37.0 | 96 / 92 | 72 / 0 / 4 | 64 | 91.05 | Yu^ta feat. みずにんじん - Fly up to : the Sky [HEAVEN] |
| 7.37 | 5.84 | 7.37 | 6.76 / 6.45 / 5.83 | <0.6x | 0.45x | chordstream | 184* | 154 | 20.4 | 2.41 | 41.0 / 35.0 | 86 / 79 | 29 / 4 / 11 | 50 | 91.65 | tcheb / mov:Roaring Flame / Illust:ゆーま。/差分 赤い人 - Shade of Gloria [INFERNO] |
| 7.38 | 5.78 | 7.38 | 6.74 / 6.43 / 5.79 | <0.6x | 0.45x | chordstream | 200 | 97 | 25.9 | 2.33 | 41.0 / 37.0 | 91 / 84 | 60 / 1 / 0 | 72 |  | こどものなみだ / BANZAI - 白の魔法の光 (LHGOD-) |
| 7.38 | 5.80 | 7.38 | 6.75 / 6.43 / 5.80 | <0.6x | 0.45x | chordstream | 210 | 157 | 19.4 | 2.25 | 41.0 / 37.0 | 86 / 78 | 27 / 7 / 9 | 49 | 92.40 | otoshi.b × みゅい & tolz × はしたかさん & mute - 玉響サーチライト [Little Little Unisons] |
| 7.39 | 5.84 | 7.39 | 6.77 / 6.46 / 5.84 | <0.6x | 0.50x | chordstream +tech | 201 | 163 | 18.4 | 2.20 | 38.5 / 34.0 | 81 / 75 | 24 / 3 / 9 | 60 |  | 黒皇帝 - alicemourn [INSANE] |
| 7.39 | 5.81 | 7.39 | 6.76 / 6.45 / 5.82 | <0.6x | 0.45x | chordstream +tech | 180 | 159 | 23.4 | 2.80 | 42.5 / 37.0 | 90 / 84 | 26 / 4 / 18 | 46 | 90.99 | COWBELL MASTER 心愛 -COCOA- - GET ON WiTH FUNKOT [SP X-BUNNY] |
| 7.39 | 5.93 | 7.39 | 6.81 / 6.51 / 5.93 | <0.6x | 0.45x | chordstream | 175 | 110 | 24.9 | 2.83 | 40.0 / 35.0 | 95 / 93 | 42 / 0 / 24 | 52 |  | Sho Fish - Sparks Hit My Head [ShortCircuit] |
| 7.40 | 5.79 | 7.40 | 6.76 / 6.44 / 5.79 | <0.6x | 0.45x | chordstream | 186 | 124 | 21.5 | 2.41 | 40.0 / 38.0 | 86 / 85 | 49 / 1 / 1 | 49 |  | itaojirou - Way of Life! -life- |
| 7.40 | 5.85 | 7.80 | 7.18 / 6.87 / 6.25 | <0.6x | 0.45x | jack | 214 | 129 | 19.6 | 2.67 | 42.5 / 36.5 | 83 / 77 | 19 / 1 / 25 | 22 | 89.46 | kanoryo/obj:赤い人 - 幽冥クライシス[INFERNO] |
| 7.41 | 5.90 | 7.41 | 6.81 / 6.50 / 5.90 | <0.6x | 0.45x | chordstream | 170 | 134 | 18.5 | 2.41 | 40.0 / 37.0 | 89 / 86 | 32 / 1 / 8 | 42 |  | Puru - Grimheart [Project AG] |
| 7.44 | 5.88 | 7.44 | 6.81 / 6.50 / 5.88 | <0.6x | 0.40x | chordstream | 180 | 126 | 22.5 | 2.53 | 43.5 / 38.0 | 92 / 87 | 48 / 0 / 6 | 50 |  | 美樹さやか vs. 美樹さやか (fw. 美樹さやか) - squartatrice |
| 7.47 | 5.92 | 7.87 | 7.25 / 6.94 / 6.32 | <0.6x | 0.45x | jack | 105 | 130 | 23.9 | 3.07 | 42.0 / 36.0 | 98 / 95 | 34 / 0 / 41 | 38 |  | 前川みく + 多田李衣菜 / さぶん : ゆさ こずえ - Rockstar [KOZUExtra] |
| 7.48 | 5.84 | 7.48 | 6.82 / 6.50 / 5.84 | <0.6x | 0.45x | chordstream | 200 | 125 | 25.0 | 2.65 | 41.0 / 37.0 | 93 / 90 | 54 / 2 / 5 | 60 |  | ルゼ / selene. - Titanomaquia -Genocide- |
| 7.52 | 5.93 | 7.52 | 6.89 / 6.57 / 5.94 | <0.6x | 0.45x | chordstream | 200 | 143 | 20.9 | 2.52 | 41.5 / 37.5 | 84 / 76 | 21 / 4 / 18 | 51 | 93.85 | 翡乃イスカ / A - Cosmogazer[3099.10.13] |
| 7.53 | 5.92 | 7.53 | 6.89 / 6.56 / 5.92 | <0.6x | 0.45x | chordstream | 180* | 177 | 19.6 | 2.77 | 42.0 / 39.5 | 88 / 87 | 34 / 0 / 17 | 31 |  | Alex Turell - GOTH (Darksabun Edit) [Nightmare: DEMONstration] |
| 7.55 | 5.95 | 7.95 | 7.31 / 6.99 / 6.35 | <0.6x | 0.45x | jack +tech | 200 | 154 | 21.8 | 2.30 | 42.0 / 36.0 | 86 / 78 | 17 / 6 / 18 | 57 | 91.75 | ああああ茶漬け / A - さよならコスモノート [3544.11.01] |
| 7.57 | 5.90 | 7.57 | 6.90 / 6.57 / 5.90 | <0.6x | 0.45x | chordstream | 191* | 146 | 21.2 | 2.34 | 43.0 / 34.5 | 92 / 85 | 44 / 5 / 0 | 56 |  | xi / obj.siokaze - Halcyon [Prelapsarian] |
| 7.58 | 5.92 | 7.98 | 7.32 / 6.98 / 6.32 | <0.6x | 0.45x | jack | 175 | 111 | 29.9 | 3.35 | 39.5 / 36.5 | 99 / 93 | 29 / 1 / 45 | 42 |  | Freezer feat. 妃苺 - Berry Go!! [Other] |
| 7.59 | 5.98 | 8.00 | 7.35 / 7.03 / 6.38 | <0.6x | 0.45x | jack | 212 | 119 | 25.0 | 3.44 | 42.0 / 38.5 | 90 / 88 | 8 / 0 / 44 | 25 |  | Sampling Challenger BYTE / obj : Mary_Sue - School of Scramble [FINAL EXAM] |
| 7.71 | 6.03 | 7.71 | 7.04 / 6.70 / 6.03 | <0.6x | 0.45x | chordstream | 185 | 108 | 23.3 | 2.79 | 42.0 / 40.5 | 89 / 88 | 40 / 0 / 10 | 34 | 91.57 | SEPHID BGA by EraPi0nner / obj:Criyajuh - Enneaquest [CODE:lain] |
| 7.73 | 6.06 | 8.13 | 7.46 / 7.13 / 6.46 | <0.6x | 0.45x | jack | 195 | 136 | 27.6 | 3.23 | 42.5 / 38.5 | 94 / 94 | 23 / 0 / 47 | 26 | 93.54 | nmk / obj:Omino - sola[Other] |
| 7.74 | 6.09 | 8.14 | 7.48 / 7.15 / 6.49 | <0.6x | 0.45x | jack | 220 | 66 | 26.3 | 3.82 | 42.5 / 38.5 | 97 / 93 | 2 / 0 / 54 | 23 | 81.59 | P4koo feat. A.Dokuga - FRAGMENT. [God Speed] |
| 7.85 | 6.19 | 8.25 | 7.58 / 7.25 / 6.59 | <0.6x | 0.50x | jack | 200* | 147 | 22.8 | 4.02 | 39.0 / 37.5 | 92 / 91 | 0 / 0 / 45 | 2 |  | sasakure.UK / obj. laner - 海神寓拝[for whale] |

### st3 (170 charts)

| SR | HT SR | eSR | eSR at 0.9 / 0.85 / 0.75x | Rate → C | Wall rate | Type | BPM | Len s | nps | Chord | Peak / p90 | ≥16 / ≥19 % | CS / S / JK % | Thumb/min | Best / now | Chart |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5.65 | 4.61 | 5.65 | 5.23 / 5.02 / 4.61 | 0.60x | 0.60x | chordstream | 120 | 160 | 21.4 | 2.80 | 32.5 / 27.0 | 93 / 82 | 58 / 0 / 11 | 37 | 96.51 | MINT - CYCLONE ［微縦］ |
| 6.04 | 4.67 | 6.34 | 5.79 / 5.51 / 4.96 | <0.6x | 0.60x | stream | 155 | 85 | 24.0 | 1.00 | 32.5 / 31.5 | 98 / 94 | 0 / 74 / 0 | 205 |  | ueotan - Mario Paint (Time Regression Mix for BMS) [D-ANOTHER] |
| 6.07 | 4.93 | 6.07 | 5.61 / 5.38 / 4.92 | <0.6x | 0.55x | chordstream +tech | 177 | 132 | 19.0 | 2.11 | 34.0 / 26.0 | 92 / 76 | 50 / 12 / 5 | 46 |  | かたぎり - Angel's Salad [REALISM] |
| 6.16 | 4.86 | 6.16 | 5.64 / 5.38 / 4.86 | 0.60x | 0.55x | chordstream | 137 | 140 | 23.3 | 2.55 | 33.0 / 31.0 | 94 / 92 | 55 / 0 / 20 | 30 |  | Nami Haven - Save the Water [Refrain From Swilling Water] |
| 6.34 | 5.03 | 6.34 | 5.81 / 5.55 / 5.02 | <0.6x | 0.55x | chordstream | 144 | 137 | 17.8 | 2.31 | 33.0 / 28.5 | 91 / 78 | 32 / 0 / 29 | 49 |  | Junk / obj:KCOOL - The Formula [連打の原理] |
| 6.34 | 5.03 | 6.34 | 5.82 / 5.55 / 5.03 | <0.6x | 0.60x | chordstream | 130 | 146 | 20.8 | 2.84 | 32.5 / 30.0 | 94 / 92 | 40 / 0 / 23 | 28 |  | ridis /obj. laner - Rigel [mayones] |
| 6.39 | 5.09 | 6.69 | 6.17 / 5.91 / 5.39 | <0.6x | 0.50x | stream | 300* | 91 | 23.0 | 1.43 | 39.0 / 32.0 | 94 / 93 | 0 / 68 / 0 | 152 |  | Vector27 vs Blue-J/さ - Complex path(bms edit) [さぼてんのとげザ－] |
| 6.46 | 5.11 | 6.46 | 5.92 / 5.65 / 5.11 | <0.6x | 0.55x | chordstream | 159 | 115 | 22.8 | 2.55 | 34.5 / 31.0 | 88 / 86 | 62 / 0 / 4 | 50 |  | あとぅす feat. はらもりよしな / Lian - Rusty Gate [SAVIOR] [[st_3]] |
| 6.46 | 5.09 | 6.86 | 6.31 / 6.03 / 5.48 | <0.6x | 0.55x | jack | 160 | 156 | 19.4 | 3.13 | 34.0 / 32.0 | 91 / 83 | 28 / 0 / 31 | 22 | 97.40 | みーに feat. 初音ミク - Edge of bravery[Persist in Devastation] |
| 6.47 | 5.12 | 6.47 | 5.93 / 5.66 / 5.12 | <0.6x | 0.55x | chordstream | 143 | 122 | 20.5 | 2.16 | 33.5 / 31.0 | 87 / 81 | 46 / 1 / 12 | 40 |  | I\'m Sorry for STASTA - Plasma Sphere (SP kusofumen) |
| 6.49 | 5.16 | 6.79 | 6.26 / 5.99 / 5.46 | <0.6x | 0.50x | stream +tech | 175 | 153 | 15.7 | 1.45 | 36.0 / 30.0 | 74 / 62 | 4 / 31 / 1 | 78 |  | Shinji Hirano / obj:Rian - OR [issue] [Insane] |
| 6.51 | 5.16 | 6.51 | 5.97 / 5.70 / 5.16 | <0.6x | 0.55x | chordstream | 122 | 133 | 26.1 | 3.34 | 35.0 / 32.5 | 98 / 98 | 56 / 0 / 33 | 29 |  | ridis(Rai) / obj. laner - Dilapidated city [おにぎり] |
| 6.51 | 5.19 | 6.51 | 5.98 / 5.72 / 5.19 | <0.6x | 0.60x | chordstream | 117 | 153 | 21.3 | 3.19 | 32.0 / 29.0 | 92 / 89 | 42 / 0 / 23 | 31 |  | otoshi.b × みゅい × はしたかさん × BAECON - Cong＊Chu＊Jelly [mint flavor] |
| 6.54 | 5.26 | 6.54 | 6.03 / 5.77 / 5.26 | <0.6x | 0.55x | chordstream | 155 | 107 | 23.1 | 2.61 | 35.0 / 32.0 | 97 / 89 | 61 / 0 / 10 | 56 |  | Gun-SEKI // 如 - This is the RAVE!! (Extra7) |
| 6.55 | 5.15 | 6.55 | 5.99 / 5.71 / 5.15 | <0.6x | 0.55x | chordstream | 157 | 118 | 24.4 | 2.61 | 35.0 / 32.0 | 92 / 89 | 65 / 0 / 3 | 43 |  | あとぅす feat. はらもりよしな / Lian - Rechenaultia [INFATUATION] [[st_3]] |
| 6.58 | 5.15 | 6.58 | 6.01 / 5.72 / 5.15 | <0.6x | 0.50x | chordstream | 155 | 157 | 29.5 | 2.88 | 36.0 / 33.0 | 98 / 98 | 94 / 0 / 0 | 42 |  | -45 / Karin-C - A D D i c T i O N 4 5 0 0 0 0 0 [sfida] [[st_3]] |
| 6.59 | 5.21 | 6.59 | 6.03 / 5.76 / 5.20 | <0.6x | 0.50x | chordstream | 150 | 147 | 23.9 | 2.58 | 37.5 / 32.5 | 93 / 90 | 69 / 0 / 1 | 47 |  | silcostones - METABOKNIGHT [PIZZA] |
| 6.62 | 5.26 | 6.62 | 6.07 / 5.80 / 5.26 | <0.6x | 0.50x | chordstream | 140 | 138 | 16.0 | 2.10 | 37.5 / 31.5 | 69 / 65 | 29 / 3 / 0 | 39 |  | qfeileadh - plentifulness [SP FLOWER] |
| 6.67 | 5.30 | 6.97 | 6.42 / 6.15 / 5.60 | <0.6x | 0.45x | stream | 175 | 121 | 23.3 | 1.46 | 41.0 / 32.0 | 92 / 86 | 9 / 65 / 0 | 135 |  | Alkome / 魔女 - BIG LOVE [HEARTFUL] [[st_3]] |
| 6.68 | 5.19 | 6.68 | 6.09 / 5.79 / 5.20 | <0.6x | 0.50x | chordstream | 235* | 131 | 24.0 | 2.00 | 35.5 / 33.0 | 85 / 82 | 56 / 1 / 0 | 72 |  | SECRET HEROINE 朝霧-ASAGI-/ 差分 赤い人 - MA.DA.KA.NA. MAKAIWARS(仮)[INFERNO] |
| 6.69 | 5.25 | 6.69 | 6.11 / 5.82 / 5.25 | <0.6x | 0.50x | chordstream +tech | 162 | 138 | 23.7 | 2.02 | 37.0 / 33.0 | 92 / 84 | 37 / 18 / 9 | 70 |  | horoscope / selene. - Leonids -Eclipse- |
| 6.71 | 5.27 | 7.01 | 6.43 / 6.14 / 5.56 | <0.6x | 0.50x | stream | 145 | 113 | 27.0 | 1.43 | 36.5 / 33.5 | 98 / 97 | 0 / 72 / 0 | 202 |  | -45/わなな・BANI / obj:発汗BMS - Empress of Raizze [フルマラソン] |
| 6.72 | 5.28 | 6.72 | 6.14 / 5.85 / 5.27 | <0.6x | 0.55x | chordstream | 148 | 182 | 21.7 | 2.69 | 34.5 / 31.5 | 83 / 83 | 50 / 0 / 7 | 40 |  | saikoro - far in the blue sky... [remember...] |
| 6.74 | 5.33 | 6.74 | 6.17 / 5.89 / 5.33 | <0.6x | 0.50x | chordstream +tech | 170 | 158 | 18.8 | 1.97 | 36.5 / 33.0 | 85 / 78 | 40 / 10 / 0 | 63 | 92.51 | 翡乃イスカ × otoshi.b - Twin☆kle Galaxies [Journey 2 Sparkling Galaxies!!] |
| 6.76 | 5.40 | 6.76 | 6.21 / 5.94 / 5.39 | <0.6x | 0.50x | chordstream | 150 | 108 | 19.7 | 2.62 | 39.0 / 31.0 | 88 / 81 | 25 / 1 / 24 | 37 |  | 竜。 feat.結月ゆかり obj:音ゲーマーゆかり - あのね、涙は。[凛] |
| 6.77 | 5.32 | 7.07 | 6.49 / 6.20 / 5.62 | <0.6x | 0.50x | stream | 167 | 121 | 24.1 | 1.48 | 36.5 / 34.0 | 91 / 85 | 1 / 47 / 11 | 125 |  | Yu^ta - Planisphere [Hexagon] |
| 6.78 | 5.25 | 6.78 | 6.17 / 5.86 / 5.25 | <0.6x | 0.50x | chordstream | 210 | 96 | 25.5 | 2.08 | 36.5 / 36.0 | 95 / 94 | 45 / 9 / 13 | 90 |  | しらいし - Happico Happico -mundanity- |
| 6.81 | 5.33 | 7.11 | 6.52 / 6.22 / 5.63 | <0.6x | 0.50x | stream | 185 | 135 | 24.4 | 1.63 | 36.5 / 34.0 | 97 / 95 | 34 / 39 / 0 | 118 |  | 養土卵 光 / 浜 柔好 / air / SHARLES. - electric butterfly/side:A |
| 6.81 | 5.34 | 6.81 | 6.22 / 5.92 / 5.33 | <0.6x | 0.50x | chordstream | 200 | 124 | 25.4 | 2.37 | 37.5 / 34.0 | 94 / 91 | 52 / 3 / 16 | 92 | 93.98 | GU-Note / obj: Mary_Sue - Purely Runes 〔SP Maryther 7keys〕 |
| 6.81 | 5.33 | 7.11 | 6.52 / 6.22 / 5.63 | <0.6x | 0.50x | stream | 175 | 114 | 19.7 | 1.68 | 38.0 / 33.5 | 81 / 78 | 8 / 38 / 0 | 101 |  | syzfonics - BLAST [Radiation+] |
| 6.82 | 5.38 | 7.12 | 6.54 / 6.26 / 5.68 | <0.6x | 0.50x | stream +tech | 160 | 121 | 20.8 | 1.50 | 38.5 / 32.0 | 85 / 80 | 15 / 34 / 0 | 98 |  | er/ 差分 赤い人 - 年中夢中な好奇心[INFERNO] |
| 6.83 | 5.40 | 6.83 | 6.26 / 5.97 / 5.39 | <0.6x | 0.55x | chordstream | 144 | 123 | 22.4 | 3.15 | 35.0 / 33.0 | 90 / 86 | 45 / 0 / 5 | 27 |  | 榊原ゆい/Team-OZ/山下慎一狼 remixed by Lemon beads - ドキドキ☆ココロ☆フレーバー (Lemon beads Hands-Up bootleg) -BMS Edit- |
| 6.85 | 5.40 | 6.85 | 6.27 / 5.98 / 5.40 | <0.6x | 0.50x | chordstream | 150 | 127 | 27.8 | 2.76 | 36.0 / 34.5 | 99 / 97 | 74 / 0 / 1 | 55 |  | Silentroom × mommy × Nate / selene. - Implexrough -Genocide- |
| 6.85 | 5.39 | 6.85 | 6.27 / 5.97 / 5.39 | <0.6x | 0.50x | chordstream | 161 | 110 | 19.0 | 2.49 | 35.5 / 33.5 | 81 / 70 | 30 / 0 / 9 | 36 |  | 69 de 74 feat.小宮真央 - Stand Up!! Stand Up!![DESPERATE] |
| 6.85 | 5.36 | 6.85 | 6.25 / 5.95 / 5.36 | <0.6x | 0.50x | chordstream | 285 | 133 | 21.6 | 1.74 | 38.5 / 34.0 | 83 / 77 | 28 / 24 / 0 | 91 | no NM pass | ROKINA / obj:スノート - Icicle Stinger [反逆の月] |
| 6.85 | 5.48 | 7.25 | 6.70 / 6.42 / 5.87 | <0.6x | 0.50x | jack +tech | 256 | 112 | 24.4 | 3.39 | 36.0 / 32.0 | 96 / 94 | 2 / 2 / 57 | 36 |  | dawn-system - ただいま、Bar“BOOMY” [ばぶぅみぃ] |
| 6.86 | 5.45 | 6.86 | 6.30 / 6.01 / 5.45 | <0.6x | 0.45x | chordstream | 145 | 132 | 24.2 | 2.55 | 41.0 / 31.5 | 93 / 92 | 65 / 1 / 0 | 42 |  | kanone - Blue Dragoon - Ｏ Ｖ Ｅ Ｒ 　 Ｋ  Ｉ  Ｌ Ｌ - |
| 6.87 | 5.41 | 6.87 | 6.29 / 5.99 / 5.41 | <0.6x | 0.50x | chordstream +tech | 215 | 124 | 18.5 | 1.97 | 38.0 / 33.5 | 77 / 71 | 15 / 14 / 4 | 42 |  | Neun_jack - Gypsy gets the Tek [Maryther] |
| 6.88 | 5.50 | 7.28 | 6.73 / 6.45 / 5.90 | <0.6x | 0.50x | jack | 128 | 135 | 24.7 | 3.62 | 38.5 / 32.0 | 95 / 87 | 3 / 0 / 53 | 24 | 88.90 | ミズゴロウ - ミシロタウン2014 [Hexagon] |
| 6.89 | 5.48 | 6.89 | 6.33 / 6.05 / 5.48 | <0.6x | 0.50x | chordstream | 145 | 119 | 19.7 | 2.24 | 39.0 / 31.5 | 84 / 78 | 44 / 0 / 1 | 33 |  | 椎名まゆり - 星屑アポトーシス [WILLTHER] |
| 6.89 | 5.45 | 6.89 | 6.31 / 6.02 / 5.45 | <0.6x | 0.50x | chordstream | 227 | 136 | 22.4 | 2.12 | 38.0 / 34.0 | 90 / 88 | 7 / 3 / 1 | 74 |  | Lime - Stellaria [Stellae mare] |
| 6.89 | 5.43 | 6.89 | 6.30 / 6.01 / 5.42 | <0.6x | 0.50x | chordstream | 130* | 87 | 23.0 | 3.42 | 36.0 / 33.5 | 88 / 87 | 51 / 0 / 10 | 30 |  | Yu^ta feat. みずにんじん / obj:七海 - Kiss me, please. -To The Future- |
| 6.91 | 5.42 | 6.91 | 6.32 / 6.02 / 5.43 | <0.6x | 0.50x | chordstream | 196* | 140 | 21.8 | 2.01 | 38.5 / 34.5 | 92 / 87 | 37 / 14 / 2 | 69 |  | Luxion /差分 赤い人 - High-Priestess[INFERNO] |
| 6.91 | 5.41 | 7.21 | 6.61 / 6.31 / 5.71 | <0.6x | 0.50x | stream | 175 | 100 | 21.9 | 1.75 | 37.0 / 34.5 | 90 / 86 | 20 / 30 / 0 | 107 |  | wa. remixed celas / obj:BAECON - 銀の風邪 |
| 6.91 | 5.39 | 6.91 | 6.30 / 6.00 / 5.39 | <0.6x | 0.50x | chordstream | 165 | 129 | 30.0 | 2.22 | 39.0 / 35.0 | 100 / 99 | 82 / 12 / 0 | 89 | no NM pass | LisicA / movie : ルゼ(LuzeriA) / illust : Orphee - テウメッサ -Violence- |
| 6.91 | 5.48 | 6.91 | 6.34 / 6.05 / 5.48 | <0.6x | 0.50x | chordstream | 138 | 139 | 20.7 | 2.74 | 36.5 / 34.0 | 93 / 92 | 55 / 0 / 2 | 41 |  | syatten - aliceblue (Radio Edit) [Daintiest] |
| 6.91 | 5.47 | 6.91 | 6.33 / 6.05 / 5.47 | <0.6x | 0.50x | chordstream | 144 | 147 | 19.4 | 2.80 | 37.5 / 32.5 | 87 / 86 | 40 / 0 / 13 | 31 |  | あとぅす / obj:Tortinita - al fine[Dear Ms. "A",] |
| 6.92 | 5.42 | 6.92 | 6.32 / 6.02 / 5.42 | <0.6x | 0.50x | chordstream | 122 | 133 | 22.2 | 1.77 | 39.0 / 35.0 | 92 / 90 | 30 / 28 / 0 | 77 |  | scytheleg - gazer [Delay MANIAQ] |
| 6.93 | 5.51 | 6.93 | 6.36 / 6.08 / 5.51 | <0.6x | 0.50x | chordstream | 140 | 137 | 19.5 | 2.86 | 36.0 / 33.0 | 91 / 87 | 39 / 0 / 17 | 44 |  | syatten + 140 obj:Icyc1e - Evangelize (Radio Edit) (Icyther) |
| 6.94 | 5.54 | 6.94 | 6.38 / 6.10 / 5.54 | <0.6x | 0.50x | chordstream | 190 | 123 | 21.3 | 2.50 | 38.0 / 32.0 | 90 / 85 | 56 / 0 / 2 | 58 |  | LeaF / obj:BAECON vs 秘密 - Evanescent[DAYDREAM] |
| 6.94 | 5.51 | 6.94 | 6.37 / 6.08 / 5.51 | <0.6x | 0.50x | chordstream | 198 | 98 | 23.1 | 2.34 | 39.0 / 34.0 | 97 / 94 | 67 / 0 / 0 | 58 |  | TEKINA - H.A.L. X-Form |
| 6.95 | 5.60 | 6.95 | 6.41 / 6.14 / 5.60 | <0.6x | 0.50x | chordstream | 152 | 140 | 21.6 | 2.71 | 38.0 / 34.0 | 92 / 88 | 47 / 0 / 18 | 53 | 87.52 | yassu feat. ちな - 友情＞＞＞(越えられない壁)＞＞＞恋愛 -ぎゃる- |
| 6.96 | 5.53 | 6.96 | 6.39 / 6.10 / 5.53 | <0.6x | 0.50x | chordstream | 132 | 134 | 23.8 | 2.56 | 36.5 / 32.0 | 92 / 87 | 50 / 3 / 3 | 55 |  | qfeileadh feat. レゾナンスもえこ / obj:C4 - サカサマの空に在ったのは [SP PUDDLE] |
| 6.97 | 5.44 | 6.97 | 6.36 / 6.05 / 5.44 | <0.6x | 0.50x | chordstream | 300 | 88 | 26.6 | 3.14 | 38.5 / 36.5 | 99 / 97 | 79 / 0 / 11 | 31 |  | FALL feat. yufu_sekka/さ - コスモワンダラー (･∀･) |
| 6.97 | 5.50 | 6.97 | 6.38 / 6.09 / 5.50 | <0.6x | 0.45x | chordstream | 154 | 125 | 27.5 | 2.80 | 41.5 / 33.5 | 98 / 97 | 52 / 1 / 16 | 50 |  | MINT - CYCLONE ［微縦］ |
| 6.99 | 5.66 | 7.39 | 6.86 / 6.59 / 6.05 | <0.6x | 0.50x | jack | 151 | 118 | 23.2 | 2.92 | 37.5 / 33.5 | 96 / 92 | 25 / 1 / 35 | 28 |  | わかどり - NightTheater [FishLife] |
| 7.00 | 5.51 | 7.29 | 6.70 / 6.40 / 5.81 | <0.6x | 0.50x | stream +tech | 150 | 117 | 22.9 | 1.54 | 37.5 / 35.5 | 92 / 88 | 15 / 41 / 0 | 111 |  | w_tre - FIONA [DREAM] |
| 7.00 | 5.57 | 7.00 | 6.43 / 6.14 / 5.57 | <0.6x | 0.50x | chordstream | 134 | 125 | 22.1 | 2.82 | 36.5 / 31.0 | 93 / 84 | 30 / 0 / 21 | 36 |  | yassu / 小宮真央 - Midnight Driving |
| 7.03 | 5.47 | 7.03 | 6.41 / 6.10 / 5.48 | <0.6x | 0.50x | chordstream +tech | 165 | 117 | 20.3 | 2.02 | 39.0 / 37.0 | 88 / 80 | 28 / 20 / 1 | 66 |  | kurenaissance / obj:夢瑠 - glorious red - 赫月、黒陽ヲ穿ツ - [yumether] |
| 7.04 | 5.52 | 7.04 | 6.44 / 6.13 / 5.53 | <0.6x | 0.55x | chordstream | 208 | 148 | 26.6 | 2.37 | 34.5 / 33.5 | 90 / 86 | 55 / 0 / 7 | 60 |  | Utuka / fuko - Oracle [load] [[st_3]] |
| 7.04 | 5.51 | 7.04 | 6.43 / 6.12 / 5.51 | <0.6x | 0.45x | chordstream | 180 | 116 | 23.1 | 2.40 | 39.5 / 36.0 | 91 / 85 | 50 / 1 / 6 | 62 |  | UraL vs LiaN - Non-singularity [Abnormal] |
| 7.04 | 5.55 | 7.04 | 6.44 / 6.15 / 5.55 | <0.6x | 0.50x | chordstream | 232 | 118 | 22.1 | 2.12 | 38.0 / 34.5 | 92 / 86 | 31 / 7 / 12 | 76 | 88.46 | sak feat.みゅい - Unleashed World [terminus] |
| 7.05 | 5.58 | 7.05 | 6.46 / 6.17 / 5.58 | <0.6x | 0.50x | chordstream | 320 | 167 | 19.4 | 2.64 | 36.5 / 34.0 | 91 / 85 | 43 / 0 / 12 | 44 | 89.14 | otoshi.b × FanfRS × はしたかさん / BAECON - Memories in the Blue [Reminiscence] [[st_3]] |
| 7.06 | 5.57 | 7.76 | 7.16 / 6.87 / 6.27 | <0.6x | 0.45x | chordstream +tech | 172 | 140 | 23.3 | 1.88 | 40.5 / 34.5 | 88 / 80 | 40 / 15 / 0 | 80 | no NM pass | remixed celas / 差分 赤い人 - Legend of Seeker[INFERNO] |
| 7.07 | 5.57 | 7.07 | 6.47 / 6.17 / 5.58 | <0.6x | 0.50x | chordstream | 190 | 151 | 21.0 | 2.34 | 37.5 / 35.0 | 84 / 81 | 27 / 0 / 23 | 55 |  | KA-KU feat.春歌ナナ / obj.fuko - ハートマークとエンドロール [Finale] |
| 7.09 | 5.63 | 7.09 | 6.51 / 6.21 / 5.63 | <0.6x | 0.50x | chordstream | 130 | 138 | 23.7 | 3.19 | 36.0 / 33.0 | 92 / 91 | 36 / 0 / 30 | 35 | 89.00 | otoshi.b × みゅい × はしたかさん × BAECON - Cong＊Chu＊Jelly [mint flavor] |
| 7.11 | 5.68 | 7.11 | 6.54 / 6.25 / 5.68 | <0.6x | 0.50x | chordstream | 138* | 111 | 24.7 | 2.92 | 38.5 / 35.5 | 90 / 83 | 43 / 0 / 17 | 31 |  | mommy - Funny Funky Freaky[Hell Infernal Abyss] |
| 7.12 | 5.51 | 7.12 | 6.48 / 6.15 / 5.51 | <0.6x | 0.50x | chordstream | 215* | 103 | 25.2 | 2.37 | 38.5 / 36.5 | 94 / 85 | 46 / 5 / 0 | 69 |  | kei iwata/obj:Charlotte. - CODE-F -soar to the Frontier- [地力] |
| 7.13 | 5.63 | 7.13 | 6.53 / 6.23 / 5.63 | <0.6x | 0.45x | chordstream | 242 | 125 | 24.1 | 2.11 | 40.5 / 33.5 | 94 / 92 | 40 / 24 / 4 | 74 |  | psi - EVERLASTING HAPPiNESS↑ [CAELUM] |
| 7.14 | 5.58 | 7.14 | 6.52 / 6.21 / 5.59 | <0.6x | 0.45x | chordstream | 180 | 161 | 24.8 | 2.51 | 39.5 / 38.0 | 96 / 95 | 42 / 10 / 6 | 49 |  | ZUN (Arr.sun3) - Ancient Memory [MASTER] |
| 7.14 | 5.51 | 7.14 | 6.49 / 6.16 / 5.51 | <0.6x | 0.50x | chordstream | 185* | 121 | 23.4 | 2.34 | 38.5 / 38.0 | 87 / 85 | 50 / 0 / 0 | 53 |  | P4koo / OBJ:けろささ - Illusion of Mind [kerother] |
| 7.14 | 5.63 | 7.14 | 6.54 / 6.23 / 5.63 | <0.6x | 0.45x | chordstream | 150 | 138 | 19.7 | 2.51 | 39.5 / 35.5 | 88 / 84 | 24 / 0 / 23 | 42 |  | Saz - Act #000000 (short) [Extra] |
| 7.14 | 5.68 | 7.14 | 6.55 / 6.26 / 5.68 | <0.6x | 0.50x | chordstream | 368 | 121 | 27.0 | 2.56 | 39.0 / 35.0 | 97 / 93 | 48 / 5 / 4 | 62 |  | tkqn14_Append x NIKANON / BLACK DEATH POISON - dotabata〆trickster [Trick or Trick] [[st_3]] |
| 7.15 | 5.66 | 7.55 | 6.96 / 6.66 / 6.06 | <0.6x | 0.50x | jack | 120 | 112 | 27.7 | 3.78 | 38.5 / 37.0 | 98 / 97 | 0 / 0 / 75 | 20 |  | daisan - ペニンシュラの踊り子 The dancer of a peninsula [Hexagon] |
| 7.15 | 5.64 | 7.15 | 6.54 / 6.24 / 5.64 | <0.6x | 0.45x | chordstream | 200 | 88 | 24.6 | 2.20 | 39.5 / 35.0 | 95 / 89 | 56 / 3 / 3 | 86 |  | Tlahuizcalpantecuhtli / И - Destroyer [Abgrund] |
| 7.16 | 5.67 | 7.16 | 6.57 / 6.27 / 5.67 | <0.6x | 0.45x | chordstream +tech | 225 | 106 | 26.0 | 2.05 | 40.0 / 35.0 | 95 / 93 | 32 / 14 / 8 | 76 |  | ROKINA - Grace Glaciaire [MASTER] |
| 7.16 | 5.76 | 7.16 | 6.60 / 6.32 / 5.76 | <0.6x | 0.50x | chordstream +tech | 109 | 150 | 20.5 | 2.03 | 39.0 / 34.0 | 85 / 83 | 21 / 11 / 9 | 52 |  | tarolabo - 性的猟奇的無意味[7key_Death] |
| 7.18 | 5.62 | 7.18 | 6.56 / 6.25 / 5.62 | <0.6x | 0.50x | chordstream | 191 | 110 | 24.0 | 2.69 | 38.5 / 35.5 | 88 / 76 | 49 / 0 / 5 | 43 | 93.90 | ZUN Remixed by くっちー / Mary_Sue - Koishi ～Closed EyEs [MARYTHER] [[st_3]] |
| 7.18 | 5.71 | 7.18 | 6.59 / 6.29 / 5.70 | <0.6x | 0.50x | chordstream | 134 | 111 | 20.1 | 2.55 | 39.0 / 30.5 | 87 / 81 | 42 / 0 / 14 | 38 |  | ぷらすちっくと女の子 / U - 少女の舞葬 [No_more] |
| 7.18 | 5.67 | 7.58 | 6.97 / 6.67 / 6.06 | <0.6x | 0.50x | jack | 124 | 151 | 25.0 | 3.44 | 39.0 / 35.5 | 93 / 91 | 9 / 0 / 58 | 32 |  | kei_iwata feat.レゾナンスもえこ obj:七海 - ウタカタ・サマーメモリーズ -To The Future- |
| 7.19 | 5.72 | 7.19 | 6.60 / 6.31 / 5.72 | <0.6x | 0.45x | chordstream +tech | 220 | 137 | 21.9 | 2.05 | 40.0 / 34.5 | 89 / 84 | 30 / 16 / 13 | 72 |  | Louie Fibonacci feat. ricono - #DoomeyTunes [Maryther] |
| 7.19 | 5.61 | 7.19 | 6.56 / 6.24 / 5.61 | <0.6x | 0.45x | chordstream | 225 | 124 | 25.7 | 2.26 | 41.0 / 35.5 | 94 / 90 | 44 / 3 / 7 | 84 |  | Judah - F13 [つよい] |
| 7.20 | 5.67 | 7.60 | 6.99 / 6.69 / 6.08 | <0.6x | 0.50x | jack | 126 | 96 | 19.4 | 3.19 | 37.5 / 36.0 | 89 / 86 | 11 / 0 / 30 | 14 |  | roop / И - Chatblanc [La Scala] |
| 7.20 | 5.61 | 7.20 | 6.56 / 6.24 / 5.61 | <0.6x | 0.45x | chordstream | 180 | 118 | 25.1 | 2.68 | 40.0 / 38.0 | 92 / 90 | 47 / 0 / 0 | 52 | 88.98 | honey princess / po - LOVE☆BEAM (orange summer mix) -^^- |
| 7.21 | 5.87 | 7.21 | 6.67 / 6.40 / 5.86 | <0.6x | 0.45x | chordstream | 144 | 142 | 19.1 | 2.43 | 42.0 / 29.0 | 79 / 66 | 26 / 0 / 20 | 30 |  | beatMARIO/obj KAMIO* - HAMMER the TANGRAM　（ボケ+） |
| 7.23 | 5.66 | 7.23 | 6.60 / 6.28 / 5.65 | <0.6x | 0.50x | chordstream | 188* | 135 | 23.7 | 2.33 | 38.5 / 35.5 | 92 / 91 | 60 / 0 / 0 | 69 |  | m108/さ - * Crow Solace * (・∀・) |
| 7.24 | 5.67 | 7.24 | 6.61 / 6.30 / 5.67 | <0.6x | 0.45x | chordstream | 180 | 108 | 29.5 | 2.62 | 40.5 / 37.5 | 93 / 92 | 76 / 0 / 0 | 72 | no NM pass | 秋山 澪 / obj:BAECON - 水晶世界 ～Fracture～ [GOD] |
| 7.26 | 5.62 | 7.26 | 6.61 / 6.28 / 5.63 | <0.6x | 0.45x | chordstream | 170 | 152 | 29.6 | 2.70 | 40.0 / 37.5 | 91 / 91 | 77 / 0 / 0 | 51 | 90.57 | numuto feat. 重音テト/夏色花梨 / Tristan97 - My fearless destiny [Animosus] [[st_3]] |
| 7.27 | 5.67 | 7.27 | 6.63 / 6.31 / 5.67 | <0.6x | 0.50x | chordstream | 174 | 93 | 29.2 | 3.28 | 38.5 / 36.0 | 94 / 94 | 53 / 0 / 21 | 45 |  | knot - cold planet [Hexagon] |
| 7.27 | 5.70 | 7.27 | 6.64 / 6.32 / 5.69 | <0.6x | 0.50x | chordstream | 192 | 130 | 23.0 | 2.22 | 38.0 / 36.0 | 87 / 83 | 44 / 1 / 3 | 62 |  | LunaticSounds / ShiginoEicar - Drop Down [stand alone] |
| 7.29 | 5.83 | 7.29 | 6.70 / 6.41 / 5.82 | <0.6x | 0.45x | chordstream | 190 | 118 | 26.1 | 2.17 | 40.0 / 34.5 | 95 / 90 | 55 / 14 / 0 | 72 |  | ROKINA - Holyvenger [MASTER] |
| 7.30 | 5.77 | 7.30 | 6.69 / 6.38 / 5.77 | <0.6x | 0.45x | chordstream | 180 | 131 | 25.0 | 2.53 | 41.0 / 37.0 | 91 / 89 | 55 / 1 / 0 | 50 |  | void / Gt. HAKKYOU-KUN - Never Escape [Never Give Up] |
| 7.30 | 5.77 | 7.30 | 6.69 / 6.38 / 5.77 | <0.6x | 0.45x | chordstream | 180 | 109 | 26.4 | 2.49 | 41.5 / 37.5 | 91 / 90 | 67 / 1 / 2 | 86 |  | sun3 / Add Sounds:??? / obj. AXION - APOLLON [GOD] |
| 7.31 | 5.76 | 7.71 | 7.09 / 6.78 / 6.16 | <0.6x | 0.50x | jack | 224* | 135 | 24.8 | 3.60 | 38.5 / 35.5 | 92 / 92 | 1 / 0 / 61 | 8 |  | 秋月アキラ feat. 保堂 京 - 黄昏のメロディア [黄泉の歌] |
| 7.31 | 5.75 | 7.31 | 6.69 / 6.37 / 5.75 | <0.6x | 0.45x | chordstream | 200 | 139 | 25.8 | 2.45 | 41.0 / 35.0 | 91 / 90 | 30 / 9 / 25 | 61 |  | kei_iwata - フロンティア↑↑エクスプローラー [UNIVERSE] |
| 7.31 | 5.68 | 7.31 | 6.66 / 6.33 / 5.67 | <0.6x | 0.45x | chordstream | 195 | 119 | 23.6 | 2.06 | 41.5 / 38.5 | 94 / 89 | 41 / 9 / 3 | 84 |  | Yosk! / obj:けろささ - Little Wizard [Kerother] |
| 7.32 | 5.71 | 7.32 | 6.68 / 6.36 / 5.71 | <0.6x | 0.45x | chordstream | 230 | 128 | 20.9 | 2.34 | 39.5 / 37.0 | 83 / 78 | 36 / 0 / 8 | 43 |  | kanoryo / obj:marquee - GREMLIN [EX] |
| 7.32 | 5.89 | 7.32 | 6.75 / 6.46 / 5.89 | <0.6x | 0.45x | chordstream | 150 | 115 | 19.3 | 2.74 | 41.5 / 35.5 | 83 / 76 | 26 / 0 / 22 | 30 |  | vorbis / obj:夢瑠 - Back 2 Oldskool [yumether] |
| 7.33 | 5.72 | 7.33 | 6.69 / 6.37 / 5.73 | <0.6x | 0.45x | chordstream | 180 | 150 | 25.6 | 2.78 | 41.0 / 38.0 | 94 / 90 | 52 / 0 / 9 | 47 | 90.09 | chocolate max - ★SweeT DiscoverY★ -Be HappY!- |
| 7.33 | 5.73 | 7.33 | 6.69 / 6.37 / 5.73 | <0.6x | 0.45x | chordstream | 172 | 139 | 27.0 | 2.53 | 40.5 / 35.0 | 96 / 95 | 75 / 1 / 0 | 90 | 88.96 | 髭姫 feat.しゆ＆橘花音/ 差分 赤い人 - しぇる☆どっきんぐ ～だめ！このままじゃ溢れちゃう！～[INFERNO] |
| 7.33 | 5.72 | 7.33 | 6.69 / 6.36 / 5.72 | <0.6x | 0.45x | chordstream | 190* | 125 | 23.6 | 2.68 | 39.5 / 36.0 | 93 / 93 | 60 / 0 / 0 | 44 |  | DOMINATOR VS SHREDDER - EXORCIST -Execution- |
| 7.35 | 5.82 | 7.35 | 6.74 / 6.43 / 5.82 | <0.6x | 0.45x | chordstream | 200 | 98 | 27.7 | 2.53 | 39.5 / 36.5 | 96 / 95 | 74 / 0 / 0 | 66 |  | xi / obj:BAECON - Time files[GOD] |
| 7.36 | 5.80 | 7.36 | 6.74 / 6.43 / 5.80 | <0.6x | 0.45x | chordstream | 150 | 132 | 22.6 | 2.71 | 42.0 / 36.5 | 93 / 93 | 59 / 0 / 0 | 36 |  | sasakure.UK - Sygnal [Other] |
| 7.37 | 5.75 | 7.37 | 6.72 / 6.40 / 5.75 | <0.6x | 0.50x | chordstream | 178 | 131 | 25.1 | 2.50 | 38.5 / 36.0 | 93 / 89 | 57 / 1 / 2 | 51 |  | tanacoro/BGA:musao,wars,M.Takezaki / selene. - Dark Sky -Bloody- |
| 7.37 | 5.75 | 7.37 | 6.72 / 6.40 / 5.75 | <0.6x | 0.45x | chordstream | 180 | 121 | 22.4 | 2.63 | 42.5 / 38.0 | 87 / 82 | 43 / 0 / 2 | 36 | 89.63 | はがね / И - +84 [+200] |
| 7.37 | 5.79 | 7.37 | 6.74 / 6.42 / 5.79 | <0.6x | 0.50x | chordstream | 230 | 153 | 16.0 | 2.04 | 38.5 / 37.0 | 77 / 73 | 22 / 0 / 7 | 31 | 89.30 | MisomyL - Catalinesie -Luna- |
| 7.37 | 5.81 | 7.37 | 6.75 / 6.43 / 5.81 | <0.6x | 0.45x | chordstream | 185* | 121 | 21.9 | 2.99 | 40.5 / 37.5 | 90 / 87 | 36 / 0 / 18 | 34 |  | ginkiha - Oriens [LETHAL] |
| 7.38 | 5.75 | 7.38 | 6.73 / 6.40 / 5.75 | <0.6x | 0.45x | chordstream | 185 | 119 | 24.8 | 2.62 | 39.5 / 38.5 | 92 / 90 | 60 / 0 / 7 | 46 |  | Cosmograph - Comet (BMS Edit) [CHOCOMINT=CRIME] |
| 7.38 | 5.74 | 7.38 | 6.72 / 6.39 / 5.74 | <0.6x | 0.45x | chordstream | 182 | 137 | 27.4 | 2.64 | 40.5 / 38.0 | 96 / 95 | 67 / 0 / 6 | 62 |  | SHIKI / obj:DDX - Endless Dream -Zero Dimensions- |
| 7.38 | 5.86 | 7.68 | 7.07 / 6.77 / 6.15 | <0.6x | 0.45x | stream | 145* | 120 | 22.5 | 1.57 | 42.0 / 33.5 | 95 / 93 | 11 / 55 / 3 | 125 |  | SABREMISSILE (mov:jubeated) - Pernicious Deed [陸上] |
| 7.38 | 5.75 | 7.38 | 6.73 / 6.40 / 5.75 | <0.6x | 0.45x | chordstream | 188 | 121 | 26.3 | 2.54 | 40.0 / 37.5 | 86 / 85 | 60 / 0 / 0 | 44 | 86.10 | 猫蟹丸 / obj: black train - 7SP:雪の少女-MorningDash!Mix-[GOD] |
| 7.39 | 5.75 | 7.39 | 6.74 / 6.41 / 5.76 | <0.6x | 0.45x | chordstream | 192 | 110 | 20.4 | 2.34 | 40.0 / 37.5 | 83 / 79 | 41 / 0 / 0 | 35 |  | wa. vs ETIA. - Akasagarbha (Ｔ)貴公・・・ |
| 7.39 | 5.78 | 7.79 | 7.15 / 6.82 / 6.18 | <0.6x | 0.45x | jack | 182 | 128 | 26.0 | 3.27 | 41.5 / 38.0 | 95 / 95 | 21 / 0 / 49 | 35 |  | でぱみぃ - なんかたのしいことないかな -Despair- |
| 7.39 | 5.85 | 7.79 | 7.17 / 6.86 / 6.24 | <0.6x | 0.50x | jack | 205 | 118 | 27.4 | 3.07 | 38.5 / 35.0 | 98 / 94 | 30 / 0 / 46 | 46 |  | Freezer feat. 妃苺 - 温泉大作戦 [温泉卵] |
| 7.41 | 5.84 | 7.41 | 6.78 / 6.47 / 5.84 | <0.6x | 0.45x | chordstream +tech | 190 | 141 | 21.0 | 1.97 | 41.0 / 36.5 | 89 / 83 | 32 / 15 / 0 | 72 | 90.79 | 翡乃イスカ × otoshi.b - Twin☆kle Galaxies [Journey 2 Sparkling Galaxies!!] |
| 7.43 | 5.81 | 7.83 | 7.18 / 6.86 / 6.21 | <0.6x | 0.50x | jack | 111 | 114 | 21.0 | 3.54 | 39.0 / 37.5 | 88 / 87 | 0 / 0 / 55 | 14 |  | Lubinn / obj. laner - 夜明けの少女たち[triple] |
| 7.44 | 5.80 | 7.44 | 6.79 / 6.46 / 5.81 | <0.6x | 0.45x | chordstream +tech | 185 | 119 | 21.8 | 2.18 | 40.5 / 37.5 | 94 / 93 | 28 / 14 / 1 | 58 |  | 髭姫 - Dancing of the spirit (LUNA) |
| 7.45 | 5.81 | 7.45 | 6.79 / 6.47 / 5.81 | <0.6x | 0.45x | chordstream | 186 | 149 | 30.2 | 2.77 | 40.0 / 38.5 | 97 / 97 | 77 / 0 / 0 | 42 | 89.03 | dandeless / 魔女 - bioluminescence [HEARTFUL] [[st_3]] |
| 7.46 | 5.80 | 7.46 | 6.80 / 6.46 / 5.80 | <0.6x | 0.45x | chordstream | 210 | 135 | 20.1 | 2.46 | 41.0 / 39.5 | 89 / 82 | 37 / 2 / 9 | 43 | 90.12 | otoshi.b BGI:はしたかさん - Sparkling☆Sunshine!! [ShinyStrike!!] |
| 7.47 | 5.83 | 7.47 | 6.81 / 6.49 / 5.83 | <0.6x | 0.45x | chordstream | 190 | 116 | 22.7 | 2.61 | 40.0 / 38.0 | 89 / 87 | 5 / 0 / 1 | 44 | 92.68 | NIKITA / misokabocha - 夢、幻。 [SSSSA] |
| 7.47 | 5.89 | 7.47 | 6.84 / 6.52 / 5.89 | <0.6x | 0.45x | chordstream | 180 | 117 | 27.8 | 2.93 | 41.5 / 39.5 | 94 / 93 | 35 / 3 / 20 | 49 |  | tolz feat.音街ウナ - Telescope [Hexagon] |
| 7.48 | 5.87 | 7.88 | 7.24 / 6.92 / 6.27 | <0.6x | 0.45x | jack | 180 | 140 | 28.1 | 3.94 | 41.5 / 39.5 | 96 / 92 | 17 / 0 / 51 | 25 |  | er - STAR STREAM [Hexagon] |
| 7.48 | 5.82 | 7.48 | 6.82 / 6.48 / 5.82 | <0.6x | 0.45x | chordstream | 200* | 114 | 26.4 | 2.19 | 40.0 / 38.5 | 94 / 92 | 52 / 6 / 0 | 95 |  | Yu^ta /差分 赤い人 - ShootingStar[INFERNO] |
| 7.49 | 5.81 | 7.49 | 6.82 / 6.49 / 5.82 | <0.6x | 0.45x | chordstream | 180 | 160 | 26.2 | 2.88 | 42.0 / 39.0 | 96 / 93 | 57 / 0 / 7 | 40 |  | nao/雪仁/水城新人 remixed by Lemon beads - タイヨウパラダイス(Lemon beads J-core bootleg) -BMS Edit- -もういっかい!- |
| 7.49 | 5.86 | 7.89 | 7.24 / 6.91 / 6.26 | <0.6x | 0.45x | jack | 190 | 131 | 23.0 | 3.13 | 40.0 / 38.0 | 95 / 92 | 28 / 0 / 31 | 28 | 93.86 | みーに feat. 初音ミク - Edge of bravery[Persist in Devastation] |
| 7.50 | 5.96 | 7.50 | 6.89 / 6.58 / 5.97 | <0.6x | 0.45x | chordstream | 220 | 139 | 19.5 | 2.41 | 41.0 / 35.5 | 88 / 78 | 23 / 2 / 14 | 50 |  | NASA / ZUN / obj:chack - marchendreams.（BMS edit） [7key Insanity] |
| 7.50 | 5.83 | 7.50 | 6.83 / 6.50 / 5.84 | <0.6x | 0.45x | chordstream | 178 | 129 | 28.0 | 2.65 | 40.5 / 37.0 | 95 / 94 | 54 / 0 / 8 | 50 |  | Lime - Replica -LAST BOSS- |
| 7.50 | 5.85 | 7.50 | 6.84 / 6.51 / 5.85 | <0.6x | 0.45x | chordstream | 189 | 112 | 26.3 | 2.68 | 41.0 / 38.0 | 92 / 90 | 47 / 0 / 0 | 55 | 87.03 | honey princess / po - LOVE☆BEAM (orange summer mix) -^^- |
| 7.51 | 5.84 | 7.51 | 6.84 / 6.51 / 5.84 | <0.6x | 0.45x | chordstream | 182 | 137 | 28.0 | 2.80 | 41.0 / 39.0 | 96 / 91 | 55 / 0 / 10 | 65 |  | SHIKI // BGA:あかくらげ & M.H / selene. - Endless Dream -Reminiscence- |
| 7.51 | 5.88 | 7.51 | 6.86 / 6.53 / 5.87 | <0.6x | 0.45x | chordstream +tech | 192 | 121 | 28.0 | 2.38 | 40.5 / 37.5 | 97 / 93 | 58 / 8 / 4 | 82 |  | 魔界都市ニイガタ（黄泉路テヂーモ×dawn-system×かゆき） - 浮世絵横丁 [Hexagon] |
| 7.52 | 5.87 | 7.52 | 6.86 / 6.53 / 5.87 | <0.6x | 0.45x | chordstream | 184* | 124 | 23.9 | 2.62 | 42.0 / 38.0 | 91 / 89 | 46 / 0 / 4 | 51 |  | Nego_tiator - Paracelestia [Project AG] |
| 7.53 | 5.86 | 7.53 | 6.86 / 6.53 / 5.86 | <0.6x | 0.45x | chordstream | 190 | 134 | 21.8 | 2.61 | 40.5 / 38.5 | 82 / 78 | 44 / 0 / 0 | 29 |  | E0ri4 - Rainy Gate [Squall] |
| 7.54 | 5.91 | 7.54 | 6.89 / 6.56 / 5.91 | <0.6x | 0.50x | chordstream | 175 | 138 | 29.7 | 3.39 | 39.0 / 36.5 | 96 / 94 | 53 / 0 / 19 | 50 | 91.01 | ろうて - アリスの空虚で愉快な人形劇 [Hexagon] |
| 7.56 | 6.00 | 7.56 | 6.93 / 6.62 / 5.99 | <0.6x | 0.40x | chordstream | 180* | 155 | 20.2 | 2.64 | 44.0 / 38.0 | 95 / 91 | 42 / 0 / 5 | 52 |  | eoll / Visual: HEART OF MIND - 010 [MANIAC] |
| 7.57 | 5.93 | 7.97 | 7.31 / 6.99 / 6.33 | <0.6x | 0.45x | jack | 177 | 141 | 29.2 | 2.53 | 39.5 / 36.5 | 97 / 96 | 31 / 0 / 31 | 69 |  | yassu - Memories of Sky -2018- [Hexagon] |
| 7.57 | 5.98 | 7.97 | 7.34 / 7.02 / 6.38 | <0.6x | 0.45x | jack | 209 | 105 | 25.9 | 3.00 | 40.5 / 35.5 | 88 / 85 | 27 / 0 / 31 | 38 | 90.47 | p_d/s_h - Dandelion Sparkle!! (´；ω；｀) |
| 7.61 | 5.98 | 7.61 | 6.96 / 6.63 / 5.98 | <0.6x | 0.45x | chordstream +tech | 212 | 139 | 21.5 | 2.33 | 42.5 / 38.0 | 86 / 82 | 34 / 2 / 14 | 40 |  | uma vs. モリモリあつし - Re:End of a Dream [terminus] |
| 7.61 | 5.96 | 7.61 | 6.95 / 6.62 / 5.96 | <0.6x | 0.45x | chordstream | 182 | 138 | 18.5 | 2.89 | 41.5 / 40.0 | 96 / 95 | 23 / 0 / 9 | 39 |  | 6yen / И - on the sequence #3 [Apocalypsis] |
| 7.62 | 5.97 | 7.62 | 6.96 / 6.63 / 5.97 | <0.6x | 0.45x | chordstream +tech | 196 | 117 | 22.0 | 2.07 | 43.0 / 38.0 | 91 / 84 | 23 / 17 / 4 | 53 |  | Xect. - Emptiness [GOD] |
| 7.63 | 5.95 | 7.63 | 6.96 / 6.62 / 5.95 | <0.6x | 0.45x | chordstream | 186 | 126 | 27.1 | 3.14 | 41.5 / 38.5 | 96 / 93 | 6 / 0 / 2 | 40 |  | イヴ/さ - 絵空事の世界と私　[EX] |
| 7.63 | 6.05 | 7.63 | 7.00 / 6.68 / 6.05 | <0.6x | 0.40x | chordstream | 185 | 127 | 21.9 | 2.79 | 43.5 / 38.5 | 90 / 87 | 40 / 1 / 9 | 32 | 89.77 | ETIA. feat.Jenga - Say A Vengeance [No_more] |
| 7.64 | 6.03 | 7.64 | 7.00 / 6.67 / 6.03 | <0.6x | 0.45x | chordstream | 180 | 123 | 23.0 | 2.86 | 43.0 / 39.5 | 93 / 85 | 32 / 0 / 16 | 58 |  | TCN180 (DJ TECHNORCH) / selene. - Gothic System -Genocide- |
| 7.66 | 6.14 | 7.66 | 7.05 / 6.75 / 6.14 | <0.6x | 0.45x | chordstream +tech | 157 | 101 | 27.9 | 3.07 | 40.0 / 33.5 | 100 / 100 | 56 / 0 / 38 | 37 |  | o.s.gate feat 重音テト / Ds - 重波Samba de Render |
| 7.68 | 5.99 | 7.68 | 7.00 / 6.66 / 5.99 | <0.6x | 0.45x | chordstream | 189 | 139 | 29.1 | 3.21 | 40.5 / 39.0 | 96 / 93 | 58 / 0 / 12 | 42 |  | BOKKEN PINK / 魔女 - eth ken [HEARTFUL] [[st_3]] |
| 7.70 | 6.05 | 7.70 | 7.04 / 6.71 / 6.05 | <0.6x | 0.45x | chordstream | 200* | 146 | 22.8 | 2.97 | 43.0 / 38.5 | 89 / 87 | 21 / 0 / 19 | 35 |  | Team:SASAKURATION / selene. - AVALON -Genocide- |
| 7.72 | 6.04 | 7.72 | 7.05 / 6.72 / 6.05 | <0.6x | 0.40x | chordstream | 195 | 121 | 28.0 | 2.31 | 43.5 / 38.5 | 93 / 91 | 61 / 0 / 0 | 99 |  | bbangsami feat.Sugar Reactor / Haping,SMIN/ 差分　赤い人 - kkotipari Hangaduk[INFERNO] |
| 7.72 | 6.05 | 7.72 | 7.05 / 6.72 / 6.05 | <0.6x | 0.45x | chordstream | 200 | 125 | 23.2 | 2.26 | 43.0 / 38.5 | 90 / 89 | 50 / 2 / 1 | 55 | 87.02 | ROKINA - Happy Ending Story☆ -TrueEND- |
| 7.72 | 6.02 | 7.72 | 7.04 / 6.70 / 6.02 | <0.6x | 0.45x | chordstream | 187 | 123 | 24.9 | 2.60 | 43.0 / 39.0 | 89 / 84 | 43 / 0 / 12 | 48 |  | loz - Cinderella Cage -Trancecore Mix- [K] |
| 7.72 | 6.11 | 7.72 | 7.07 / 6.75 / 6.11 | <0.6x | 0.40x | chordstream | 195* | 148 | 20.8 | 2.37 | 45.0 / 36.5 | 81 / 74 | 39 / 2 / 0 | 48 |  | uet (mov:いかお) - Batrachotoxin -EXHAUST- |
| 7.73 | 6.01 | 7.73 | 7.04 / 6.70 / 6.01 | <0.6x | 0.45x | chordstream | 194 | 129 | 23.3 | 2.70 | 40.0 / 38.5 | 89 / 86 | 42 / 0 / 6 | 35 | 86.71 | Setca. & みーに feat. 初音ミク / potechang - Miokuru Ichiboshi, muga no Sora [WHITE OUT] [[st_3]] |
| 7.74 | 6.03 | 7.74 | 7.06 / 6.72 / 6.04 | <0.6x | 0.45x | chordstream | 198 | 121 | 24.5 | 2.70 | 42.5 / 39.0 | 89 / 88 | 54 / 0 / 7 | 60 |  | 69 de 74 - 確固たる意志[INFERNO] |
| 7.74 | 6.08 | 7.74 | 7.08 / 6.75 / 6.08 | <0.6x | 0.45x | chordstream | 198 | 121 | 28.8 | 2.79 | 42.5 / 38.5 | 93 / 92 | 60 / 0 / 15 | 50 |  | hayato87b - Funky Anthem "F" [SP INSANE] |
| 7.75 | 6.14 | 8.14 | 7.50 / 7.18 / 6.54 | <0.6x | 0.45x | jack +tech | 196 | 124 | 22.8 | 2.93 | 42.5 / 36.5 | 86 / 84 | 17 / 3 / 34 | 45 | 92.15 | LiA /obj: zukocchi - 星少女ステラユニオン -Stella- |
| 7.75 | 6.08 | 7.75 | 7.08 / 6.75 / 6.08 | <0.6x | 0.45x | chordstream | 222* | 131 | 21.6 | 2.37 | 42.5 / 36.5 | 91 / 90 | 37 / 1 / 13 | 51 |  | さかみりと - 地獄の業火で焼肉大会！？ [黄泉混沌火炎地獄] |
| 7.75 | 6.06 | 8.15 | 7.48 / 7.14 / 6.47 | <0.6x | 0.45x | jack | 187 | 130 | 30.0 | 3.93 | 41.0 / 39.5 | 99 / 97 | 7 / 0 / 58 | 24 |  | Remixed by MSMcorp. - カラクリ屋敷(インドネシア地方版) [Hexagon] |
| 7.75 | 6.23 | 7.75 | 7.14 / 6.84 / 6.23 | <0.6x | 0.40x | chordstream +tech | 212 | 138 | 19.0 | 1.81 | 44.5 / 36.0 | 85 / 77 | 30 / 10 / 0 | 80 |  | RearDawn - T'Suramic -Despair- |
| 7.78 | 6.14 | 8.18 | 7.52 / 7.20 / 6.54 | <0.6x | 0.45x | jack | 175 | 111 | 25.5 | 2.53 | 43.0 / 36.5 | 92 / 85 | 30 / 1 / 31 | 70 |  | Freezer feat. 妃苺 / O - Berry Go!! [Bitter] |
| 7.79 | 6.04 | 7.79 | 7.09 / 6.74 / 6.05 | <0.6x | 0.45x | chordstream | 185 | 124 | 30.5 | 3.05 | 42.5 / 40.5 | 97 / 96 | 53 / 0 / 15 | 57 | no NM pass | kohaxy feat. kyon / 魔女 - Liberator [HEARTFUL] [[st_3]] |
| 7.80 | 6.08 | 7.80 | 7.11 / 6.77 / 6.08 | <0.6x | 0.40x | chordstream | 200 | 88 | 27.5 | 2.65 | 43.5 / 40.0 | 96 / 91 | 49 / 1 / 11 | 66 |  | Tlahuizcalpantecuhtli - Destroyer［Oxygen］ |
| 7.80 | 6.10 | 7.80 | 7.12 / 6.77 / 6.09 | <0.6x | 0.40x | chordstream | 170 | 167 | 22.3 | 2.89 | 44.0 / 37.0 | 85 / 84 | 50 / 1 / 3 | 27 |  | Flat:nique Dolls Orchestra - Pure White † Crimson Coffin -Genocide- |
| 7.81 | 6.16 | 8.21 | 7.55 / 7.22 / 6.56 | <0.6x | 0.45x | jack | 200 | 155 | 27.0 | 2.94 | 41.0 / 37.0 | 93 / 92 | 33 / 1 / 35 | 51 |  | Is-m // あまね（COOL&CREATE） - 虹夜パレッド [Pentagon] |
| 7.81 | 6.04 | 7.81 | 7.10 / 6.75 / 6.04 | <0.6x | 0.45x | chordstream | 190 | 101 | 24.2 | 2.54 | 41.5 / 40.5 | 85 / 83 | 46 / 0 / 0 | 54 | 85.57 | Yu^ta feat. みずにんじん - Sigmoid [Supersingulary] |
| 7.81 | 6.11 | 7.81 | 7.13 / 6.79 / 6.11 | <0.6x | 0.45x | chordstream | 197 | 124 | 25.0 | 2.60 | 42.5 / 39.5 | 93 / 91 | 51 / 3 / 5 | 37 | 87.97 | Micelle feat.Yshida / obj:Lian - 俗物フェスティバル[无何之郷] |
| 7.83 | 6.19 | 8.23 | 7.58 / 7.25 / 6.60 | <0.6x | 0.45x | jack | 222* | 133 | 27.5 | 3.17 | 42.0 / 36.5 | 99 / 96 | 18 / 1 / 48 | 30 |  | あるさん / obj. Tristan97 - Bohemian Chic [Eloise] |
| 7.83 | 6.13 | 8.23 | 7.55 / 7.21 / 6.53 | <0.6x | 0.45x | jack | 200 | 124 | 24.2 | 3.13 | 43.0 / 39.0 | 95 / 92 | 28 / 0 / 32 | 30 | 89.21 | みーに feat. 初音ミク - Edge of bravery[Persist in Devastation] |
| 7.85 | 6.09 | 7.85 | 7.15 / 6.79 / 6.09 | <0.6x | 0.45x | chordstream | 194 | 122 | 21.9 | 2.69 | 41.5 / 39.5 | 87 / 81 | 29 / 1 / 3 | 42 |  | K4Y5 / BGI:  / obj.tsukisaka - HAPPILIZE[FELICIA] |
| 7.86 | 6.18 | 7.86 | 7.19 / 6.85 / 6.18 | <0.6x | 0.40x | chordstream | 205 | 125 | 23.7 | 2.25 | 44.0 / 37.0 | 84 / 82 | 34 / 2 / 10 | 59 |  | Len - Septem Peccata Mortalia [Deus] |
| 7.86 | 6.16 | 8.26 | 7.58 / 7.24 / 6.55 | <0.6x | 0.45x | jack | 136* | 138 | 26.2 | 4.40 | 39.5 / 36.5 | 96 / 95 | 0 / 0 / 66 | 1 |  | guna with チーム・キュッキュ / obj. laner - subconsciousness [wide] |
| 8.00 | 6.29 | 8.00 | 7.32 / 6.97 / 6.29 | <0.6x | 0.45x | chordstream | 220 | 131 | 24.3 | 2.34 | 42.0 / 40.0 | 88 / 84 | 27 / 0 / 21 | 63 | no NM pass | KA-KU feat.春歌ナナ / obj.fuko - ハートマークとエンドロール [Finale] |
| 8.10 | 6.40 | 8.50 | 7.82 / 7.48 / 6.80 | <0.6x | 0.45x | jack +tech | 138 | 116 | 29.7 | 5.03 | 41.0 / 35.5 | 98 / 97 | 0 / 0 / 78 | 8 |  | S.S.D. Arranged by Y.W / obj. laner - トレジャーフェスティバル!!!  [wide] |

### st4 (144 charts)

| SR | HT SR | eSR | eSR at 0.9 / 0.85 / 0.75x | Rate → C | Wall rate | Type | BPM | Len s | nps | Chord | Peak / p90 | ≥16 / ≥19 % | CS / S / JK % | Thumb/min | Best / now | Chart |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5.96 | 4.75 | 5.96 | 5.48 / 5.23 / 4.75 | 0.60x | 0.60x | chordstream | 120 | 136 | 20.4 | 2.76 | 32.0 / 29.0 | 91 / 82 | 52 / 0 / 7 | 27 |  | Ras - TURNDOWN [Hexagon] |
| 6.02 | 4.76 | 6.02 | 5.52 / 5.27 / 4.76 | 0.60x | 0.60x | chordstream | 120 | 144 | 23.0 | 3.05 | 32.5 / 30.0 | 97 / 95 | 73 / 0 / 11 | 38 | 92.17 | azu / po - Alicia Story[po] |
| 6.39 | 5.12 | 6.39 | 5.88 / 5.63 / 5.12 | <0.6x | 0.60x | chordstream | 188* | 134 | 26.3 | 2.96 | 32.0 / 31.0 | 99 / 98 | 84 / 0 / 2 | 54 |  | maki (original:watson) - rabbit burrow [rabbit blow] |
| 6.42 | 5.13 | 6.82 | 6.30 / 6.04 / 5.53 | <0.6x | 0.50x | jack | 150 | 140 | 21.0 | 2.48 | 35.5 / 31.0 | 87 / 84 | 26 / 1 / 34 | 39 |  | Lycoris vs. Pied d\'Alouette / obj:speiegelbeeld - Kaleidoscope [FLOURESCENT] |
| 6.47 | 5.06 | 6.47 | 5.91 / 5.63 / 5.06 | <0.6x | 0.50x | chordstream | 165 | 139 | 28.4 | 2.09 | 37.0 / 32.5 | 100 / 99 | 60 / 31 / 0 | 106 | 89.33 | LisicA / 七海+Mary_Sue - Sirohakko -Ceremony- [[st_4]] |
| 6.50 | 5.11 | 6.80 | 6.24 / 5.96 / 5.40 | <0.6x | 0.50x | stream +tech | 190 | 132 | 21.5 | 1.62 | 35.5 / 32.5 | 90 / 87 | 27 / 28 / 3 | 105 |  | かむちゃうらる / qtp13 - Crazy Watermelon [HyperSuika] [[st_4]] |
| 6.51 | 5.10 | 6.51 | 5.95 / 5.66 / 5.10 | <0.6x | 0.55x | chordstream | 175 | 118 | 21.3 | 2.21 | 34.0 / 31.0 | 83 / 79 | 38 / 0 / 19 | 63 |  | paraneumann - CRUSH THE PARTY [BREAK THE RULES] |
| 6.59 | 5.21 | 6.59 | 6.04 / 5.76 / 5.21 | <0.6x | 0.50x | chordstream | 135 | 128 | 25.9 | 3.05 | 36.0 / 33.0 | 98 / 96 | 77 / 0 / 5 | 43 |  | azu / po - Alicia Story[po] |
| 6.60 | 5.18 | 6.60 | 6.03 / 5.75 / 5.18 | <0.6x | 0.55x | chordstream | 288 | 133 | 25.7 | 2.87 | 33.0 / 31.5 | 95 / 91 | 41 / 0 / 30 | 56 |  | mommy / REИ - La Fontaine [7key,Allegro] |
| 6.60 | 5.17 | 6.90 | 6.33 / 6.04 / 5.47 | <0.6x | 0.55x | stream | 142 | 149 | 21.0 | 1.55 | 34.0 / 32.0 | 90 / 88 | 0 / 58 / 0 | 132 |  | 2X - TENTEN |
| 6.63 | 5.34 | 6.63 | 6.11 / 5.85 / 5.34 | <0.6x | 0.55x | chordstream | 160* | 117 | 21.2 | 2.55 | 34.0 / 30.5 | 95 / 89 | 42 / 4 / 19 | 52 |  | xixuezique - ophthalmomyiasis [SP ANOTHER] |
| 6.66 | 5.25 | 6.66 | 6.09 / 5.81 / 5.24 | <0.6x | 0.55x | chordstream | 160 | 109 | 22.9 | 2.36 | 34.0 / 32.0 | 97 / 96 | 56 / 5 / 10 | 57 |  | 牧野 - S.Q.4.D. |
| 6.67 | 5.26 | 6.67 | 6.10 / 5.82 / 5.26 | <0.6x | 0.50x | chordstream | 160 | 121 | 19.6 | 2.10 | 36.0 / 32.0 | 86 / 77 | 33 / 10 / 8 | 55 |  | Hyparpax - Rin-Rin [7K LT's INSANE] |
| 6.67 | 5.26 | 7.37 | 6.80 / 6.52 / 5.95 | <0.6x | 0.55x | stream +tech | 145 | 149 | 22.3 | 1.65 | 34.5 / 32.0 | 90 / 85 | 9 / 48 / 0 | 107 |  | Nakaiankow - Smudge |
| 6.69 | 5.38 | 7.09 | 6.56 / 6.30 / 5.77 | <0.6x | 0.50x | jack | 168* | 92 | 21.6 | 2.37 | 36.5 / 31.0 | 88 / 82 | 5 / 0 / 57 | 45 |  | 削除 - No namer [Pentagon] |
| 6.72 | 5.24 | 6.72 | 6.13 / 5.83 / 5.24 | <0.6x | 0.50x | chordstream | 180 | 186 | 24.6 | 2.04 | 37.0 / 34.0 | 92 / 91 | 36 / 27 / 1 | 91 | 89.77 | syatten + coda - hurt, scenery, groundrainbow [Beautiful Scenery] |
| 6.75 | 5.34 | 7.05 | 6.49 / 6.21 / 5.64 | <0.6x | 0.50x | stream | 182 | 132 | 25.2 | 1.44 | 36.5 / 34.0 | 94 / 94 | 21 / 50 / 0 | 152 |  | ProjectG - FAKE LIFE [Nihilism] |
| 6.76 | 5.33 | 6.76 | 6.19 / 5.90 / 5.33 | <0.6x | 0.55x | chordstream | 146 | 131 | 20.7 | 2.61 | 34.5 / 31.0 | 88 / 86 | 33 / 0 / 28 | 57 |  | DJ Eye - SEKIDO [Catastrophe] |
| 6.76 | 5.28 | 7.46 | 6.87 / 6.57 / 5.98 | <0.6x | 0.50x | stream +tech | 180 | 107 | 22.1 | 1.34 | 37.5 / 34.5 | 88 / 87 | 0 / 63 / 0 | 177 |  | しらいし / obj:夢瑠 - 天叢雲剣 |
| 6.77 | 5.34 | 7.17 | 6.60 / 6.31 / 5.74 | <0.6x | 0.50x | jack +tech | 175 | 127 | 22.0 | 2.83 | 36.0 / 31.0 | 91 / 89 | 17 / 0 / 45 | 34 |  | 矢立肇 / obj: Mary_Sue - God Morning [Maryther] |
| 6.83 | 5.43 | 6.83 | 6.27 / 5.99 / 5.43 | <0.6x | 0.45x | chordstream | 154 | 124 | 24.8 | 2.51 | 39.5 / 33.5 | 99 / 88 | 49 / 1 / 3 | 46 |  | nmk feat. nayuta / 妖夢 / OYAKI - split second [S_Maniac] [[st_4]] |
| 6.87 | 5.43 | 6.87 | 6.30 / 6.01 / 5.43 | <0.6x | 0.50x | chordstream | 160 | 145 | 20.8 | 2.22 | 36.5 / 31.5 | 82 / 77 | 44 / 4 / 0 | 58 | 88.92 | kohaxy / obj:Rian - Function Generator (Overflow) |
| 6.88 | 5.48 | 6.88 | 6.32 / 6.04 / 5.49 | <0.6x | 0.50x | chordstream | 150 | 117 | 21.7 | 2.38 | 36.5 / 33.5 | 93 / 91 | 53 / 5 / 8 | 44 |  | Is-m / obj:Rian - galaxy fall -SP DARKMATTER- |
| 6.94 | 5.45 | 6.94 | 6.34 / 6.04 / 5.44 | <0.6x | 0.50x | chordstream | 186 | 125 | 28.4 | 2.50 | 37.5 / 34.5 | 98 / 97 | 57 / 12 / 18 | 96 | 91.21 | kurenaissance / obj:夢瑠 - saucy plume [yumether] |
| 6.96 | 5.50 | 6.96 | 6.38 / 6.08 / 5.50 | <0.6x | 0.50x | chordstream | 155 | 111 | 24.9 | 2.82 | 38.0 / 34.5 | 94 / 89 | 64 / 0 / 1 | 24 |  | イズミケイ - SIREN OF DAWN [AIR-RAID SIREN] |
| 6.97 | 5.55 | 7.37 | 6.80 / 6.52 / 5.96 | <0.6x | 0.50x | jack | 155 | 123 | 21.8 | 2.77 | 37.5 / 34.0 | 88 / 78 | 20 / 0 / 22 | 52 |  | nmk feat.かなえゆめ mov:わっふゑ - あさつゆ [朝露] |
| 6.97 | 5.56 | 6.97 | 6.41 / 6.12 / 5.56 | <0.6x | 0.50x | chordstream | 232 | 123 | 20.8 | 1.87 | 39.0 / 31.0 | 88 / 79 | 34 / 16 / 4 | 96 |  | CYLTIE. - Needy Samples Overdose [INSANE] |
| 6.97 | 5.46 | 6.97 | 6.36 / 6.06 / 5.45 | <0.6x | 0.50x | chordstream | 131 | 118 | 24.5 | 2.26 | 37.5 / 34.5 | 91 / 90 | 31 / 17 / 15 | 62 | no NM pass | lixound feat. 薛南 / IBARAGI_YOSHIMI - FREEZE [SUPER ULTIMATE ANOTHER] [[st_4]] |
| 6.99 | 5.47 | 6.99 | 6.38 / 6.08 / 5.47 | <0.6x | 0.50x | chordstream | 153 | 138 | 20.3 | 2.50 | 36.5 / 34.0 | 93 / 92 | 50 / 3 / 5 | 46 |  | スーパーサイキッカー 藤井 -FUJY- obj:hoi2 - ダーク・アヴァターラ・ビーム †LEGGENDARIA† |
| 6.99 | 5.53 | 6.99 | 6.41 / 6.12 / 5.53 | <0.6x | 0.50x | chordstream | 140 | 144 | 20.3 | 2.99 | 36.5 / 34.5 | 93 / 90 | 31 / 0 / 19 | 28 |  | parakeet41/2 - perfume of reunion [Hexagon] |
| 7.00 | 5.53 | 7.00 | 6.41 / 6.12 / 5.53 | <0.6x | 0.50x | chordstream | 144 | 131 | 21.0 | 2.80 | 36.5 / 34.0 | 82 / 80 | 44 / 0 / 5 | 33 |  | あとぅす feat.橘花音 - LAST PROPOZE [Farewell] |
| 7.00 | 5.54 | 7.00 | 6.41 / 6.12 / 5.53 | <0.6x | 0.55x | chordstream | 147 | 111 | 25.0 | 2.76 | 35.0 / 32.5 | 93 / 88 | 55 / 0 / 4 | 34 | no NM pass | Ras - TURNDOWN [Hexagon] |
| 7.02 | 5.54 | 7.02 | 6.43 / 6.14 / 5.55 | <0.6x | 0.50x | chordstream | 135 | 132 | 25.6 | 2.92 | 38.5 / 36.5 | 98 / 95 | 62 / 0 / 11 | 57 |  | mommy - 88D |
| 7.02 | 5.57 | 7.02 | 6.44 / 6.15 / 5.57 | <0.6x | 0.50x | chordstream | 200 | 125 | 22.6 | 2.43 | 39.0 / 34.0 | 88 / 85 | 47 / 3 / 5 | 50 |  | ルゼ - Titanomaquia [Tartarus] |
| 7.03 | 5.54 | 7.73 | 7.14 / 6.84 / 6.24 | <0.6x | 0.50x | chordstream +tech | 120 | 138 | 21.4 | 2.11 | 38.0 / 35.0 | 92 / 90 | 36 / 9 / 8 | 70 |  | qfeileadh feat.kei_iwata - 明日をけっとばせ！ [腕をぶっこわせ！] |
| 7.03 | 5.58 | 7.43 | 6.85 / 6.56 / 5.98 | <0.6x | 0.50x | jack | 130 | 119 | 27.4 | 2.51 | 37.5 / 33.0 | 97 / 96 | 26 / 11 / 40 | 69 | no NM pass | sak with.ごくごくプリン - Cutee☆NeverLand [LAST BOSS] |
| 7.04 | 5.53 | 7.04 | 6.43 / 6.13 / 5.53 | <0.6x | 0.50x | chordstream +tech | 133 | 115 | 26.6 | 2.45 | 36.0 / 33.0 | 98 / 97 | 73 / 1 / 3 | 54 |  | paraneumann / obj:Mary_Sue - Fungus Dance [Maryther] |
| 7.05 | 5.60 | 7.05 | 6.47 / 6.18 / 5.60 | <0.6x | 0.50x | chordstream +tech | 165* | 134 | 20.8 | 2.37 | 38.0 / 34.0 | 90 / 88 | 28 / 9 / 21 | 51 |  | saaa ft. MC iwata Bros. / BGA : 空読無 白眼 - Head BONK ache [CLUSTER HEADACHE] |
| 7.05 | 5.49 | 7.05 | 6.43 / 6.11 / 5.49 | <0.6x | 0.50x | chordstream | 195 | 122 | 28.9 | 2.43 | 38.0 / 37.5 | 94 / 92 | 64 / 0 / 5 | 81 |  | ALFOU - Fluctuate [Pentagon] |
| 7.07 | 5.54 | 7.47 | 6.86 / 6.55 / 5.95 | <0.6x | 0.50x | jack | 177* | 144 | 21.5 | 2.29 | 37.0 / 34.5 | 88 / 84 | 25 / 7 / 26 | 56 |  | ユメミド - Lyrith -迷宮リリス- [Ruin] |
| 7.11 | 5.57 | 7.11 | 6.50 / 6.19 / 5.57 | <0.6x | 0.50x | chordstream +tech | 165 | 128 | 26.8 | 2.07 | 39.0 / 36.0 | 95 / 94 | 64 / 6 / 3 | 85 |  | LisicA - イナリッチ -midnight- |
| 7.11 | 5.47 | 7.41 | 6.75 / 6.43 / 5.77 | <0.6x | 0.50x | stream | 140 | 137 | 19.2 | 1.73 | 38.0 / 37.0 | 86 / 86 | 19 / 23 / 0 | 93 |  | syatten + 140 / selene. respect for 発汗BMS - Evangelize (Radio Edit) -Long Distance race- |
| 7.13 | 5.67 | 7.43 | 6.84 / 6.55 / 5.96 | <0.6x | 0.50x | stream | 160 | 108 | 25.9 | 1.81 | 39.0 / 35.0 | 92 / 91 | 30 / 44 / 0 | 129 |  | Est / obj : LindBlum - phyla -Acid- |
| 7.13 | 5.60 | 7.13 | 6.52 / 6.21 / 5.60 | <0.6x | 0.50x | chordstream | 200 | 144 | 29.1 | 2.22 | 38.5 / 34.0 | 99 / 96 | 60 / 11 / 16 | 107 | 87.49 | Namiel - Grimoire Judgment -Eclipse- |
| 7.17 | 5.62 | 7.17 | 6.55 / 6.24 / 5.62 | <0.6x | 0.50x | chordstream +tech | 145* | 123 | 23.1 | 2.44 | 37.5 / 35.0 | 90 / 89 | 54 / 0 / 1 | 42 |  | Lokan - introspect [introspection] |
| 7.18 | 5.68 | 7.48 | 6.88 / 6.58 / 5.98 | <0.6x | 0.45x | stream +tech | 225 | 133 | 21.7 | 1.97 | 40.0 / 35.0 | 93 / 86 | 20 / 21 / 13 | 76 |  | 佐久丸(sak vs wumalutsufuri) - 宵桜回廊 [狂] |
| 7.18 | 5.65 | 7.18 | 6.57 / 6.26 / 5.65 | <0.6x | 0.50x | chordstream | 146 | 106 | 26.5 | 3.19 | 39.0 / 34.0 | 94 / 81 | 53 / 0 / 6 | 26 |  | Kuwagata / obj:七海 - Bittersweet Magic -To The Future- |
| 7.20 | 5.65 | 7.20 | 6.58 / 6.27 / 5.65 | <0.6x | 0.50x | chordstream | 167 | 133 | 29.1 | 2.82 | 39.0 / 37.0 | 96 / 93 | 77 / 0 / 0 | 56 |  | er - スーパーイザナギオブジェクト [Other] |
| 7.21 | 5.70 | 7.91 | 7.31 / 7.01 / 6.41 | <0.6x | 0.50x | chordstream +tech | 130 | 133 | 27.5 | 2.05 | 38.5 / 33.5 | 96 / 91 | 50 / 15 / 1 | 104 |  | マピ子 - arosonik'A [ヒム子] |
| 7.21 | 5.58 | 7.51 | 6.86 / 6.53 / 5.88 | <0.6x | 0.50x | stream | 148 | 133 | 22.2 | 1.75 | 38.5 / 37.0 | 84 / 75 | 0 / 48 / 0 | 84 |  | Shaman Cure-All - Tuk Tuk Boshi [Hexagon] |
| 7.21 | 5.65 | 7.21 | 6.59 / 6.28 / 5.65 | <0.6x | 0.50x | chordstream | 224 | 133 | 25.8 | 2.13 | 37.5 / 35.0 | 93 / 90 | 48 / 10 / 2 | 78 |  | Nuekawa / 魔女 - Jellyfish look up at the moon [HEARTFUL] [[st_4]] |
| 7.22 | 5.92 | 7.22 | 6.70 / 6.44 / 5.92 | <0.6x | 0.50x | chordstream +tech | 290* | 124 | 19.2 | 2.01 | 39.0 / 32.0 | 84 / 75 | 22 / 15 / 13 | 62 |  | ああああ - わがまま×マニフェスト [Dead Ending] |
| 7.22 | 5.66 | 7.62 | 6.99 / 6.68 / 6.05 | <0.6x | 0.45x | jack | 176 | 131 | 23.5 | 2.72 | 40.0 / 35.0 | 90 / 85 | 12 / 8 / 37 | 48 | 92.26 | P4koo (Vocal : ToRuCHi) - Hot Heart is Sprinting Love~!! [宇宙を超越した愛] |
| 7.24 | 5.70 | 7.24 | 6.63 / 6.32 / 5.70 | <0.6x | 0.50x | chordstream | 410 | 131 | 24.6 | 2.14 | 39.0 / 35.5 | 92 / 88 | 28 / 11 / 7 | 80 |  | HOUJIROU - Buuuuuuurstraffic [Congestion] |
| 7.24 | 5.71 | 7.24 | 6.63 / 6.32 / 5.71 | <0.6x | 0.45x | chordstream | 155 | 142 | 14.1 | 2.58 | 39.5 / 36.5 | 87 / 86 | 28 / 0 / 4 | 32 |  | Joulez - Violet Haze [410nm] |
| 7.29 | 5.70 | 7.29 | 6.65 / 6.34 / 5.70 | <0.6x | 0.45x | chordstream | 185 | 126 | 29.6 | 2.04 | 40.0 / 37.0 | 95 / 93 | 44 / 30 / 0 | 107 |  | ROKINA / C4 vs selene. - emergency call: Xeno [World Destroyer] |
| 7.30 | 5.68 | 7.30 | 6.65 / 6.33 / 5.68 | <0.6x | 0.50x | chordstream | 172 | 100 | 30.3 | 2.82 | 39.0 / 37.5 | 96 / 95 | 81 / 0 / 0 | 59 |  | Scarfaith & Graviton / IBARAGI_YOSHIMI - Twilight [Solid Stream] [[st_4]] |
| 7.31 | 5.70 | 7.31 | 6.67 / 6.34 / 5.70 | <0.6x | 0.45x | chordstream | 228 | 122 | 20.0 | 2.27 | 40.0 / 38.0 | 72 / 64 | 35 / 0 / 0 | 58 |  | 激辛マニア /差分赤い人 - Deublithick[INFELNO] |
| 7.31 | 5.68 | 7.31 | 6.66 / 6.33 / 5.68 | <0.6x | 0.45x | chordstream | 202 | 136 | 20.1 | 2.26 | 39.5 / 37.0 | 89 / 81 | 40 / 0 / 0 | 41 |  | VeetaCrush - Sterelogue [Vengeance] |
| 7.31 | 5.80 | 7.61 | 7.01 / 6.70 / 6.10 | <0.6x | 0.45x | stream | 162* | 144 | 18.9 | 1.65 | 43.0 / 33.5 | 88 / 80 | 5 / 35 / 0 | 104 |  | カラフル・サウンズ・ポート/mov:むらしん/obj:赤い人 - 聖戦の輪舞[DELAYMASTER] |
| 7.32 | 5.86 | 7.32 | 6.74 / 6.45 / 5.87 | <0.6x | 0.45x | chordstream +tech | 220 | 131 | 24.2 | 2.34 | 41.5 / 34.5 | 96 / 92 | 32 / 14 / 19 | 62 |  | Cataclysmic Order - VENDeTTA [Un diavolo scaccia l'atro] |
| 7.32 | 5.70 | 7.32 | 6.67 / 6.35 / 5.70 | <0.6x | 0.50x | chordstream | 188 | 121 | 34.1 | 2.82 | 38.5 / 37.0 | 100 / 100 | 92 / 0 / 6 | 64 |  | 猫蟹丸(obj.WAS) - 雪の少女-MorningDash!Mix-[RuNRuN-EX] |
| 7.33 | 5.76 | 7.33 | 6.70 / 6.39 / 5.76 | <0.6x | 0.45x | chordstream | 166 | 116 | 25.1 | 3.04 | 39.5 / 37.5 | 93 / 93 | 50 / 0 / 17 | 31 |  | ProjectG / И - Midnight Flux [Night Sky] |
| 7.33 | 5.72 | 7.33 | 6.69 / 6.36 / 5.72 | <0.6x | 0.50x | chordstream | 208 | 122 | 26.8 | 2.48 | 38.5 / 36.0 | 89 / 87 | 64 / 0 / 0 | 62 |  | Nuekawa - DUARRIER [Twin Stream] |
| 7.33 | 5.78 | 7.73 | 7.11 / 6.80 / 6.18 | <0.6x | 0.45x | jack | 168 | 146 | 24.1 | 3.41 | 39.5 / 35.5 | 93 / 90 | 23 / 0 / 40 | 34 |  | Le Dos-on arranged by s-don - Howling the Nightmare (bms edit) [Pentagon] |
| 7.34 | 5.90 | 7.64 | 7.07 / 6.78 / 6.21 | <0.6x | 0.40x | stream | 217 | 151 | 22.3 | 1.60 | 44.0 / 31.0 | 91 / 81 | 4 / 55 / 0 | 115 |  | SP-# - corneal -Corrupted Nature- |
| 7.34 | 5.79 | 7.34 | 6.72 / 6.41 / 5.79 | <0.6x | 0.45x | chordstream | 174 | 103 | 21.5 | 2.24 | 40.0 / 36.0 | 84 / 78 | 50 / 1 / 1 | 56 |  | Micelle / obj:Rian - Al-raune[逋ｺ迢] |
| 7.35 | 5.77 | 7.35 | 6.72 / 6.40 / 5.77 | <0.6x | 0.45x | chordstream | 200 | 154 | 23.0 | 2.26 | 41.0 / 37.0 | 87 / 82 | 42 / 5 / 3 | 54 |  | ああああ茶漬け - さよならコスモノート [SpaceX] |
| 7.36 | 5.72 | 7.36 | 6.71 / 6.38 / 5.73 | <0.6x | 0.50x | chordstream | 175 | 132 | 24.2 | 2.67 | 38.5 / 37.0 | 92 / 91 | 46 / 1 / 7 | 43 |  | polysha / obj : LindBlum - It's "alice" dream[I want to be...] |
| 7.37 | 5.77 | 7.37 | 6.73 / 6.41 / 5.77 | <0.6x | 0.45x | chordstream | 160 | 111 | 23.8 | 2.52 | 41.0 / 37.0 | 88 / 86 | 37 / 20 / 3 | 52 |  | Nycticebus / obj.fuko - Mondlicht [Moonlight] |
| 7.38 | 5.74 | 8.08 | 7.43 / 7.10 / 6.44 | <0.6x | 0.50x | stream +tech | 193* | 119 | 26.9 | 1.94 | 39.0 / 37.0 | 94 / 89 | 20 / 31 / 15 | 118 | 88.95 | ROKINA / obj : Mary_Sue - ELIZA - Accelerated Spirit [MARYTHER] |
| 7.38 | 5.74 | 8.08 | 7.42 / 7.09 / 6.44 | <0.6x | 0.50x | stream +tech | 193 | 119 | 26.9 | 1.94 | 39.0 / 37.0 | 94 / 89 | 21 / 33 / 15 | 118 |  | ROKINA / Mary_Sue - ELIZA - Accelerated Spirit [MARYTHER] [[st_4]] |
| 7.38 | 5.92 | 7.68 | 7.09 / 6.80 / 6.22 | <0.6x | 0.40x | stream +tech | 150 | 154 | 17.2 | 1.58 | 46.0 / 34.5 | 83 / 68 | 13 / 23 / 0 | 97 |  | 姉ヶ崎 寧々 - ZENITHALIZE [Monsther] |
| 7.39 | 5.80 | 7.39 | 6.75 / 6.43 / 5.79 | <0.6x | 0.45x | chordstream | 145 | 119 | 20.5 | 2.74 | 40.5 / 34.5 | 90 / 88 | 32 / 0 / 15 | 24 |  | KaKi / obj:otoshi.b - violet[Barren] |
| 7.39 | 5.87 | 7.39 | 6.78 / 6.47 / 5.86 | <0.6x | 0.45x | chordstream +tech | 145 | 143 | 17.5 | 2.01 | 41.5 / 34.5 | 87 / 84 | 38 / 9 / 0 | 59 |  | saaa - Time shrinker [PARADOX] |
| 7.42 | 5.86 | 7.82 | 7.20 / 6.89 / 6.27 | <0.6x | 0.50x | jack +tech | 140* | 93 | 23.5 | 2.23 | 39.0 / 36.0 | 92 / 92 | 7 / 20 / 36 | 77 | no NM pass | じぽたん MIDI : 猫姫 差分:わふわふ - ピアノ連弾的「You」～ひぐらしのなく頃に～ [雛見沢大災害] |
| 7.43 | 5.76 | 7.43 | 6.76 / 6.43 / 5.76 | <0.6x | 0.45x | chordstream +tech | 175 | 119 | 22.7 | 2.52 | 41.0 / 37.5 | 87 / 84 | 44 / 0 / 1 | 49 | 86.41 | NIKITA / misokabocha - ELECTRiCiTY -TWiNKLE- |
| 7.44 | 5.75 | 7.44 | 6.76 / 6.43 / 5.75 | <0.6x | 0.45x | chordstream | 198 | 130 | 27.2 | 2.51 | 40.5 / 39.0 | 98 / 97 | 73 / 0 / 4 | 55 |  | Ym1024 feat. lamie* / obj : はしたかさん - sweet pop [not sweet] |
| 7.44 | 5.87 | 7.84 | 7.21 / 6.90 / 6.27 | <0.6x | 0.45x | jack | 150* | 141 | 16.8 | 2.82 | 40.5 / 36.0 | 82 / 80 | 4 / 0 / 34 | 22 |  | DJ TECHNORCH / BGA: SYNK - axs (-------) |
| 7.45 | 5.86 | 7.45 | 6.81 / 6.49 / 5.86 | <0.6x | 0.45x | chordstream | 223 | 121 | 25.2 | 2.13 | 39.5 / 36.5 | 95 / 88 | 44 / 10 / 3 | 76 |  | FOLiACETATE /差分 赤い人 - Heterochromia Iridis[INFERNO] |
| 7.46 | 5.91 | 7.46 | 6.84 / 6.52 / 5.90 | <0.6x | 0.45x | chordstream +tech | 170 | 170 | 21.8 | 2.43 | 42.0 / 34.5 | 88 / 85 | 40 / 6 / 8 | 52 |  | Crimsona - Hyper Fiber World Spectrum [Exotic Ethnic] |
| 7.47 | 5.95 | 7.47 | 6.86 / 6.56 / 5.95 | <0.6x | 0.45x | chordstream | 261 | 118 | 23.4 | 2.23 | 41.0 / 34.0 | 96 / 93 | 28 / 14 / 14 | 86 |  | Spire / obj.7zs - Comatose state [Spinal Reflex] |
| 7.48 | 5.82 | 7.48 | 6.81 / 6.48 / 5.82 | <0.6x | 0.45x | chordstream | 180 | 107 | 31.6 | 2.75 | 41.0 / 40.0 | 95 / 94 | 73 / 0 / 0 | 71 |  | TAK / 140 - Levitation [Pentagon] |
| 7.49 | 6.00 | 7.49 | 6.89 / 6.59 / 6.00 | <0.6x | 0.40x | chordstream | 144 | 155 | 17.0 | 2.71 | 44.5 / 35.5 | 83 / 82 | 36 / 0 / 5 | 20 |  | Dachs / И - MOBILYS [nostalgie] |
| 7.49 | 5.97 | 7.49 | 6.88 / 6.58 / 5.97 | <0.6x | 0.45x | chordstream | 69 | 143 | 19.6 | 1.96 | 43.0 / 35.5 | 88 / 88 | 29 / 19 / 2 | 70 |  | ABE3 / Monsta - lest -殺- [[st_4]] |
| 7.49 | 5.88 | 7.89 | 7.24 / 6.92 / 6.27 | <0.6x | 0.45x | jack | 120 | 128 | 28.4 | 3.58 | 41.0 / 39.5 | 98 / 97 | 17 / 0 / 58 | 29 |  | Dolphin feat. Sennzai - Wonderful Tomorrow [Powerful Days] |
| 7.50 | 5.91 | 7.50 | 6.86 / 6.55 / 5.91 | <0.6x | 0.45x | chordstream | 240 | 112 | 25.6 | 2.40 | 42.0 / 37.5 | 91 / 88 | 36 / 2 / 18 | 64 |  | toby fox Remixed by uet / obj : LindBlum - Spider Dance(METTAMETA Remix) -Xe- |
| 7.50 | 5.89 | 7.50 | 6.85 / 6.53 / 5.88 | <0.6x | 0.45x | chordstream +tech | 215* | 133 | 22.8 | 2.31 | 42.0 / 37.0 | 91 / 82 | 7 / 0 / 0 | 69 |  | sak - Inherited World [cliche] |
| 7.51 | 5.90 | 7.51 | 6.87 / 6.55 / 5.90 | <0.6x | 0.45x | chordstream | 165 | 99 | 28.3 | 2.90 | 41.0 / 38.5 | 96 / 96 | 60 / 0 / 4 | 68 |  | NS-Factory - MASAMUNE [Hexagon] |
| 7.51 | 5.89 | 7.51 | 6.86 / 6.54 / 5.90 | <0.6x | 0.45x | chordstream | 220 | 112 | 24.3 | 2.22 | 41.0 / 37.0 | 95 / 85 | 45 / 12 / 5 | 76 | no NM pass | LeaF/さ - 失望Choco (・∀・) |
| 7.52 | 5.93 | 7.92 | 7.28 / 6.97 / 6.33 | <0.6x | 0.45x | jack | 134 | 138 | 22.8 | 3.21 | 39.5 / 35.0 | 91 / 90 | 12 / 0 / 44 | 25 |  | Aliesrite* (Ym1024 feat. lamie*) / 鰐 - Juliet [Wander+] [[st_4]] |
| 7.54 | 5.87 | 7.54 | 6.87 / 6.54 / 5.88 | <0.6x | 0.45x | chordstream | 180 | 118 | 21.8 | 1.89 | 42.5 / 39.0 | 92 / 89 | 26 / 21 / 0 | 48 |  | judithz / И - Egypt [!!!] |
| 7.55 | 5.96 | 7.95 | 7.32 / 7.00 / 6.37 | <0.6x | 0.50x | jack | 133 | 73 | 23.8 | 3.17 | 39.0 / 35.5 | 89 / 83 | 5 / 0 / 53 | 26 |  | roop/obj.z - Danger Love (cheap sound mix)[DX] |
| 7.55 | 5.94 | 7.55 | 6.90 / 6.58 / 5.94 | <0.6x | 0.40x | chordstream | 214* | 113 | 24.8 | 2.35 | 43.5 / 37.5 | 94 / 90 | 55 / 0 / 3 | 65 |  | MA$AKI /obj.z - Bangin' Dumpin' Rumble Bomber[OVERHEAT-] |
| 7.55 | 6.04 | 7.95 | 7.35 / 7.04 / 6.44 | <0.6x | 0.45x | jack | 130 | 103 | 18.1 | 3.28 | 42.0 / 34.0 | 71 / 61 | 0 / 0 / 44 | 17 |  | roop / obj:わふわふ - colorbar [横認識] |
| 7.57 | 5.92 | 7.57 | 6.91 / 6.58 / 5.92 | <0.6x | 0.45x | chordstream | 222 | 100 | 28.0 | 2.52 | 40.0 / 37.5 | 92 / 92 | 68 / 0 / 0 | 58 |  | Y.W / IBARAGI_YOSHIMI - Pokemon battle imaging - No.2 [スーパーボール級] [[st_4]] |
| 7.59 | 5.89 | 7.59 | 6.91 / 6.57 / 5.89 | <0.6x | 0.45x | chordstream | 192 | 141 | 25.6 | 2.43 | 41.0 / 38.0 | 94 / 91 | 58 / 1 / 0 | 66 |  | Azel - Astraia [ELITHER] |
| 7.61 | 5.94 | 7.61 | 6.94 / 6.60 / 5.93 | <0.6x | 0.45x | chordstream | 187 | 164 | 22.4 | 2.67 | 40.5 / 38.5 | 90 / 86 | 37 / 0 / 10 | 51 | 89.09 | Sound piercer feat.DAZBEE - 花たちに希望を [akather] |
| 7.62 | 5.95 | 7.62 | 6.95 / 6.62 / 5.95 | <0.6x | 0.40x | chordstream | 195 | 149 | 22.6 | 2.35 | 43.5 / 40.0 | 88 / 86 | 51 / 0 / 0 | 56 |  | An - TearVid [Other] |
| 7.63 | 6.06 | 8.03 | 7.40 / 7.09 / 6.46 | <0.6x | 0.45x | jack | 167 | 135 | 28.0 | 3.30 | 41.5 / 36.5 | 97 / 94 | 30 / 0 / 36 | 47 |  | BMS：Ｆ／Ａ１８　MIDI：た人 / さ - 神さびた古戦場　～ Suwa Foughten Field　(ANOTHER) [[st_4]] |
| 7.63 | 5.99 | 8.03 | 7.37 / 7.05 / 6.39 | <0.6x | 0.45x | jack | 192 | 109 | 26.4 | 3.48 | 39.5 / 36.5 | 94 / 86 | 0 / 1 / 57 | 31 |  | RioRa - SINGURIZE |
| 7.65 | 5.95 | 7.65 | 6.97 / 6.63 / 5.95 | <0.6x | 0.45x | chordstream | 180 | 117 | 29.1 | 2.89 | 43.0 / 40.5 | 98 / 98 | 64 / 0 / 0 | 46 |  | DJ TAKUAN 及び 佐倉アヤキ remixed by uet - 織姫(Independent from God, Everlasting love remix)[gratitude] |
| 7.66 | 5.97 | 7.66 | 6.99 / 6.65 / 5.98 | <0.6x | 0.45x | chordstream | 178 | 126 | 28.4 | 2.82 | 40.5 / 37.5 | 89 / 88 | 63 / 0 / 0 | 35 |  | Lime - Ophelia[Extreme] |
| 7.66 | 6.04 | 7.66 | 7.01 / 6.68 / 6.03 | <0.6x | 0.40x | chordstream | 210 | 114 | 24.8 | 2.76 | 43.5 / 39.0 | 95 / 91 | 47 / 2 / 8 | 49 |  | ASSASSIN - The Angel That Announces Death |
| 7.66 | 5.99 | 8.06 | 7.39 / 7.05 / 6.39 | <0.6x | 0.45x | jack | 120 | 150 | 32.9 | 5.60 | 42.5 / 40.5 | 100 / 100 | 0 / 0 / 96 | 0 |  | guna / obj. laner - 雪月夜鐘 [widest] |
| 7.67 | 6.02 | 8.37 | 7.71 / 7.38 / 6.72 | <0.6x | 0.45x | jack +tech | 96 | 123 | 30.9 | 3.45 | 39.5 / 38.0 | 98 / 97 | 10 / 0 / 73 | 32 |  | qfeileadh feat. レゾナンスもえこ / tsukisaka - Giraffe Evolution [DOMO MASTER] [[st_4]] |
| 7.67 | 6.05 | 7.67 | 7.02 / 6.70 / 6.05 | <0.6x | 0.40x | chordstream | 200 | 130 | 24.1 | 2.41 | 43.5 / 38.0 | 91 / 87 | 55 / 3 / 1 | 57 |  | ZUN remixed by LeaF/ 差分 赤い人 - Calamity Fortune[INFERNO] |
| 7.67 | 5.98 | 7.67 | 6.99 / 6.66 / 5.98 | <0.6x | 0.45x | chordstream | 192 | 114 | 30.6 | 2.96 | 40.0 / 38.5 | 98 / 98 | 76 / 1 / 0 | 47 |  | Arch - Evoltex [Eventual Epoch] |
| 7.68 | 6.01 | 7.68 | 7.01 / 6.68 / 6.01 | <0.6x | 0.40x | chordstream | 105 | 125 | 24.1 | 2.42 | 43.5 / 40.0 | 88 / 85 | 50 / 0 / 1 | 56 |  | Mr.Faine - Intercosmic travel [cosmos] |
| 7.72 | 6.03 | 7.72 | 7.05 / 6.71 / 6.04 | <0.6x | 0.45x | chordstream +tech | 218 | 113 | 22.3 | 2.11 | 42.0 / 39.0 | 90 / 90 | 38 / 13 / 6 | 60 |  | Yu^ta - Rainy [GOD] |
| 7.74 | 6.02 | 7.74 | 7.05 / 6.71 / 6.02 | <0.6x | 0.40x | chordstream | 195 | 125 | 31.6 | 2.77 | 43.5 / 40.0 | 98 / 97 | 76 / 0 / 0 | 68 |  | 卯月 - Blooming Jump! [Maneuver] |
| 7.74 | 6.22 | 8.14 | 7.53 / 7.23 / 6.63 | <0.6x | 0.45x | jack | 255 | 113 | 24.5 | 3.40 | 42.0 / 36.5 | 92 / 90 | 8 / 0 / 44 | 15 |  | TOMA Remixed by FALL / obj.fuko - あにまらいおっと [Raker] |
| 7.75 | 6.17 | 7.75 | 7.12 / 6.80 / 6.17 | <0.6x | 0.45x | chordstream | 220 | 114 | 24.6 | 2.20 | 40.0 / 36.0 | 95 / 93 | 45 / 13 / 11 | 81 |  | 混沌の彼方より出ずるもの / 歪みと重みに悶える祈りの存在 - ZHRO |
| 7.75 | 6.03 | 7.75 | 7.06 / 6.72 / 6.03 | <0.6x | 0.45x | chordstream | 190 | 121 | 24.0 | 2.48 | 42.0 / 40.0 | 89 / 88 | 48 / 1 / 0 | 42 |  | Ice Plumes - 壊廊 [Hexagon] |
| 7.76 | 6.19 | 7.76 | 7.13 / 6.82 / 6.19 | <0.6x | 0.45x | chordstream +tech | 314 | 139 | 24.8 | 2.06 | 42.5 / 36.0 | 93 / 86 | 35 / 16 / 7 | 84 |  | Sound piercer & Sobrem / selene. - ロスト：ユートピアと真理と純粋の極彩世界 -Catastrophe- |
| 7.76 | 6.25 | 7.76 | 7.16 / 6.86 / 6.25 | <0.6x | 0.40x | chordstream | 164 | 166 | 24.9 | 2.02 | 45.0 / 34.0 | 93 / 91 | 56 / 9 / 0 | 78 |  | Zun /差分 赤い人 - ネクロファンタジア[INFELNO] |
| 7.76 | 6.23 | 7.76 | 7.15 / 6.84 / 6.23 | <0.6x | 0.40x | chordstream | 240 | 124 | 24.4 | 2.32 | 46.5 / 37.5 | 93 / 85 | 42 / 0 / 14 | 48 |  | はがね - Fusionik -FINAL BOSS- |
| 7.79 | 6.07 | 7.79 | 7.10 / 6.76 / 6.07 | <0.6x | 0.40x | chordstream | 195 | 116 | 23.1 | 2.57 | 44.0 / 40.5 | 86 / 85 | 39 / 0 / 9 | 39 |  | er - N - flat waves - [\] |
| 7.80 | 6.06 | 7.80 | 7.10 / 6.75 / 6.06 | <0.6x | 0.45x | chordstream | 192 | 140 | 28.6 | 3.00 | 41.0 / 39.0 | 96 / 94 | 52 / 2 / 10 | 46 |  | litmus* as Ester - Krave [Hexagon] |
| 7.80 | 6.15 | 8.21 | 7.55 / 7.22 / 6.56 | <0.6x | 0.45x | jack | 130 | 144 | 23.4 | 3.02 | 41.0 / 37.0 | 96 / 95 | 19 / 0 / 38 | 36 |  | tarolabo / 七海+Luvtek - Gynandromorph -Mosaic Noise- [[st_4]] |
| 7.81 | 6.13 | 7.81 | 7.14 / 6.80 / 6.13 | <0.6x | 0.45x | chordstream | 208 | 166 | 29.7 | 2.97 | 42.0 / 36.5 | 97 / 96 | 44 / 0 / 18 | 48 |  | SP-# / selene. - tinnitus -Genocide- |
| 7.82 | 6.31 | 8.22 | 7.62 / 7.32 / 6.71 | <0.6x | 0.40x | jack | 171 | 96 | 20.4 | 2.43 | 47.5 / 37.0 | 78 / 77 | 14 / 0 / 28 | 31 |  | Y.W / obj:秘密 - Challenge the final mission! [Hide] |
| 7.85 | 6.41 | 7.85 | 7.28 / 6.99 / 6.42 | <0.6x | 0.45x | chordstream | 200 | 138 | 25.6 | 2.36 | 40.5 / 35.5 | 95 / 91 | 32 / 2 / 21 | 82 |  | DJ HoppingRabbit - Jumping Leaping! ＼((((*'∀'人))))／ |
| 7.85 | 6.09 | 7.85 | 7.15 / 6.80 / 6.09 | <0.6x | 0.45x | chordstream | 200 | 154 | 21.4 | 2.08 | 42.5 / 41.0 | 86 / 85 | 36 / 11 / 2 | 59 |  | ZUN/arr.みょん / iimode-do / かげきち/ obj:BAECON - Plastic Mind [EX] |
| 7.86 | 6.23 | 8.26 | 7.61 / 7.29 / 6.64 | <0.6x | 0.45x | jack | 123 | 84 | 30.4 | 3.68 | 42.5 / 38.5 | 100 / 98 | 26 / 0 / 67 | 24 |  | paraoka - L9 -Genocide- |
| 7.86 | 6.17 | 7.86 | 7.18 / 6.84 / 6.17 | <0.6x | 0.40x | chordstream | 210 | 157 | 23.0 | 2.29 | 45.0 / 39.5 | 91 / 87 | 49 / 3 / 0 | 63 | 86.71 | otoshi.b × みゅい & tolz × はしたかさん & BAECON - 玉響サーチライト [陽溜ファーストステップ] |
| 7.88 | 6.21 | 7.88 | 7.22 / 6.88 / 6.22 | <0.6x | 0.45x | chordstream +tech | 200 | 137 | 25.0 | 2.59 | 43.0 / 38.0 | 94 / 91 | 35 / 1 / 22 | 58 |  | QH. - SpringField [end of spring] |
| 7.89 | 6.13 | 7.89 | 7.19 / 6.83 / 6.13 | <0.6x | 0.40x | chordstream | 195 | 122 | 26.1 | 2.73 | 45.0 / 41.0 | 94 / 91 | 31 / 1 / 10 | 56 |  | ARForest / inukoro - The Last Page -LAST BOSS- |
| 7.90 | 6.18 | 8.20 | 7.51 / 7.17 / 6.48 | <0.6x | 0.45x | stream +tech | 192 | 120 | 20.9 | 1.98 | 42.0 / 39.0 | 84 / 83 | 10 / 20 / 8 | 70 |  | Yu^ta feat. みずにんじん - Strawberry Mint Chocolate [v('ω')v] |
| 7.93 | 6.16 | 7.93 | 7.22 / 6.87 / 6.16 | <0.6x | 0.40x | chordstream | 216 | 98 | 22.2 | 2.56 | 43.5 / 40.5 | 92 / 87 | 36 / 0 / 9 | 52 |  | Aozuna obj:??? - 腹腹時計 |
| 7.97 | 6.22 | 7.97 | 7.27 / 6.92 / 6.22 | <0.6x | 0.40x | chordstream | 200 | 135 | 22.5 | 2.45 | 43.5 / 41.0 | 87 / 81 | 28 / 3 / 5 | 54 |  | otoshi.b - Absolute Future [Infinity] |
| 7.97 | 6.25 | 7.97 | 7.28 / 6.94 / 6.25 | <0.6x | 0.40x | chordstream | 200 | 175 | 21.5 | 2.40 | 43.5 / 40.5 | 81 / 77 | 39 / 0 / 2 | 42 |  | Yu^ta / obj:Monsta - 人形楽団　～ Puppet Ensemble ・∀・ ～ |
| 8.00 | 6.26 | 8.00 | 7.31 / 6.96 / 6.26 | <0.6x | 0.40x | chordstream | 200 | 111 | 28.2 | 2.59 | 44.5 / 40.0 | 90 / 89 | 52 / 3 / 3 | 63 |  | kagerow - Wonder World! (GOD) |
| 8.02 | 6.32 | 8.02 | 7.34 / 7.00 / 6.31 | <0.6x | 0.40x | chordstream | 200* | 148 | 21.9 | 2.50 | 44.0 / 40.0 | 88 / 86 | 40 / 0 / 7 | 38 |  | UnLimited (Ural vs. Lian) - Lebensumlauf [BEHEMOTH] |
| 8.03 | 6.29 | 8.03 | 7.33 / 6.98 / 6.28 | <0.6x | 0.40x | chordstream | 190 | 115 | 28.4 | 2.70 | 45.5 / 38.0 | 97 / 96 | 62 / 4 / 10 | 62 |  | LeaF/さ - Arcanum Guardian[EX] |
| 8.05 | 6.35 | 8.05 | 7.37 / 7.03 / 6.35 | <0.6x | 0.40x | chordstream | 200 | 94 | 25.1 | 2.35 | 45.0 / 40.0 | 93 / 91 | 55 / 11 / 0 | 77 |  | 猫蟹丸 - おジャ魔女でBANBAN！(Pop-mix) -爆裂魔法- |
| 8.09 | 6.65 | 8.09 | 7.51 / 7.22 / 6.64 | <0.6x | 0.35x | chordstream | 150 | 85 | 21.7 | 2.93 | 51.0 / 40.0 | 89 / 85 | 46 / 0 / 5 | 22 |  | Nankumo / BGA：Cube3 - DRAGONLADY (7key MASTER) |
| 8.15 | 6.50 | 8.55 | 7.89 / 7.56 / 6.90 | <0.6x | 0.40x | jack | 131 | 117 | 25.3 | 4.02 | 46.0 / 36.0 | 93 / 91 | 0 / 0 / 60 | 11 |  | sweet smeller - サクライロフワリ(mania7) |
| 8.15 | 6.50 | 8.15 | 7.49 / 7.16 / 6.49 | <0.6x | 0.40x | chordstream | 182 | 127 | 26.8 | 2.43 | 46.5 / 39.0 | 95 / 91 | 62 / 2 / 3 | 82 |  | Satsuki Akatsuka × Sakura Shinohara - Crimson Liar("Sadistic girl" Mix) -Nightmare- |
| 8.18 | 6.46 | 8.58 | 7.89 / 7.55 / 6.86 | <0.6x | 0.40x | jack | 122 | 133 | 22.4 | 3.24 | 47.5 / 40.0 | 91 / 90 | 0 / 0 / 50 | 8 |  | scytheleg / obj.siokaze - gazer [MASTER] |
| 8.21 | 6.45 | 8.21 | 7.51 / 7.15 / 6.45 | <0.6x | 0.40x | chordstream | 222 | 151 | 21.9 | 2.33 | 44.5 / 38.5 | 90 / 87 | 37 / 0 / 8 | 61 |  | Silentroom × iimo / selene. - Finixe -Genocide- |
| 8.46 | 6.75 | 8.86 | 8.17 / 7.83 / 7.15 | <0.6x | 0.40x | jack | 222 | 123 | 27.7 | 3.44 | 46.5 / 38.0 | 96 / 92 | 2 / 0 / 61 | 22 |  | kagerow - にじいろクレヨン [GOD] |
| 8.53 | 6.67 | 8.93 | 8.19 / 7.82 / 7.08 | <0.6x | 0.35x | jack | 105 | 103 | 29.0 | 5.38 | 49.0 / 44.5 | 97 / 97 | 0 / 0 / 50 | 4 |  | 裏吉川 obj:垢伴次郎 - A [n/a] |
| 8.74 | 6.95 | 9.14 | 8.43 / 8.07 / 7.36 | <0.6x | 0.40x | jack | 132 | 105 | 22.7 | 2.67 | 48.0 / 40.0 | 81 / 77 | 3 / 0 / 35 | 43 |  | ROKINA - 七つの鍵盤と大きな円盤とゴリラのための練習曲 第四番 ロ短調 "かみなりぐものした" |

<!-- END:FULL -->
