# 08: Stratosphere collection (Satellite sl0–sl6), chart analysis

**[local]** Measured on 2026-12-10 from the player's own files: `F:\osu!\collection.db` (collection `1|  Stratosphere`), the `.osu` charts in `Songs/`, `osu!.db` (SR, NoMod) and `scores.db` (plays and accuracy). 663 charts, all 7K, all Satellite sl0–sl6 BMS converts.

- **Every metric, one row per chart:** [research_notes/stratosphere-charts.csv](research_notes/stratosphere-charts.csv). Filter it for anything the lists below don't cover. Its `path` column feeds straight into `tools/sections.py`.
- **Refresh** (after new plays, or when C moves). From `.claude/tools/`:
  1. `python -I collscan.py "F:/osu!" "Stratosphere" ../research/research_notes/stratosphere-charts.csv`
  2. `python -I colldoc.py ../research/research_notes/stratosphere-charts.csv ../research/08-stratosphere-charts.md`

  Step 2 rewrites only the tables between the `BEGIN`/`END` markers. The prose numbers have to be re-checked by hand. The role lists use the C ≈ 4.0–4.2 bands; change the filters in `colldoc.py` when C moves.
- The same two tools work on any collection (e.g. `"Orbital Space"`). Give each its own CSV and doc.

## How to read the tables

| Column | Meaning |
|---|---|
| SR | osu! stable star rating, NoMod (`osu!.db`) |
| eSR | SR + the plan's skill offset (training-plan.md Section 1): stream **+0.3** (plan v1.3, 2026-12-14; was +0.8), tech **+0.7**, jack **+0.4**, chordstream **0**. A chart with two skills takes the smaller offset. A chart whose rhythm changes on most rows (`rhy` ≥ 60) counts as tech (+0.7) whatever its type. |
| Type | The section type taking the most time, from `sections.py` bar labels: **chordstream** (≥2 notes a row, few jacks), **stream** (<2 notes a row), **jack** (chordjack + jack bars). **+tech** = irregular rhythm (`rhy` ≥ 38: more than 38% of consecutive gaps change length by >15%) or many snap types (`snapH` ≥ 2.3 bits). |
| BPM | Main BPM. **\*** = the BPM changes by more than 10% somewhere. The plan says to skip those converts, so they are left out of every role list. |
| nps, Chord | Notes per second over the chart; notes per row |
| Peak | Densest ±1 s window around any note, in notes/s |
| ≥16 / ≥19 % | Share of notes whose ±1 s window is at least 16 / 19 notes/s. **16 notes/s is where the hits went late on 2026-12-10** (log, Day 2 evening). The CSV also has `f1619`, the share in 16–19. |
| CS / S / JK % | Share of chart time in chordstream / stream / jack+chordjack bars. The rest is "light" (bars under 0.75× the chart's own 30 s peak density), so the three don't add up to 100. |
| Thumb/min | Rows per minute where **Space is hit with no left-finger note** in the same row, at ≥12 notes/s. That is the case where the left thumb ran +17 to +25 ms late on 2026-12-10. |
| Best / now | Best NoMod pass ever / **best since the return (2026-12-09)**. Blank = never played. |

**Caveats.**
- Labels and eSR are heuristics. They are good for shortlisting, not for grading. Open a chart, or run `sections.py` on it, before relying on its type.
- A "never played" chart may still have been played without a saved score: fails and quits aren't saved.
- **Bug fixed while making this file:** `sections.py` added a zero-length bar next to every real bar in charts that have a timing line on every bar, which many BMS converts do. This only happened when rounding put a bar start a hair before the next timing line. In those charts, many real bars came out labelled "light": 311 of 663 charts here had wrong labels. The Day 2 log charts were checked and were not affected.

## 1. The collection by level

<!-- BEGIN:STATS -->
| Level | Charts | Never played | Median SR | Median eSR | Type mix (CS / stream / jack) | Tech flag | Median peak | Notes ≥16 nps | Played, median best NoMod |
|---|---|---|---|---|---|---|---|---|---|
| sl0 | 70 | 50 | 3.81 | 4.10 | 13 / 56 / 1 | 24 | 19.0 | 20% | 20, 99.00% |
| sl1 | 120 | 86 | 4.26 | 4.46 | 64 / 54 / 2 | 25 | 22.0 | 46% | 34, 98.88% |
| sl2 | 115 | 77 | 4.59 | 4.71 | 67 / 43 / 5 | 21 | 24.0 | 58% | 38, 98.93% |
| sl3 | 100 | 61 | 4.80 | 4.91 | 58 / 38 / 4 | 15 | 25.0 | 67% | 39, 98.88% |
| sl4 | 104 | 63 | 5.03 | 5.12 | 73 / 31 / 0 | 18 | 26.5 | 74% | 41, 98.38% |
| sl5 | 81 | 47 | 5.27 | 5.39 | 54 / 23 / 4 | 15 | 28.0 | 76% | 34, 97.88% |
| sl6 | 73 | 45 | 5.40 | 5.48 | 62 / 9 / 2 | 9 | 29.0 | 81% | 28, 97.76% |
| **All** | 663 | 429 | 4.74 | 4.88 | 391 / 254 / 18 | 127 | 25.0 | 65% | 234, 98.48% |
<!-- END:STATS -->

- **Levels climb mostly by density.** The median peak goes from 19 notes/s (sl0) to 29 (sl6), and the share of notes at ≥16 notes/s from 20% to 81%. Chord size grows much less: the median goes from 1.6 to 2.2 notes a row.
- **sl0 is the only level that mostly stays under the speed wall.** From sl1 up, half or more of the notes sit in ≥16 notes/s windows.
- **Stream-led charts are common at sl0–sl2 and get rare by sl6** (56 of 70 at sl0, 9 of 73 at sl6). Speed work is best at sl0–sl2; chordstream volume can come from every level.
- **Jack is almost absent:** 18 charts are jack-led. For jack days, use the Jack dan practice pack or the `7k Jack Maps` sets.
- **The pre-break record is clean:** median best 97.8–99.0% at every level. 234 charts played, 429 never played.
- **Unplayed charts at the current level are scarce.** At C ≈ 4.0–4.2 the consolidation band is eSR 3.7–4.2, and only 40 never-played charts are in it (Section 3; 22 before the speed offset went to +0.3). Most unplayed charts sit at eSR 4.5–5.5: push material now, and consolidation material once C rises.

## 2. What the post-break plays show (2026-12-09 and 12-10)

Every chart in this collection with a saved NoMod pass since the return. "now" is the post-break best.

<!-- BEGIN:POST -->
| SR | eSR | Type | BPM | Len s | nps | Chord | Peak | ≥16 / ≥19 % | CS / S / JK % | Thumb/min | Best / now | Chart |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3.78 | 4.08 | stream | 136 | 125 | 11.9 | 1.62 | 19.5 | 38 / 3 | 8 / 56 / 1 | 43 | 99.60 / **98.36** | litmus* - Latch (Flip-Flop) [Spinner+] |
| 3.93 | 3.93 | chordstream | 133 | 96 | 12.5 | 2.01 | 19.0 | 36 / 1 | 58 / 0 / 0 | 31 | 99.01 / **99.01** | Manaka Takane feat.Nananao - Once in my life [LovePlus+] |
| 4.05 | 4.35 | stream | 225 | 133 | 12.6 | 1.60 | 20.0 | 47 / 11 | 21 / 31 / 3 | 55 | 95.90 / **95.90** | 佐久丸(sak vs wumalutsufuri) - 宵桜回廊 [ANOTHER] |
| 4.41 | 4.41 | chordstream | 120 | 138 | 13.0 | 1.87 | 23.5 | 57 / 27 | 38 / 9 / 2 | 41 | 98.88 / **95.08** | ETIA. feat. Jenga - XVOTO [ZOI] |
| 4.72 | 4.72 | chordstream | 165 | 82 | 15.3 | 2.49 | 24.5 | 78 / 47 | 69 / 0 / 0 | 29 | 99.47 / **96.74** | Est / obj:七海千秋 - Like an Orange -Hope- |
| 4.76 | 5.06 | stream | 178 | 114 | 15.5 | 1.75 | 24.0 | 56 / 32 | 15 / 41 / 9 | 63 | 98.90 / **95.37** | nmk feat.橘花音 / obj:十六夜 - Electric Emotion [YoitherEASY] |
| 4.82 | 5.12 | stream | 227 | 141 | 12.7 | 1.57 | 27.5 | 34 / 8 | 24 / 38 / 3 | 48 | 98.29 / **95.79** | Lime / inukoro - Chronomia [ANOTHER7] |
| 4.87 | 4.87 | chordstream | 138 | 153 | 16.6 | 2.32 | 26.0 | 73 / 54 | 67 / 0 / 4 | 28 | 98.85 / **95.73** | Kuwagata - Colour My Sky [Cartelet] |
| 4.89 | 4.89 | chordstream | 146 | 131 | 12.8 | 1.87 | 24.5 | 62 / 47 | 37 / 12 / 0 | 39 | 92.27 / **92.27** | Hayata# - Blazing Blizzard -Frostbite- |
| 5.29 | 5.29 | chordstream | 173* | 143 | 16.0 | 1.88 | 27.5 | 70 / 57 | 25 / 24 / 1 | 47 | 98.38 / **90.68** | Black Lotus - suffruti [ZOI] |
| 5.50 | 5.50 | chordstream +tech | 148 | 98 | 14.6 | 1.88 | 30.0 | 63 / 50 | 33 / 9 / 0 | 41 | 97.67 / **91.48** | BMS:Nego_tiator/Movie:Fiz/Object:K-SPIN - 空想都市トーキョー -Dreaming- |
| 5.82 | 5.82 | chordstream | 192 | 124 | 17.4 | 1.92 | 34.0 | 73 / 64 | 29 / 23 / 1 | 66 | 97.66 / **86.13** | 69 de 74 - 5億円が欲しいRENAISSANCE [ZOI] |
<!-- END:POST -->

- **Chord size separates the dense charts.** The four charts under 93% (Blazing Blizzard, suffruti, 空想都市トーキョー, RENAISSANCE) all have ≥47% of their notes in ≥19 notes/s windows, with 1.87–1.92 notes a row. Like an Orange and Colour My Sky are just as dense (47–54% at ≥19) but chord-heavy (2.3–2.5 notes a row), and they held 95.7–96.7%. This matches the baseline: dense chords hold up, fast thin patterns don't.
- **The +0.8 speed offset may be too large on these converts.** Electric Emotion and Chronomia (stream-led, eSR 5.6) scored 95.4–95.8%, the same as chordstream charts at eSR 4.7–4.9. But both were familiar charts, and this is 12 plays. Check it at the Week 1 review. **Settled at the Week 1 review (2026-12-14): the speed offset is +0.3 from plan v1.3**, after 4 of 4 new speed charts played like chordstream at the same raw SR plus 0.2–0.3.
- 空想都市トーキョー and RENAISSANCE were Day 1 plays, before the rapid-trigger change and the warm-up rule.

## 3. Practice-role lists (for C ≈ 4.0–4.2)

Never-played charts unless a list says otherwise, and no charts with BPM changes. Use them with the plan's bands: warm-up C−1.5 to C−1.0, consolidation C−0.3 to C, push C+0.8 to C+1.2, all in eSR. The Day 3–4 picks in the session log (2026-12-10) come from these lists.

<!-- BEGIN:ROLES -->
### Warm-up: dense parts never past ~17 nps

All charts (played or not) whose peak is ≤17 nps. The familiar ones are the safest warm-ups.

| SR | eSR | Type | BPM | Len s | nps | Chord | Peak | ≥16 / ≥19 % | CS / S / JK % | Thumb/min | Best / now | Chart |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3.31 | 3.61 | stream | 195 | 117 | 12.3 | 1.24 | 15.5 | 0 / 0 | 0 / 93 / 0 | 97 |  | 7mai - Boxel Adventure |
| 3.33 | 4.03 | chordstream +tech | 124 | 124 | 9.2 | 1.85 | 16.5 | 0 / 0 | 44 / 5 / 3 | 22 |  | ag obj.screw - Right Back |
| 3.35 | 3.65 | stream | 138 | 113 | 11.1 | 1.62 | 16.5 | 0 / 0 | 0 / 72 / 0 | 26 |  | Lokan - Anger Control [ANOTHER] |
| 3.37 | 3.67 | stream | 115 | 138 | 10.6 | 1.56 | 17.0 | 1 / 0 | 3 / 50 / 0 | 11 | 98.72 | KB_Ondin / Tamago&WHO - Chit-Chat [7Key Another] |
| 3.47 | 3.77 | stream | 158 | 138 | 9.5 | 1.47 | 16.5 | 8 / 0 | 0 / 51 / 7 | 18 | 99.57 | litmus* + Sound Souler - TwoPhace [SP Another] |
| 3.54 | 3.84 | stream | 195 | 113 | 10.8 | 1.65 | 17.0 | 11 / 0 | 25 / 30 / 5 | 31 |  | Zekk - MEJIRUSHI |

### Consolidation: never played, eSR 3.7–4.2

Sorted by type, then eSR. Pick one per axis on Days 4–5.

| SR | eSR | Type | BPM | Len s | nps | Chord | Peak | ≥16 / ≥19 % | CS / S / JK % | Thumb/min | Best / now | Chart |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3.73 | 3.73 | chordstream | 130 | 100 | 10.6 | 1.96 | 18.5 | 26 / 0 | 32 / 7 / 0 | 17 |  | roop from STR - STAR TRACK (NiraicA_nai Mix) [constellation] |
| 3.73 | 3.73 | chordstream | 126 | 96 | 9.6 | 1.91 | 19.0 | 36 / 0 | 33 / 4 / 0 | 18 |  | roop - Chatblanc [clonter] |
| 3.87 | 3.87 | chordstream | 184 | 115 | 13.0 | 1.90 | 19.0 | 44 / 0 | 39 / 27 / 9 | 37 |  | Sakamiya feat.前野 - 翼の折れた天使たちのレクイエム [Another] |
| 3.90 | 3.90 | chordstream | 170 | 107 | 11.4 | 1.91 | 20.5 | 22 / 2 | 45 / 8 / 1 | 33 |  | cranky /obj:980円の人 - YAKUSOKU "kanon Tr_10 speed remix" [Max] |
| 3.98 | 3.98 | chordstream | 172 | 139 | 11.5 | 1.77 | 20.0 | 13 / 3 | 32 / 15 / 4 | 32 |  | HEXAHEDRA / BGA:Johnny - KRAKEN |
| 4.04 | 4.04 | chordstream | 170 | 131 | 14.3 | 2.41 | 19.5 | 22 / 0 | 77 / 2 / 0 | 17 |  | T & Y obj. Kamikaze - サラダ [Touch Grass] |
| 4.07 | 4.07 | chordstream | 122 | 134 | 14.8 | 1.89 | 21.5 | 65 / 18 | 39 / 35 / 1 | 80 |  | scytheleg / obj.tigris - gazer [Another++] |
| 4.10 | 4.10 | chordstream | 140 | 96 | 11.9 | 1.99 | 20.5 | 42 / 7 | 50 / 2 / 0 | 26 |  | roop × Mentalstock / selene. - Disco Balls -Twilight- |
| 4.11 | 4.11 | chordstream | 140 | 116 | 14.7 | 2.03 | 21.5 | 64 / 28 | 46 / 20 / 0 | 40 |  | Aliesrite* (Ym1024 feat. lamie*) - Second Synthesis [7key Extra] |
| 4.12 | 4.12 | chordstream | 170 | 140 | 10.8 | 1.66 | 21.5 | 38 / 12 | 22 / 9 / 0 | 26 |  | Ino(chronoize) feat. 柳瀬マサキ - カラッポ・ノンフィクション [みらい] |
| 4.14 | 4.14 | chordstream | 180 | 129 | 13.2 | 1.89 | 22.0 | 65 / 6 | 36 / 18 / 0 | 30 |  | U2 Remixed by rider - Missing Banquet [7KEY ANOTHER] |
| 4.15 | 4.15 | chordstream | 135 | 130 | 12.2 | 1.66 | 22.0 | 44 / 27 | 28 / 10 / 0 | 33 |  | DJ LATI - The World of Cyber [SP INSANE] |
| 4.16 | 4.16 | chordstream | 130 | 118 | 12.3 | 1.83 | 21.5 | 45 / 15 | 41 / 17 / 0 | 43 |  | litmus* - The NightScape [Insane] |
| 4.18 | 4.18 | chordstream | 145 | 116 | 13.0 | 1.89 | 21.5 | 52 / 3 | 49 / 4 / 6 | 44 |  | Ras / obj:K-SPIN - JUGGLE -SPINNER- |
| 3.94 | 3.94 | chordstream +tech | 152 | 136 | 9.7 | 1.98 | 20.5 | 13 / 2 | 30 / 16 / 2 | 13 |  | maki - stairway to the universe [A] |
| 3.33 | 4.03 | chordstream +tech | 124 | 124 | 9.2 | 1.85 | 16.5 | 0 / 0 | 44 / 5 / 3 | 22 |  | ag obj.screw - Right Back |
| 4.13 | 4.13 | chordstream +tech | 130 | 147 | 10.7 | 2.43 | 19.5 | 51 / 6 | 50 / 0 / 1 | 9 |  | Hendrex / obj: Lennon - lightsphere -ほしをみるひと- |
| 4.19 | 4.19 | chordstream +tech | 145 | 122 | 14.0 | 1.96 | 22.0 | 37 / 3 | 34 / 24 / 19 | 49 |  | Sakamiya feat.遊左 未 - Suffering of screw [BlackAnother] |
| 3.50 | 3.90 | jack +tech | 220 | 117 | 10.7 | 2.10 | 17.5 | 2 / 0 | 18 / 19 / 30 | 18 |  | マフラーアカペンギン - Garefowl[Another] |
| 3.44 | 3.74 | stream | 120 | 138 | 10.3 | 1.44 | 18.5 | 11 / 0 | 0 / 63 / 0 | 30 |  | ETIA. feat. Jenga - XVOTO |
| 3.48 | 3.78 | stream | 150 | 121 | 11.1 | 1.59 | 18.5 | 9 / 0 | 16 / 52 / 1 | 23 |  | knot - sincere smile |
| 3.54 | 3.84 | stream | 195 | 113 | 10.8 | 1.65 | 17.0 | 11 / 0 | 25 / 30 / 5 | 31 |  | Zekk - MEJIRUSHI |
| 3.58 | 3.88 | stream | 175 | 121 | 10.7 | 1.62 | 17.5 | 3 / 0 | 9 / 39 / 6 | 30 |  | Zekk - Merry-Go-Round [SP Another] |
| 3.65 | 3.95 | stream | 147 | 109 | 11.7 | 1.73 | 17.5 | 6 / 0 | 30 / 43 / 2 | 35 |  | ⑮ - z/e |
| 3.66 | 3.96 | stream | 180 | 165 | 8.1 | 1.30 | 18.5 | 38 / 0 | 0 / 36 / 0 | 26 |  | eoll - 010 [SKT] |
| 3.69 | 3.99 | stream | 132 | 98 | 11.8 | 1.67 | 18.5 | 14 / 0 | 11 / 48 / 3 | 35 |  | 54cm - Kurofune [SP another] |
| 3.73 | 4.03 | stream | 122 | 128 | 11.7 | 1.73 | 19.5 | 13 / 0 | 30 / 45 / 6 | 32 |  | minun♂ Remixed by AMAZE - Dai-katsugeki(AMAZE Remix) [7ANOTHER] |
| 3.78 | 4.08 | stream | 175 | 133 | 11.1 | 1.74 | 19.0 | 9 / 0 | 4 / 33 / 9 | 37 |  | Gabriel - Estella [SP ANOTHER] |
| 3.78 | 4.08 | stream | 190 | 131 | 12.1 | 1.58 | 19.0 | 25 / 0 | 26 / 38 / 0 | 26 |  | EXCITECH / obj. marie - Hypertext Transfer Protocol -418- |
| 3.79 | 4.09 | stream | 175 | 148 | 12.1 | 1.64 | 17.5 | 4 / 0 | 0 / 42 / 22 | 45 |  | kohaxy - Out Low |
| 3.80 | 4.10 | stream | 140 | 138 | 11.6 | 1.54 | 19.0 | 20 / 1 | 8 / 42 / 0 | 27 |  | qfeileadh - plentifulness [SP ANOTHER] |
| 3.81 | 4.11 | stream | 160 | 123 | 11.6 | 1.32 | 18.5 | 22 / 0 | 2 / 53 / 1 | 44 |  | HOUJIROU - H∀TE [ANOTHER] |
| 3.85 | 4.15 | stream | 165 | 128 | 11.9 | 1.56 | 19.0 | 36 / 1 | 6 / 47 / 9 | 57 |  | EBIMAYO - GOODWORLD [A] |
| 3.87 | 4.17 | stream | 174 | 146 | 10.3 | 1.57 | 21.0 | 10 / 1 | 18 / 32 / 4 | 35 |  | NONE - Sogaikan Utopia [ANOTHER] |
| 3.60 | 3.90 | stream +tech | 190 | 81 | 9.9 | 1.53 | 19.5 | 16 / 0 | 12 / 48 / 3 | 16 |  | ああああ - カウガールとおもちゃの拳銃[Another] |
| 3.68 | 3.98 | stream +tech | 134 | 112 | 12.1 | 1.46 | 18.5 | 19 / 0 | 5 / 58 / 3 | 49 |  | saaa - Blah Dha [ANOTHER] |
| 3.79 | 4.09 | stream +tech | 170 | 170 | 10.1 | 1.54 | 20.0 | 6 / 0 | 3 / 50 / 4 | 25 |  | Crimsona - Hyper Fiber World Spectrum [ANOTHER] |
| 3.84 | 4.14 | stream +tech | 170 | 138 | 11.0 | 1.61 | 19.5 | 12 / 1 | 5 / 48 / 1 | 35 |  | ume - Dear Glint |
| 3.88 | 4.18 | stream +tech | 148 | 118 | 13.3 | 1.84 | 18.5 | 24 / 0 | 36 / 39 / 0 | 40 |  | Ras / obj.0samil0 vs siokaze - 白黒高速大回転 [皿高速大回転] |
| 3.49 | 4.19 | stream +tech | 145 | 149 | 10.7 | 1.26 | 17.5 | 4 / 0 | 0 / 59 / 0 | 50 |  | Nakaiankow - Smudge |

### Speed wall drill: never played, stream-led, 16–19 nps sections, peak ≤19.5

Sorted by the share of notes in 16–19 nps windows. These train the point where hits went late on 2026-12-10 without going far past it.

| SR | eSR | Type | BPM | Len s | nps | Chord | Peak | ≥16 / ≥19 % | CS / S / JK % | Thumb/min | Best / now | Chart |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4.05 | 4.35 | stream | 148 | 130 | 14.2 | 1.79 | 19.0 | 50 / 0 | 24 / 43 / 1 | 44 |  | RYO/obj:980円の人+ - Sky is the Limit[Max] |
| 3.66 | 3.96 | stream | 180 | 165 | 8.1 | 1.30 | 18.5 | 38 / 0 | 0 / 36 / 0 | 26 |  | eoll - 010 [SKT] |
| 4.02 | 4.72 | stream +tech | 148 | 130 | 14.3 | 1.81 | 19.5 | 38 / 1 | 25 / 43 / 1 | 57 |  | ゆんゆん/obj.bourbon whiskey - MANHATTAN [sweet Vermut] |
| 3.85 | 4.15 | stream | 165 | 128 | 11.9 | 1.56 | 19.0 | 36 / 1 | 6 / 47 / 9 | 57 |  | EBIMAYO - GOODWORLD [A] |
| 4.05 | 4.35 | stream +tech | 192 | 140 | 13.1 | 1.68 | 19.0 | 35 / 1 | 18 / 46 / 2 | 42 |  | litmus* as Ester - Krave [Another] |
| 3.81 | 4.51 | stream +tech | 270 | 105 | 13.5 | 1.64 | 18.5 | 26 / 0 | 10 / 55 / 8 | 67 |  | 帽子屋 - ALICE IN PICOPICO NIGHT (SP Another) |
| 3.78 | 4.08 | stream | 190 | 131 | 12.1 | 1.58 | 19.0 | 25 / 0 | 26 / 38 / 0 | 26 |  | EXCITECH / obj. marie - Hypertext Transfer Protocol -418- |
| 3.88 | 4.18 | stream +tech | 148 | 118 | 13.3 | 1.84 | 18.5 | 24 / 0 | 36 / 39 / 0 | 40 |  | Ras / obj.0samil0 vs siokaze - 白黒高速大回転 [皿高速大回転] |
| 4.00 | 4.30 | stream | 157 | 123 | 10.7 | 1.61 | 19.5 | 26 / 5 | 8 / 38 / 4 | 28 |  | NA7+OMI- - Bioinformatics |
| 3.81 | 4.11 | stream | 160 | 123 | 11.6 | 1.32 | 18.5 | 22 / 0 | 2 / 53 / 1 | 44 |  | HOUJIROU - H∀TE [ANOTHER] |
| 4.08 | 4.38 | stream | 200 | 144 | 9.4 | 1.53 | 19.0 | 22 / 1 | 4 / 25 / 2 | 20 |  | Yusie x Awfuless - Ashen Land [SP ANOTHER] |

### Thumb drill: never played, single Space notes per minute (at ≥12 nps), SR ≤4.3

Space hit with no left-finger note in the same row: the late-thumb case.

| SR | eSR | Type | BPM | Len s | nps | Chord | Peak | ≥16 / ≥19 % | CS / S / JK % | Thumb/min | Best / now | Chart |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3.31 | 3.61 | stream | 195 | 117 | 12.3 | 1.24 | 15.5 | 0 / 0 | 0 / 93 / 0 | 97 |  | 7mai - Boxel Adventure |
| 4.23 | 4.53 | stream | 164 | 111 | 15.5 | 1.53 | 20.5 | 43 / 11 | 9 / 76 / 0 | 92 |  | +45 - B e l i - R[ANOTHER] |
| 4.07 | 4.07 | chordstream | 122 | 134 | 14.8 | 1.89 | 21.5 | 65 / 18 | 39 / 35 / 1 | 80 |  | scytheleg / obj.tigris - gazer [Another++] |
| 4.12 | 4.42 | stream | 155 | 111 | 13.4 | 1.61 | 21.5 | 52 / 15 | 11 / 47 / 3 | 76 |  | KaKi - Forbidden Area [SP ANOTHER+] |
| 3.98 | 4.28 | stream | 168 | 126 | 13.3 | 1.54 | 20.0 | 18 / 1 | 11 / 71 / 2 | 69 |  | 69 de 74 - My Typical[ANOTHER] |
| 3.81 | 4.51 | stream +tech | 270 | 105 | 13.5 | 1.64 | 18.5 | 26 / 0 | 10 / 55 / 8 | 67 |  | 帽子屋 - ALICE IN PICOPICO NIGHT (SP Another) |
| 4.27 | 4.57 | stream | 141 | 123 | 14.3 | 1.86 | 22.5 | 63 / 21 | 35 / 35 / 0 | 66 |  | Ark-Z feat. かなえゆめ / ill:tachi mov:わっふゑ - I'M HERE NOW [ZOI] |
| 4.15 | 4.45 | stream | 148 | 123 | 14.2 | 1.34 | 21.5 | 49 / 14 | 9 / 62 / 0 | 66 |  | P.E./SGR/obj:月門 - Central DELAY [BEGINNER] |
| 4.28 | 4.58 | stream +tech | 165 | 126 | 13.9 | 1.55 | 21.5 | 65 / 16 | 6 / 67 / 0 | 64 |  | LisicA - キユビック |
| 4.23 | 4.53 | stream | 175 | 111 | 13.7 | 1.83 | 21.0 | 21 / 2 | 37 / 40 / 1 | 64 |  | Freezer feat. 妃苺 - Berry Go!! [ZOI-EZ] |
| 4.21 | 4.51 | stream +tech | 155 | 116 | 13.7 | 1.74 | 21.5 | 33 / 7 | 19 / 51 / 1 | 61 |  | r - Abendo [Trioxide] |
| 3.98 | 4.28 | stream +tech | 135 | 100 | 13.8 | 1.71 | 20.0 | 42 / 8 | 19 / 33 / 7 | 58 |  | Yu^ta - Sunny [Charmante] |

88 more match; filter the CSV.

### Jack: all charts with ≥10% of their time in jack/chordjack bars

Stratosphere has few jack charts. Use the Jack practice packs or the 7k Jack Maps sets for jack days.

| SR | eSR | Type | BPM | Len s | nps | Chord | Peak | ≥16 / ≥19 % | CS / S / JK % | Thumb/min | Best / now | Chart |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3.50 | 3.90 | jack +tech | 220 | 117 | 10.7 | 2.10 | 17.5 | 2 / 0 | 18 / 19 / 30 | 18 |  | マフラーアカペンギン - Garefowl[Another] |
| 3.59 | 3.89 | stream +tech | 150 | 131 | 9.0 | 1.55 | 18.5 | 5 / 0 | 8 / 48 / 21 | 8 | 98.93 | Iriss-Frantzz - Blacksphere[SP Another] |
| 3.79 | 4.09 | stream | 175 | 148 | 12.1 | 1.64 | 17.5 | 4 / 0 | 0 / 42 / 22 | 45 |  | kohaxy - Out Low |
| 3.98 | 4.28 | stream +tech | 150 | 142 | 11.8 | 1.76 | 21.0 | 33 / 3 | 16 / 29 / 15 | 37 |  | EmoCo. × NO/SER - MAGENTA POTION [ANOTHER] |
| 4.06 | 4.36 | stream | 185 | 125 | 11.6 | 1.96 | 22.0 | 16 / 3 | 8 / 39 / 15 | 37 |  | LhoU / MetaGalaxy / obj：のれぽん - Highlander [NORETHER] |
| 4.12 | 4.52 | jack | 176 | 91 | 15.3 | 2.56 | 20.0 | 23 / 1 | 35 / 4 / 38 | 32 |  | Hate × Ritsu × Salita / obj : lemon_aided - 架空ユリカゴ [in esse] |
| 4.18 | 4.48 | stream | 150 | 106 | 12.9 | 1.80 | 21.5 | 25 / 13 | 6 / 45 / 16 | 32 |  | ⑮ - intersection？！ |
| 4.19 | 4.19 | chordstream +tech | 145 | 122 | 14.0 | 1.96 | 22.0 | 37 / 3 | 34 / 24 / 19 | 49 |  | Sakamiya feat.遊左 未 - Suffering of screw [BlackAnother] |
| 4.20 | 4.50 | stream | 150 | 141 | 12.7 | 1.84 | 22.0 | 56 / 15 | 12 / 30 / 16 | 39 |  | siqlo - One Way Street [Monotone] |
| 4.23 | 4.23 | chordstream +tech | 140 | 91 | 13.1 | 2.08 | 23.0 | 57 / 12 | 42 / 12 / 10 | 35 |  | Nankumo (BGA：HYOUTAN) - WAYLAID (Additional) |
| 4.23 | 4.63 | jack | 134 | 122 | 11.6 | 2.00 | 20.0 | 39 / 14 | 15 / 11 / 27 | 23 |  | Xacla - Philadelphia Xperiment [Experiments] |
| 4.25 | 4.25 | chordstream | 130 | 89 | 14.2 | 2.78 | 21.0 | 59 / 16 | 53 / 0 / 12 | 24 | 97.89 | sweez & Meine Meinung remixed by roop - Colorful (roop remix) [MANIAC7] |
| 4.27 | 4.67 | jack | 128 | 135 | 12.6 | 1.83 | 20.5 | 35 / 8 | 14 / 11 / 19 | 24 |  | tanacoro - VISTA [windows] |
| 4.28 | 4.28 | chordstream +tech | 132 | 147 | 16.3 | 2.90 | 21.0 | 78 / 19 | 66 / 0 / 11 | 14 | 99.32 | Concordia(Aeris+Cervesia) feat.ヒトトリ - Sea Breeze Memory -Summer Vacation- |
| 4.28 | 4.68 | jack | 200* | 164 | 11.2 | 2.17 | 22.5 | 41 / 7 | 18 / 4 / 23 | 16 |  | daisan feat. えみゅう。 / zue-row / 差分 赤い人 - Dance Doll Dream[HARD] |
| 4.29 | 4.29 | chordstream +tech | 153 | 112 | 12.5 | 1.86 | 22.5 | 34 / 11 | 24 / 23 / 12 | 40 |  | Queen P.A.L. - JULIAN "for B.O.F. 2009" [SP-RX INSANE] |
| 4.35 | 4.35 | chordstream | 172 | 145 | 13.2 | 2.12 | 21.5 | 31 / 10 | 44 / 13 / 11 | 41 |  | q/stol / obj. Cloudy Boy - Pain Continues [SP Cloudy] |
| 4.36 | 5.06 | chordstream +tech | 122 | 110 | 13.7 | 2.17 | 23.5 | 76 / 30 | 47 / 5 / 10 | 28 | 97.73 | Tima - Kanon's Fantasia -Flower Forest- [ver.翠] |
| 4.37 | 4.37 | chordstream | 135 | 146 | 12.9 | 2.16 | 24.0 | 57 / 19 | 40 / 14 / 10 | 43 | 98.91 | nonomori feat. SAKO - JOKER GAME [ANOTHER+] |
| 4.43 | 4.73 | stream | 150 | 114 | 14.0 | 1.83 | 22.0 | 48 / 13 | 27 / 30 / 11 | 44 |  | kinaphar - PANIC RACE! |
| 4.44 | 4.44 | chordstream | 184 | 133 | 12.8 | 2.17 | 23.0 | 52 / 29 | 36 / 1 / 12 | 22 | 99.71 | Ym1024 feat. lamie* / obj:BAECON - 7 colors* -Prismatic Colors- |
| 4.46 | 4.46 | chordstream | 166 | 150 | 14.7 | 2.29 | 23.0 | 54 / 14 | 45 / 7 / 10 | 21 |  | Remixed by votomu - 鳥の詩 - Euro Techno Mix - [plume] |
| 4.47 | 4.47 | chordstream | 136 | 136 | 12.9 | 1.89 | 24.5 | 71 / 39 | 27 / 12 / 17 | 50 |  | TrioStaR x Lilyca* x Mentalstock - Floating Garden [Hortulani] |
| 4.48 | 4.78 | stream +tech | 186 | 132 | 13.4 | 1.76 | 23.5 | 53 / 21 | 22 / 29 / 12 | 60 |  | 立秋 feat.ちょこ - 田中 [ANOTHER] |
| 4.50 | 4.50 | chordstream +tech | 130 | 118 | 12.9 | 2.54 | 22.0 | 48 / 22 | 27 / 0 / 11 | 19 |  | -RYO- / obj:秘密 - Natullary [Hi] |
| 4.50 | 4.90 | jack | 89 | 137 | 12.4 | 2.57 | 22.0 | 27 / 2 | 17 / 0 / 38 | 17 |  | Hazel-D feat. Ms.Valentine / obj: 0samil0 - Snow Black -Vendetta- [Finale] |
| 4.53 | 4.83 | stream | 160 | 133 | 13.0 | 1.76 | 23.0 | 53 / 37 | 19 / 23 / 11 | 54 |  | eoll feat.白羽美依 - パステルプラネット [ZOI] |
| 4.56 | 4.86 | stream | 180 | 112 | 13.6 | 1.67 | 24.0 | 74 / 38 | 3 / 43 / 12 | 52 | 98.97 | wa. / deadblue238 - Lieselotte [REDUCTION] |
| 4.56 | 4.86 | stream | 192 | 120 | 13.2 | 1.75 | 23.0 | 65 / 43 | 16 / 24 / 10 | 46 | 98.61 | Yu^ta feat. みずにんじん - Strawberry Mint Chocolate [ice cream] |
| 4.56 | 4.56 | chordstream | 116 | 91 | 11.5 | 2.13 | 23.0 | 60 / 17 | 28 / 0 / 13 | 28 |  | ETIA. feat.Jenga - Love Blood [INSANE] |
| 4.57 | 4.87 | stream | 180 | 129 | 13.8 | 1.83 | 25.0 | 57 / 31 | 18 / 30 / 12 | 38 |  | Enritsu - ZABANIYA [SP AZOTHER] |
| 4.62 | 4.62 | chordstream | 150 | 98 | 13.9 | 2.44 | 23.5 | 86 / 47 | 50 / 2 / 12 | 22 |  | onoken - Love☆Love☆Christmas -Hope- |
| 4.63 | 4.63 | chordstream | 144 | 118 | 12.6 | 2.51 | 22.5 | 35 / 13 | 36 / 0 / 18 | 13 |  | Y.W / A - はるいろ こみち [春] |
| 4.64 | 4.64 | chordstream | 165 | 121 | 14.9 | 2.09 | 24.5 | 55 / 35 | 27 / 9 / 23 | 34 |  | NGTMT - N-Flux -ANOTHER- |
| 4.65 | 4.65 | chordstream | 108 | 110 | 14.9 | 2.33 | 24.0 | 65 / 45 | 28 / 1 / 16 | 24 |  | RearDawn / obj:marquee - Feel Mixture [IR] |
| 4.67 | 4.67 | chordstream | 174 | 98 | 15.7 | 2.76 | 22.5 | 68 / 18 | 52 / 3 / 18 | 20 |  | Sakamiya feat.一花 - 煉情ミスティフィリア [Another] |
| 4.68 | 4.68 | chordstream | 170 | 116 | 14.1 | 2.31 | 24.5 | 58 / 23 | 27 / 8 / 15 | 31 |  | Kankitsu feat. Salita - 僕が見た世界 [Be My Star!!] |
| 4.69 | 4.69 | chordstream | 100 | 137 | 15.8 | 2.60 | 24.0 | 81 / 43 | 59 / 0 / 10 | 28 |  | Sakamiya feat.toz - 空 [ZOI] |
| 4.69 | 4.99 | stream +tech | 185 | 125 | 12.2 | 1.55 | 29.5 | 20 / 6 | 5 / 46 / 17 | 33 | 98.21 | gmtn. mov:solidstock - OneviA -ANOTHER- |
| 4.72 | 4.72 | chordstream | 110* | 107 | 16.9 | 2.44 | 24.5 | 82 / 57 | 35 / 0 / 23 | 33 |  | 森きるは - 森 [炎] |

58 more match; filter the CSV.

### Tech: never played, tech flag, eSR ≤4.6

Sorted by eSR.

| SR | eSR | Type | BPM | Len s | nps | Chord | Peak | ≥16 / ≥19 % | CS / S / JK % | Thumb/min | Best / now | Chart |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3.60 | 3.90 | stream +tech | 190 | 81 | 9.9 | 1.53 | 19.5 | 16 / 0 | 12 / 48 / 3 | 16 |  | ああああ - カウガールとおもちゃの拳銃[Another] |
| 3.50 | 3.90 | jack +tech | 220 | 117 | 10.7 | 2.10 | 17.5 | 2 / 0 | 18 / 19 / 30 | 18 |  | マフラーアカペンギン - Garefowl[Another] |
| 3.94 | 3.94 | chordstream +tech | 152 | 136 | 9.7 | 1.98 | 20.5 | 13 / 2 | 30 / 16 / 2 | 13 |  | maki - stairway to the universe [A] |
| 3.68 | 3.98 | stream +tech | 134 | 112 | 12.1 | 1.46 | 18.5 | 19 / 0 | 5 / 58 / 3 | 49 |  | saaa - Blah Dha [ANOTHER] |
| 3.33 | 4.03 | chordstream +tech | 124 | 124 | 9.2 | 1.85 | 16.5 | 0 / 0 | 44 / 5 / 3 | 22 |  | ag obj.screw - Right Back |
| 3.79 | 4.09 | stream +tech | 170 | 170 | 10.1 | 1.54 | 20.0 | 6 / 0 | 3 / 50 / 4 | 25 |  | Crimsona - Hyper Fiber World Spectrum [ANOTHER] |
| 4.13 | 4.13 | chordstream +tech | 130 | 147 | 10.7 | 2.43 | 19.5 | 51 / 6 | 50 / 0 / 1 | 9 |  | Hendrex / obj: Lennon - lightsphere -ほしをみるひと- |
| 3.84 | 4.14 | stream +tech | 170 | 138 | 11.0 | 1.61 | 19.5 | 12 / 1 | 5 / 48 / 1 | 35 |  | ume - Dear Glint |
| 3.88 | 4.18 | stream +tech | 148 | 118 | 13.3 | 1.84 | 18.5 | 24 / 0 | 36 / 39 / 0 | 40 |  | Ras / obj.0samil0 vs siokaze - 白黒高速大回転 [皿高速大回転] |
| 3.49 | 4.19 | stream +tech | 145 | 149 | 10.7 | 1.26 | 17.5 | 4 / 0 | 0 / 59 / 0 | 50 |  | Nakaiankow - Smudge |
| 4.19 | 4.19 | chordstream +tech | 145 | 122 | 14.0 | 1.96 | 22.0 | 37 / 3 | 34 / 24 / 19 | 49 |  | Sakamiya feat.遊左 未 - Suffering of screw [BlackAnother] |
| 4.23 | 4.23 | chordstream +tech | 140 | 91 | 13.1 | 2.08 | 23.0 | 57 / 12 | 42 / 12 / 10 | 35 |  | Nankumo (BGA：HYOUTAN) - WAYLAID (Additional) |
| 4.23 | 4.23 | chordstream +tech | 167 | 133 | 14.1 | 1.76 | 20.5 | 56 / 11 | 36 / 33 / 1 | 49 |  | er / obj:五月雨雀 - スーパーイザナギオブジェクト [SAMITHER] |
| 3.98 | 4.28 | stream +tech | 135 | 100 | 13.8 | 1.71 | 20.0 | 42 / 8 | 19 / 33 / 7 | 58 |  | Yu^ta - Sunny [Charmante] |
| 3.98 | 4.28 | stream +tech | 150 | 142 | 11.8 | 1.76 | 21.0 | 33 / 3 | 16 / 29 / 15 | 37 |  | EmoCo. × NO/SER - MAGENTA POTION [ANOTHER] |

14 more match; filter the CSV.

### Gate candidates: never played, stream or chordstream, SR 4.0–4.5, ≤30% of notes at ≥19 nps

For the re-entry gate (≥97% on an unfamiliar 4.0–4.5★ stream convert). Sorted by SR.

| SR | eSR | Type | BPM | Len s | nps | Chord | Peak | ≥16 / ≥19 % | CS / S / JK % | Thumb/min | Best / now | Chart |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4.02 | 4.72 | stream +tech | 148 | 130 | 14.3 | 1.81 | 19.5 | 38 / 1 | 25 / 43 / 1 | 57 |  | ゆんゆん/obj.bourbon whiskey - MANHATTAN [sweet Vermut] |
| 4.04 | 4.04 | chordstream | 170 | 131 | 14.3 | 2.41 | 19.5 | 22 / 0 | 77 / 2 / 0 | 17 |  | T & Y obj. Kamikaze - サラダ [Touch Grass] |
| 4.05 | 4.35 | stream +tech | 192 | 140 | 13.1 | 1.68 | 19.0 | 35 / 1 | 18 / 46 / 2 | 42 |  | litmus* as Ester - Krave [Another] |
| 4.05 | 4.35 | stream | 148 | 130 | 14.2 | 1.79 | 19.0 | 50 / 0 | 24 / 43 / 1 | 44 |  | RYO/obj:980円の人+ - Sky is the Limit[Max] |
| 4.06 | 4.36 | stream | 185 | 125 | 11.6 | 1.96 | 22.0 | 16 / 3 | 8 / 39 / 15 | 37 |  | LhoU / MetaGalaxy / obj：のれぽん - Highlander [NORETHER] |
| 4.06 | 4.36 | stream | 139 | 138 | 11.7 | 1.61 | 21.0 | 24 / 5 | 9 / 46 / 6 | 39 |  | 黄泉路テヂーモ - エーデルワイス[SP ANOTHER] |
| 4.07 | 4.07 | chordstream | 122 | 134 | 14.8 | 1.89 | 21.5 | 65 / 18 | 39 / 35 / 1 | 80 |  | scytheleg / obj.tigris - gazer [Another++] |
| 4.08 | 4.38 | stream | 200 | 144 | 9.4 | 1.53 | 19.0 | 22 / 1 | 4 / 25 / 2 | 20 |  | Yusie x Awfuless - Ashen Land [SP ANOTHER] |
| 4.10 | 4.10 | chordstream | 140 | 96 | 11.9 | 1.99 | 20.5 | 42 / 7 | 50 / 2 / 0 | 26 |  | roop × Mentalstock / selene. - Disco Balls -Twilight- |
| 4.10 | 4.80 | chordstream +tech | 260 | 154 | 12.6 | 1.81 | 22.0 | 46 / 6 | 27 / 18 / 0 | 47 |  | wigen_ / Note:薄杏 - Ring Ring Ring ☆ Let's H! [M@STER] |
| 4.11 | 4.81 | chordstream +tech | 125 | 123 | 11.9 | 2.12 | 23.5 | 20 / 4 | 37 / 14 / 1 | 31 |  | Hazel-D - Allie Stars [Insane] |
| 4.11 | 4.11 | chordstream | 140 | 116 | 14.7 | 2.03 | 21.5 | 64 / 28 | 46 / 20 / 0 | 40 |  | Aliesrite* (Ym1024 feat. lamie*) - Second Synthesis [7key Extra] |
| 4.12 | 4.42 | stream | 155 | 111 | 13.4 | 1.61 | 21.5 | 52 / 15 | 11 / 47 / 3 | 76 |  | KaKi - Forbidden Area [SP ANOTHER+] |
| 4.12 | 4.12 | chordstream | 170 | 140 | 10.8 | 1.66 | 21.5 | 38 / 12 | 22 / 9 / 0 | 26 |  | Ino(chronoize) feat. 柳瀬マサキ - カラッポ・ノンフィクション [みらい] |
| 4.13 | 4.13 | chordstream +tech | 130 | 147 | 10.7 | 2.43 | 19.5 | 51 / 6 | 50 / 0 / 1 | 9 |  | Hendrex / obj: Lennon - lightsphere -ほしをみるひと- |
| 4.14 | 4.14 | chordstream | 180 | 129 | 13.2 | 1.89 | 22.0 | 65 / 6 | 36 / 18 / 0 | 30 |  | U2 Remixed by rider - Missing Banquet [7KEY ANOTHER] |
| 4.14 | 4.84 | stream +tech | 130 | 70 | 13.5 | 1.78 | 21.5 | 47 / 15 | 20 / 45 / 0 | 43 |  | IZ Nit Feat. CH Wit - John and Robert again lied [Loft] |
| 4.15 | 4.15 | chordstream | 135 | 130 | 12.2 | 1.66 | 22.0 | 44 / 27 | 28 / 10 / 0 | 33 |  | DJ LATI - The World of Cyber [SP INSANE] |
| 4.15 | 4.45 | stream | 142 | 126 | 12.7 | 1.77 | 21.0 | 56 / 17 | 23 / 30 / 0 | 48 |  | SOMON - -零-【ANOTHER】 |
| 4.15 | 4.45 | stream | 148 | 123 | 14.2 | 1.34 | 21.5 | 49 / 14 | 9 / 62 / 0 | 66 |  | P.E./SGR/obj:月門 - Central DELAY [BEGINNER] |

65 more match; filter the CSV.

### Next step up: never played, eSR 4.4–4.8, ≤40% of notes at ≥19 nps

For when C rises past ~4.4. The 8 lowest-eSR charts of each type.

| SR | eSR | Type | BPM | Len s | nps | Chord | Peak | ≥16 / ≥19 % | CS / S / JK % | Thumb/min | Best / now | Chart |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4.45 | 4.45 | chordstream +tech | 130 | 133 | 13.3 | 2.11 | 24.0 | 47 / 16 | 51 / 1 / 5 | 33 |  | litmus* / movie : Kazari - Good Life [ZOI] |
| 4.46 | 4.46 | chordstream | 166 | 150 | 14.7 | 2.29 | 23.0 | 54 / 14 | 45 / 7 / 10 | 21 |  | Remixed by votomu - 鳥の詩 - Euro Techno Mix - [plume] |
| 4.46 | 4.46 | chordstream | 144 | 138 | 15.1 | 1.88 | 22.5 | 70 / 28 | 45 / 15 / 0 | 59 |  | qfeileadh - 夜間飛行トラベラー [SP AMNESIA] |
| 4.47 | 4.47 | chordstream | 130 | 116 | 12.2 | 2.04 | 23.5 | 54 / 29 | 34 / 6 / 0 | 31 |  | Aliesrite* (Ym1024 feat. lamie*) - twinkle white* [snow memory] |
| 4.47 | 4.47 | chordstream | 136 | 136 | 12.9 | 1.89 | 24.5 | 71 / 39 | 27 / 12 / 17 | 50 |  | TrioStaR x Lilyca* x Mentalstock - Floating Garden [Hortulani] |
| 4.50 | 4.50 | chordstream +tech | 130 | 118 | 12.9 | 2.54 | 22.0 | 48 / 22 | 27 / 0 / 11 | 19 |  | -RYO- / obj:秘密 - Natullary [Hi] |
| 4.51 | 4.51 | chordstream | 185 | 138 | 12.3 | 2.18 | 23.5 | 58 / 25 | 43 / 4 / 2 | 31 |  | 影虎。 - Reimei [Futabather] |
| 4.51 | 4.51 | chordstream | 134 | 152 | 13.4 | 1.99 | 22.0 | 57 / 23 | 44 / 10 / 0 | 45 |  | Ym1024 feat. lamie* - rePrayer [7key EX] |
| 4.12 | 4.52 | jack | 176 | 91 | 15.3 | 2.56 | 20.0 | 23 / 1 | 35 / 4 / 38 | 32 |  | Hate × Ritsu × Salita / obj : lemon_aided - 架空ユリカゴ [in esse] |
| 4.23 | 4.63 | jack | 134 | 122 | 11.6 | 2.00 | 20.0 | 39 / 14 | 15 / 11 / 27 | 23 |  | Xacla - Philadelphia Xperiment [Experiments] |
| 4.27 | 4.67 | jack | 128 | 135 | 12.6 | 1.83 | 20.5 | 35 / 8 | 14 / 11 / 19 | 24 |  | tanacoro - VISTA [windows] |
| 4.12 | 4.42 | stream | 155 | 111 | 13.4 | 1.61 | 21.5 | 52 / 15 | 11 / 47 / 3 | 76 |  | KaKi - Forbidden Area [SP ANOTHER+] |
| 3.75 | 4.45 | stream +tech | 118 | 110 | 10.1 | 1.76 | 19.0 | 8 / 0 | 22 / 22 / 2 | 12 |  | えびです meets ポート・フィリップ - SHERRY FLIP |
| 4.15 | 4.45 | stream | 142 | 126 | 12.7 | 1.77 | 21.0 | 56 / 17 | 23 / 30 / 0 | 48 |  | SOMON - -零-【ANOTHER】 |
| 4.15 | 4.45 | stream | 148 | 123 | 14.2 | 1.34 | 21.5 | 49 / 14 | 9 / 62 / 0 | 66 |  | P.E./SGR/obj:月門 - Central DELAY [BEGINNER] |
| 4.16 | 4.46 | stream | 199 | 118 | 12.1 | 1.69 | 22.5 | 26 / 8 | 17 / 43 / 0 | 42 |  | Flont Twiright - False Friend[ANOTHER] |
| 4.18 | 4.48 | stream | 150 | 106 | 12.9 | 1.80 | 21.5 | 25 / 13 | 6 / 45 / 16 | 32 |  | ⑮ - intersection？！ |
| 4.20 | 4.50 | stream | 150 | 141 | 12.7 | 1.84 | 22.0 | 56 / 15 | 12 / 30 / 16 | 39 |  | siqlo - One Way Street [Monotone] |
| 3.81 | 4.51 | stream +tech | 270 | 105 | 13.5 | 1.64 | 18.5 | 26 / 0 | 10 / 55 / 8 | 67 |  | 帽子屋 - ALICE IN PICOPICO NIGHT (SP Another) |

<!-- END:ROLES -->

## 4. Every chart, by level

Sorted by SR within each level.

<!-- BEGIN:FULL -->
### sl0 (70 charts)

| SR | eSR | Type | BPM | Len s | nps | Chord | Peak | ≥16 / ≥19 % | CS / S / JK % | Thumb/min | Best / now | Chart |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3.31 | 3.61 | stream | 195 | 117 | 12.3 | 1.24 | 15.5 | 0 / 0 | 0 / 93 / 0 | 97 |  | 7mai - Boxel Adventure |
| 3.33 | 4.03 | chordstream +tech | 124 | 124 | 9.2 | 1.85 | 16.5 | 0 / 0 | 44 / 5 / 3 | 22 |  | ag obj.screw - Right Back |
| 3.35 | 3.65 | stream | 138 | 113 | 11.1 | 1.62 | 16.5 | 0 / 0 | 0 / 72 / 0 | 26 |  | Lokan - Anger Control [ANOTHER] |
| 3.37 | 3.67 | stream +tech | 156 | 135 | 9.9 | 1.41 | 17.5 | 3 / 0 | 3 / 51 / 0 | 26 | 98.80 | yusi. - Stream Amalgamate [SP ANOTHER] |
| 3.37 | 3.67 | stream | 115 | 138 | 10.6 | 1.56 | 17.0 | 1 / 0 | 3 / 50 / 0 | 11 | 98.72 | KB_Ondin / Tamago&WHO - Chit-Chat [7Key Another] |
| 3.44 | 3.74 | stream | 120 | 138 | 10.3 | 1.44 | 18.5 | 11 / 0 | 0 / 63 / 0 | 30 |  | ETIA. feat. Jenga - XVOTO |
| 3.45 | 3.75 | stream | 160 | 133 | 10.7 | 1.40 | 18.5 | 6 / 0 | 4 / 62 / 1 | 22 | 99.65 | corok-Bb - Fatal Function (ANOTHER) |
| 3.47 | 3.77 | stream | 158 | 138 | 9.5 | 1.47 | 16.5 | 8 / 0 | 0 / 51 / 7 | 18 | 99.57 | litmus* + Sound Souler - TwoPhace [SP Another] |
| 3.48 | 3.78 | stream | 150 | 121 | 11.1 | 1.59 | 18.5 | 9 / 0 | 16 / 52 / 1 | 23 |  | knot - sincere smile |
| 3.49 | 4.19 | stream +tech | 145 | 149 | 10.7 | 1.26 | 17.5 | 4 / 0 | 0 / 59 / 0 | 50 |  | Nakaiankow - Smudge |
| 3.50 | 3.90 | jack +tech | 220 | 117 | 10.7 | 2.10 | 17.5 | 2 / 0 | 18 / 19 / 30 | 18 |  | マフラーアカペンギン - Garefowl[Another] |
| 3.54 | 3.84 | stream | 195 | 113 | 10.8 | 1.65 | 17.0 | 11 / 0 | 25 / 30 / 5 | 31 |  | Zekk - MEJIRUSHI |
| 3.57 | 3.87 | stream +tech | 87 | 135 | 9.4 | 1.44 | 18.5 | 7 / 0 | 0 / 31 / 0 | 30 | 99.37 | sound piercer (mov : EMSH) - 君の色に染まる [幸せの約束] |
| 3.58 | 3.88 | stream | 175 | 121 | 10.7 | 1.62 | 17.5 | 3 / 0 | 9 / 39 / 6 | 30 |  | Zekk - Merry-Go-Round [SP Another] |
| 3.59 | 3.59 | chordstream | 180 | 152 | 11.1 | 1.84 | 18.5 | 16 / 0 | 32 / 18 / 5 | 31 |  | ume - RAVE YOUR ROCK |
| 3.59 | 3.89 | stream +tech | 150 | 131 | 9.0 | 1.55 | 18.5 | 5 / 0 | 8 / 48 / 21 | 8 | 98.93 | Iriss-Frantzz - Blacksphere[SP Another] |
| 3.60 | 3.90 | stream +tech | 145* | 122 | 9.8 | 1.33 | 18.5 | 11 / 0 | 0 / 58 / 0 | 30 |  | Lokan - introspect [SP ANOTHER] |
| 3.60 | 3.90 | stream +tech | 190 | 81 | 9.9 | 1.53 | 19.5 | 16 / 0 | 12 / 48 / 3 | 16 |  | ああああ - カウガールとおもちゃの拳銃[Another] |
| 3.62 | 4.32 | stream +tech | 120 | 114 | 10.6 | 1.31 | 21.0 | 6 / 1 | 0 / 51 / 4 | 18 |  | utzbo - Kiss in the dark [SP ANOTHER] |
| 3.62 | 3.92 | stream | 170 | 134 | 10.6 | 1.33 | 18.5 | 14 / 0 | 0 / 58 / 4 | 63 | 99.36 | punchhh - the scenery [ANOTHER] |
| 3.65 | 3.95 | stream | 147 | 109 | 11.7 | 1.73 | 17.5 | 6 / 0 | 30 / 43 / 2 | 35 |  | ⑮ - z/e |
| 3.66 | 3.96 | stream | 180 | 165 | 8.1 | 1.30 | 18.5 | 38 / 0 | 0 / 36 / 0 | 26 |  | eoll - 010 [SKT] |
| 3.68 | 3.98 | stream +tech | 134 | 112 | 12.1 | 1.46 | 18.5 | 19 / 0 | 5 / 58 / 3 | 49 |  | saaa - Blah Dha [ANOTHER] |
| 3.69 | 3.99 | stream | 132 | 98 | 11.8 | 1.67 | 18.5 | 14 / 0 | 11 / 48 / 3 | 35 |  | 54cm - Kurofune [SP another] |
| 3.73 | 4.03 | stream | 122 | 128 | 11.7 | 1.73 | 19.5 | 13 / 0 | 30 / 45 / 6 | 32 |  | minun♂ Remixed by AMAZE - Dai-katsugeki(AMAZE Remix) [7ANOTHER] |
| 3.75 | 4.45 | stream +tech | 118 | 110 | 10.1 | 1.76 | 19.0 | 8 / 0 | 22 / 22 / 2 | 12 |  | えびです meets ポート・フィリップ - SHERRY FLIP |
| 3.77 | 4.07 | stream | 168 | 144 | 10.0 | 1.42 | 19.0 | 21 / 1 | 3 / 55 / 2 | 32 | 98.04 | TARXO - Thermal Expansion [Another] |
| 3.78 | 3.78 | chordstream | 210 | 165 | 9.1 | 1.71 | 19.5 | 25 / 1 | 24 / 9 / 2 | 14 | 98.94 | Juggernaut. - Revenant [Another] |
| 3.78 | 4.08 | stream | 175 | 133 | 11.1 | 1.74 | 19.0 | 9 / 0 | 4 / 33 / 9 | 37 |  | Gabriel - Estella [SP ANOTHER] |
| 3.79 | 4.09 | stream | 175 | 148 | 12.1 | 1.64 | 17.5 | 4 / 0 | 0 / 42 / 22 | 45 |  | kohaxy - Out Low |
| 3.79 | 4.09 | stream +tech | 170 | 170 | 10.1 | 1.54 | 20.0 | 6 / 0 | 3 / 50 / 4 | 25 |  | Crimsona - Hyper Fiber World Spectrum [ANOTHER] |
| 3.79 | 4.09 | stream +tech | 145* | 123 | 11.1 | 1.31 | 19.5 | 24 / 0 | 0 / 62 / 5 | 47 |  | 5-let x Kolipamus.3 x Alnilam - Asymmetric Grooves [ROCK] |
| 3.80 | 4.10 | stream | 165 | 128 | 12.0 | 1.58 | 19.0 | 56 / 0 | 6 / 57 / 0 | 41 | 99.26 | おみー - Girl's Heart ～人形少女 [SP ANOTHER] |
| 3.80 | 4.10 | stream | 140 | 138 | 11.6 | 1.54 | 19.0 | 20 / 1 | 8 / 42 / 0 | 27 |  | qfeileadh - plentifulness [SP ANOTHER] |
| 3.80 | 4.10 | stream | 130 | 103 | 9.1 | 1.64 | 20.0 | 20 / 2 | 16 / 25 / 0 | 18 | 99.29 | roop / obj:秘密 - colorbar [Hi] |
| 3.81 | 4.51 | stream +tech | 270 | 105 | 13.5 | 1.64 | 18.5 | 26 / 0 | 10 / 55 / 8 | 67 |  | 帽子屋 - ALICE IN PICOPICO NIGHT (SP Another) |
| 3.81 | 4.11 | stream | 160 | 123 | 11.6 | 1.32 | 18.5 | 22 / 0 | 2 / 53 / 1 | 44 |  | HOUJIROU - H∀TE [ANOTHER] |
| 3.83 | 4.13 | stream | 185 | 148 | 11.1 | 1.62 | 18.5 | 25 / 0 | 26 / 32 / 1 | 39 | 98.53 | kyosei/Artwork:うまるつふり - HealingFactor[SP HYPER] |
| 3.84 | 4.14 | stream +tech | 170 | 138 | 11.0 | 1.61 | 19.5 | 12 / 1 | 5 / 48 / 1 | 35 |  | ume - Dear Glint |
| 3.85 | 4.15 | stream | 165 | 128 | 11.9 | 1.56 | 19.0 | 36 / 1 | 6 / 47 / 9 | 57 |  | EBIMAYO - GOODWORLD [A] |
| 3.87 | 3.87 | chordstream | 184 | 115 | 13.0 | 1.90 | 19.0 | 44 / 0 | 39 / 27 / 9 | 37 |  | Sakamiya feat.前野 - 翼の折れた天使たちのレクイエム [Another] |
| 3.87 | 4.17 | stream | 148* | 144 | 11.0 | 1.71 | 19.0 | 9 / 0 | 9 / 33 / 2 | 18 |  | SOMON - -終天-[BLACK ANOTHER] |
| 3.87 | 4.17 | stream | 174 | 146 | 10.3 | 1.57 | 21.0 | 10 / 1 | 18 / 32 / 4 | 35 |  | NONE - Sogaikan Utopia [ANOTHER] |
| 3.88 | 4.58 | chordstream +tech | 220 | 100 | 11.5 | 2.31 | 21.0 | 20 / 1 | 5 / 1 / 2 | 17 |  | るり / A - Pompadour |
| 3.90 | 4.20 | stream | 138* | 137 | 10.2 | 1.73 | 20.0 | 46 / 2 | 0 / 25 / 0 | 23 |  | [IX] / BGA : EMSH - Crystalline White [SP INSANE] |
| 3.92 | 4.21 | stream | 147 | 111 | 11.4 | 1.74 | 20.5 | 21 / 1 | 22 / 39 / 4 | 26 |  | Ras - TURNDOWN [PIETHER] |
| 3.93 | 3.93 | chordstream | 133 | 96 | 12.5 | 2.01 | 19.0 | 36 / 1 | 58 / 0 / 0 | 31 | 99.01 / **99.01** | Manaka Takane feat.Nananao - Once in my life [LovePlus+] |
| 3.94 | 3.94 | chordstream +tech | 152 | 136 | 9.7 | 1.98 | 20.5 | 13 / 2 | 30 / 16 / 2 | 13 |  | maki - stairway to the universe [A] |
| 3.95 | 4.25 | stream | 160 | 100 | 12.3 | 1.70 | 20.5 | 41 / 4 | 13 / 34 / 3 | 47 |  | Darkist/obj:YAN*TS vs C4 - Blood Castle -Bloody- |
| 3.98 | 4.68 | chordstream +tech | 105 | 147 | 9.0 | 2.00 | 19.5 | 27 / 3 | 31 / 0 / 1 | 14 |  | Silentroom × 駿 - GAMEBOY [ANOTHER other] |
| 3.98 | 4.28 | stream +tech | 135 | 100 | 13.8 | 1.71 | 20.0 | 42 / 8 | 19 / 33 / 7 | 58 |  | Yu^ta - Sunny [Charmante] |
| 3.98 | 4.28 | stream +tech | 150 | 142 | 11.8 | 1.76 | 21.0 | 33 / 3 | 16 / 29 / 15 | 37 |  | EmoCo. × NO/SER - MAGENTA POTION [ANOTHER] |
| 4.00 | 4.30 | stream | 157 | 123 | 10.7 | 1.61 | 19.5 | 26 / 5 | 8 / 38 / 4 | 28 |  | NA7+OMI- - Bioinformatics |
| 4.00 | 4.30 | stream | 165 | 129 | 12.8 | 1.75 | 21.5 | 31 / 5 | 29 / 35 / 3 | 52 | 98.24 | Rethisly - Amethyst Moon [SP Another] |
| 4.03 | 4.33 | stream | 140 | 134 | 11.2 | 1.60 | 21.5 | 20 / 3 | 10 / 57 / 1 | 37 | 98.84 | daisan - Deepsea Moonlight |
| 4.04 | 4.34 | stream | 190 | 134 | 10.4 | 1.57 | 21.5 | 23 / 2 | 4 / 34 / 7 | 26 | 98.99 | E0ri4 - Rainy Gate [Another] |
| 4.05 | 4.35 | stream +tech | 192 | 140 | 13.1 | 1.68 | 19.0 | 35 / 1 | 18 / 46 / 2 | 42 |  | litmus* as Ester - Krave [Another] |
| 4.05 | 4.35 | stream | 176 | 128 | 10.1 | 1.47 | 23.0 | 23 / 2 | 1 / 31 / 1 | 21 | 97.89 | lixound - Break Through The Barrier [HYPER] |
| 4.06 | 4.36 | stream | 185 | 125 | 11.6 | 1.96 | 22.0 | 16 / 3 | 8 / 39 / 15 | 37 |  | LhoU / MetaGalaxy / obj：のれぽん - Highlander [NORETHER] |
| 4.06 | 4.36 | stream | 152 | 125 | 12.6 | 1.67 | 21.0 | 43 / 16 | 11 / 43 / 2 | 52 | 99.56 | Reku Mochizuki - PHAZE UPPER [HONEZT] |
| 4.06 | 4.06 | chordstream +tech | 122 | 110 | 11.7 | 2.07 | 21.5 | 47 / 16 | 37 / 0 / 0 | 20 | 99.25 | SECRET HEROINE 朝霧-ASAGI- / obj:水素 - NEW ANACHRONISM -もう、主人公になれない-(dream side) |
| 4.10 | 4.10 | chordstream | 140 | 96 | 11.9 | 1.99 | 20.5 | 42 / 7 | 50 / 2 / 0 | 26 |  | roop × Mentalstock / selene. - Disco Balls -Twilight- |
| 4.11 | 4.81 | chordstream +tech | 125 | 123 | 11.9 | 2.12 | 23.5 | 20 / 4 | 37 / 14 / 1 | 31 |  | Hazel-D - Allie Stars [Insane] |
| 4.13 | 4.13 | chordstream +tech | 130 | 147 | 10.7 | 2.43 | 19.5 | 51 / 6 | 50 / 0 / 1 | 9 |  | Hendrex / obj: Lennon - lightsphere -ほしをみるひと- |
| 4.15 | 4.45 | stream | 145* | 132 | 11.0 | 1.67 | 20.5 | 30 / 6 | 10 / 34 / 1 | 30 |  | 空読無 白眼 - 新いかBMSシRchHtりAnbkXyZしKKKKtTけどM早HamNsmL青白いSnPBpRssT常990 [7KEY ANOTHER] |
| 4.16 | 4.46 | stream | 199 | 118 | 12.1 | 1.69 | 22.5 | 26 / 8 | 17 / 43 / 0 | 42 |  | Flont Twiright - False Friend[ANOTHER] |
| 4.18 | 4.18 | chordstream | 200 | 124 | 12.8 | 2.01 | 20.0 | 23 / 1 | 49 / 15 / 1 | 28 | 99.65 | みーに feat. 初音ミク - Edge of bravery[VENGEANCE] |
| 4.18 | 4.48 | stream | 150 | 106 | 12.9 | 1.80 | 21.5 | 25 / 13 | 6 / 45 / 16 | 32 |  | ⑮ - intersection？！ |
| 4.23 | 4.53 | stream | 175 | 111 | 13.7 | 1.83 | 21.0 | 21 / 2 | 37 / 40 / 1 | 64 |  | Freezer feat. 妃苺 - Berry Go!! [ZOI-EZ] |
| 4.44 | 4.74 | stream | 130 | 103 | 12.9 | 1.66 | 25.5 | 15 / 6 | 19 / 26 / 0 | 23 |  | tdef - LOE4 Another |

### sl1 (120 charts)

| SR | eSR | Type | BPM | Len s | nps | Chord | Peak | ≥16 / ≥19 % | CS / S / JK % | Thumb/min | Best / now | Chart |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3.64 | 3.64 | chordstream | 128 | 122 | 12.2 | 1.77 | 17.5 | 36 / 0 | 42 / 19 / 0 | 22 |  | Miloudi / movie: Ratif - Mekhtalef[INSANE] |
| 3.73 | 3.73 | chordstream | 126 | 96 | 9.6 | 1.91 | 19.0 | 36 / 0 | 33 / 4 / 0 | 18 |  | roop - Chatblanc [clonter] |
| 3.73 | 3.73 | chordstream | 130 | 100 | 10.6 | 1.96 | 18.5 | 26 / 0 | 32 / 7 / 0 | 17 |  | roop from STR - STAR TRACK (NiraicA_nai Mix) [constellation] |
| 3.78 | 4.08 | stream | 136 | 125 | 11.9 | 1.62 | 19.5 | 38 / 3 | 8 / 56 / 1 | 43 | 99.60 / **98.36** | litmus* - Latch (Flip-Flop) [Spinner+] |
| 3.86 | 4.16 | stream | 128* | 136 | 12.6 | 1.50 | 18.0 | 29 / 0 | 9 / 45 / 0 | 36 |  | crossworld - Zero Feet [ANOTHER] |
| 3.88 | 4.58 | stream +tech | 125 | 123 | 11.5 | 1.66 | 18.5 | 15 / 0 | 4 / 60 / 3 | 33 |  | Kyuzo Sameura feat. a-m - Play Me Your Love Song [7KEYS ANOTHER] |
| 3.90 | 3.90 | chordstream | 170 | 107 | 11.4 | 1.91 | 20.5 | 22 / 2 | 45 / 8 / 1 | 33 |  | cranky /obj:980円の人 - YAKUSOKU "kanon Tr_10 speed remix" [Max] |
| 3.91 | 4.21 | stream | 180 | 123 | 12.6 | 1.56 | 20.0 | 39 / 3 | 9 / 65 / 0 | 44 | 99.14 | A-ZERO Project + iF + TeePy - EMOJISM |
| 3.95 | 4.25 | stream | 196 | 123 | 12.5 | 1.67 | 20.0 | 28 / 5 | 7 / 57 / 0 | 37 |  | pr.s - Lepontinia |
| 3.95 | 3.95 | chordstream | 150* | 125 | 9.2 | 1.76 | 22.0 | 36 / 10 | 14 / 9 / 0 | 27 |  | GUANA / LuCenT - Another Day [HIDDEN] |
| 3.96 | 4.26 | stream | 160 | 108 | 13.6 | 1.82 | 20.5 | 67 / 6 | 20 / 54 / 0 | 43 | 99.51 | anubasu-anubasu / obj:sagoo - Jack o' Lantern [sagANOTHER] |
| 3.97 | 3.97 | chordstream | 130 | 120 | 14.0 | 2.08 | 20.0 | 41 / 3 | 63 / 9 / 1 | 34 | 98.73 | Ryo Nakamura/obj_jakko - Late Summer [Another+] |
| 3.98 | 4.28 | stream | 140 | 121 | 12.8 | 1.63 | 21.5 | 29 / 4 | 7 / 56 / 1 | 56 |  | NASA - Trancing 'Tempo'rary [ANOTHER] |
| 3.98 | 3.98 | chordstream | 172 | 139 | 11.5 | 1.77 | 20.0 | 13 / 3 | 32 / 15 / 4 | 32 |  | HEXAHEDRA / BGA:Johnny - KRAKEN |
| 3.98 | 4.28 | stream | 168 | 126 | 13.3 | 1.54 | 20.0 | 18 / 1 | 11 / 71 / 2 | 69 |  | 69 de 74 - My Typical[ANOTHER] |
| 3.99 | 3.99 | chordstream +tech | 170* | 139 | 10.5 | 1.70 | 20.5 | 33 / 5 | 22 / 20 / 3 | 35 |  | ああああ / in 幻の世界 - マージナル＊フロンティア [魔法世界へようこそ] |
| 3.99 | 3.99 | chordstream | 158 | 111 | 15.1 | 2.06 | 20.0 | 53 / 4 | 55 / 29 / 0 | 43 | 99.78 | Sound Souler - Out of Sense [Another] |
| 4.00 | 4.30 | stream | 163 | 144 | 11.7 | 1.52 | 19.5 | 15 / 1 | 3 / 66 / 0 | 37 |  | utubo - deg w∧v chu doc [ANOTHER] |
| 4.01 | 4.01 | chordstream | 140 | 112 | 12.0 | 1.82 | 20.0 | 42 / 7 | 28 / 0 / 3 | 22 | 99.46 | qfeileadh - スピカ [moon_child] |
| 4.01 | 4.31 | stream +tech | 160 | 121 | 11.8 | 1.29 | 22.0 | 18 / 5 | 0 / 68 / 0 | 54 | 98.48 | Soba Yamamori - SYNTHETICS |
| 4.01 | 4.31 | stream | 155 | 129 | 11.3 | 1.47 | 22.0 | 46 / 5 | 2 / 52 / 0 | 45 | 98.86 | kanone - CO5M1C R4ILR0AD [M3←T→Я0] |
| 4.02 | 4.72 | stream +tech | 148 | 130 | 14.3 | 1.81 | 19.5 | 38 / 1 | 25 / 43 / 1 | 57 |  | ゆんゆん/obj.bourbon whiskey - MANHATTAN [sweet Vermut] |
| 4.02 | 4.02 | chordstream | 148* | 108 | 10.3 | 1.97 | 20.0 | 21 / 6 | 33 / 4 / 0 | 24 |  | AKITO - 七つの鍵盤のためのソナタ -嬰ニ短調- -Last Song- |
| 4.03 | 4.33 | stream | 132 | 134 | 13.5 | 1.58 | 20.0 | 25 / 1 | 0 / 66 / 1 | 64 | 98.35 | qfeileadh feat. レゾナンスもえこ / obj:C4 - サカサマの空に在ったのは [SP INSANE] |
| 4.04 | 4.04 | chordstream +tech | 180 | 159 | 12.5 | 1.80 | 21.5 | 50 / 13 | 28 / 16 / 2 | 37 | 99.02 | COWBELL MASTER 心愛 -COCOA- - GET ON WiTH FUNKOT [SP HELL] |
| 4.05 | 4.35 | stream | 148 | 130 | 14.2 | 1.79 | 19.0 | 50 / 0 | 24 / 43 / 1 | 44 |  | RYO/obj:980円の人+ - Sky is the Limit[Max] |
| 4.06 | 4.36 | stream +tech | 134 | 116 | 13.0 | 1.69 | 19.5 | 33 / 4 | 27 / 40 / 1 | 49 | 98.77 | Qayo feat.美島愛音 mov:140/fth - Repeat⇔Again [SP DEFEATED] |
| 4.06 | 4.36 | stream | 139 | 138 | 11.7 | 1.61 | 21.0 | 24 / 5 | 9 / 46 / 6 | 39 |  | 黄泉路テヂーモ - エーデルワイス[SP ANOTHER] |
| 4.07 | 4.37 | stream | 154 | 114 | 13.6 | 1.59 | 20.5 | 66 / 14 | 5 / 63 / 0 | 53 | 98.97 | Sound piercer vs. Iriss - BOUNCE THE TECH [SP ANOTHER] |
| 4.08 | 4.38 | stream | 200 | 144 | 9.4 | 1.53 | 19.0 | 22 / 1 | 4 / 25 / 2 | 20 |  | Yusie x Awfuless - Ashen Land [SP ANOTHER] |
| 4.10 | 4.80 | chordstream +tech | 260 | 154 | 12.6 | 1.81 | 22.0 | 46 / 6 | 27 / 18 / 0 | 47 |  | wigen_ / Note:薄杏 - Ring Ring Ring ☆ Let's H! [M@STER] |
| 4.11 | 4.81 | chordstream +tech | 118 | 144 | 10.7 | 1.75 | 22.5 | 14 / 4 | 28 / 12 / 0 | 19 | 98.42 | Ym1024 feat. lamie* / obj: かに - holy night celebration [White Christmas] |
| 4.11 | 4.11 | chordstream | 140 | 116 | 14.7 | 2.03 | 21.5 | 64 / 28 | 46 / 20 / 0 | 40 |  | Aliesrite* (Ym1024 feat. lamie*) - Second Synthesis [7key Extra] |
| 4.12 | 4.52 | jack | 176 | 91 | 15.3 | 2.56 | 20.0 | 23 / 1 | 35 / 4 / 38 | 32 |  | Hate × Ritsu × Salita / obj : lemon_aided - 架空ユリカゴ [in esse] |
| 4.12 | 4.42 | stream | 155 | 111 | 13.4 | 1.61 | 21.5 | 52 / 15 | 11 / 47 / 3 | 76 |  | KaKi - Forbidden Area [SP ANOTHER+] |
| 4.12 | 4.12 | chordstream | 170 | 140 | 10.8 | 1.66 | 21.5 | 38 / 12 | 22 / 9 / 0 | 26 |  | Ino(chronoize) feat. 柳瀬マサキ - カラッポ・ノンフィクション [みらい] |
| 4.12 | 4.42 | stream | 156 | 134 | 12.7 | 1.66 | 22.5 | 29 / 3 | 9 / 46 / 9 | 46 | 99.39 | Ponchi♪ feat.はぁち - ハッピーフェイクショー[SP Another] |
| 4.14 | 4.14 | chordstream | 180 | 129 | 13.2 | 1.89 | 22.0 | 65 / 6 | 36 / 18 / 0 | 30 |  | U2 Remixed by rider - Missing Banquet [7KEY ANOTHER] |
| 4.14 | 4.84 | stream +tech | 130 | 70 | 13.5 | 1.78 | 21.5 | 47 / 15 | 20 / 45 / 0 | 43 |  | IZ Nit Feat. CH Wit - John and Robert again lied [Loft] |
| 4.15 | 4.15 | chordstream | 135 | 130 | 12.2 | 1.66 | 22.0 | 44 / 27 | 28 / 10 / 0 | 33 |  | DJ LATI - The World of Cyber [SP INSANE] |
| 4.15 | 4.45 | stream | 142 | 126 | 12.7 | 1.77 | 21.0 | 56 / 17 | 23 / 30 / 0 | 48 |  | SOMON - -零-【ANOTHER】 |
| 4.16 | 4.16 | chordstream | 130 | 118 | 12.3 | 1.83 | 21.5 | 45 / 15 | 41 / 17 / 0 | 43 |  | litmus* - The NightScape [Insane] |
| 4.18 | 4.18 | chordstream | 145 | 116 | 13.0 | 1.89 | 21.5 | 52 / 3 | 49 / 4 / 6 | 44 |  | Ras / obj:K-SPIN - JUGGLE -SPINNER- |
| 4.18 | 4.88 | stream +tech | 128 | 143 | 13.7 | 1.92 | 21.5 | 51 / 8 | 28 / 29 / 0 | 43 |  | 葵 / obj:みっと - オリヴィアの幻術 [Close-up] |
| 4.19 | 4.19 | chordstream +tech | 145 | 122 | 14.0 | 1.96 | 22.0 | 37 / 3 | 34 / 24 / 19 | 49 |  | Sakamiya feat.遊左 未 - Suffering of screw [BlackAnother] |
| 4.21 | 4.21 | chordstream | 178 | 108 | 11.9 | 2.12 | 21.0 | 26 / 1 | 30 / 16 / 7 | 29 |  | Est - Dog Ear [ZOI] |
| 4.21 | 4.51 | stream | 150 | 102 | 15.0 | 1.90 | 22.0 | 54 / 14 | 34 / 55 / 0 | 56 |  | Saikoro //obj:R1N - Azure Zephyr [7A] |
| 4.21 | 4.51 | stream +tech | 155 | 116 | 13.7 | 1.74 | 21.5 | 33 / 7 | 19 / 51 / 1 | 61 |  | r - Abendo [Trioxide] |
| 4.23 | 4.23 | chordstream | 190 | 123 | 12.6 | 1.84 | 22.5 | 47 / 12 | 32 / 21 / 2 | 26 |  | Ninja Action Team / selene. - Showguts -otoshi.d- |
| 4.23 | 4.23 | chordstream +tech | 140 | 91 | 13.1 | 2.08 | 23.0 | 57 / 12 | 42 / 12 / 10 | 35 |  | Nankumo (BGA：HYOUTAN) - WAYLAID (Additional) |
| 4.23 | 4.53 | stream | 168 | 118 | 14.7 | 1.88 | 21.5 | 75 / 30 | 21 / 46 / 5 | 48 | 99.56 | nmk feat.橘花音 - 永劫綺譚の純潔葬花 -White Lily- |
| 4.23 | 4.53 | stream | 164 | 111 | 15.5 | 1.53 | 20.5 | 43 / 11 | 9 / 76 / 0 | 92 |  | +45 - B e l i - R[ANOTHER] |
| 4.23 | 4.93 | stream +tech | 130 | 142 | 10.6 | 1.68 | 21.5 | 32 / 6 | 6 / 33 / 6 | 26 |  | STR ALLSTARS / OBJ.SWA - Crossover (Chain mix) |
| 4.24 | 4.24 | chordstream | 138 | 125 | 10.8 | 1.78 | 22.5 | 28 / 13 | 26 / 23 / 0 | 26 |  | AKITO / obj.siokaze - 桜華月 [7key sio] |
| 4.25 | 4.25 | chordstream | 130 | 89 | 14.2 | 2.78 | 21.0 | 59 / 16 | 53 / 0 / 12 | 24 | 97.89 | sweez & Meine Meinung remixed by roop - Colorful (roop remix) [MANIAC7] |
| 4.25 | 4.55 | stream +tech | 96 | 142 | 12.3 | 1.56 | 23.5 | 41 / 9 | 8 / 35 / 1 | 49 | 98.08 | qfeileadh＆レゾナンスもえこ - Psalms ～魂の還るばしょ～ [SP ANOTHER] |
| 4.25 | 4.55 | stream | 145 | 142 | 9.9 | 1.74 | 22.0 | 64 / 12 | 3 / 32 / 0 | 32 | 99.51 | 140/fth + Est - Selenotaxis [nostalgia] |
| 4.25 | 4.55 | stream | 162 | 124 | 11.9 | 1.62 | 22.5 | 37 / 7 | 6 / 39 / 4 | 37 |  | kanone feat. かぼちゃ - Burning Beat [B-Fight] |
| 4.26 | 4.26 | chordstream +tech | 96 | 109 | 15.7 | 2.23 | 21.5 | 71 / 33 | 39 / 21 / 6 | 47 | 98.49 | fkRadish - Elnath [Memory] |
| 4.26 | 4.56 | stream | 170 | 117 | 13.3 | 1.88 | 22.5 | 29 / 11 | 32 / 38 / 9 | 44 | 98.95 | ETIA. feat. Jenga - On And On!! [PIETHER] |
| 4.26 | 4.26 | chordstream | 194 | 129 | 11.5 | 1.98 | 21.5 | 49 / 19 | 31 / 4 / 6 | 18 |  | Setca. & みーに feat. 初音ミク - 見送る一星、無我のソラ[100 min] |
| 4.27 | 4.57 | stream | 141 | 123 | 14.3 | 1.86 | 22.5 | 63 / 21 | 35 / 35 / 0 | 66 |  | Ark-Z feat. かなえゆめ / ill:tachi mov:わっふゑ - I'M HERE NOW [ZOI] |
| 4.27 | 4.27 | chordstream | 135 | 128 | 13.6 | 1.88 | 22.5 | 54 / 23 | 35 / 24 / 0 | 46 |  | azu/obj:uet - Alicia Story(UETHER) |
| 4.28 | 4.98 | chordstream +tech | 132 | 109 | 13.6 | 2.80 | 20.0 | 59 / 12 | 48 / 3 / 8 | 16 |  | U-ske feat. かずらなつ / obj:七海 - 彼女が告白をした理由 -Hope- |
| 4.28 | 4.28 | chordstream | 170 | 148 | 13.3 | 2.14 | 22.0 | 33 / 6 | 52 / 8 / 4 | 28 | 99.53 | polysha feat. Sennzai - Crazy Sweetie Glitter Candy Color [ZOI] |
| 4.28 | 4.68 | jack | 200* | 164 | 11.2 | 2.17 | 22.5 | 41 / 7 | 18 / 4 / 23 | 16 |  | daisan feat. えみゅう。 / zue-row / 差分 赤い人 - Dance Doll Dream[HARD] |
| 4.29 | 4.59 | stream | 160 | 111 | 14.3 | 1.80 | 22.0 | 61 / 25 | 13 / 46 / 0 | 46 |  | Nycticebus - Mondlicht [SP ANOTHER] |
| 4.29 | 4.29 | chordstream +tech | 153 | 112 | 12.5 | 1.86 | 22.5 | 34 / 11 | 24 / 23 / 12 | 40 |  | Queen P.A.L. - JULIAN "for B.O.F. 2009" [SP-RX INSANE] |
| 4.30 | 4.60 | stream | 182 | 153 | 10.6 | 1.61 | 21.0 | 23 / 18 | 6 / 34 / 8 | 30 |  | Aliesrite* (Ym1024 feat. lamie*) - Linkager [EX] |
| 4.31 | 4.31 | chordstream | 151 | 118 | 13.5 | 1.86 | 23.0 | 71 / 32 | 34 / 27 / 0 | 50 | 97.32 | わかどり - NightTheater [SP AGASTIA] |
| 4.32 | 4.32 | chordstream | 150 | 108 | 11.7 | 2.00 | 23.5 | 54 / 35 | 24 / 17 / 1 | 29 |  | 竜。 feat.結月ゆかり obj:紲星あかり - あのね、涙は。[月と星] |
| 4.32 | 4.32 | chordstream | 144 | 150 | 12.9 | 1.89 | 23.0 | 36 / 11 | 34 / 25 / 9 | 34 |  | しーけー - La souvenir |
| 4.32 | 4.62 | stream | 169* | 105 | 13.8 | 1.58 | 22.5 | 46 / 16 | 12 / 53 / 1 | 61 |  | wa. / obj. Limite - 事象の地平 [事件の前兆] |
| 4.33 | 4.33 | chordstream +tech | 138 | 116 | 14.5 | 1.99 | 23.5 | 55 / 16 | 42 / 22 / 2 | 46 |  | Ino(chronoize) feat. 柳瀬マサキ / A - アイム・マイヒーロー [覚醒] |
| 4.34 | 4.34 | chordstream | 144 | 123 | 13.0 | 2.19 | 21.0 | 39 / 13 | 42 / 6 / 6 | 27 |  | 榊原ゆい/Team-OZ/山下慎一狼 remixed by Lemon beads - ドキドキ☆ココロ☆フレーバー (Lemon beads Hands-Up bootleg) -BMS Edit- [Le Jardin Ensoleile] |
| 4.35 | 4.35 | chordstream | 130 | 129 | 11.0 | 1.92 | 22.5 | 46 / 10 | 38 / 7 / 1 | 25 |  | くるぶっこちゃん - DIGITAL DIVER 20XX［FUTURE］ |
| 4.35 | 4.35 | chordstream | 172 | 145 | 13.2 | 2.12 | 21.5 | 31 / 10 | 44 / 13 / 11 | 41 |  | q/stol / obj. Cloudy Boy - Pain Continues [SP Cloudy] |
| 4.36 | 4.66 | stream +tech | 132* | 153 | 11.5 | 1.61 | 22.0 | 30 / 10 | 10 / 41 / 2 | 34 |  | Grand Thaw - Aeventyr [MX] |
| 4.36 | 4.36 | chordstream +tech | 135 | 124 | 11.2 | 1.83 | 23.5 | 35 / 18 | 25 / 23 / 0 | 29 |  | roop vs Jamadanischer / 佐久間まゆ - CUTSIC |
| 4.36 | 4.66 | stream | 142 | 113 | 13.2 | 1.64 | 23.0 | 44 / 13 | 17 / 41 / 0 | 50 |  | ArcadeStuff / KAZARI - Life Style [INSANE] |
| 4.37 | 4.37 | chordstream | 135 | 146 | 12.9 | 2.16 | 24.0 | 57 / 19 | 40 / 14 / 10 | 43 | 98.91 | nonomori feat. SAKO - JOKER GAME [ANOTHER+] |
| 4.37 | 4.67 | stream | 165 | 117 | 14.2 | 1.89 | 22.5 | 73 / 34 | 23 / 46 / 2 | 40 |  | おみー - Shooting Silver Bullet [ANOTHER] |
| 4.37 | 4.67 | stream | 150* | 141 | 12.2 | 1.61 | 23.0 | 36 / 9 | 21 / 40 / 1 | 37 |  | 削除 feat. void / 浪漫映像制作倶楽部 / obj : xi - Black Lair[ANOTHER] |
| 4.38 | 4.68 | stream | 172 | 110 | 15.3 | 1.54 | 23.5 | 49 / 19 | 15 / 52 / 1 | 93 | 97.87 | しらいし - 彼女なのか [ANOTHER] |
| 4.38 | 4.68 | stream | 128 | 150 | 9.7 | 1.79 | 22.5 | 45 / 15 | 12 / 16 / 0 | 31 |  | Meisolate - Afterwhile [Twilight] |
| 4.38 | 4.38 | chordstream | 175 | 112 | 9.5 | 1.88 | 23.0 | 39 / 15 | 27 / 6 / 1 | 30 | 99.69 | Street - Sakura Fubuki [桜、夢。] |
| 4.41 | 4.71 | stream +tech | 185 | 119 | 12.8 | 1.62 | 22.5 | 43 / 14 | 11 / 40 / 6 | 44 |  | Cosmograph - Comet (BMS Edit) [SP ANOTHER] |
| 4.41 | 4.71 | stream | 150 | 134 | 12.7 | 1.69 | 23.0 | 46 / 20 | 5 / 55 / 0 | 48 | 97.27 | rider - Princess × Pegasus[ANOTHER] |
| 4.43 | 4.73 | stream | 150 | 114 | 14.0 | 1.83 | 22.0 | 48 / 13 | 27 / 30 / 11 | 44 |  | kinaphar - PANIC RACE! |
| 4.45 | 4.45 | chordstream | 145* | 116 | 11.7 | 1.60 | 22.5 | 58 / 16 | 25 / 18 / 0 | 45 |  | eoll obj.にゃむ - Love Like[a little] |
| 4.46 | 4.46 | chordstream | 166 | 150 | 14.7 | 2.29 | 23.0 | 54 / 14 | 45 / 7 / 10 | 21 |  | Remixed by votomu - 鳥の詩 - Euro Techno Mix - [plume] |
| 4.46 | 4.76 | stream | 175 | 121 | 13.2 | 1.75 | 22.0 | 38 / 9 | 24 / 38 / 0 | 37 |  | ETIA. feat. Jenga - IKAROS [HARD] |
| 4.46 | 4.76 | stream | 160 | 86 | 14.5 | 1.82 | 24.0 | 53 / 24 | 22 / 29 / 2 | 44 |  | HASEKO feat.setuna - JUDGEMENT ARROWS -Luna- |
| 4.47 | 4.47 | chordstream | 136 | 89 | 13.2 | 2.26 | 25.0 | 45 / 26 | 60 / 4 / 0 | 36 | 99.57 | P4koo feat. つゆり花鈴 - Colorful Days♪ [Colour My Sky] |
| 4.47 | 4.47 | chordstream | 130 | 116 | 12.2 | 2.04 | 23.5 | 54 / 29 | 34 / 6 / 0 | 31 |  | Aliesrite* (Ym1024 feat. lamie*) - twinkle white* [snow memory] |
| 4.49 | 4.79 | stream | 150 | 142 | 14.5 | 1.78 | 23.5 | 73 / 43 | 26 / 40 / 0 | 62 |  | R*uLuru / obj:C4 + monaka - Alitatrieb [Madness] |
| 4.49 | 4.79 | stream +tech | 192 | 122 | 13.0 | 1.64 | 22.5 | 35 / 9 | 21 / 37 / 2 | 49 | 98.26 | 魔界都市ニイガタ（黄泉路テヂーモ×dawn-system×かゆき） - 浮世絵横丁 |
| 4.50 | 4.80 | stream | 155 | 140 | 13.8 | 1.84 | 24.5 | 54 / 28 | 16 / 43 / 1 | 49 |  | あとぅす - Crossion[ANOTHER] |
| 4.51 | 4.51 | chordstream | 185 | 138 | 12.3 | 2.18 | 23.5 | 58 / 25 | 43 / 4 / 2 | 31 |  | 影虎。 - Reimei [Futabather] |
| 4.51 | 4.51 | chordstream | 134 | 152 | 13.4 | 1.99 | 22.0 | 57 / 23 | 44 / 10 / 0 | 45 |  | Ym1024 feat. lamie* - rePrayer [7key EX] |
| 4.53 | 4.53 | chordstream | 138 | 112 | 14.9 | 2.02 | 23.0 | 62 / 22 | 59 / 8 / 0 | 42 |  | みーに feat. 初音ミク - 冬星センチメンタル[AVALANCHE] |
| 4.55 | 4.55 | chordstream | 135 | 115 | 14.9 | 1.92 | 24.5 | 67 / 21 | 51 / 29 / 2 | 55 |  | er - new earth [ZOI] |
| 4.56 | 4.86 | stream | 192 | 120 | 13.2 | 1.75 | 23.0 | 65 / 43 | 16 / 24 / 10 | 46 | 98.61 | Yu^ta feat. みずにんじん - Strawberry Mint Chocolate [ice cream] |
| 4.57 | 4.57 | chordstream | 180 | 108 | 11.0 | 1.93 | 25.0 | 59 / 28 | 35 / 17 / 0 | 28 |  | 白銀楽団 / 制限 - 平行世界のテスタメント |
| 4.57 | 4.57 | chordstream | 186 | 126 | 13.6 | 1.91 | 25.0 | 56 / 16 | 6 / 3 / 0 | 45 |  | イヴ - 絵空事の世界と私 [Another] |
| 4.57 | 4.87 | stream | 180 | 129 | 13.8 | 1.83 | 25.0 | 57 / 31 | 18 / 30 / 12 | 38 |  | Enritsu - ZABANIYA [SP AZOTHER] |
| 4.58 | 4.58 | chordstream | 164 | 120 | 16.1 | 2.11 | 22.0 | 78 / 55 | 42 / 27 / 0 | 52 |  | uma feat. ましろ - Brave My Soul -Flareness Heart- |
| 4.58 | 4.58 | chordstream | 162* | 138 | 11.1 | 1.72 | 24.0 | 31 / 14 | 15 / 7 / 5 | 43 |  | Grand Thaw - ERIS MX |
| 4.58 | 4.58 | chordstream | 175 | 111 | 15.1 | 1.92 | 23.0 | 57 / 17 | 51 / 20 / 0 | 53 |  | Freezer feat. 妃苺 - Berry Go!! [Esteem and Love] |
| 4.62 | 4.92 | stream | 172 | 136 | 11.4 | 1.67 | 23.5 | 53 / 29 | 4 / 37 / 4 | 42 | 98.24 | 櫟井唯 / 岡野佳 / 制限 - Smiling |
| 4.62 | 4.62 | chordstream | 145 | 142 | 9.3 | 1.83 | 24.5 | 61 / 48 | 27 / 0 / 0 | 28 | 98.07 | 140/fth + Est - Selenotaxis [Full Moon] |
| 4.62 | 4.62 | chordstream | 150 | 98 | 13.9 | 2.44 | 23.5 | 86 / 47 | 50 / 2 / 12 | 22 |  | onoken - Love☆Love☆Christmas -Hope- |
| 4.63 | 4.63 | chordstream | 144 | 118 | 12.6 | 2.51 | 22.5 | 35 / 13 | 36 / 0 / 18 | 13 |  | Y.W / A - はるいろ こみち [春] |
| 4.64 | 4.64 | chordstream | 197 | 124 | 13.9 | 1.92 | 23.0 | 56 / 13 | 49 / 15 / 7 | 19 |  | Micelle feat.Yshida - 俗物フェスティバル[ANOTHER] |
| 4.69 | 4.99 | stream +tech | 185 | 125 | 12.2 | 1.55 | 29.5 | 20 / 6 | 5 / 46 / 17 | 33 | 98.21 | gmtn. mov:solidstock - OneviA -ANOTHER- |
| 4.72 | 4.72 | chordstream | 271 | 127 | 13.7 | 1.80 | 25.5 | 72 / 56 | 26 / 22 / 1 | 52 |  | 立秋 feat.ちょこ / 月作ちゃんでより - プナイプナイげんそう～５人の並行世界から来たてるやまたちが世界を救う！？　プナイプナイinワンダーランド～ [プナイプナイの右往左往ファンタジア] |
| 4.72 | 5.42 | chordstream +tech | 132 | 132 | 12.6 | 2.02 | 26.0 | 65 / 22 | 40 / 1 / 0 | 52 |  | Ym1024 - Asgard [ZOI] |
| 4.75 | 4.75 | chordstream | 167 | 91 | 15.2 | 2.32 | 24.5 | 71 / 37 | 39 / 2 / 20 | 31 | 99.25 | Kuwagata feat.つゆり花鈴 - 夢の地図と僕らの旅[departure] |
| 4.76 | 4.76 | chordstream | 148 | 182 | 12.6 | 1.79 | 25.5 | 53 / 36 | 45 / 1 / 0 | 28 | 99.47 | saikoro / obj.rat - far in the blue sky... [rather] |
| 4.79 | 4.79 | chordstream | 138 | 139 | 11.8 | 2.19 | 25.0 | 78 / 55 | 51 / 0 / 0 | 15 |  | Ym1024 - April's Fantasy -Spring Bloom- |

### sl2 (115 charts)

| SR | eSR | Type | BPM | Len s | nps | Chord | Peak | ≥16 / ≥19 % | CS / S / JK % | Thumb/min | Best / now | Chart |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3.78 | 4.08 | stream | 190 | 131 | 12.1 | 1.58 | 19.0 | 25 / 0 | 26 / 38 / 0 | 26 |  | EXCITECH / obj. marie - Hypertext Transfer Protocol -418- |
| 3.88 | 4.18 | stream +tech | 148 | 118 | 13.3 | 1.84 | 18.5 | 24 / 0 | 36 / 39 / 0 | 40 |  | Ras / obj.0samil0 vs siokaze - 白黒高速大回転 [皿高速大回転] |
| 4.04 | 4.04 | chordstream | 170 | 131 | 14.3 | 2.41 | 19.5 | 22 / 0 | 77 / 2 / 0 | 17 |  | T & Y obj. Kamikaze - サラダ [Touch Grass] |
| 4.07 | 4.07 | chordstream | 122 | 134 | 14.8 | 1.89 | 21.5 | 65 / 18 | 39 / 35 / 1 | 80 |  | scytheleg / obj.tigris - gazer [Another++] |
| 4.08 | 4.38 | stream | 148 | 124 | 11.7 | 1.44 | 22.5 | 18 / 4 | 1 / 61 / 1 | 48 | 98.12 | Ino(chronoize) - ネコノテ・カリタガール [Virtual] |
| 4.13 | 4.43 | stream | 232 | 118 | 13.1 | 1.41 | 20.5 | 55 / 4 | 6 / 49 / 8 | 90 | 96.86 | sak feat.みゅい - Unleashed World [ANOTHER-] |
| 4.14 | 4.14 | chordstream | 120 | 120 | 13.5 | 1.99 | 21.5 | 58 / 21 | 43 / 22 / 0 | 40 | 98.68 | Dolphin feat. Sennzai - Wonderful Tomorrow [WONDER] |
| 4.15 | 4.45 | stream | 148 | 123 | 14.2 | 1.34 | 21.5 | 49 / 14 | 9 / 62 / 0 | 66 |  | P.E./SGR/obj:月門 - Central DELAY [BEGINNER] |
| 4.17 | 4.17 | chordstream | 135* | 129 | 15.1 | 1.95 | 22.5 | 72 / 33 | 40 / 28 / 0 | 57 | 99.16 | SHK / obj:ノワール - Reality [LASTATION] |
| 4.20 | 4.50 | stream | 150 | 141 | 12.7 | 1.84 | 22.0 | 56 / 15 | 12 / 30 / 16 | 39 |  | siqlo - One Way Street [Monotone] |
| 4.22 | 4.52 | stream | 148 | 122 | 12.0 | 1.72 | 20.5 | 35 / 16 | 12 / 25 / 0 | 28 |  | G.G - zodiac(ANOTHER7) |
| 4.23 | 4.63 | jack | 134 | 122 | 11.6 | 2.00 | 20.0 | 39 / 14 | 15 / 11 / 27 | 23 |  | Xacla - Philadelphia Xperiment [Experiments] |
| 4.23 | 4.23 | chordstream +tech | 167 | 133 | 14.1 | 1.76 | 20.5 | 56 / 11 | 36 / 33 / 1 | 49 |  | er / obj:五月雨雀 - スーパーイザナギオブジェクト [SAMITHER] |
| 4.27 | 4.57 | stream | 150 | 134 | 14.8 | 1.74 | 22.5 | 65 / 24 | 16 / 52 / 1 | 61 | 99.09 | Nego_tiator - Bouquet colore [Macuil] |
| 4.27 | 4.67 | jack | 128 | 135 | 12.6 | 1.83 | 20.5 | 35 / 8 | 14 / 11 / 19 | 24 |  | tanacoro - VISTA [windows] |
| 4.28 | 4.28 | chordstream +tech | 132 | 147 | 16.3 | 2.90 | 21.0 | 78 / 19 | 66 / 0 / 11 | 14 | 99.32 | Concordia(Aeris+Cervesia) feat.ヒトトリ - Sea Breeze Memory -Summer Vacation- |
| 4.28 | 4.58 | stream | 161* | 143 | 9.1 | 1.64 | 22.5 | 62 / 27 | 15 / 21 / 0 | 29 |  | CELLON. - Cube of mind [Companion Cube] |
| 4.30 | 4.30 | chordstream | 123 | 84 | 16.3 | 2.04 | 22.5 | 88 / 31 | 64 / 18 / 4 | 44 |  | paraoka / obj:NASA - L9 [★] |
| 4.31 | 4.61 | stream | 170 | 126 | 13.2 | 1.58 | 24.0 | 34 / 6 | 9 / 62 / 6 | 58 | 98.53 | SAMBA MASTER 佐藤 -SATOH- Remixed by Yosk! - ☆ウィンドサンバランド☆ -ANOTHER- |
| 4.32 | 4.62 | stream | 208 | 113 | 13.6 | 1.66 | 22.0 | 39 / 7 | 26 / 27 / 4 | 53 |  | srask - αMe:TRiC -Another- |
| 4.32 | 4.32 | chordstream | 165* | 118 | 13.6 | 1.82 | 22.0 | 71 / 25 | 29 / 27 / 5 | 34 | 98.05 | Sakamiya feat.mirina - RiZE UP FUTURE [Dif] |
| 4.34 | 4.64 | stream | 174 | 105 | 13.1 | 1.71 | 23.0 | 44 / 11 | 22 / 36 / 6 | 50 |  | polysha - Hypnos Metropolis |
| 4.38 | 4.38 | chordstream | 126 | 152 | 13.7 | 2.14 | 23.0 | 60 / 25 | 51 / 1 / 2 | 32 |  | TKR/obj_jakko - Meaning of Existence [niche] |
| 4.39 | 4.39 | chordstream | 140 | 154 | 10.7 | 1.84 | 23.5 | 30 / 17 | 18 / 14 / 3 | 19 |  | Flat:nique - Challenge [Insane] |
| 4.39 | 4.69 | stream +tech | 227* | 144 | 12.4 | 1.69 | 22.5 | 50 / 10 | 26 / 31 / 5 | 52 | 98.33 | Lime - Luminaria [ANOTHER7] |
| 4.40 | 4.70 | stream | 158 | 109 | 13.1 | 1.88 | 23.5 | 56 / 22 | 29 / 32 / 7 | 46 |  | くっちー / selene. - locked girl@Scarlet-Devils Palace -Luna- |
| 4.41 | 4.71 | stream | 195 | 122 | 13.4 | 1.59 | 25.0 | 58 / 19 | 25 / 32 / 0 | 66 |  | ARForest / inukoro - The Last Page [SP INSANE] |
| 4.41 | 4.71 | stream | 220 | 140 | 13.9 | 1.53 | 22.0 | 54 / 13 | 12 / 55 / 2 | 51 |  | ROKINA / obj:sagoo - キミとボクへの葬送歌 [sagANOTHER] |
| 4.42 | 4.72 | stream | 276 | 127 | 13.4 | 1.54 | 23.5 | 49 / 21 | 19 / 34 / 1 | 47 |  | Lime - BEYOND [ANOTHER7] |
| 4.42 | 4.42 | chordstream +tech | 154 | 112 | 13.4 | 1.82 | 23.5 | 58 / 37 | 30 / 12 / 0 | 54 | 98.23 | P4koo - HIGHWAY RACING [ANOTHER] |
| 4.42 | 4.72 | stream +tech | 175 | 119 | 12.1 | 1.64 | 22.5 | 35 / 8 | 13 / 29 / 0 | 36 |  | NIKITA / misokabocha - ELECTRiCiTY [7_another] |
| 4.43 | 4.73 | stream | 145 | 146 | 14.6 | 1.79 | 21.5 | 58 / 19 | 15 / 49 / 0 | 62 |  | Koto Spirit - Skyline [SP INSANE] |
| 4.43 | 5.13 | chordstream +tech | 135 | 151 | 10.2 | 1.94 | 23.0 | 51 / 25 | 26 / 6 / 0 | 19 |  | mossari feat.TEA - Midnight o'clock -DREAMING- |
| 4.44 | 4.44 | chordstream | 184 | 133 | 12.8 | 2.17 | 23.0 | 52 / 29 | 36 / 1 / 12 | 22 | 99.71 | Ym1024 feat. lamie* / obj:BAECON - 7 colors* -Prismatic Colors- |
| 4.44 | 4.74 | stream +tech | 145* | 123 | 12.5 | 1.51 | 23.0 | 49 / 20 | 6 / 50 / 0 | 49 |  | Lokan - introspect [SP INSANE] |
| 4.44 | 4.74 | stream | 132 | 133 | 15.8 | 1.86 | 22.0 | 65 / 22 | 27 / 42 / 3 | 70 |  | qfeileadh feat. レゾナンスもえこ - サカサマの空に在ったのは [ZOI] |
| 4.45 | 4.45 | chordstream +tech | 130 | 133 | 13.3 | 2.11 | 24.0 | 47 / 16 | 51 / 1 / 5 | 33 |  | litmus* / movie : Kazari - Good Life [ZOI] |
| 4.46 | 4.46 | chordstream | 144 | 138 | 15.1 | 1.88 | 22.5 | 70 / 28 | 45 / 15 / 0 | 59 |  | qfeileadh - 夜間飛行トラベラー [SP AMNESIA] |
| 4.46 | 4.76 | stream +tech | 139 | 122 | 13.4 | 1.71 | 25.0 | 34 / 11 | 9 / 59 / 0 | 40 |  | Qayo mov:AnD + sho_ishida - Phantastic Holiday [SP PHANTASM] |
| 4.48 | 4.48 | chordstream +tech | 187 | 164 | 12.2 | 1.89 | 23.5 | 49 / 19 | 28 / 13 / 8 | 28 | 98.36 | Sound piercer feat.DAZBEE - 花たちに希望を [あの花] |
| 4.48 | 4.78 | stream | 184 | 133 | 13.0 | 1.76 | 24.5 | 59 / 32 | 10 / 44 / 0 | 40 |  | puru twk. sound piercer (feat.Hee Bun.D) - Toki (Sound piercer's Timesucker Remix) [SP ANOTHER] |
| 4.48 | 4.48 | chordstream | 182 | 167 | 12.4 | 2.23 | 23.0 | 76 / 56 | 44 / 10 / 0 | 44 |  | 6yen - on the sequence #3 (NOTVICE) |
| 4.50 | 4.50 | chordstream +tech | 130 | 118 | 12.9 | 2.54 | 22.0 | 48 / 22 | 27 / 0 / 11 | 19 |  | -RYO- / obj:秘密 - Natullary [Hi] |
| 4.50 | 4.90 | jack | 89 | 137 | 12.4 | 2.57 | 22.0 | 27 / 2 | 17 / 0 / 38 | 17 |  | Hazel-D feat. Ms.Valentine / obj: 0samil0 - Snow Black -Vendetta- [Finale] |
| 4.51 | 4.51 | chordstream | 210 | 135 | 13.4 | 1.81 | 23.5 | 66 / 50 | 26 / 24 / 5 | 48 | 98.60 | otoshi.b BGI:はしたかさん - Sparkling☆Sunshine!! [ANOTHER] |
| 4.52 | 4.52 | chordstream | 145 | 159 | 12.5 | 2.02 | 23.0 | 81 / 75 | 48 / 0 / 0 | 26 |  | canonball mukai - island dream [maniac] |
| 4.53 | 4.83 | stream | 170 | 119 | 13.4 | 1.52 | 23.5 | 41 / 19 | 12 / 42 / 0 | 56 |  | Is-m/steelyvibe - Fanciful False -SP ANOTHER- |
| 4.53 | 4.83 | stream | 160 | 133 | 13.0 | 1.76 | 23.0 | 53 / 37 | 19 / 23 / 11 | 54 |  | eoll feat.白羽美依 - パステルプラネット [ZOI] |
| 4.54 | 4.84 | stream | 145 | 127 | 13.6 | 1.88 | 23.0 | 44 / 18 | 28 / 35 / 1 | 49 |  | 作詞・作曲/上野ぱんだ　編曲/ケドメ　絵/るい　歌/初音ミク - DOLL [F] |
| 4.54 | 4.84 | stream | 182 | 153 | 13.0 | 1.73 | 24.5 | 47 / 15 | 22 / 40 / 0 | 56 |  | 篠螺悠那　obj:C4 - 物怪舞踏[座敷童子] |
| 4.55 | 4.55 | chordstream | 171 | 94 | 15.0 | 2.34 | 24.0 | 69 / 39 | 41 / 9 / 6 | 23 |  | カラフル・サウンズ・ポート - 村 [正] |
| 4.55 | 4.55 | chordstream | 170 | 117 | 12.3 | 2.21 | 24.5 | 56 / 16 | 40 / 7 / 9 | 37 | 99.26 | ETIA. feat. Jenga - On And On!! [Impulse] |
| 4.56 | 4.56 | chordstream | 140 | 118 | 16.2 | 1.84 | 25.0 | 77 / 38 | 38 / 32 / 0 | 67 | 98.75 | Linne X SCTL - WHIRLWIND [ABNORMAL] |
| 4.56 | 4.56 | chordstream | 116 | 91 | 11.5 | 2.13 | 23.0 | 60 / 17 | 28 / 0 / 13 | 28 |  | ETIA. feat.Jenga - Love Blood [INSANE] |
| 4.57 | 4.87 | stream | 170* | 131 | 11.6 | 1.80 | 25.5 | 89 / 64 | 8 / 48 / 0 | 55 |  | Process 2.3.1. - チョウの標本 [Bullfighter] |
| 4.58 | 4.88 | stream +tech | 191* | 144 | 13.4 | 1.76 | 24.0 | 43 / 8 | 16 / 43 / 9 | 42 |  | ねこかぶりサイクロン(xi+ねこみりん) feat.えみゅう。 - After Burner |
| 4.58 | 4.88 | stream | 172 | 109 | 13.5 | 1.70 | 27.0 | 29 / 10 | 18 / 44 / 0 | 47 | 98.92 | 山蝙蝠ホールディングス - ほしぞら遊覧飛行 -under the milkyway- |
| 4.59 | 4.89 | stream | 182 | 133 | 14.2 | 1.66 | 23.5 | 55 / 37 | 7 / 51 / 6 | 39 | 98.30 | Lime - 8bit Voyager [ANOTHER7] |
| 4.59 | 4.59 | chordstream | 150 | 150 | 16.1 | 2.02 | 24.0 | 83 / 48 | 50 / 20 / 5 | 50 |  | REX - Road to Dwarf -Little Princess Medley- -EXTRA- |
| 4.59 | 4.59 | chordstream | 135 | 101 | 17.4 | 2.65 | 25.0 | 84 / 47 | 81 / 0 / 2 | 40 |  | Est + Ym1024 feat. Miku Hatsune - えがおをキミに　[EX] |
| 4.61 | 5.01 | jack | 171 | 107 | 13.7 | 2.77 | 23.0 | 71 / 30 | 2 / 0 / 4 | 19 | 99.12 | nmk feat.℃ｉｅｌ /差分　赤い人 - 紅月夜想　～Scarlet Nocturne～[HARD] |
| 4.61 | 4.61 | chordstream | 137 | 102 | 12.1 | 2.13 | 24.0 | 70 / 54 | 37 / 2 / 5 | 28 | 99.04 | wigen_ / obj.siokaze - Loli Plaza (pms edit) [MANIAQ] |
| 4.62 | 4.92 | stream +tech | 128 | 149 | 14.3 | 1.79 | 25.5 | 68 / 38 | 27 / 28 / 0 | 50 |  | * (Asterisk) / obj:スノート - Lonely Cat [Snother] |
| 4.63 | 4.63 | chordstream | 154 | 114 | 16.2 | 1.88 | 23.5 | 84 / 59 | 41 / 24 / 0 | 48 | 99.22 | Sound piercer vs. Iriss - BOUNCE THE TECH†LEGGENDARIA |
| 4.63 | 4.63 | chordstream | 142 | 152 | 14.1 | 2.17 | 24.5 | 82 / 44 | 60 / 3 / 0 | 22 |  | きゃと composed by TiS /  差分 赤い人 - FORBIDDEN APPLE[HARD] |
| 4.64 | 4.64 | chordstream | 165 | 121 | 14.9 | 2.09 | 24.5 | 55 / 35 | 27 / 9 / 23 | 34 |  | NGTMT - N-Flux -ANOTHER- |
| 4.64 | 4.64 | chordstream | 162 | 146 | 15.0 | 2.01 | 23.0 | 69 / 33 | 41 / 19 / 4 | 32 | 98.54 | TiS feat.紅梔子 / Notes:薄杏 - Starry Fate [EX] |
| 4.65 | 4.65 | chordstream | 175 | 132 | 12.3 | 1.71 | 24.5 | 46 / 24 | 34 / 7 / 0 | 24 | 99.05 | Duca/Scuderia K Remixed by Lemon beads / obj:sagoo - ネコイチ(Lemon beads Remix) -BMS edit- [sagANOTHER] |
| 4.65 | 4.65 | chordstream | 108 | 110 | 14.9 | 2.33 | 24.0 | 65 / 45 | 28 / 1 / 16 | 24 |  | RearDawn / obj:marquee - Feel Mixture [IR] |
| 4.65 | 4.95 | stream | 210 | 124 | 13.0 | 1.61 | 25.0 | 61 / 46 | 6 / 29 / 2 | 38 |  | Juggernaut. - Apocaliptix [Doomsayer] |
| 4.65 | 4.95 | stream | 140 | 116 | 14.5 | 1.74 | 25.5 | 61 / 28 | 27 / 43 / 0 | 63 |  | tcheb / mov : inukoro - Feast of Lights -BMS Edit- [SP Natsumatsuri] |
| 4.66 | 4.66 | chordstream | 124 | 112 | 16.0 | 1.98 | 26.5 | 74 / 38 | 44 / 24 / 0 | 46 | 99.01 | mommy - Metropolis[7key,Another+] |
| 4.66 | 4.66 | chordstream | 170 | 145 | 9.8 | 1.85 | 25.5 | 45 / 23 | 20 / 8 / 8 | 35 | 98.48 | Puru - Grimheart[Heartbeat] |
| 4.67 | 4.67 | chordstream | 174 | 98 | 15.7 | 2.76 | 22.5 | 68 / 18 | 52 / 3 / 18 | 20 |  | Sakamiya feat.一花 - 煉情ミスティフィリア [Another] |
| 4.68 | 5.38 | chordstream +tech | 100 | 125 | 13.7 | 2.15 | 25.0 | 56 / 17 | 57 / 4 / 4 | 33 |  | composed by だい / arranged by dn3r - YOU from "ひぐらしのなく頃に" |
| 4.68 | 4.98 | stream | 145 | 110 | 16.2 | 1.88 | 23.5 | 67 / 25 | 19 / 57 / 1 | 55 |  | momo★yama,erotic server,Initial-P,pinky brass man,JUMPERS - 空跳ぶ少女 [JUMPER(Lanother)] |
| 4.68 | 4.68 | chordstream | 170 | 116 | 14.1 | 2.31 | 24.5 | 58 / 23 | 27 / 8 / 15 | 31 |  | Kankitsu feat. Salita - 僕が見た世界 [Be My Star!!] |
| 4.68 | 4.98 | stream | 150 | 117 | 14.3 | 1.50 | 25.5 | 72 / 27 | 12 / 57 / 0 | 89 |  | w_tre obj:C4 - FIONA[Sog] |
| 4.68 | 4.68 | chordstream | 198 | 117 | 13.8 | 1.78 | 24.5 | 55 / 36 | 25 / 17 / 5 | 32 |  | Hammer Switch / BGA:Johnny / obj:NASA - Lots Of Spices [甘口] |
| 4.68 | 4.68 | chordstream | 188* | 119 | 13.8 | 2.30 | 25.0 | 62 / 49 | 43 / 6 / 9 | 29 |  | NeLiME / TofaKim / 制限 - LIGHT OF HARMONY |
| 4.69 | 4.69 | chordstream | 188 | 116 | 12.5 | 1.86 | 23.0 | 49 / 24 | 29 / 10 / 1 | 23 |  | Gazan (obj.TARO) - 豪華絢爛少女[SP Another] |
| 4.70 | 4.70 | chordstream +tech | 183 | 123 | 13.8 | 1.95 | 25.0 | 69 / 54 | 42 / 8 / 4 | 32 |  | アクジ - 草 [lol] |
| 4.72 | 4.72 | chordstream | 150 | 154 | 15.2 | 2.02 | 25.0 | 83 / 64 | 41 / 19 / 0 | 58 |  | sukuramu42 - Under the starry sky [ZOI] |
| 4.72 | 4.72 | chordstream | 110* | 107 | 16.9 | 2.44 | 24.5 | 82 / 57 | 35 / 0 / 23 | 33 |  | 森きるは - 森 [炎] |
| 4.72 | 4.72 | chordstream | 150 | 128 | 15.4 | 1.97 | 25.5 | 77 / 52 | 30 / 28 / 5 | 63 |  | Ryo Nakamura - Existence [Another+] |
| 4.72 | 4.72 | chordstream | 165 | 82 | 15.3 | 2.49 | 24.5 | 78 / 47 | 69 / 0 / 0 | 29 | 99.47 / **96.74** | Est / obj:七海千秋 - Like an Orange -Hope- |
| 4.73 | 4.73 | chordstream +tech | 180 | 93 | 15.7 | 2.81 | 25.0 | 75 / 55 | 37 / 0 / 24 | 15 |  | サケとカワボとえかたん - シャーロック・シェリンフォードのテーマwithえかたん [Why done it?] |
| 4.74 | 4.74 | chordstream | 175 | 122 | 12.8 | 1.88 | 24.5 | 56 / 28 | 37 / 8 / 1 | 28 |  | nora2r feat. カラフル・サウンズ・ポート - Replunge -Breakthrough- |
| 4.74 | 4.74 | chordstream | 152 | 140 | 13.1 | 1.97 | 26.0 | 67 / 38 | 37 / 13 / 6 | 35 | 99.13 | yassu feat. ちな / D - 友情＞＞＞(越えられない壁)＞＞＞恋愛 [La Senorita] |
| 4.74 | 5.04 | stream | 168 | 157 | 15.1 | 1.75 | 25.5 | 61 / 25 | 17 / 36 / 2 | 63 | 99.13 | kbwnk max /差分 赤い人 - ★So SweeT LittlE HearT★[HARD] |
| 4.75 | 4.75 | chordstream +tech | 195 | 125 | 15.0 | 2.06 | 24.5 | 68 / 27 | 48 / 21 / 3 | 33 | 98.94 | 卯月 - Blooming Jump! [SP あなざー] |
| 4.76 | 4.76 | chordstream | 138 | 116 | 14.9 | 2.10 | 24.0 | 74 / 52 | 50 / 16 / 1 | 48 | 99.24 | TiS feat. maho - Lucid Dreaming [U] |
| 4.77 | 4.77 | chordstream | 200 | 130 | 14.0 | 2.23 | 25.5 | 73 / 40 | 39 / 1 / 18 | 40 |  | Nameless14 Sound Team "alfear vs crim" - リリカと魔法の言葉 [ZOI] |
| 4.78 | 4.78 | chordstream | 174 | 110 | 14.2 | 1.98 | 24.0 | 61 / 30 | 36 / 20 / 6 | 36 | 98.89 | Futaba Anzu - Anzu no Kakkoi Ongaku [SP EXTRA] |
| 4.78 | 5.08 | stream | 156 | 132 | 12.0 | 1.76 | 26.0 | 44 / 30 | 10 / 10 / 10 | 23 |  | Yunosuke - GLAZ [OTs-03] |
| 4.79 | 4.79 | chordstream | 170 | 127 | 13.0 | 2.08 | 25.0 | 34 / 11 | 3 / 1 / 0 | 25 | 98.42 | Trish - Blooming [7key Spring] |
| 4.79 | 4.79 | chordstream | 170 | 130 | 14.0 | 1.87 | 27.0 | 58 / 34 | 30 / 19 / 0 | 48 |  | Antistar//mov:Niba - Shore in the Rain [SP ANOTHER] |
| 4.80 | 4.80 | chordstream +tech | 167 | 127 | 14.8 | 2.05 | 25.0 | 65 / 39 | 38 / 15 / 8 | 28 |  | NIKITA / nabehiro - Fakeover[SP ANOTHER] |
| 4.81 | 4.81 | chordstream | 146 | 106 | 15.9 | 2.55 | 25.0 | 49 / 29 | 39 / 0 / 18 | 38 | 99.31 | Kuwagata - Bittersweet Magic [Chocolate] |
| 4.82 | 5.12 | stream | 227 | 141 | 12.7 | 1.57 | 27.5 | 34 / 8 | 24 / 38 / 3 | 48 | 98.29 / **95.79** | Lime / inukoro - Chronomia [ANOTHER7] |
| 4.83 | 5.13 | stream | 183 | 118 | 12.6 | 1.82 | 26.0 | 70 / 51 | 17 / 27 / 0 | 52 | 98.43 | sky_delta - Kreuz [時間と機械の物語] |
| 4.88 | 4.88 | chordstream | 165 | 96 | 14.4 | 2.00 | 27.0 | 75 / 59 | 33 / 21 / 0 | 34 | 99.21 | Nush - Third World [World's End] |
| 4.88 | 4.88 | chordstream | 162 | 125 | 12.4 | 2.14 | 24.5 | 51 / 38 | 32 / 0 / 6 | 24 |  | Mathfabric ft. Aoki Lapis - Nowhere [if] |
| 4.89 | 4.89 | chordstream | 142 | 145 | 13.0 | 2.23 | 25.5 | 75 / 49 | 51 / 4 / 1 | 26 |  | 天音/さ - 綺雪朧月 (EX) |
| 4.89 | 4.89 | chordstream | 175 | 110 | 13.4 | 1.92 | 27.0 | 36 / 22 | 31 / 8 / 0 | 32 | 99.08 | 暁美ほむら /差分 赤い人 - -if-扉のその向こう側へ[HARD] |
| 4.89 | 4.89 | chordstream | 144 | 129 | 14.1 | 2.26 | 27.0 | 86 / 48 | 60 / 1 / 0 | 42 |  | SOMON - -雪月花- [ZOI] |
| 4.89 | 5.19 | stream | 180 | 131 | 14.9 | 1.72 | 25.5 | 76 / 53 | 16 / 46 / 1 | 59 |  | void / Gt. HAKKYOU-KUN - Never Escape -Luna- |
| 4.90 | 5.60 | chordstream +tech | 222 | 116 | 14.3 | 1.92 | 27.5 | 65 / 43 | 35 / 12 / 5 | 44 | 99.15 | ROKINA on schwarzekugel - Fiore Tempesta [HARD] |
| 4.92 | 5.22 | stream | 170 | 127 | 16.1 | 1.90 | 28.5 | 72 / 34 | 20 / 38 / 17 | 65 | 98.79 | Sakamiya feat.A.Dokuga - Epic Bellum -universum- [BlackAnother] |
| 5.00 | 5.40 | jack | 173 | 77 | 18.1 | 3.01 | 27.0 | 74 / 51 | 12 / 12 / 51 | 29 |  | o.s.gate - リジットXXパラダイス -Hope- |
| 5.01 | 5.01 | chordstream | 145 | 143 | 11.5 | 1.75 | 27.0 | 45 / 24 | 23 / 13 / 0 | 31 |  | daph / 出前 - Silver Eater -Sharira- |
| 5.04 | 5.04 | chordstream | 175 | 132 | 13.3 | 2.10 | 27.0 | 52 / 27 | 22 / 4 / 16 | 30 |  | Arch/movie: Reku - fragile crystal [Amethyst] |
| 5.04 | 5.04 | chordstream | 296 | 103 | 18.8 | 2.03 | 26.0 | 89 / 45 | 64 / 17 / 3 | 88 |  | mommy - rough[7key,Another] |
| 5.05 | 5.05 | chordstream | 185 | 130 | 13.7 | 1.95 | 26.5 | 56 / 29 | 40 / 10 / 1 | 34 |  | Εσοπτρον/差分 赤い人 - Απομνημονευμαι[HARD] |
| 5.48 | 5.78 | stream +tech | 133 | 115 | 14.8 | 1.79 | 31.0 | 62 / 17 | 7 / 54 / 6 | 62 |  | paraneumann - Fungus Dance [INSANE] |

### sl3 (100 charts)

| SR | eSR | Type | BPM | Len s | nps | Chord | Peak | ≥16 / ≥19 % | CS / S / JK % | Thumb/min | Best / now | Chart |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4.05 | 4.35 | stream | 225 | 133 | 12.6 | 1.60 | 20.0 | 47 / 11 | 21 / 31 / 3 | 55 | 95.90 / **95.90** | 佐久丸(sak vs wumalutsufuri) - 宵桜回廊 [ANOTHER] |
| 4.26 | 4.26 | chordstream | 215 | 119 | 13.9 | 1.88 | 22.0 | 61 / 20 | 5 / 3 / 1 | 41 |  | Cosine - The Third Castle [ANOTHER] |
| 4.28 | 4.58 | stream +tech | 165 | 126 | 13.9 | 1.55 | 21.5 | 65 / 16 | 6 / 67 / 0 | 64 |  | LisicA - キユビック |
| 4.28 | 4.28 | chordstream | 152 | 142 | 12.7 | 1.99 | 22.5 | 47 / 24 | 25 / 19 / 1 | 54 |  | q/stol - Re/Im [ZOI] |
| 4.34 | 4.34 | chordstream | 188 | 125 | 14.4 | 1.84 | 21.5 | 73 / 21 | 34 / 29 / 7 | 55 |  | saaa - HARDCORE UNDERSTAND [ANOTHER] |
| 4.34 | 4.64 | stream | 155 | 111 | 13.5 | 1.79 | 22.0 | 67 / 39 | 28 / 31 / 0 | 55 |  | Nankumo - PASERI [7keys EX] |
| 4.38 | 4.38 | chordstream +tech | 121 | 120 | 15.3 | 2.10 | 23.5 | 84 / 45 | 44 / 37 / 0 | 61 |  | RearDawn / obj:980円の人 - Objection to the vortex [Max] |
| 4.41 | 4.71 | stream | 190 | 134 | 14.5 | 1.69 | 23.5 | 55 / 15 | 11 / 53 / 4 | 62 |  | YuuSaKi - 甘でラッシュ！ [W] |
| 4.41 | 4.41 | chordstream | 120 | 138 | 13.0 | 1.87 | 23.5 | 57 / 27 | 38 / 9 / 2 | 41 | 98.88 / **95.08** | ETIA. feat. Jenga - XVOTO [ZOI] |
| 4.42 | 5.12 | chordstream +tech | 115 | 141 | 12.7 | 2.13 | 22.5 | 43 / 8 | 36 / 19 / 0 | 32 |  | 譜蘭師須古・坐比栄流・feat.西川寅吉 - うきせいこう [ZOI] |
| 4.45 | 4.75 | stream | 271 | 125 | 13.7 | 1.66 | 23.5 | 65 / 43 | 10 / 35 / 6 | 36 |  | 立秋 feat.ちょこ /obj:赤い人 - プナイプナイせんそう[HARD] |
| 4.45 | 4.75 | stream | 160* | 117 | 14.3 | 1.86 | 22.0 | 63 / 16 | 28 / 49 / 3 | 66 |  | xixuezique - ophthalmomyiasis [SP HYPER] |
| 4.48 | 4.78 | stream +tech | 186 | 132 | 13.4 | 1.76 | 23.5 | 53 / 21 | 22 / 29 / 12 | 60 |  | 立秋 feat.ちょこ - 田中 [ANOTHER] |
| 4.48 | 4.78 | stream | 145 | 119 | 14.5 | 1.82 | 22.0 | 67 / 35 | 25 / 33 / 0 | 62 |  | KaKi - violet [SP K4K1NSANE] |
| 4.51 | 4.51 | chordstream | 149 | 120 | 15.2 | 1.92 | 23.0 | 64 / 27 | 43 / 19 / 1 | 50 |  | Music:庭師/BGA:SELDO/OBJ.sitoras - Cyclone-Joker 【M4X1MUM-DЯ1V3】 |
| 4.52 | 4.82 | stream | 190 | 141 | 14.0 | 1.77 | 22.5 | 57 / 25 | 19 / 27 / 4 | 58 | 97.54 | brz1128 / obj:Kennifh - Plumage |
| 4.53 | 4.83 | stream +tech | 290* | 124 | 12.1 | 1.57 | 23.0 | 57 / 26 | 21 / 28 / 0 | 49 | 95.61 | ああああ - わがまま×マニフェスト [EX] |
| 4.53 | 4.83 | stream | 210 | 136 | 13.6 | 1.64 | 24.5 | 57 / 33 | 8 / 24 / 2 | 50 |  | ZUN remixed by LeaF - Armageddon [Calamity] |
| 4.54 | 4.83 | stream | 200 | 111 | 14.0 | 1.75 | 23.5 | 69 / 30 | 12 / 41 / 4 | 52 |  | callasoiled - FUELBLOODS [SP ANOTHER] |
| 4.55 | 4.55 | chordstream +tech | 212 | 139 | 14.0 | 1.79 | 24.5 | 62 / 27 | 26 / 22 / 6 | 45 | 98.06 | uma vs. モリモリあつし - Re:End of a Dream [Anfang] |
| 4.56 | 4.86 | stream | 180 | 112 | 13.6 | 1.67 | 24.0 | 74 / 38 | 3 / 43 / 12 | 52 | 98.97 | wa. / deadblue238 - Lieselotte [REDUCTION] |
| 4.56 | 4.86 | stream | 159 | 120 | 12.6 | 1.55 | 25.5 | 56 / 24 | 11 / 34 / 0 | 51 | 99.09 | Lunatic Sounds / Yusi. - ZERODAY [INSANE] |
| 4.56 | 4.56 | chordstream | 134 | 118 | 14.8 | 1.93 | 24.0 | 74 / 51 | 49 / 4 / 0 | 44 | 99.15 | Kankitsu - Breeze [BITTER7] |
| 4.58 | 4.88 | stream | 160 | 121 | 12.3 | 1.57 | 25.5 | 42 / 16 | 18 / 34 / 0 | 38 |  | tarolabo / obj BUN×BUN - ◆ B a r o q u e ◆ －Reincarnation－ |
| 4.59 | 4.89 | stream +tech | 150 | 149 | 12.8 | 1.33 | 25.0 | 41 / 16 | 1 / 51 / 0 | 75 |  | Is-m - Anti Function -SP HYPER- |
| 4.60 | 4.60 | chordstream | 140 | 144 | 13.1 | 1.97 | 23.5 | 71 / 56 | 38 / 8 / 0 | 42 |  | U-hey　BGA:ユウノ - Take Me Away [SAETHER] |
| 4.61 | 5.31 | chordstream +tech | 256* | 114 | 12.9 | 1.84 | 23.5 | 60 / 34 | 20 / 19 / 0 | 35 |  | dawn-system - ただいま、Bar“BOOMY” [Cocktail] |
| 4.61 | 4.91 | stream +tech | 1 | 145 | 13.0 | 1.86 | 24.0 | 67 / 37 | 1 / 5 / 4 | 44 |  | 紅蓮月影 - Andro -Hope- |
| 4.63 | 4.63 | chordstream | 144 | 113 | 15.0 | 1.88 | 24.0 | 63 / 24 | 44 / 25 / 2 | 62 |  | noal - Demagogie [Hetzerei] |
| 4.64 | 4.64 | chordstream | 230 | 121 | 13.2 | 2.19 | 24.0 | 48 / 25 | 39 / 1 / 4 | 21 |  | しーけー - ラケシスと永遠の祈祷者 [Coeli] |
| 4.65 | 4.65 | chordstream | 102 | 160 | 11.6 | 2.36 | 22.5 | 61 / 34 | 56 / 0 / 0 | 24 |  | koorijake - Bluish mood [凍結] |
| 4.65 | 4.95 | stream | 134 | 149 | 13.4 | 1.69 | 25.5 | 41 / 13 | 17 / 34 / 0 | 46 |  | Grand Thaw / obj:夢瑠 - Flesvelka [yumether] |
| 4.66 | 5.36 | stream +tech | 152* | 135 | 12.5 | 1.31 | 26.0 | 50 / 26 | 0 / 52 / 0 | 66 |  | Widowmaker - Giselle [Leggiero] |
| 4.69 | 4.69 | chordstream | 100 | 137 | 15.8 | 2.60 | 24.0 | 81 / 43 | 59 / 0 / 10 | 28 |  | Sakamiya feat.toz - 空 [ZOI] |
| 4.70 | 5.00 | stream | 180 | 111 | 13.9 | 1.66 | 26.0 | 78 / 56 | 13 / 38 / 0 | 50 | 99.16 | Music : Lunatic Sounds / BGA : Photonskyto - DataErr0r [11001001010] |
| 4.71 | 4.71 | chordstream | 140 | 112 | 17.2 | 2.09 | 25.0 | 82 / 63 | 64 / 0 / 0 | 56 |  | qfeileadh / obj:monaka + C4 - スピカ [Elgafar] |
| 4.71 | 4.71 | chordstream | 156 | 121 | 13.4 | 1.76 | 24.0 | 76 / 56 | 28 / 22 / 1 | 51 |  | kas_0120 - ALife Contradiction |
| 4.72 | 5.02 | stream | 185 | 114 | 14.8 | 1.54 | 25.0 | 62 / 37 | 0 / 52 / 0 | 64 | 97.74 | chip - Iolite Quintz |
| 4.72 | 4.72 | chordstream | 174 | 103 | 16.9 | 2.04 | 23.5 | 81 / 38 | 47 / 20 / 8 | 55 | 98.76 | Micelle / obj:七海 - Al-raune -Hope?- |
| 4.72 | 4.72 | chordstream +tech | 160 | 129 | 15.0 | 1.84 | 25.0 | 81 / 40 | 33 / 21 / 12 | 56 |  | qfeileadh - シレノ [SP INSANE] |
| 4.74 | 4.74 | chordstream | 142* | 152 | 14.2 | 1.99 | 24.5 | 74 / 64 | 49 / 0 / 0 | 48 |  | 9RAN - 鍵 [ZOI] |
| 4.75 | 5.04 | stream | 192 | 139 | 12.6 | 1.78 | 24.0 | 54 / 31 | 16 / 18 / 4 | 50 |  | eicateve - R.I.P. [W] (fix) |
| 4.75 | 4.75 | chordstream | 190 | 121 | 16.4 | 1.99 | 26.0 | 69 / 52 | 38 / 26 / 0 | 64 | 99.05 | Reku Mochizuki / obj : C4 vs selene. - Phynalvent [offensive] |
| 4.76 | 4.76 | chordstream | 165 | 116 | 16.3 | 2.36 | 25.5 | 66 / 29 | 66 / 2 / 11 | 47 |  | Kitty - ネコにまつわるエキストラ [ZOI] |
| 4.76 | 5.06 | stream | 178 | 114 | 15.5 | 1.75 | 24.0 | 56 / 32 | 15 / 41 / 9 | 63 | 98.90 / **95.37** | nmk feat.橘花音 / obj:十六夜 - Electric Emotion [YoitherEASY] |
| 4.77 | 4.77 | chordstream | 130* | 110 | 12.8 | 2.11 | 25.0 | 63 / 60 | 38 / 0 / 0 | 22 |  | LhoU / obj.siokaze vs 0samil0 - Renaissance [Revolution] |
| 4.78 | 4.78 | chordstream | 294 | 108 | 17.9 | 1.93 | 24.0 | 87 / 58 | 50 / 30 / 2 | 59 | 99.10 | mommy - Shamshir -rough Pt.2-[7key,Another] |
| 4.79 | 4.79 | chordstream +tech | 186 | 145 | 14.2 | 1.95 | 24.5 | 64 / 46 | 4 / 2 / 1 | 38 | 99.15 | 志熊けい - clockworkforest [ANOTHER] |
| 4.80 | 4.80 | chordstream | 140 | 112 | 13.7 | 2.05 | 25.0 | 66 / 47 | 23 / 8 / 9 | 39 | 96.73 | qfeileadh - スピカ -In your heart- |
| 4.80 | 4.80 | chordstream | 172 | 142 | 13.5 | 2.54 | 24.5 | 62 / 28 | 29 / 3 / 21 | 25 |  | polycube × 鑓田(alpha complex) - Agito [ENT+] |
| 4.81 | 5.11 | stream | 146* | 145 | 14.2 | 1.84 | 24.5 | 56 / 37 | 23 / 26 / 1 | 38 |  | Team:SASAKURATION obj:C4 - エピトゥリカの祀[c-663] |
| 4.81 | 5.11 | stream | 164 | 105 | 15.6 | 1.85 | 27.0 | 59 / 29 | 16 / 36 / 14 | 61 |  | 38k / obj:NASA - 虫 [Insecta] |
| 4.83 | 4.83 | chordstream | 165 | 128 | 14.4 | 2.04 | 25.5 | 71 / 53 | 48 / 6 / 1 | 30 |  | -45 - The ArcticLight |
| 4.83 | 5.13 | stream | 180 | 115 | 14.0 | 1.56 | 26.5 | 71 / 63 | 0 / 49 / 1 | 65 |  | NIKITA - Believe the Future -ANOTHER- |
| 4.83 | 4.83 | chordstream | 126 | 124 | 14.4 | 2.51 | 25.0 | 77 / 60 | 35 / 0 / 15 | 27 | 98.08 | 円湯(Maroyu) - Digital Signage [W] |
| 4.85 | 4.85 | chordstream +tech | 134* | 144 | 10.9 | 2.11 | 25.0 | 54 / 32 | 28 / 1 / 5 | 17 | 99.09 | Ym1024 feat. lamie* - strawberry happiness [UnHappiness] |
| 4.85 | 5.15 | stream | 162 | 134 | 14.4 | 1.40 | 27.0 | 53 / 17 | 1 / 65 / 1 | 69 | 97.75 | HARD RENAISSAMBA MASTER 佐藤 -SATOH- / obj:sagoo - ハードルネッサンバ [sagANOTHER] |
| 4.87 | 4.87 | chordstream | 138 | 153 | 16.6 | 2.32 | 26.0 | 73 / 54 | 67 / 0 / 4 | 28 | 98.85 / **95.73** | Kuwagata - Colour My Sky [Cartelet] |
| 4.88 | 4.88 | chordstream | 200 | 123 | 17.2 | 2.09 | 27.5 | 72 / 43 | 48 / 27 / 9 | 48 | 99.39 | ねこみみ魔法使い - ★LittlE HearTs★ [ZOI] |
| 4.88 | 5.18 | stream | 188 | 119 | 14.9 | 1.56 | 26.5 | 75 / 49 | 8 / 54 / 0 | 77 |  | flicknote - ４２２ [Mild] |
| 4.88 | 4.88 | chordstream | 175 | 113 | 16.6 | 2.06 | 24.0 | 64 / 34 | 49 / 13 / 9 | 46 | 98.92 | uma feat. ましろ - Love☆Spellcard [ZOI] |
| 4.88 | 4.88 | chordstream | 142 | 119 | 17.0 | 2.00 | 26.0 | 73 / 53 | 61 / 16 / 0 | 58 | 98.40 | mommy / obj:nono22 - Precious!!! [ANOTHER+] |
| 4.89 | 5.19 | stream | 180 | 107 | 14.1 | 1.74 | 26.5 | 74 / 53 | 16 / 37 / 0 | 57 | 97.04 | GRASSEZ - GLITCH SWITCH [SP INSANE] |
| 4.90 | 5.20 | stream | 155 | 117 | 15.7 | 1.84 | 27.0 | 73 / 42 | 22 / 48 / 1 | 59 |  | おみー - 白き星姫-Принцесса белая звезда-[Another] |
| 4.91 | 4.91 | chordstream | 135 | 171 | 13.5 | 2.14 | 27.5 | 65 / 37 | 40 / 9 / 2 | 28 |  | Xacla a.k.a. fen / iimode-do / obj: pw - deep blue sunrise (pw-Another+) |
| 4.91 | 4.91 | chordstream | 150 | 134 | 12.5 | 1.93 | 27.0 | 75 / 73 | 36 / 6 / 0 | 47 | 98.40 | 44teru-k remixed wa. / 差分 赤い人 - 異説彼岸花 第一 -原初のアマリリス-[HARD] |
| 4.92 | 4.92 | chordstream | 193 | 129 | 14.1 | 1.95 | 25.5 | 75 / 46 | 33 / 18 / 1 | 49 |  | HyuN - Disorder [7K Anotherl] -ANOTHER- |
| 4.92 | 5.22 | stream | 145 | 106 | 14.1 | 1.89 | 26.5 | 75 / 37 | 29 / 30 / 0 | 44 |  | itaojirou / obj.OXYGEN - Chinese Tea -Re:O2ther- |
| 4.92 | 4.92 | chordstream | 134 | 128 | 14.6 | 2.21 | 23.5 | 78 / 28 | 52 / 7 / 10 | 39 |  | 哀愁マニア - the lost dedicated (extra) |
| 4.92 | 5.22 | stream | 150 | 147 | 12.6 | 1.84 | 27.0 | 74 / 57 | 24 / 28 / 0 | 36 |  | ETIA. - Scaffold -Execution- |
| 4.93 | 5.33 | jack | 122 | 142 | 15.4 | 2.65 | 26.0 | 66 / 58 | 20 / 0 / 26 | 26 | 99.21 | stereoberry/zero img teritory/obj:shion - ametsuchi[SP EXTRA] |
| 4.94 | 5.24 | stream | 170 | 135 | 18.3 | 1.70 | 25.0 | 88 / 74 | 5 / 74 / 0 | 71 |  | LV.4/obj.poly - Angel dust [FEATHER] |
| 4.95 | 4.95 | chordstream | 122 | 114 | 14.2 | 2.28 | 27.5 | 73 / 67 | 33 / 0 / 16 | 29 | 97.46 | Y.W / A - あきいろ アルバム [秋] |
| 4.95 | 4.95 | chordstream | 155 | 112 | 16.1 | 2.06 | 26.5 | 74 / 61 | 47 / 4 / 5 | 47 | 98.93 | Kuwagata / note:Michael - シグナルほっぴんぐ [⌒c(∪・x・)] |
| 5.00 | 5.00 | chordstream | 155 | 108 | 17.3 | 2.56 | 26.5 | 87 / 67 | 66 / 3 / 2 | 39 | 98.93 | Sakamiya feat.一花 - マツユキソウ [ZOI] |
| 5.02 | 5.02 | chordstream | 155 | 99 | 15.7 | 1.94 | 26.5 | 80 / 66 | 37 / 22 / 0 | 54 | 98.17 | 削除 / 140 / obj:SUKIMA - Laplace |
| 5.02 | 5.02 | chordstream | 160* | 100 | 15.2 | 1.91 | 24.5 | 69 / 50 | 38 / 20 / 0 | 46 |  | Darkist / obj:いい靴 - Blood Castle -Ether- |
| 5.03 | 5.03 | chordstream +tech | 141 | 99 | 15.0 | 2.01 | 26.0 | 78 / 53 | 49 / 7 / 2 | 33 | 98.97 | paraoka - summerghost -dawn- |
| 5.03 | 5.03 | chordstream | 125 | 121 | 16.7 | 2.43 | 26.5 | 81 / 70 | 59 / 0 / 0 | 31 | 99.27 | あまつち探検隊 - プラネット -Nebula- |
| 5.03 | 5.33 | stream | 210 | 157 | 13.4 | 1.80 | 28.0 | 65 / 38 | 21 / 25 / 4 | 42 | 97.86 | otoshi.b × みゅい & tolz × はしたかさん & mute - 玉響サーチライト [SP ANOTHER+] |
| 5.05 | 5.05 | chordstream | 132 | 124 | 16.1 | 2.25 | 25.5 | 71 / 48 | 59 / 0 / 0 | 42 | 99.07 | void - Twilight Observer [Another+] |
| 5.05 | 5.05 | chordstream | 166* | 130 | 14.0 | 1.93 | 28.0 | 58 / 38 | 32 / 15 / 1 | 44 | 99.19 | Ino(chronoize) × みずたま - fly*high*five [ZOI] |
| 5.05 | 5.05 | chordstream | 140 | 137 | 14.1 | 1.94 | 27.5 | 68 / 48 | 33 / 6 / 0 | 51 | 98.30 | polysha - Castor(BMS edit) [QuintetStar] |
| 5.05 | 5.05 | chordstream | 150 | 130 | 14.8 | 2.19 | 29.0 | 74 / 53 | 33 / 8 / 10 | 48 |  | siqlo - Me & U [Q] |
| 5.07 | 5.07 | chordstream +tech | 150 | 142 | 13.3 | 2.02 | 28.0 | 61 / 46 | 27 / 7 / 8 | 23 |  | EmoCo. × NO/SER - MAGENTA POTION [INSANE] |
| 5.09 | 5.39 | stream | 160 | 123 | 15.4 | 1.54 | 27.0 | 56 / 33 | 13 / 39 / 5 | 60 |  | HOUJIROU a.k.a 2000Notes党首 - H∀TE [ANOTHER 2000Notes] |
| 5.09 | 5.09 | chordstream | 180 | 136 | 14.4 | 1.77 | 31.5 | 63 / 48 | 26 / 21 / 0 | 53 |  | 佐久間まゆ / 星輝子 / 制限 - 恋愛シンドローム |
| 5.09 | 5.49 | jack | 184 | 152 | 10.9 | 2.60 | 28.0 | 77 / 57 | 12 / 2 / 31 | 18 | 98.98 | eicateve / obj:Restia - Luca [ABNORMAL] |
| 5.10 | 5.40 | stream | 176 | 141 | 11.8 | 1.75 | 25.0 | 64 / 38 | 13 / 19 / 4 | 47 |  | RicoLys - Verktix [SP INSANE] |
| 5.12 | 5.12 | chordstream | 146* | 107 | 14.3 | 1.93 | 31.0 | 72 / 26 | 46 / 12 / 0 | 46 |  | MILK / obj:京都306 - RAY -diffuse- |
| 5.14 | 5.54 | jack | 150 | 102 | 14.1 | 2.69 | 29.5 | 65 / 49 | 6 / 0 / 39 | 36 |  | RiraN / obj.7zs - Unshakable [Spiral Horn] |
| 5.16 | 5.16 | chordstream | 210 | 110 | 18.2 | 1.99 | 29.5 | 81 / 63 | 42 / 23 / 0 | 80 |  | Reku Mochizuki / obj : C4 vs selene. - Phynalvent [offensive] |
| 5.16 | 5.16 | chordstream | 170 | 126 | 17.1 | 2.25 | 28.5 | 76 / 36 | 63 / 1 / 7 | 64 |  | b-UMB feat.橘花音 - Call Me Murasa [Lunatic] |
| 5.17 | 5.17 | chordstream | 138 | 139 | 14.7 | 2.21 | 27.0 | 69 / 64 | 44 / 1 / 0 | 29 | 98.73 | @gra_pha - Aquahighway[INSANE] |
| 5.17 | 5.17 | chordstream | 138* | 151 | 13.0 | 1.97 | 28.5 | 73 / 51 | 31 / 1 / 0 | 32 |  | shimizushi - To the restored sunflower garden [White Another] |
| 5.20 | 5.60 | jack | 174 | 148 | 12.1 | 2.43 | 25.5 | 67 / 49 | 15 / 0 / 25 | 17 |  | Nardis - LOSTAIR -SA- |
| 5.22 | 5.22 | chordstream | 130* | 87 | 16.8 | 2.49 | 27.5 | 61 / 57 | 39 / 2 / 0 | 47 |  | Yu^ta feat. みずにんじん / obj:Azel - Kiss me, please.[東京] |
| 5.23 | 5.23 | chordstream | 198 | 142 | 14.6 | 1.87 | 27.5 | 67 / 50 | 25 / 19 / 0 | 46 | 96.82 | Nota / obj:Kennifh - Ice Festival |
| 5.29 | 5.59 | stream | 176 | 98 | 17.5 | 1.88 | 28.0 | 79 / 63 | 12 / 54 / 5 | 53 |  | Yu^ta feat. みずにんじん / obj:Cure p7 - Fly up to : the Sky [Insane] |
| 5.46 | 5.76 | stream | 231 | 104 | 12.1 | 1.63 | 37.0 | 52 / 32 | 15 / 30 / 3 | 32 |  | うまるつふり - 天海原～あまみはら～[水平線] |

### sl4 (104 charts)

| SR | eSR | Type | BPM | Len s | nps | Chord | Peak | ≥16 / ≥19 % | CS / S / JK % | Thumb/min | Best / now | Chart |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4.36 | 5.06 | chordstream +tech | 122 | 110 | 13.7 | 2.17 | 23.5 | 76 / 30 | 47 / 5 / 10 | 28 | 97.73 | Tima - Kanon's Fantasia -Flower Forest- [ver.翠] |
| 4.47 | 4.47 | chordstream | 136 | 136 | 12.9 | 1.89 | 24.5 | 71 / 39 | 27 / 12 / 17 | 50 |  | TrioStaR x Lilyca* x Mentalstock - Floating Garden [Hortulani] |
| 4.54 | 4.54 | chordstream | 192 | 122 | 12.5 | 2.02 | 22.0 | 69 / 27 | 42 / 9 / 1 | 25 |  | 黒皇帝 - Astar [ANOTHER+] |
| 4.55 | 5.25 | stream +tech | 134 | 147 | 14.8 | 1.70 | 23.5 | 79 / 50 | 14 / 54 / 0 | 84 |  | q/stol - Immigrants From Fantasy [Penguins' Party] |
| 4.62 | 4.92 | stream | 161 | 131 | 15.9 | 1.77 | 25.5 | 75 / 45 | 19 / 44 / 0 | 55 | 98.95 | おみー - 雪月風花 ～Silver Moon [SP Another] |
| 4.65 | 4.65 | chordstream | 145 | 111 | 16.1 | 1.94 | 23.5 | 61 / 45 | 51 / 14 / 0 | 51 |  | HOUJIROU/obj_jakko - Soul of Deep-sea Fish[queER7] |
| 4.69 | 4.99 | stream +tech | 90 | 146 | 12.2 | 1.45 | 25.5 | 62 / 51 | 0 / 43 / 0 | 64 |  | 削除 - Altale [the story] |
| 4.70 | 4.70 | chordstream | 144 | 133 | 16.4 | 1.89 | 24.5 | 67 / 23 | 40 / 33 / 1 | 70 |  | Y.W - Ruined field -ZERO- |
| 4.72 | 4.72 | chordstream | 150 | 125 | 14.9 | 1.89 | 27.0 | 74 / 59 | 31 / 16 / 10 | 57 | 98.57 | あとぅす feat.つゆり花鈴 - FIRST PROMIZE[INSANE] |
| 4.73 | 4.73 | chordstream | 151 | 118 | 14.1 | 1.74 | 26.0 | 68 / 42 | 31 / 19 / 0 | 54 | 99.18 | わかどり - NightTheater [Thriller] |
| 4.74 | 4.74 | chordstream | 156 | 106 | 17.5 | 2.08 | 24.5 | 87 / 69 | 59 / 15 / 0 | 30 |  | かゆき/obj.sitoras - 黒い絵 (MAS-B) |
| 4.75 | 4.75 | chordstream | 180 | 112 | 15.4 | 1.96 | 25.5 | 70 / 42 | 32 / 24 / 1 | 40 | 99.27 | Nizikawa - Maxi [Ephedrine] |
| 4.75 | 4.75 | chordstream +tech | 144 | 160 | 16.1 | 1.93 | 24.0 | 80 / 66 | 36 / 29 / 3 | 60 | 98.20 | MIDI:mozell BMS:Geek - バンバード ～Piano Version～ [sunny] |
| 4.77 | 5.07 | stream +tech | 127 | 142 | 12.9 | 1.60 | 25.0 | 46 / 22 | 21 / 23 / 4 | 50 |  | unknown "β" - Barely Barely |
| 4.78 | 4.78 | chordstream | 200 | 160 | 12.7 | 1.95 | 24.5 | 53 / 36 | 21 / 10 / 8 | 26 |  | Columba (Daily vs Roon_kun) - 赤 (原曲: 天衣無縫) [W] |
| 4.79 | 5.09 | stream | 274 | 138 | 14.3 | 1.69 | 24.0 | 64 / 32 | 19 / 42 / 7 | 58 |  | sound piercer feat.Ritsu - 愛と煩悩と輪廻と常識の極彩世界 [SP ANOTHER] |
| 4.80 | 4.80 | chordstream | 190 | 124 | 15.7 | 1.98 | 25.0 | 75 / 67 | 44 / 11 / 1 | 49 |  | ETIA./obj_jakko - Knock It Off [ANOTHER+] |
| 4.80 | 4.80 | chordstream | 184 | 138 | 11.9 | 1.81 | 25.5 | 71 / 55 | 22 / 14 / 6 | 38 |  | Venstant - Arioso Killer [Bloody] |
| 4.81 | 4.81 | chordstream | 200 | 137 | 14.8 | 1.94 | 25.5 | 79 / 49 | 32 / 21 / 5 | 45 | 98.97 | QH. - SpringField [spring's arrival] |
| 4.82 | 5.12 | stream | 155 | 131 | 14.9 | 1.76 | 26.5 | 72 / 58 | 13 / 44 / 0 | 52 | 97.84 | xelloscope / obj:Monsta - Apollo [Monsther] |
| 4.82 | 5.12 | stream | 208 | 166 | 17.8 | 1.88 | 24.0 | 79 / 67 | 21 / 38 / 0 | 50 |  | SP-# - tinnitus -7 another- |
| 4.82 | 5.12 | stream | 172 | 141 | 13.6 | 1.12 | 27.5 | 75 / 24 | 2 / 61 / 0 | 116 |  | plastic feat.サキト / C4 - ひつぎとふたご [7KEY/A2] |
| 4.83 | 5.53 | chordstream +tech | 126 | 145 | 12.1 | 2.17 | 25.0 | 51 / 33 | 36 / 0 / 0 | 35 |  | GNMD / mov: litmus* - Pusha Plucka!! -SWAGGER- |
| 4.83 | 4.83 | chordstream | 133* | 122 | 16.6 | 2.18 | 25.0 | 82 / 53 | 77 / 0 / 0 | 42 | 97.47 | Junk - Life is PIANO [Rea'ju] |
| 4.83 | 5.13 | stream | 192 | 130 | 15.4 | 1.59 | 26.0 | 73 / 51 | 3 / 52 / 1 | 63 |  | LunaticSounds / ShiginoEicar - Drop Down [SP Insane] |
| 4.86 | 5.16 | stream | 179 | 111 | 17.8 | 1.81 | 25.0 | 78 / 35 | 15 / 65 / 2 | 87 | 96.64 | 69 de 74 - Holy Wind[ULTIMATE] |
| 4.87 | 5.57 | chordstream +tech | 120 | 106 | 16.4 | 2.31 | 26.5 | 80 / 50 | 63 / 2 / 7 | 43 |  | tcheb / ドーナツシネマ / obj:ks382 - Mr. BLACKRUM [SP RUNOTHER -Cuba Libre-] |
| 4.87 | 5.17 | stream | 230 | 145 | 14.8 | 1.70 | 25.5 | 68 / 43 | 17 / 28 / 3 | 54 | 97.71 | MisomyL - Amnehilesie[AbNormal] |
| 4.87 | 5.17 | stream | 255 | 102 | 14.8 | 1.72 | 25.5 | 71 / 44 | 12 / 38 / 3 | 69 |  | keyc - Forceful Beat [B] |
| 4.89 | 4.89 | chordstream | 146 | 131 | 12.8 | 1.87 | 24.5 | 62 / 47 | 37 / 12 / 0 | 39 | 92.27 / **92.27** | Hayata# - Blazing Blizzard -Frostbite- |
| 4.89 | 4.89 | chordstream | 112 | 156 | 13.3 | 2.15 | 25.5 | 65 / 39 | 43 / 1 / 1 | 27 |  | Frums - Wavetapper [Normality.] |
| 4.89 | 4.89 | chordstream +tech | 178 | 128 | 13.1 | 2.49 | 24.0 | 45 / 13 | 34 / 12 / 11 | 18 |  | アクジ / obj:morio - BAD NEWS [Another] |
| 4.90 | 5.60 | stream +tech | 148 | 130 | 16.8 | 1.79 | 23.5 | 71 / 41 | 30 / 42 / 0 | 72 | 98.77 | ゆんゆん - MANHATTAN  [SP BLACK ANOTHER] |
| 4.90 | 4.90 | chordstream | 144 | 117 | 17.5 | 2.05 | 25.5 | 82 / 66 | 44 / 26 / 0 | 60 | 98.28 | + / movie:sgvc - Busy Factory [Append] |
| 4.90 | 4.90 | chordstream | 161 | 149 | 15.7 | 2.10 | 25.0 | 78 / 62 | 51 / 2 / 1 | 41 |  | おみー - White Phoenix -白き翼- |
| 4.91 | 5.21 | stream +tech | 170 | 162 | 11.1 | 1.13 | 27.0 | 43 / 34 | 0 / 27 / 0 | 66 |  | ルゼ ☆ えみゅう。 ☆ 石王マサト, obj.SeunghoLee - 運命論 ~notte stellata~ |
| 4.91 | 4.91 | chordstream +tech | 96* | 136 | 10.4 | 1.68 | 25.0 | 72 / 50 | 19 / 17 / 3 | 36 |  | ぜらにも×bj.HaLo×小宮真央×LUKASH - Littlegirl Complex -Hope- |
| 4.91 | 5.21 | stream | 158 | 155 | 15.5 | 1.79 | 25.0 | 72 / 37 | 26 / 34 / 0 | 66 |  | Sound piercer feat.ΣX - 新 漢江水打令 (The New Han River Anthem) [SP LEGGENDARIA] |
| 4.92 | 5.22 | stream | 180 | 128 | 16.3 | 1.85 | 26.5 | 71 / 51 | 18 / 26 / 5 | 70 | 98.09 | ねこみりん + nora2r feat. 小宮真央 - 人里に下ったアタイがいつの間にか社畜になっていた件[HARD] |
| 4.92 | 5.22 | stream +tech | 167* | 137 | 15.9 | 1.73 | 26.0 | 72 / 50 | 23 / 35 / 1 | 69 |  | orangentle / deadblue238 / Note:薄杏 - HAELEQUIN [EX] |
| 4.93 | 4.93 | chordstream | 180 | 135 | 16.4 | 2.03 | 26.0 | 80 / 63 | 48 / 13 / 3 | 45 | 99.02 | Padla/obj K-SPIN - Hecatoncheir |
| 4.93 | 4.93 | chordstream | 155 | 140 | 13.4 | 1.76 | 25.5 | 80 / 75 | 27 / 25 / 0 | 52 | 98.43 | DJ Aye^2 - Spherescense [Nemesis] |
| 4.95 | 5.25 | stream | 198 | 130 | 15.8 | 1.74 | 27.5 | 69 / 49 | 30 / 36 / 0 | 59 | 98.34 | Ym1024 feat. lamie* - sweet pop [7key EX] |
| 4.95 | 4.95 | chordstream | 142 | 203 | 12.2 | 1.85 | 25.0 | 62 / 49 | 34 / 2 / 1 | 42 |  | 2X / obj:bw3 - TEN [Ryether] |
| 4.96 | 5.26 | stream | 160 | 108 | 16.2 | 1.57 | 28.0 | 79 / 61 | 20 / 40 / 0 | 69 | 97.45 | Sound piercer - DistortedIntelligence [AntiArea] |
| 4.96 | 5.66 | stream +tech | 118* | 134 | 14.8 | 1.58 | 25.5 | 78 / 55 | 0 / 65 / 0 | 64 |  | chocolate max/さ-flm - ＊CinnamoN＊ |
| 4.97 | 4.97 | chordstream | 111 | 114 | 13.0 | 1.81 | 28.0 | 79 / 53 | 28 / 23 / 0 | 44 | 97.53 | Lubinn / obj.siokaze - 夜明けの少女たち [Delay] |
| 4.97 | 4.97 | chordstream +tech | 190 | 137 | 13.7 | 1.85 | 25.5 | 73 / 52 | 4 / 3 / 1 | 42 | 97.83 | MALVA. vs. Venstant - Spiritoso Killer[SP INSANE] |
| 5.00 | 5.30 | stream | 190 | 104 | 13.9 | 1.81 | 25.0 | 59 / 37 | 15 / 20 / 9 | 35 | 96.56 | 8284 vs wa. - Adularescence[ANOTHER] |
| 5.01 | 5.31 | stream | 175 | 107 | 13.8 | 1.49 | 28.5 | 52 / 32 | 11 / 37 / 0 | 63 |  | Nizikawa feat. nayuta - Babel [Infinity Sky] |
| 5.02 | 5.32 | stream | 170 | 135 | 12.9 | 2.00 | 27.5 | 62 / 39 | 6 / 30 / 8 | 33 | 98.74 | mossari / obj:NASA - Coda [★] |
| 5.03 | 5.03 | chordstream | 196 | 118 | 15.6 | 1.91 | 28.5 | 75 / 52 | 33 / 20 / 2 | 52 | 98.63 | Alicia* obj:kinoko - アイーシャの剣-Forcing breakthrough-[KINOTHER] |
| 5.03 | 5.03 | chordstream | 165 | 128 | 19.2 | 2.28 | 27.5 | 96 / 94 | 78 / 3 / 0 | 54 | 99.18 | Rethisly - Amethyst Moon -Pure White Crystal- |
| 5.03 | 5.33 | stream | 175 | 159 | 12.3 | 1.65 | 27.0 | 59 / 46 | 11 / 23 / 1 | 32 |  | Nakaiankow / obj:NASA - First Super-Skullcat [cat's walk] |
| 5.04 | 5.04 | chordstream | 247 | 141 | 13.2 | 2.09 | 27.0 | 80 / 72 | 33 / 9 / 6 | 27 | 97.30 | くるぶっこちゃん - AIWS [ZOI] |
| 5.05 | 5.05 | chordstream | 172 | 102 | 15.5 | 2.83 | 25.0 | 77 / 41 | 45 / 0 / 27 | 11 |  | 大臣 - The Fate of The Fairies |
| 5.06 | 5.06 | chordstream | 167 | 109 | 18.9 | 1.84 | 27.5 | 93 / 83 | 68 / 15 / 0 | 67 |  | L-Mys / selene. - Lucifuge Rofocale (twilight) |
| 5.07 | 5.07 | chordstream | 171 | 134 | 13.5 | 2.25 | 26.5 | 74 / 40 | 28 / 5 / 1 | 54 |  | Puella - your wind, my blind [ZOI] |
| 5.07 | 5.07 | chordstream | 178 | 132 | 15.5 | 1.94 | 25.5 | 78 / 55 | 37 / 12 / 1 | 56 |  | Lime / 制限 - Aurora |
| 5.08 | 5.38 | stream | 242 | 125 | 17.1 | 1.64 | 28.0 | 86 / 56 | 10 / 45 / 8 | 87 | 98.36 | psi - EVERLASTING HAPPiNESS↑ [ZOI] |
| 5.08 | 5.08 | chordstream | 167 | 132 | 15.6 | 2.21 | 27.0 | 76 / 46 | 40 / 7 / 7 | 49 |  | Cosine - Is This Your Memory? [ZOI] |
| 5.08 | 5.08 | chordstream | 175 | 110 | 14.8 | 2.17 | 26.0 | 67 / 51 | 43 / 0 / 0 | 42 | 99.26 | idzuchi takl feat. TEA - 明空リュウセイグン [Daybreak] |
| 5.08 | 5.08 | chordstream | 150 | 140 | 16.9 | 1.93 | 26.0 | 79 / 66 | 39 / 18 / 2 | 54 | 98.78 | HOLY SAMBA MASTER 佐藤 -SATOH- - ホーリーサンバランド [White Another] |
| 5.08 | 5.08 | chordstream | 150 | 128 | 16.2 | 2.13 | 28.0 | 81 / 77 | 50 / 2 / 7 | 37 |  | NS-Factory × deadblue238 × hi-low / obj:AMERIA - Infinite Galaxy [SP AMETHER] |
| 5.08 | 5.08 | chordstream | 205 | 118 | 16.0 | 1.99 | 28.0 | 71 / 25 | 45 / 18 / 9 | 52 | 98.66 | Freezer feat. 妃苺 - 温泉大作戦 [ZOI] |
| 5.09 | 5.09 | chordstream | 175 | 110 | 16.5 | 2.17 | 26.5 | 71 / 55 | 45 / 11 / 9 | 57 |  | Freezer feat. 妃苺 - Berry Go!! [sweet] |
| 5.09 | 5.09 | chordstream +tech | 122 | 126 | 15.5 | 1.84 | 27.5 | 71 / 63 | 39 / 15 / 2 | 42 |  | suki - ファンファーレ [INSANE] |
| 5.10 | 5.10 | chordstream | 148 | 117 | 17.7 | 1.99 | 25.5 | 86 / 84 | 62 / 3 / 0 | 68 |  | Est / air　obj:EMERALD - Angelic Snow -吹雪- |
| 5.11 | 5.11 | chordstream | 162* | 132 | 15.0 | 1.88 | 25.5 | 81 / 59 | 32 / 24 / 1 | 56 |  | xenothium remixed by gmtn. - 幸なる旋律 -the solitary melody- [F] |
| 5.11 | 5.11 | chordstream | 150 | 127 | 15.9 | 2.03 | 28.0 | 79 / 61 | 49 / 12 / 4 | 71 |  | Silentroom × mommy × Nate - Implexrough [ZOI] |
| 5.11 | 5.11 | chordstream | 168 | 107 | 16.6 | 2.01 | 27.0 | 86 / 80 | 29 / 27 / 4 | 53 | 98.55 | otokaz/obj:夢瑠 - 聖戦ものがたり[yumether] |
| 5.11 | 5.41 | stream | 175 | 145 | 15.6 | 1.90 | 28.5 | 64 / 37 | 28 / 31 / 2 | 56 |  | ginkiha / obj : Lampades - EOS [女神] |
| 5.12 | 5.12 | chordstream +tech | 155 | 143 | 15.7 | 2.65 | 26.5 | 73 / 60 | 32 / 2 / 11 | 26 | 98.16 | nekomimi_STRaw / obj:七海 - わるいコ -希望- |
| 5.12 | 5.42 | stream | 192* | 133 | 14.1 | 1.80 | 26.0 | 77 / 65 | 13 / 36 / 4 | 53 |  | Mastermind(xi+nora2r) - Dreadnought [Bravery] |
| 5.13 | 5.13 | chordstream | 160 | 110 | 18.4 | 2.09 | 28.0 | 91 / 73 | 69 / 7 / 1 | 51 | 98.36 | Sakamiya feat.一花 - Impulse of destruction [AbNormal] |
| 5.13 | 5.43 | stream | 90 | 144 | 13.7 | 1.77 | 30.0 | 82 / 67 | 18 / 32 / 0 | 64 |  | 削除 feat. Nikki Simmons / obj:七海千秋 - Destr0yer -Hope- |
| 5.14 | 5.14 | chordstream | 130 | 133 | 13.5 | 2.01 | 26.0 | 62 / 55 | 31 / 3 / 1 | 28 | 98.85 | puru / kkkfff2 / obj:秘密 - Toki [Hrs] |
| 5.14 | 5.44 | stream | 190 | 123 | 13.2 | 1.71 | 28.5 | 69 / 54 | 10 / 30 / 4 | 52 |  | sak respect for Arata Iiyoshi - Reason of being [ZOI] |
| 5.16 | 5.16 | chordstream | 159 | 102 | 16.6 | 1.95 | 26.5 | 84 / 65 | 49 / 17 / 0 | 47 |  | Blue-J - FULL COMBO Pt.2 [FULL COMBO] |
| 5.17 | 5.17 | chordstream | 154 | 102 | 15.0 | 1.96 | 27.5 | 65 / 43 | 45 / 1 / 0 | 52 | 98.73 | ピクニカル男かゆき - ピクニックガール [Dead] |
| 5.17 | 5.17 | chordstream | 175 | 135 | 13.8 | 2.19 | 25.5 | 57 / 39 | 24 / 4 / 15 | 29 | 97.52 | Nardis - Cosmo Memory [sLunatic] |
| 5.18 | 5.18 | chordstream | 190* | 130 | 15.0 | 1.85 | 27.0 | 60 / 42 | 29 / 20 / 0 | 51 |  | 梅干茶漬け - Panic! Pop'n! Picnic! [abysmal weather] |
| 5.21 | 5.21 | chordstream | 144 | 133 | 16.9 | 2.05 | 27.0 | 86 / 81 | 67 / 0 / 0 | 70 | 99.20 | Yu^ta - Now in the Castle Age [Tower Rush] |
| 5.24 | 5.24 | chordstream | 191 | 120 | 15.8 | 1.91 | 27.0 | 74 / 53 | 34 / 21 / 0 | 56 |  | Feryquitous / obj：mad2ki - Dstorv [Another+] |
| 5.25 | 5.25 | chordstream | 155 | 124 | 16.8 | 2.16 | 28.5 | 68 / 50 | 50 / 1 / 0 | 43 |  | Iriss-Frantzz / obj:みっと - Turndup[Refrain] |
| 5.26 | 5.26 | chordstream | 154 | 124 | 17.3 | 2.16 | 30.0 | 84 / 81 | 58 / 2 / 0 | 44 |  | くっちー/さ - 小さなてのひら (Join Handz Remix) [SABOTHER] |
| 5.26 | 5.26 | chordstream | 150 | 147 | 14.8 | 1.76 | 28.0 | 74 / 61 | 24 / 19 / 1 | 66 |  | TKR - oo i s oo - Perfection - [IDENTITY] |
| 5.27 | 5.27 | chordstream | 163 | 144 | 14.9 | 1.91 | 29.0 | 72 / 45 | 41 / 18 / 0 | 52 |  | utubo - deg w∧v chu doc [W] |
| 5.28 | 5.28 | chordstream | 175 | 121 | 20.3 | 2.28 | 27.5 | 97 / 94 | 82 / 0 / 0 | 57 |  | Rethisly - Amethyst Moon -Pure White Crystal- |
| 5.29 | 5.29 | chordstream | 173* | 143 | 16.0 | 1.88 | 27.5 | 70 / 57 | 25 / 24 / 1 | 47 | 98.38 / **90.68** | Black Lotus - suffruti [ZOI] |
| 5.31 | 5.31 | chordstream | 157 | 122 | 16.9 | 2.21 | 30.0 | 86 / 74 | 61 / 8 / 0 | 58 |  | 5argon - Dystopia High [ZOI] |
| 5.33 | 5.33 | chordstream | 167* | 152 | 14.5 | 1.99 | 28.5 | 72 / 62 | 42 / 3 / 0 | 34 |  | ZUN / BMS:average BGA:のりろー - Romantic Children [SP ANOTHER2] |
| 5.37 | 5.37 | chordstream | 170 | 137 | 14.3 | 1.75 | 29.5 | 57 / 51 | 25 / 8 / 1 | 40 |  | 天音 / BGA:Johnny - u gotta party [Viva La Vida!] |
| 5.38 | 5.38 | chordstream | 140 | 96 | 16.6 | 2.77 | 29.0 | 85 / 76 | 53 / 0 / 3 | 24 |  | roop × Mentalstock / selene. - Disco Balls -Luna- |
| 5.39 | 5.39 | chordstream | 184 | 125 | 16.2 | 2.34 | 30.0 | 84 / 51 | 54 / 1 / 10 | 41 |  | Nego_tiator - Paracelestia [ZOI] |
| 5.39 | 5.39 | chordstream | 152 | 124 | 16.8 | 2.95 | 29.5 | 76 / 58 | 31 / 1 / 28 | 25 | 98.77 | ダージリン / AA - Noblesse Gloria[Churchill Mk-VII] |
| 5.40 | 5.40 | chordstream | 170 | 114 | 14.7 | 2.12 | 30.5 | 64 / 55 | 36 / 6 / 0 | 40 |  | nora2r / 出前 /差分 赤い人 - B.B.K.K.B.K.K. [HARD] |
| 5.40 | 5.40 | chordstream +tech | 192 | 140 | 17.1 | 2.38 | 31.0 | 82 / 62 | 35 / 5 / 23 | 42 |  | litmus* as Ester - Krave [Insane] |
| 5.41 | 5.71 | stream | 162 | 142 | 12.5 | 1.68 | 30.5 | 61 / 35 | 11 / 28 / 0 | 34 | 98.52 | P4koo/Thekara - magia [Insane] |
| 5.42 | 5.42 | chordstream | 181 | 113 | 16.9 | 2.13 | 30.0 | 83 / 71 | 46 / 19 / 0 | 54 |  | Umiai - End Point [ZOI] |
| 5.55 | 5.55 | chordstream | 275 | 108 | 15.6 | 2.06 | 31.0 | 81 / 64 | 38 / 8 / 4 | 58 |  | sak feat.みゅい - ハニエルのうた [ZOI] |
| 5.56 | 5.56 | chordstream +tech | 160 | 149 | 13.6 | 2.20 | 28.5 | 71 / 54 | 36 / 1 / 5 | 42 |  | ああああ - carnation [ZOI] |
| 5.60 | 5.60 | chordstream | 167 | 98 | 18.0 | 2.27 | 31.0 | 82 / 67 | 42 / 10 / 15 | 54 | 97.81 | P4koo - PLUS+INFINITY [ZOI] |
| 5.61 | 5.91 | stream | 192 | 141 | 16.9 | 1.67 | 29.5 | 72 / 59 | 10 / 42 / 2 | 72 |  | Azel - Astraia[Another] |

### sl5 (81 charts)

| SR | eSR | Type | BPM | Len s | nps | Chord | Peak | ≥16 / ≥19 % | CS / S / JK % | Thumb/min | Best / now | Chart |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4.46 | 5.16 | stream +tech | 135* | 128 | 16.4 | 1.24 | 23.5 | 73 / 42 | 0 / 73 / 0 | 117 |  | sa10/差分 赤い人 - banana man[HARD] |
| 4.73 | 5.03 | stream +tech | 96 | 119 | 10.7 | 1.38 | 23.5 | 76 / 50 | 0 / 39 / 0 | 58 |  | 69 de 74 feat.a-m - はじまりの詩[INSANE] |
| 4.74 | 4.74 | chordstream | 123 | 84 | 17.7 | 2.26 | 24.0 | 88 / 60 | 72 / 4 / 5 | 57 | 96.66 | paraoka / 制限 - L9 |
| 4.75 | 5.05 | stream | 160 | 121 | 16.0 | 1.69 | 24.5 | 67 / 43 | 27 / 29 / 0 | 80 |  | Hyparpax - Rin-Rin [W] |
| 4.78 | 4.78 | chordstream | 145 | 132 | 11.2 | 1.75 | 25.0 | 77 / 67 | 43 / 0 / 1 | 29 | 97.71 | 椎名まゆり / obj:Monsta - 星屑アポトーシス [Monsther] |
| 4.79 | 4.79 | chordstream | 170 | 135 | 15.3 | 2.16 | 25.0 | 57 / 22 | 25 / 1 / 15 | 41 | 99.63 | kozato / obj:C4 - 四十五年ノ雪桜[Blossoms] |
| 4.86 | 5.16 | stream | 175 | 131 | 16.4 | 1.90 | 26.0 | 69 / 49 | 26 / 30 / 7 | 46 |  | ボテ旨 ぽふまろえ - BLOODY ROSE [F] |
| 4.87 | 5.27 | jack | 115 | 132 | 14.8 | 2.26 | 24.0 | 57 / 18 | 2 / 0 / 1 | 36 |  | mrt - Term of Atrophy [ANOTHER] |
| 4.89 | 5.19 | stream +tech | 225 | 112 | 17.1 | 1.77 | 26.5 | 88 / 67 | 19 / 37 / 5 | 74 | 97.80 | ROKINA - Grace Glaciaire [ANOTHER] |
| 4.89 | 5.19 | stream +tech | 160 | 119 | 16.5 | 1.47 | 25.5 | 87 / 63 | 0 / 68 / 0 | 84 |  | Lian - Marmot [INSANE] |
| 4.89 | 5.19 | stream | 224 | 118 | 11.9 | 1.53 | 25.5 | 43 / 33 | 3 / 22 / 2 | 41 |  | kurenaissance/obj:颯 vs C4 - LivedaM(imagination) |
| 4.93 | 5.23 | stream | 180 | 111 | 14.6 | 1.76 | 27.0 | 84 / 76 | 13 / 42 / 0 | 53 | 97.16 | Music : Lunatic Sounds / BGA : Photonskyto - DataErr0r [SP INSANE] |
| 4.94 | 5.24 | stream | 215 | 141 | 16.2 | 2.00 | 26.0 | 79 / 62 | 5 / 31 / 26 | 50 | 97.21 | er / obj.swa - ハイパーミラクルシューティングスター[大車輪山嵐] |
| 4.94 | 5.24 | stream | 227 | 136 | 16.3 | 1.69 | 26.5 | 78 / 52 | 30 / 35 / 2 | 63 | 97.88 | Lime/obj:83929 - Stellaria [Antares] |
| 4.94 | 5.64 | stream +tech | 130 | 133 | 19.0 | 1.83 | 25.5 | 93 / 71 | 19 / 59 / 0 | 76 |  | マピ子 - arosonik'A [ZOI] |
| 4.97 | 5.27 | stream | 144 | 116 | 16.3 | 1.84 | 26.0 | 75 / 54 | 31 / 35 / 3 | 57 |  | Qga - Flicker [F] |
| 4.99 | 4.99 | chordstream | 200 | 117 | 15.2 | 1.95 | 26.0 | 62 / 37 | 35 / 17 / 4 | 36 |  | 隣の庭は青い(庭師+Aoi) - カリオストロの穿孔 [Key] |
| 5.00 | 5.00 | chordstream | 200* | 164 | 12.9 | 2.24 | 26.5 | 61 / 39 | 22 / 3 / 16 | 19 |  | daisan feat. えみゅう。 / zue-row - Dance Doll Dream [Antoinette] |
| 5.01 | 5.01 | chordstream | 161 | 109 | 14.6 | 1.82 | 25.5 | 68 / 56 | 26 / 18 / 0 | 30 | 98.04 | nekomimi_STRaw - District IX [Insane] |
| 5.01 | 5.01 | chordstream | 154 | 96 | 16.6 | 2.07 | 26.5 | 78 / 66 | 34 / 19 / 2 | 51 | 98.57 | ねこみりん / 小宮真央 / わんびぃ  /obj:BAECON - でじたるふぁじー！ -Radio Edit- [EX] |
| 5.05 | 5.35 | stream | 218 | 106 | 15.9 | 1.50 | 26.0 | 87 / 64 | 9 / 55 / 0 | 100 | 95.64 | Yu^ta - Rainy [雨] |
| 5.09 | 5.09 | chordstream +tech | 208 | 137 | 14.8 | 1.86 | 26.0 | 72 / 56 | 27 / 22 / 1 | 52 | 97.73 | otoshi.b × みゅい × はしたかさん × BAECON - Shiny☆Strike!!! [SP INSANE] |
| 5.10 | 5.40 | stream | 197 | 117 | 14.9 | 1.86 | 27.5 | 68 / 52 | 20 / 25 / 5 | 55 | 98.39 | Lime / Frantzz / 制限 - 8bit Adventurer |
| 5.11 | 5.11 | chordstream | 195 | 130 | 12.4 | 1.86 | 28.0 | 72 / 64 | 23 / 20 / 0 | 43 |  | メスクラ (エヴァたん＆メコたん) - アズール <ABNORMAL> |
| 5.12 | 5.12 | chordstream | 185 | 134 | 15.5 | 2.16 | 27.0 | 75 / 49 | 24 / 16 / 11 | 38 |  | Aglaia(Re:gats& vs. Nego_tiator) - 天 -Apocalypse- |
| 5.13 | 5.53 | jack | 194 | 136 | 16.4 | 2.19 | 26.0 | 74 / 60 | 22 / 10 / 25 | 36 |  | Fl00t - Derve [Grief] |
| 5.13 | 5.43 | stream | 232 | 118 | 16.3 | 1.69 | 27.0 | 83 / 57 | 15 / 33 / 13 | 91 |  | sak feat.みゅい - Unleashed World [ZOI] |
| 5.16 | 5.16 | chordstream | 145 | 122 | 16.2 | 2.08 | 26.5 | 73 / 61 | 45 / 9 / 3 | 53 |  | kei_iwata - ゼイタクするまで抱きしめて [サエザー] |
| 5.16 | 5.16 | chordstream | 200 | 130 | 15.7 | 1.81 | 27.0 | 67 / 63 | 29 / 14 / 2 | 48 |  | SANY/ZUN - Behind you [Lunatic] |
| 5.18 | 5.18 | chordstream | 131 | 146 | 16.8 | 2.29 | 27.0 | 75 / 57 | 49 / 0 / 9 | 42 | 98.46 | カラフル・サウンズ・ポート - カラフル・サウンズ・カッター [Colorful] |
| 5.19 | 5.19 | chordstream | 155 | 130 | 15.3 | 1.92 | 28.0 | 80 / 63 | 43 / 15 / 1 | 57 | 97.88 | kanone / obj.swa - CO5M1C R4ILR0AD [ON3 M0RE 3XTR4] |
| 5.20 | 5.50 | stream | 161 | 145 | 17.5 | 1.80 | 27.5 | 78 / 50 | 26 / 36 / 0 | 88 |  | Epic Sprite vs S.C.T.L - MK-ULTRA [isocosa's 7k Insane] |
| 5.21 | 5.21 | chordstream | 112 | 116 | 19.8 | 2.59 | 27.5 | 86 / 75 | 61 / 0 / 7 | 43 | 97.93 | Yu^ta - CLOUDY PARK [Crepuscular Ray] |
| 5.21 | 5.21 | chordstream +tech | 180 | 128 | 17.2 | 2.17 | 28.5 | 79 / 63 | 37 / 11 / 13 | 42 |  | EBIMAYO - GOODBOUNCE [建大入口駅1番出口から徒歩10分] |
| 5.21 | 5.51 | stream | 180 | 96 | 18.0 | 2.31 | 27.0 | 85 / 57 | 18 / 24 / 15 | 64 |  | arranged by Yamajet / obj:980円の人 - Lapis -The Heavens Remix- [Max] |
| 5.23 | 5.23 | chordstream | 195 | 122 | 17.6 | 2.03 | 28.0 | 82 / 72 | 33 / 21 / 2 | 51 | 98.39 | ARForest / inukoro - The Last Page [Endgame] |
| 5.24 | 5.24 | chordstream | 149 | 119 | 16.9 | 2.27 | 27.5 | 71 / 44 | 43 / 11 / 7 | 40 |  | Y.W / A - ふゆいろ ドリーマー [冬] |
| 5.25 | 5.25 | chordstream | 160 | 120 | 16.5 | 2.01 | 26.5 | 79 / 65 | 40 / 9 / 0 | 60 |  | dust.c / obj:みっと - My Hardcore [Difficult] |
| 5.25 | 5.55 | stream | 200 | 155 | 16.9 | 1.87 | 28.0 | 86 / 75 | 18 / 33 / 3 | 55 |  | Is-m // あまね（COOL&CREATE） - 虹夜パレッド -Rainbow- |
| 5.25 | 5.25 | chordstream | 108 | 119 | 16.7 | 2.22 | 28.5 | 72 / 65 | 2 / 0 / 1 | 35 |  | ニンフィアかわいい！！ - せるびずむ！[NIGHTMARE] |
| 5.27 | 5.57 | stream | 200 | 155 | 16.3 | 1.73 | 28.5 | 74 / 40 | 21 / 47 / 8 | 58 |  | Is-m // あまね（COOL&CREATE） - 虹夜パレッド -SP ANOTHER- |
| 5.27 | 5.27 | chordstream | 160 | 120 | 16.1 | 2.26 | 27.5 | 79 / 73 | 56 / 0 / 0 | 20 | 98.60 | 橘花音 かなえゆめ composed by nmk - 図書室のエルザ[HARDEST] |
| 5.29 | 5.29 | chordstream | 169* | 166 | 14.3 | 2.03 | 29.0 | 61 / 49 | 3 / 2 / 1 | 39 |  | Chicala Lpis (mov:Spring Sky)/obj:赤い人 - Tragedia [HARD] |
| 5.29 | 5.29 | chordstream +tech | 135 | 115 | 16.6 | 2.09 | 27.0 | 66 / 45 | 45 / 16 / 4 | 43 | 97.97 | ああああ - 太陽と月の宴 |
| 5.30 | 5.30 | chordstream | 128 | 134 | 15.0 | 2.43 | 27.0 | 81 / 58 | 47 / 0 / 3 | 25 | 98.11 | BELUGA - New Windy Paradise [Refreshing] |
| 5.30 | 5.30 | chordstream | 173 | 146 | 14.5 | 1.82 | 30.5 | 70 / 52 | 37 / 13 / 2 | 54 |  | ikaruga_nex feat. Salita / obj:shelther - We are the xxxx[Shelther] |
| 5.35 | 5.75 | jack | 160 | 81 | 17.7 | 3.37 | 30.0 | 87 / 58 | 2 / 0 / 58 | 17 |  | BMS:9-zen obj:Lorse - Grape Garden [Hi-Jump] |
| 5.35 | 5.35 | chordstream | 304 | 119 | 16.9 | 2.08 | 28.0 | 79 / 69 | 44 / 4 / 6 | 45 | 97.34 | hugepulse - クォークの海を泳いで [Photonica] |
| 5.37 | 5.37 | chordstream | 240* | 134 | 16.2 | 2.29 | 29.5 | 71 / 59 | 46 / 1 / 1 | 28 |  | KA-KU - 茜の旅人 [twilight] |
| 5.38 | 5.68 | stream | 161 | 110 | 18.1 | 1.78 | 31.5 | 85 / 53 | 30 / 39 / 2 | 79 |  | うまるつふり / selene. - 魂姫～たまひめ～ -狂- |
| 5.39 | 5.39 | chordstream +tech | 195 | 112 | 20.0 | 2.15 | 29.0 | 96 / 74 | 65 / 13 / 7 | 58 |  | 髭姫 feat. えみゅう。/obj:comet - 貴女と秘密の… [Lilie] |
| 5.39 | 5.39 | chordstream | 140 | 113 | 16.6 | 2.04 | 29.5 | 76 / 68 | 44 / 1 / 0 | 36 |  | ginkiha - Fading Star -Canopus- |
| 5.40 | 5.40 | chordstream +tech | 126 | 135 | 15.2 | 1.84 | 29.5 | 63 / 43 | 22 / 11 / 3 | 43 |  | qfeileadh - breathe [SP INSANE] |
| 5.41 | 5.41 | chordstream | 170 | 146 | 16.6 | 2.09 | 29.5 | 80 / 72 | 41 / 14 / 2 | 46 |  | Lian - ソラハナ [INSANE] |
| 5.41 | 5.71 | stream | 186 | 127 | 16.3 | 1.57 | 28.0 | 70 / 58 | 13 / 33 / 5 | 76 |  | m108 - XIII Charlotte-BLACK ANOTHER- |
| 5.41 | 5.41 | chordstream | 195 | 118 | 16.3 | 2.30 | 31.0 | 72 / 52 | 39 / 8 / 7 | 45 |  | Se-U-Ra - 写儀の少女Lix [ZOI] |
| 5.41 | 5.41 | chordstream | 152 | 99 | 17.0 | 2.39 | 31.0 | 77 / 54 | 45 / 0 / 5 | 34 |  | Y.W / A - なついろ アーチ [夏] |
| 5.44 | 5.44 | chordstream | 148 | 110 | 18.1 | 2.48 | 27.5 | 83 / 68 | 59 / 4 / 2 | 44 |  | First Class - fancy bus [W] |
| 5.45 | 5.45 | chordstream +tech | 180 | 124 | 15.2 | 1.77 | 29.5 | 65 / 54 | 22 / 14 / 1 | 58 | 93.32 | kinaphar vs dim. / obj:Lennon - Operation_ALTAIR [CodeName-V.E.G.A.] |
| 5.47 | 5.77 | stream | 227 | 139 | 13.1 | 1.84 | 30.0 | 65 / 44 | 14 / 20 / 10 | 45 |  | Lime / inukoro / 制限 - Chronomia |
| 5.48 | 5.48 | chordstream | 178 | 132 | 16.4 | 1.84 | 28.0 | 73 / 67 | 32 / 18 / 0 | 66 | 98.13 | 薄荷堂 龍 / obj. Tristan97 - 薄雲 [7KEYS TRISTANOTHER] |
| 5.48 | 5.48 | chordstream | 140 | 82 | 19.0 | 2.31 | 28.5 | 86 / 76 | 3 / 0 / 1 | 52 | 97.87 | P4koo obj:Lorse - 炎花 - flameflower - [ClimaX] |
| 5.49 | 5.49 | chordstream | 155 | 117 | 18.1 | 2.15 | 30.0 | 85 / 75 | 62 / 3 / 1 | 60 | 92.82 | おみー / obj:椎葉紬 - 白き星姫-Принцесса белая звезда-[декабристов] |
| 5.49 | 5.79 | stream +tech | 100 | 106 | 14.1 | 1.91 | 29.5 | 64 / 44 | 9 / 26 / 2 | 66 |  | LeaF - もぺもぺ [ZOI-SC] |
| 5.49 | 5.49 | chordstream | 154 | 109 | 20.3 | 2.13 | 29.5 | 88 / 78 | 58 / 6 / 0 | 78 | 99.25 | STARSTREAK CHAOS-TL12 - VENUS INVADER [for A.] |
| 5.50 | 5.50 | chordstream +tech | 148 | 98 | 14.6 | 1.88 | 30.0 | 63 / 50 | 33 / 9 / 0 | 41 | 97.67 / **91.48** | BMS:Nego_tiator/Movie:Fiz/Object:K-SPIN - 空想都市トーキョー -Dreaming- |
| 5.51 | 5.91 | jack | 92 | 117 | 14.6 | 2.99 | 31.5 | 63 / 35 | 17 / 0 / 26 | 22 |  | みーに feat. 初音ミク - 五月雨に誓う[SP EX+] |
| 5.52 | 5.52 | chordstream | 154 | 114 | 16.4 | 1.93 | 30.0 | 77 / 71 | 41 / 5 / 0 | 51 | 97.69 | Sound piercer vs. Iriss - BOUNCE THE TECH [M4KE S0M3 N01SE] |
| 5.54 | 5.54 | chordstream | 179 | 146 | 15.5 | 2.06 | 28.0 | 79 / 70 | 32 / 9 / 8 | 39 | 97.71 | Cutos / selene. - Between Sanity and Insanity -Luna- |
| 5.55 | 5.55 | chordstream | 152 | 114 | 16.0 | 2.04 | 30.5 | 82 / 74 | 42 / 10 / 0 | 40 |  | SHIKI / 壱air - Jade Star [Dimlight] |
| 5.56 | 5.56 | chordstream | 172* | 142 | 17.1 | 2.45 | 33.5 | 79 / 62 | 53 / 3 / 8 | 33 |  | LeaF - Alice in Misanthrope -厭世アリス- [rejection] |
| 5.57 | 5.57 | chordstream | 195 | 113 | 12.8 | 1.94 | 34.0 | 66 / 48 | 32 / 2 / 1 | 34 |  | ARForest - Altros -VIRTUAL REALITY- |
| 5.61 | 5.61 | chordstream | 191 | 124 | 16.0 | 2.13 | 28.5 | 70 / 59 | 35 / 0 / 7 | 26 | 98.09 | Feryquitous - Strahv -Encore- |
| 5.62 | 5.62 | chordstream +tech | 190 | 125 | 15.7 | 2.39 | 28.0 | 82 / 72 | 28 / 7 / 25 | 41 |  | eicateve - itsuka [明日また会えるよね] |
| 5.65 | 5.65 | chordstream | 172 | 127 | 16.7 | 2.02 | 31.0 | 75 / 64 | 36 / 11 / 2 | 57 | 98.17 | れおん - ☆ twinkleskytower ☆ [MANIAC] |
| 5.74 | 5.74 | chordstream +tech | 199 | 119 | 15.0 | 2.44 | 31.5 | 65 / 52 | 22 / 3 / 15 | 31 |  | Se-U-Ra - QSHELL －拒色のシェルル－ [ZOI] |
| 5.76 | 5.76 | chordstream | 180 | 97 | 18.7 | 2.04 | 32.0 | 88 / 78 | 57 / 12 / 0 | 62 | 98.48 | Yu^ta / obj:Azel - My Little Sweet Kitty [Append] |
| 5.76 | 5.76 | chordstream | 164 | 84 | 18.0 | 2.35 | 30.0 | 82 / 72 | 58 / 0 / 0 | 48 | 97.85 | P4koo/Ruriling/Tofa Kim - 今日一日も全力疾走！ -Hope- |
| 5.80 | 5.80 | chordstream | 178 | 129 | 17.9 | 2.13 | 32.5 | 86 / 56 | 51 / 16 / 6 | 69 | 97.53 | Lime - Replica [ZOI] |
| 5.82 | 5.82 | chordstream | 192 | 124 | 17.4 | 1.92 | 34.0 | 73 / 64 | 29 / 23 / 1 | 66 | 97.66 / **86.13** | 69 de 74 - 5億円が欲しいRENAISSANCE [ZOI] |
| 5.97 | 5.97 | chordstream | 190 | 92 | 19.8 | 2.04 | 32.0 | 88 / 78 | 51 / 13 / 1 | 65 |  | Yu^ta / obj:Azel - My Little Sweet Kitty [Append] |

### sl6 (73 charts)

| SR | eSR | Type | BPM | Len s | nps | Chord | Peak | ≥16 / ≥19 % | CS / S / JK % | Thumb/min | Best / now | Chart |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4.49 | 4.79 | stream +tech | 244* | 128 | 14.5 | 1.13 | 23.5 | 70 / 32 | 0 / 64 / 0 | 100 | 94.85 | tarolabo - Fireball -Hopeless- |
| 4.74 | 4.74 | chordstream | 150 | 115 | 17.1 | 1.95 | 25.0 | 79 / 53 | 64 / 11 / 4 | 63 |  | q/stol ft. rebecca / obj:BAECON - 蓄積×フラストレーション [交錯×アサーション] |
| 4.98 | 4.98 | chordstream | 144 | 158 | 14.3 | 2.02 | 26.5 | 73 / 47 | 18 / 17 / 17 | 42 | 93.93 | sukuramu42 - Exploring the blue sky [Li] |
| 5.00 | 5.30 | stream +tech | 145* | 123 | 15.0 | 1.71 | 27.0 | 75 / 58 | 25 / 29 / 0 | 68 |  | Lokan - introspect [KF7] |
| 5.06 | 5.06 | chordstream | 122 | 133 | 14.9 | 2.58 | 27.5 | 82 / 78 | 50 / 0 / 4 | 28 | 98.10 | ridis(Rai) / obj. laner - Dilapidated city [グミ] |
| 5.07 | 5.07 | chordstream | 230 | 130 | 16.4 | 2.03 | 25.0 | 86 / 74 | 45 / 19 / 2 | 47 |  | saaa - INSANER [ANOTHER] |
| 5.10 | 5.10 | chordstream | 170* | 164 | 18.3 | 1.91 | 26.0 | 82 / 79 | 55 / 7 / 0 | 54 |  | 鳩 - Alastor [Nigh] |
| 5.12 | 5.12 | chordstream | 153 | 133 | 16.7 | 2.15 | 27.0 | 84 / 70 | 39 / 15 / 6 | 55 | 98.52 | LiA - 桜シロガネ妖狐伝説 [ZOI] |
| 5.14 | 5.14 | chordstream | 240 | 132 | 15.9 | 2.23 | 27.0 | 69 / 59 | 32 / 2 / 14 | 32 |  | tetorimino / A - Megalovania HardRockArrange [Do you wanna have a bad time?] |
| 5.16 | 5.16 | chordstream | 195* | 116 | 14.7 | 1.88 | 27.5 | 77 / 53 | 34 / 25 / 0 | 46 |  | er - N - flat waves - [Lucid] |
| 5.17 | 5.17 | chordstream | 120 | 130 | 15.4 | 2.42 | 30.5 | 80 / 67 | 48 / 0 / 8 | 41 |  | daisan - 奏龍ピアソラ [D.Append] |
| 5.19 | 5.19 | chordstream | 188 | 134 | 20.9 | 2.37 | 26.5 | 98 / 96 | 86 / 0 / 0 | 71 |  | maki (original:watson)/さ - rabbit burrow -EX- |
| 5.19 | 5.19 | chordstream +tech | 135 | 128 | 15.3 | 2.21 | 27.5 | 78 / 62 | 44 / 8 / 5 | 30 | 97.72 | STASTA BGA : nanairo / obj.7zs - BiBiRi [Electric Mouse] |
| 5.19 | 5.49 | stream | 140* | 93 | 16.1 | 1.79 | 26.5 | 88 / 72 | 27 / 27 / 7 | 72 |  | じぽたん MIDI : 猫姫/差分　赤い人 - ピアノ連弾的「You」～ひぐらしのなく頃に～ [ LEVEL 4 ] |
| 5.19 | 5.49 | stream | 195 | 128 | 19.4 | 1.94 | 28.0 | 92 / 81 | 34 / 42 / 1 | 81 | 96.93 | Gazan - 春夏秋冬少女[All Season] |
| 5.22 | 5.22 | chordstream | 185 | 134 | 15.8 | 2.00 | 26.5 | 81 / 72 | 26 / 23 / 4 | 54 | 96.48 | Negentropy / obj:AMERIA - ouroVoros [SP AMETHER-A] |
| 5.24 | 5.24 | chordstream | 170* | 158 | 17.3 | 2.01 | 28.0 | 91 / 74 | 50 / 14 / 0 | 65 |  | 鳩 / obj. AXION - Alastor [End] |
| 5.25 | 5.25 | chordstream | 132 | 135 | 17.6 | 1.99 | 27.0 | 80 / 67 | 50 / 8 / 1 | 56 |  | qfeileadh feat. レゾナンスもえこ - サカサマの空に在ったのは [Dreaming] |
| 5.25 | 5.25 | chordstream | 144 | 128 | 15.2 | 1.85 | 28.5 | 79 / 61 | 30 / 8 / 14 | 53 |  | 69 de 74 - Snow Crystal[INSANE] |
| 5.27 | 5.27 | chordstream +tech | 196 | 115 | 16.3 | 2.90 | 28.0 | 69 / 62 | 29 / 0 / 18 | 26 |  | LiA - 星少女ステラユニオン -Defense System- |
| 5.27 | 5.27 | chordstream | 195 | 118 | 16.0 | 2.14 | 27.5 | 77 / 61 | 43 / 11 / 3 | 42 |  | VeetaCrush - Press [X to Pay Respect] |
| 5.27 | 5.27 | chordstream | 150 | 109 | 18.9 | 2.18 | 28.5 | 86 / 70 | 39 / 16 / 1 | 65 | 97.44 | れおん - Kirby in Luminous Land(short ver.) [ZOI] |
| 5.28 | 5.28 | chordstream | 142 | 126 | 16.2 | 2.18 | 27.0 | 75 / 67 | 46 / 4 / 6 | 53 |  | void / tes - reverieland [7KEYS EXTRA] |
| 5.29 | 5.99 | stream +tech | 192 | 122 | 15.8 | 1.64 | 28.0 | 71 / 53 | 16 / 43 / 1 | 67 |  | 魔界都市ニイガタ（黄泉路テヂーモ×dawn-system×かゆき） - 浮世絵横丁 -凱風快晴- |
| 5.29 | 5.59 | stream | 174 | 115 | 15.5 | 1.84 | 29.0 | 73 / 56 | 13 / 31 / 8 | 53 | 98.17 | Junk - Yellow Smile (bms edit) (ヽ*'∀')人(*'∀'ノ) |
| 5.29 | 5.29 | chordstream | 135 | 132 | 16.6 | 2.16 | 27.5 | 82 / 68 | 57 / 4 / 0 | 44 | 97.76 | mommy - 88D[大きい] |
| 5.30 | 5.60 | stream +tech | 105 | 144 | 11.1 | 1.47 | 30.5 | 61 / 40 | 2 / 29 / 0 | 48 |  | LeaF × kana / obj:chack - ◇スト [Tree] |
| 5.33 | 5.63 | stream | 180 | 121 | 13.8 | 1.89 | 29.5 | 71 / 61 | 17 / 20 / 4 | 42 |  | はがね - +84 [摩天楼] |
| 5.34 | 5.34 | chordstream | 180 | 128 | 18.0 | 1.78 | 30.5 | 89 / 80 | 39 / 23 / 0 | 60 |  | Le Dos-on - yksinaisyys [F] |
| 5.34 | 5.34 | chordstream | 155 | 136 | 18.8 | 2.06 | 27.5 | 82 / 66 | 60 / 1 / 0 | 53 |  | ZUN (Arr.sun3) / obj.OXYGEN - 星の器～STAR OF ANDROMEDA -Re:NORMAL-EX- |
| 5.34 | 5.34 | chordstream | 176 | 119 | 18.7 | 1.95 | 26.5 | 77 / 64 | 38 / 20 / 2 | 67 |  | ねこみりん feat.小宮真央×みゆ×えみゅう。 - オトゲラヴ！ [男の娘ラヴ！] |
| 5.34 | 5.64 | stream +tech | 194 | 131 | 13.7 | 1.66 | 26.0 | 67 / 63 | 6 / 30 / 0 | 62 |  | Caerula - ブラーブルー -Eternal- |
| 5.36 | 5.36 | chordstream | 192* | 122 | 19.4 | 2.17 | 27.5 | 86 / 77 | 41 / 12 / 16 | 69 |  | Ester - Dizzolve [Insane] |
| 5.37 | 5.37 | chordstream | 192* | 103 | 18.6 | 2.36 | 28.5 | 78 / 70 | 50 / 5 / 0 | 40 |  | mommy - Lace Queen[7key,Sabother] |
| 5.38 | 5.38 | chordstream | 222* | 138 | 16.6 | 2.42 | 30.0 | 85 / 81 | 49 / 8 / 5 | 39 |  | さかみりと - 地獄の業火で焼肉大会！？ [ZOI] |
| 5.39 | 5.39 | chordstream | 152 | 114 | 16.8 | 2.16 | 29.5 | 86 / 77 | 54 / 1 / 1 | 60 | 98.55 | uma feat. ましろ / obj:夢瑠 - take me to the moon [yumether] |
| 5.40 | 5.40 | chordstream | 140 | 123 | 20.1 | 2.41 | 28.5 | 93 / 92 | 69 / 0 / 0 | 51 |  | yassu/さ - Iolitia [7key/SABOTHER] |
| 5.42 | 5.42 | chordstream | 178 | 140 | 14.9 | 2.15 | 28.5 | 63 / 46 | 43 / 8 / 8 | 40 | 97.79 | nmk feat.橘花音 - Awaking Beat-From the next generation- [W] |
| 5.43 | 5.43 | chordstream | 146* | 145 | 17.0 | 2.12 | 28.0 | 82 / 69 | 53 / 2 / 1 | 41 | 97.97 | Team:SASAKURATION obj:C4 - エピトゥリカの祀[cprac-easy] |
| 5.43 | 5.43 | chordstream | 140 | 120 | 16.3 | 2.07 | 30.5 | 73 / 52 | 41 / 7 / 0 | 60 |  | CRUNCH + A.I. Junko/さ - 純子先輩[VIP] |
| 5.43 | 5.43 | chordstream | 144 | 148 | 17.1 | 2.38 | 28.0 | 77 / 62 | 40 / 2 / 14 | 26 | 95.37 | nmk feat.かなえゆめ - Memoria-Recollection- -追想の夜明け- |
| 5.43 | 5.43 | chordstream +tech | 198 | 126 | 14.2 | 2.09 | 29.0 | 64 / 45 | 26 / 9 / 12 | 40 |  | にっすぃー - dimension wanderer [ZOI] |
| 5.44 | 5.44 | chordstream +tech | 120 | 128 | 18.2 | 1.87 | 30.5 | 85 / 78 | 31 / 27 / 0 | 81 | 95.84 | Squar / 差分 赤い人 - Elina (feat. Reislaufer)[HARDEST] |
| 5.48 | 5.48 | chordstream | 158 | 111 | 19.0 | 2.31 | 28.5 | 84 / 82 | 51 / 3 / 10 | 37 |  | SOMON - BRAIN HACKER [LUNATIC] |
| 5.50 | 5.90 | jack | 180 | 151 | 16.6 | 2.78 | 30.5 | 80 / 59 | 8 / 0 / 56 | 22 |  | kagerow / いいくつ - にじいろクレヨン -Eb- |
| 5.51 | 5.51 | chordstream | 183 | 94 | 19.2 | 2.47 | 30.0 | 91 / 83 | 58 / 3 / 7 | 40 | 98.34 | fether - happy core chocobo 7 _insane |
| 5.51 | 5.51 | chordstream | 152 | 118 | 17.4 | 2.07 | 31.0 | 81 / 65 | 38 / 8 / 13 | 50 |  | Nego_tiator/BGA:Fiz - Grisaille -Black- |
| 5.54 | 5.54 | chordstream | 140 | 126 | 16.6 | 2.50 | 30.0 | 80 / 74 | 37 / 0 / 15 | 28 | 98.54 | Lime / aui /obj;vertigo - Trick or Treat? [Extra] |
| 5.55 | 5.55 | chordstream | 210 | 150 | 18.4 | 2.29 | 30.5 | 88 / 75 | 55 / 4 / 10 | 55 | 96.17 | qfeileadh&のあ - HEXPERUS [SP INSANE] |
| 5.56 | 5.56 | chordstream | 120 | 132 | 21.0 | 2.77 | 32.0 | 94 / 92 | 7 / 0 / 1 | 42 | 97.76 | -45 / selene. - Total Eclipse of the Sun -Howling- |
| 5.56 | 5.56 | chordstream | 182 | 142 | 18.1 | 2.27 | 29.5 | 84 / 80 | 42 / 4 / 10 | 41 | 98.02 | remixed celas feat.ARU - BlythE:ExtenD -SemicoloN- |
| 5.56 | 5.56 | chordstream | 152 | 118 | 16.1 | 1.79 | 30.5 | 85 / 75 | 46 / 15 / 0 | 60 |  | urimu/obj:るっくん - Bicolor Spirit [EXHARD] |
| 5.56 | 5.56 | chordstream | 175 | 133 | 14.4 | 2.07 | 29.5 | 55 / 45 | 31 / 6 / 3 | 36 |  | ikaruga_nex - After The Rain [MANIAC] |
| 5.62 | 5.62 | chordstream | 160 | 128 | 18.3 | 2.37 | 31.0 | 78 / 56 | 41 / 2 / 3 | 52 | 98.47 | EBIMAYO - Bad Cycle [ZOI] |
| 5.62 | 5.62 | chordstream | 168 | 126 | 18.9 | 2.10 | 30.5 | 90 / 78 | 54 / 12 / 4 | 52 |  | 69 de 74 - My Typical[INSANE] |
| 5.63 | 5.63 | chordstream | 180 | 139 | 16.1 | 1.90 | 31.0 | 75 / 51 | 29 / 17 / 8 | 51 |  | witch\'s slave - disperagioia [ANOTHER] |
| 5.63 | 5.63 | chordstream | 198 | 97 | 14.8 | 2.66 | 29.5 | 77 / 64 | 28 / 1 / 23 | 12 |  | Artifact - 水の螺旋 [TOWER] |
| 5.65 | 5.65 | chordstream | 155* | 115 | 17.5 | 2.11 | 31.5 | 85 / 75 | 54 / 8 / 0 | 65 | 96.64 | Sakamiya feat.小宮真央 - Luna Express 2032 [Farewell] |
| 5.65 | 5.65 | chordstream | 175 | 132 | 17.8 | 2.44 | 29.5 | 81 / 55 | 44 / 4 / 9 | 40 |  | yuki. - Catalyst [GOODNESS Again.] |
| 5.69 | 5.69 | chordstream | 165* | 107 | 19.3 | 2.30 | 31.5 | 93 / 86 | 54 / 9 / 0 | 61 | 97.46 | zest:rave / Note:薄杏 - 夜空の★FANTASY [STAR DUST] |
| 5.70 | 5.70 | chordstream | 150 | 125 | 16.4 | 2.16 | 32.5 | 89 / 88 | 56 / 4 / 0 | 42 |  | Lian - Sacrificio [INSANE] |
| 5.73 | 5.73 | chordstream | 292* | 137 | 16.9 | 2.20 | 29.5 | 83 / 74 | 48 / 10 / 1 | 58 | 97.91 | 梅干茶漬け/ obj:赤い人 - Lollipop☆driveR[HARDEST] |
| 5.74 | 5.74 | chordstream | 176 | 102 | 16.8 | 2.04 | 30.0 | 60 / 56 | 32 / 4 / 4 | 42 | 97.83 | Chocolate Powder / Lucy - To you [Affection] |
| 5.74 | 5.74 | chordstream | 170* | 165 | 12.0 | 2.03 | 32.5 | 79 / 70 | 34 / 1 / 1 | 28 |  | sasakure.UK - +i m a z i n e x o+ [returned nemesis] |
| 5.75 | 5.75 | chordstream | 144 | 147 | 16.3 | 2.30 | 32.5 | 83 / 79 | 49 / 0 / 0 | 42 |  | あとぅす - al fine[INSANE] |
| 5.75 | 5.75 | chordstream | 220 | 144 | 19.3 | 2.29 | 30.5 | 88 / 75 | 52 / 6 / 11 | 57 | 96.23 | qfeileadh&のあ - HEXPERUS [SP INSANE] |
| 5.78 | 5.78 | chordstream | 133 | 133 | 17.8 | 2.44 | 29.0 | 81 / 77 | 50 / 0 / 1 | 23 |  | Junk - Qualia [Quantia] |
| 5.79 | 5.79 | chordstream | 148 | 141 | 17.8 | 2.06 | 30.5 | 83 / 69 | 56 / 1 / 0 | 58 |  | Riku / obj. Tristan97 - Snowy Light(BMS Edit) [I'm Already Tracer] |
| 5.84 | 5.84 | chordstream | 199 | 123 | 15.0 | 2.16 | 33.0 | 82 / 66 | 44 / 2 / 5 | 42 | 97.48 | ああああ - rainbow[HARDEST] |
| 5.89 | 5.89 | chordstream | 160 | 133 | 17.7 | 1.95 | 35.0 | 80 / 70 | 53 / 4 / 1 | 74 |  | kanone - Ground Z.E.R.O. [ZOI] |
| 5.95 | 6.35 | jack | 200 | 122 | 16.8 | 2.68 | 33.0 | 72 / 52 | 11 / 1 / 37 | 32 |  | corok-Bb - Signager [ZOI] |
| 5.99 | 5.99 | chordstream | 181 | 95 | 19.0 | 2.33 | 36.5 | 94 / 93 | 60 / 5 / 9 | 63 | 98.97 | 立秋 - 白菊 [Snother] |
| 6.12 | 6.12 | chordstream | 185 | 130 | 16.4 | 2.31 | 35.0 | 71 / 66 | 34 / 2 / 9 | 34 |  | Εσοπτρον/差分 赤い人 - Απομνημονευμαι[HARDEST] |

<!-- END:FULL -->
