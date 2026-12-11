# Session log

Goes with [the training plan](../plan/training-plan.md). Short notes are fine. After playing, run `/log-session` on the PC with the osu! folder ([skill](../skills/log-session/SKILL.md)): it reads the replays with [`tools/sessionreport.py`](../tools/sessionreport.py) and files the set here. Or fill this in yourself.

**Current values** (update at the weekly review)

| Item | Value |
|---|---|
| Plan week / phase | Week 1, Phase 1 (derust). Started 2026-12-09 |
| Comfort SR **C** | Provisional **≈ 4.0–4.2★** on unfamiliar converts (XVOTO 95.08% at 4.41★, Blazing Blizzard 92.27% at 4.89★, 2026-12-10). Familiar charts hold up to 4.8★ (Ascalon chordjack 98.92%). Was 3.8★ on 12-09. **Re-entry test postponed** until a 4.0–4.5★ stream convert (gate: XVOTO) reaches ≥97%. Was about 5.9★ at the break (July 2025) |
| Scroll speed / universal offset | 35 (BPM scaling off) / −30 ms |
| Knock list | (none in Phase 1) |
| Mean hit error / UR (replay) | **2026-12-10 late set (dan songs): whole curve ~6 ms earlier — <12 nps −10 ms, 16–20 +4, 20–24 +10; light-to-dense slope unchanged. Space alone / with right hand +17 ms, with left fingers +6.5.** 2026-12-10 evening: on time below ~16 notes/s, +11 to +20 ms above it, worse in the last third of each map (speed wall + fatigue). Left hand (incl. left thumb on Space) 3–6 ms behind the right, mostly the thumb: Space +10 ms at 12–16 nps, +25 ms as a single note in a stream.** 2026-12-10 morning (RT on): **within ±3 ms** on familiar charts and ≤3.9★ (Latch +1.0 / UR 194; Ascalon 4.82★ +2.3 / UR 171), but **+12 to +17 ms, UR 229–279** on 4.4–5.3★ stream converts. That fell to **+5 to +8 ms** (UR 209–244) on the last three 4.7–4.9★ charts. **L–R gap:** left hand + Space run 5–8 ms later than the right hand on dense charts (0–3 ms pre-break). The late drift grows in the last third of each map. 2026-12-09: **+0.6 ms / UR 207 at 3.78★**, but +8 to +23 ms late and UR ~300 at 5.5–6.5★. At peak: about −5 to +6 ms, UR 150–210 on the same charts |
| Highest 96% dan | 7th (pre-break). 10th survived at 90.63% (2025-06-15) |
| Axis levels (highest dan song ≥96%, pre-break) | Jack 5th · Speed 6th · Tech 3rd (4th–7th not played; 8th 94.69%) · Stream 7th. **2026-12-10: Tech 3rd 96.23% (still ≥96), Speed 2nd 97.65%.** Re-test in Week 4. Anchors: plan Section 5 |
| eSR offsets | Speed +0.8 · Tech +0.7 · Jack +0.4 · Stream/stamina 0 (plan v1.1, check after 4 weeks) |

## How to log a session

One line per map that matters. Skip warm-up maps unless something was off.

| Column | Meaning |
|---|---|
| Day | Plan day type: A jack, B tech, C speed, D endurance, E mixed/test |
| Map | Title [difficulty]. For converts, add the table level (e.g. `sl10`, `st2`). |
| SR | osu! star rating at the rate played |
| Rate / mods | `1.0`, `0.9 (trainer)`, `RD`, `MR` … |
| Acc | Accuracy % |
| MAX:300 | Ratio from the results screen (optional) |
| UR / mean | Unstable rate and mean hit error in ms (from tosu or the hit error meter, optional) |
| Miss | Number of misses (the BMS "BP" equivalent) |
| Note | Which pattern broke, and how your hands felt |

## Week 1 (Start: 2026-12-09)

### Day 1 — 2026-12-09
Minutes: ? · Hands: ? · First session after about 16 months off.

Four passes and one exported fail saved. osu! only saves passes, plus fails whose replay you export from the fail screen. UR and mean hit error come from the local replays, read with [`tools/hiterr.py`](../tools/hiterr.py). Peak = the same chart before the break.

| Day | Map | SR | Rate / mods | Acc | MAX:300 | UR / mean | Miss | Note |
|---|---|---|---|---|---|---|---|---|
| 1 | ETIA. feat. Jenga - XVOTO [ZOI] (`sl3`) | 4.41 | 1.0 | 93.31 | 934:586 | 249 / **+13.6 ms** | 24 | First play, cold. Peak 98.88% (2025-04). Player: "timing much slower". Max combo 238/1800 |
| 1 | litmus* - Latch (Flip-Flop) [Spinner+] (`sl1`) | 3.78 | 1.0 | 97.91 | 943:474 | 207 / +0.6 ms | 4 | **On time.** Peak 99.60% (2024-03) |
| 1 | 69 de 74 - 5億円が欲しいRENAISSANCE [ZOI] (`sl5`) | 5.82 | 1.0 | 86.13 | 744:750 | 315 / **+23.3 ms** | 61 | 192 BPM. Got later through the map: +7 / +27 / +36 ms by thirds. Peak 97.66% (2025-03) |
| 1 | anubasu-anubasu - Materialize Anything [Extra] | 6.53 | 1.0 | 87.97 | 708:490 | 297 / **+14.1 ms** | 60 | **Failed** at 1582/2545 notes (62%); saved by exporting the replay. Acc covers only the notes reached. Re-entry chart 3, too early. Peak 97.72% (2023-10) |
| 1 | 空想都市トーキョー -Dreaming- (`sl5`) | 5.50 | 1.0 | 91.48 | 694:495 | 305 / +7.7 ms | 32 | Peak 97.67% (2025-03) |

**XVOTO in detail** (same chart, three replays):

| Date | Acc | Mean hit error | UR | Early / late outside the 300 window | Miss | Acc if the bias were removed |
|---|---|---|---|---|---|---|
| 2025-04-28 | 98.88% | −2.3 ms | 180 | 21 / 30 | 1 | 98.9% |
| 2025-06-23 | 98.71% | +3.1 ms | 178 | 5 / 50 | 4 | 98.8% |
| **2026-12-09** | **93.31%** | **+13.6 ms** | **249** | **18 / 246** | **24** | **95.6%** |

- Hits now land about **11–16 ms later** than at peak, in every column. The Space column is the latest (+19.5 ms).
- About **2.2% of the 5.6% loss** comes from the late bias. The rest comes from the wider spread (UR +40%) and the misses.
- The lateness is there from the start of the map (+9 ms in the first third), so it is not fatigue.

**Across all five plays:** the lateness grows with note speed: +0.6 ms on Latch (12.8 notes/s), +8 ms at 14.6, +14 ms at 19.4, +23 ms on the 192 BPM RENAISSANCE. So it is lost speed (the hands falling behind), not an offset problem. Keep the −30 ms offset. UR is 40–50% wider on every chart, even the easy one. **Provisional C ≈ 3.8★.** Plays 3–5 (5.5–6.5★) were all under 92%, and Week 1 of the plan allows no maps under 95%. Stay at 3.5–4.5★ until those are back at ≥97%.

### Day 2 — 2026-12-10
Minutes: ~50 (morning) · Hands: ? · **First plays after the keyboard change** (ATK RS7: 1.5 mm travel kept, rapid trigger on at 0.25 / 0.15 mm, confirmed by the player). The old key config is lost; see [baseline](../profile/baseline.md).

| Day | Map | SR | Rate / mods | Acc | MAX:300 | UR / mean | Miss | Note |
|---|---|---|---|---|---|---|---|---|
| E | Kuwagata - シグナルほっぴんぐ [Hyper] (`sr5`) | 3.02 | 1.0 | 98.59 | — | 181 / +2.1 ms | 2 | Peak 99.21%, UR 150, +2.7 ms (2025-03) |
| E | Kajiura Yuki - Run!Cat!Run! [Push!Exit!Push!!!!!] | 3.45 | 1.0 | **99.32** | — | **143 / −3.1 ms** | 2 | Old 100% chart (5× SS 2023–2025). 2025 plays: 99.7–100%, UR 82–127, mean −8.5 to +13 ms |

- **The keyboard change didn't move the timing.** Means of +2.1 and −3.1 ms are on time and inside the pre-break range on both charts. Keep the −30 ms offset.
- **UR is 20–30% wider than at peak**, down from 40–50% on Day 1. These charts are easier (3.0–3.5★ vs 3.8★) and Run!Cat!Run! is very familiar, so this is not yet a clean trend.
- One RT setting can't be compared with another until something is played on both.

Second set, same morning (09:23–09:28):

| Day | Map | SR | Rate / mods | Acc | MAX:300 | UR / mean | Miss | Note |
|---|---|---|---|---|---|---|---|---|
| E | 7K Regular Dan Stream Practice [0th] (Yuki wa Doko ni?) | 3.93 | 1.0 | **99.70** | — | 145 / +3.0 ms | 0 | Good pre-break plays 99.6–99.97%, UR 106–135 |
| A | 7k Jack Maps 2025.1 [chordjack Ascalon // reg2] | 4.82 | 1.0 | **98.92** | — | 171 / +2.3 ms | 6 | First jack chart on RT. Peak 99.69%, UR 123–141, mean −4.5 to +0.7 (2025-06/07). Last third later (+7.2 ms) |
| E | litmus* - Latch (Flip-Flop) [Spinner+] (`sl1`) | 3.78 | 1.0 | 98.36 | — | 194 / +1.0 ms | 1 | Day 1: 97.91%, UR 207, 4 miss. Peak 99.60%, UR 151. **Timing check passed:** +1.0 vs +0.6 ms |

- **Every play today was within ±3 ms.** Day 1 had +8 to +23 ms, but on harder charts (5.5–6.5★, plus XVOTO cold). At ≤4.8★ the lateness is gone.
- **Latch, the same chart on both days:** +0.4% acc, UR 207 → 194, 4 → 1 misses. A real but modest gain. Most of the "much better" feel comes from today's charts being at 3–4.8★.
- **UR is now 10–30% above peak** (stream 0th +15%, Ascalon +30%, Latch +28%), against +40–50% on Day 1.
- **Jacks on RT:** 98.92% at 4.82★ with no sign of sticky keys. Keep the config.
- ~~The plan's gate is met~~ **Withdrawn after the third set (below).** The ≥97% results were all on familiar charts.

Third set (09:34–09:47). Read from the replays with a scratch script, because `hiterr.py` doesn't flag mods and works only from scores.db, which osu! hadn't updated yet. For the HT play, timing is converted to real time (÷0.75).

| Day | Map | SR | Rate / mods | Acc | MAX:300 | UR / mean | Miss | Note |
|---|---|---|---|---|---|---|---|---|
| E | Manaka Takane - Once in my life [LovePlus+] (`sl0`) | 3.93 | 1.0 | 99.01 | 804:366 | 177 / −1.5 ms | 1 | No earlier replay. On time |
| E | Black Lotus - suffruti [ZOI] (`sl4`) | 5.29 | 1.0 | 90.68 | 950:839 | 279 / **+17.1 ms** | 41 | Peak 98.38%, UR 174, −7.3 ms (2024-03). 7.7% below peak |
| E | ETIA. - XVOTO [ZOI] (`sl3`) | 4.41 | 1.0 | 95.08 | 981:606 | 229 / **+12.4 ms** | 14 | Day 1: 93.31%, +13.6, UR 249. Peak 98.88%. Space column +20.1 ms |
| E | Hayata# - Blazing Blizzard -Frostbite- (`sl4`) | 4.89 | 1.0 | 92.27 | 846:535 | 276 / **+13.3 ms** | 18 | No earlier replay. Last third +24.5 ms (fading) |
| E | dandeless - bioluminescence [HEARTFUL] (`st3`) | 5.81 at HT (7.45 NM) | **HT (0.75x)** | 86.36 | 1394:1772 | 353 / **+21.8 ms** (real time) | 124 | 186 → 139.5 BPM, ~22.6 notes/s even at HT. Late from the start (+12 → +17 → +20 map-time by thirds). NM in 2025: 88.96 / 89.03% |

- **The late bias isn't gone on dense stream converts.** Charts at 4.4–5.3★ came in at +12 to +17 ms and 90–95%. Today's on-time plays (±3 ms) were familiar charts or ≤3.9★. Day 2's "lateness gone at ≤4.8★" holds only for familiar charts.
- **XVOTO is slowly improving:** 93.31 → 95.08%, UR 249 → 229. The mean is still +12 ms.
- **Space is the latest column on every dense chart:** about 7–10 ms behind the other columns (XVOTO +20, Blazing +22, suffruti +23.5). Before the break it was about 4–5 ms behind. Day 1, before RT was turned on, showed the same gap, so it's the thumb, not the keyboard setting.
- **bioluminescence HT broke two plan rules:** Week 1 allows no maps under 95%, and the "too hard" rule is under 90% → lower the rate or drop the map. At 0.75x it was still 86%, so drop it for now. st3 is a push target for Phase 2 (C+0.8 to C+1.2★), not Week 1.
- **Re-entry test postponed** under the Day 2 rule: 4.0–4.5★ converts are not yet at ≥97% (XVOTO 95.08%). suffruti at 5.29★, 7.7% below peak, suggests chart 1 (5.54★) would hit the 4% rule at once. **Gate:** XVOTO, or another 4.0–4.5★ stream convert, at ≥97%.
- **Revised provisional C ≈ 4.0–4.2★ for unfamiliar converts.** Familiar charts hold up to 4.8★ (Ascalon chordjack), so C differs by skill axis.

Fourth set (09:56–10:04):

| Day | Map | SR | Rate / mods | Acc | MAX:300 | UR / mean | Miss | Note |
|---|---|---|---|---|---|---|---|---|
| E | Kuwagata - Colour My Sky [Cartelet] (`sl3`) | 4.87 | 1.0 | 95.73 | 1435:853 | 244 / +4.7 ms | 17 | Peak 98.85%, UR 175. Thirds −4.4 / +2.4 / **+16.0** ms |
| E | Lime - Chronomia [ANOTHER7] (`sl2`) | 4.82 | 1.0 | 95.79 | 1083:542 | 235 / +5.2 ms | 16 | 227 BPM. Peak 98.29%, UR 190, −4.8 ms |
| E | Est - Like an Orange -Hope- (`sl2`) | 4.72 | 1.0 | 96.74 | 738:431 | 209 / +8.3 ms | 13 | Peak 99.47%, UR 145. Thirds +3.5 / +9.6 / +11.8 |

**Morning session summary (2026-12-10).** 13 plays, about 50 minutes (replay times 09:15–10:04). This is above Week 1's 30–45 min/day.
- **Late bias is shrinking.** The last three 4.7–4.9★ charts were +5 to +8 ms late and 2.5–3% below peak. The 4.4–5.3★ set before them was +12 to +17 ms late.
- **The hits drift later toward the end of each map** (Colour My Sky last third +16 ms, Blazing Blizzard +24.5, Like an Orange +11.8). Hands tire within a 2–3 minute map, which fits 16 months off. The stamina finisher starts in Week 2.
- **The lag is in the left hand plus Space, not Space alone.** On every dense chart today, columns 1–4 average about 5–8 ms later than columns 5–7 (Like an Orange: L +9.8 / +15.0 / +10.1 / Space +12.1 vs R +3.8 / +6.4 / +1.2). Before the break the gap was about 0–3 ms. Track it as **L–R gap** at the weekly review.

**Focus for the next session (later on 2026-12-10, a short second session):**
1. **20–30 minutes at most.** With this morning, that totals ~75 min against Week 1's 30–45; Day 3 is "rest or 20 easy minutes". If the hands or forearms feel tired, skip it.
2. **Warm-up, 2–3 maps at 3.0–3.5★** (シグナルほっぴんぐ, Run!Cat!Run!), ≥98%. These don't count.
3. **Main block: 4–5 unfamiliar chordstream/jumpstream converts at 3.9–4.4★** (sl1–sl3), aiming for 95–97%. Count thin fast speed maps as SR +0.8, so take those at ≤3.6★ SR. Cues: hit on the beat by listening, not by reacting to the notes. Make left-hand and Space notes land with the right hand.
4. **One XVOTO try** at the end of the main block, as the gate for the re-entry test (≥97%). That will be its 2nd play today, within the 2–3 a day limit.
5. **No maps above 4.5★, and no HT pushes.**

Evening set (20:22–20:51, ~30 min). Acc and judgements are from scores.db; timing from the replays (`hiterr.py`, `sections.py`). Peak = best earlier replay of the same chart.

| Day | Map | SR | Rate / mods | Acc | MAX:300 | UR / mean | Miss | Note |
|---|---|---|---|---|---|---|---|---|
| E | Camellia - Final Flash Flight [Hard] | 3.02 | 1.0 | 98.41 | 784:452 | 181 / +3.9 ms | 5 | Warm-up. Peak 99.80%, UR 144 |
| E | Program invocation of love [koi] | 4.01 | 1.0 | 98.55 | 611:403 | 199 / +4.7 ms | 0 | Familiar. Peak 99.69%, UR 153 |
| E | 宵桜回廊 [ANOTHER] (`sl3`) | 4.05 | 1.0 | 95.90 | 914:604 | 239 / +7.4 ms | 15 | Unfamiliar. Stream sections 93.7% (10 of 15 misses), chordstream 97.9% |
| E | Electric Emotion [YoitherEASY] (`sl3`) | 4.76 | 1.0 | 95.37 | 967:629 | 243 / +3.3 ms | 26 | Peak 98.90%, UR 171, −5.4 ms. Stream 93.9% (17 misses), chordjack 92.4% (peak 99.2%) |
| E | TAK/A-zert - Trinity [Maniac] (★5 ≈ `sl3`) | 4.77 | 1.0 | 92.90 | 652:483 | 268 / **+13.1 ms** | 21 | Peak 98.30%. Thirds +2.6 / +15.0 / +21.8. Chordstream (22.9 nps) 87.9%, stream 92.9% |
| E | Ayatsugu Otowa - Shiny! [The scent of sun] | 4.85 | 1.0 | **97.01** | 1363:942 | 201 / **+11.7 ms** | 3 | Peak 99.11%, −8 to +6 ms. 88 s of chordstream at 96.5%; chordjack 99.6% (= peak). Thirds +3.3 / +14.4 / +17.4 |
| E | YOASOBI - Sangenshoku (YUPPUN) [Bracket] 0.95x (7777 pack 26) | 5.02 at HT (6.42 NM) | **HT** | 92.29 | 3077:2551 | 240 / **+17.3 ms** (real time) | 45 | ~22 nps at HT for 5.4 min. Mean by minute +10.5 / +16.4 / +14.8 / +22.1 / +23.5 |

**Where the timing breaks (all 6 NoMod plays pooled, mean hit error by local density, ±1 s window):**

| Notes/s | 1st third of map | 2nd third | Last third |
|---|---|---|---|
| < 12 | −3.5 | −0.9 | −0.5 |
| 12–16 | +2.2 | +1.4 | +3.1 |
| 16–20 | +5.3 | +11.6 | +12.3 |
| 20–24 | +5.8 | +15.9 | +20.2 |
| 24+ | — | — | +28.5 |

- **Speed wall at about 16 notes/s.** Below it, hits are on time on every chart tonight. Above it they go 11–20 ms late. That holds per chart too (Shiny +1.3 at 12–16 nps vs +15.7 at 20–24; Trinity −0.5 vs +19.0). This is the "lateness grows with note speed" from Day 1, now with a number on it.
- **Fatigue doubles it.** At the same 16–24 nps, the first third of a map is +5 to +6 ms and the last third +12 to +20. The hands keep up while fresh and fall behind after about a minute of dense notes. Sangenshoku shows it over 5 minutes: +10 → +23 ms at a steady 22 nps.
- **The left hand (S D F + left thumb on Space) runs 3–6 ms behind the right** at 12–24 nps (L +4.7 / R −1.4 at 12–16; +11.8 / +6.8 at 16–20; +17.3 / +14.6 at 20–24). That's the same gap as this morning. **Most of it is the thumb:** at 12–16 nps the left fingers are +3.0 and Space +10.0. Space is latest when it's a single note in a stream (+25.5 ms at ≥12 nps). Space is +17 to +19 ms with one hand's notes, and +9.4 in chords with both hands. Space in the row doesn't delay the left fingers (+10.8 vs +9.6). So the slow motion is the thumb tapping on its own between the left fingers' notes.
- **Misses come from thin stream more than chords:** fast 1–2-note rows at 11–15 rows/s (宵桜回廊 10/15 misses in stream, Electric Emotion 17/26). Chordstream and chordjack held up better (Shiny chordjack = peak, Program 0 misses).
- **Gate not met:** 宵桜回廊, an unfamiliar 4.05★ sl3, gave 95.90%. XVOTO wasn't retried. Re-entry test stays postponed. C ≈ 4.0–4.2★ unchanged.
- **Off-plan:** three maps above 4.5★ (Electric Emotion, Trinity, Shiny) and an HT push (Sangenshoku). Trinity (92.90%) and Sangenshoku (92.29%) are under Week 1's 95% floor. Day total ≈ 80 min against 30–45.

Late set (20:58–21:14), single dan-practice songs, all familiar charts. Acc from the replay headers (scores.db hadn't saved the last two yet).

| Day | Map | SR | Rate / mods | Acc | MAX:300 | UR / mean | Miss | Note |
|---|---|---|---|---|---|---|---|---|
| E | cosMo@BousouP - Oceanus [jakads' Another] | 5.00 | 1.0 | 95.43 | 1045:667 | 250 / +6.2 ms | 13 | Peak 98.52%, UR 193, −0.6 ms. Thirds −3.7 / +8.0 / +14.2. Stream 93.0% (peak 98.2%), chordstream 95.0% |
| E | Hi Kara Kaori "Mizu Hasu" -Geki- [Lv.07] | 4.91 | 1.0 | **97.99** | 1224:569 | 211 / +2.0 ms | 6 | Peak 99.39%, UR 170. Chordstream 97.5% |
| C | 7K Regular Dan Speed Practice [2nd] (Hesperides) | 4.69 | 1.0 | **97.65** | 1090:592 | 213 / +1.1 ms | 9 | Peak 99.18%, UR 172. Stream 97.1% (8 of 9 misses), chordstream 98.6% |
| B | 7K Regular Dan Tech Practice [3rd] (Electro Peaceful) | 5.13 | 1.0 | 96.23 | 1004:719 | 237 / **+8.8 ms** | 4 | Peak 98.96%, UR 171. **Still ≥96% (pre-break Tech axis = 3rd).** Thirds +1.6 / +7.1 / +17.7, Space column +16.5. Chordstream 95.0% |

- **All four ≥95%**, the best set of the day. Speed 2nd and Tech 3rd are 1.5–2.7% below peak.
- **Dense parts are closer to on time, because everything moved earlier.** Pooled by density: <12 nps −10 ms, 12–16 −2, 16–20 +4, 20–24 +10, 24+ +16 (evening set: −2, +2, +10, +15, +28). The light parts are now ~10 ms *early*. The gap from light to dense (about 23 ms) is the same as in the evening. So you are hitting earlier overall (good, probably the "hit on the beat" cue plus warm-up), but the hands still slow down as density rises. Don't move the offset: the early light parts and late dense parts would both stay.
- **Fatigue within a map unchanged:** at 20–24 nps, first third +4.5, last third +12.6 ms. Oceanus and Tech 3rd lost most in their last third.
- **Left thumb on Space confirmed as the late finger.** At ≥12 nps, Space with left-finger notes is +6.5 ms, with both hands +6.8; alone or with right-hand notes only, +17.1. Left hand incl. thumb vs right: +2 to +5 ms at 16+ nps.
- **Misses are again in thin stream** (Oceanus stream 93.0%, Speed 2nd 8 of 9 misses in stream).
- Day total ≈ 115 minutes (Week 1: 30–45/day). Day 3 is a rest day.

**Focus for Day 3 (2026-12-11):** the plan's rest day, or 20 easy minutes at most.
- If you play: only maps whose densest parts stay under ~16 nps (roughly ≤4.0★ converts), on time, ≥97%. Cue: keep the left thumb resting on Space and press it on the beat, like a fourth left finger, not as an afterthought to S D F.
- From Day 4, on speed days, add a few maps with lots of single Space notes in streams (rolls and trills through the centre column), so the left thumb gets reps.
- From Day 4: **speed practice just over the wall.** Thin stream converts with 16–19 nps sections at 0.9x (osu-trainer) until ≥96%, then 1.0x. Not 20+ nps yet. One map at a time, stop when the third-by-third drift passes +10 ms.
- Stamina stays for Week 2 (the stamina finisher). No more 5-minute HT chordstream in Week 1.

**Chart picks for Days 3–4, from the Stratosphere collection (sl0–sl6), made 2026-12-10.** All 663 charts were scanned with [`tools/collscan.py`](../tools/collscan.py); the full analysis is in [08-stratosphere-charts.md](../research/08-stratosphere-charts.md). 429 have never been played, and none has more than 10% LNs. Charts whose BPM changes by more than 10% were left out. "Peak" is the densest ±1 s window, in notes/s. "Wall" is the share of notes in 16–19 notes/s windows. eSR is SR plus the plan's skill offset (C ≈ 4.0–4.2, so consolidation is eSR 3.7–4.2).

Day 3 (optional, at most 20 minutes). Every chart stays at or below ~16.5 notes/s at its densest:

| # | Chart | Level | SR / eSR | Why |
|---|---|---|---|---|
| 1 | KB_Ondin - Chit-Chat [7Key Another] | sl0 | 3.37 | Warm-up. Familiar: 98.72% pre-break |
| 2 | litmus* + Sound Souler - TwoPhace [SP Another] | sl0 | 3.47 | Warm-up. Familiar: 99.57% pre-break |
| 3 | 7mai - Boxel Adventure | sl0 | 3.31 / 4.1 speed | New. 93% thin stream at 195 BPM, peak 15.5 notes/s. **97 single Space notes a minute**, the most in the collection: the thumb drill at a speed where it can be on time |
| 4 | ag obj.screw - Right Back | sl0 | 3.33 / 4.0 tech | New. Rhythm changes every row (rhy 89), peak 16.5 |
| 5 | Lokan - Anger Control [ANOTHER] | sl0 | 3.35 / 4.15 speed | New. Stream, peak 16.5 |

Day 4 (Week 1 Days 4–5 template, about 40–45 minutes, 11 plays):

| Block | Chart | Level | SR / eSR | Peak / wall | Why |
|---|---|---|---|---|---|
| Warm-up | Chit-Chat, TwoPhace (as on Day 3) | sl0 | 3.4 | ≤16 | Don't count |
| Consolidation: speed | Boxel Adventure | sl0 | 3.31 / 4.1 | 15.5 / 0% | Thumb reps (see Day 3) |
| Consolidation: tech | Right Back | sl0 | 3.33 / 4.0 | 16.5 / 0% | Irregular rhythm at low density |
| Consolidation: jack | マフラーアカペンギン - Garefowl[Another] | sl0 | 3.50 / 3.9 | 17.5 / 2% | 30% of its time is chordjack/jack, the most among new charts at this SR (Stratosphere has few jack charts) |
| Consolidation: chordstream | Sakamiya - 翼の折れた天使たちのレクイエム [Another] | sl0 | 3.87 / 3.87 | 19.0 / 44% | Chordstream led, nothing above 19 |
| Consolidation: chordstream | Est - Dog Ear [ZOI] | sl1 | 4.21 / 4.21 | 21.0 / 25% | Chord-heavy (2.1 notes a row), 1% above 19. Top of the band |
| Over the wall: speed | HOUJIROU - H∀TE [ANOTHER] | sl0 | 3.81 / 4.6 | 18.5 / 22% | 70% single notes at 160 BPM. The simplest wall drill: thin stream that tops out at 18.5 |
| Over the wall: speed | EBIMAYO - GOODWORLD [A] | sl0 | 3.85 / 4.65 | 19.0 / 36% | Thin stream at 165 BPM, 57 single Space notes a minute |
| Over the wall: speed + tech | 帽子屋 - ALICE IN PICOPICO NIGHT (SP Another) | sl0 | 3.81 / 4.5 | 18.5 / 26% | 270 BPM with rhythm changes, 67 single Space notes a minute |
| Gate | ETIA. - XVOTO [ZOI] | sl3 | 4.41 | 23.5 / 30% | One try, end of the main block. ≥97% opens the re-entry test |

- The three wall maps are at eSR 4.5–4.65, above C on purpose: their dense parts sit in the 16–19 notes/s band where hits went late, and **nothing in them goes past 19**. Play them at 1.0x (no rate tool needed). Expect 93–96%. Under 93% on the first try, replay it once and then move on. Don't go over 3 tries a day.
- For each wall map, the measure is timing: on time in the 16–19 parts, and no drift through the map. I'll read it from the replays (`hiterr.py`, `sections.py`).
- **Day 2 section numbers checked after a `sections.py` fix (2026-12-10 evening):** the bug mislabelled bars in some converts with a timing line on every bar. None of the Day 2 charts was affected: they split into the same bars, and 宵桜回廊, Electric Emotion, Oceanus and Shiny reproduce the logged per-section accuracies exactly.
- Cues: thumb rests on Space and hits it on the beat like a fourth left finger. Listen to the beat rather than reacting to the notes.
- Backups if a chart doesn't feel right. Speed: Anger Control 3.35, Blood Castle -Bloody- 3.95 (peak 20.5). Chordstream: Disco Balls -Twilight- 4.10. Jack: kohaxy - Out Low 3.79 (thin jack). Tech: Kiss in the dark [SP ANOTHER] 3.62.

## Weekly reviews

### Week 1 review
- New C:
- Weakest axis:
- Mean hit error / offset change:
- UR trend:
- Hands:
- Knock list changes:
