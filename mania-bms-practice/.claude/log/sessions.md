# Session log

Goes with [the training plan](../plan/training-plan.md). Short notes are fine. After playing, run `/log-session` on the PC with the osu! folder ([skill](../skills/log-session/SKILL.md)): it reads the replays with [`tools/sessionreport.py`](../tools/sessionreport.py) and files the set here. Or fill this in yourself.

**Current values** (update at the weekly review)

| Item | Value |
|---|---|
| Plan week / phase | Week 1, Phase 1 (derust). Started 2026-12-09 |
| Comfort SR **C** | **≈ 5.2★, set by the re-entry test on 2026-12-12** (chart 1 97.00%, chart 2 New World 97.62%, chart 3 Materialize Extra 91.20%: stop). **2026-12-13: new charts 98.1–98.5% at eSR 5.0–5.1 and 96.2–96.6% at 5.3, day 1 of 2 for the +0.2★ rule.** By axis: chordstream higher (energy night 95.43% at eSR 6.04), jack lower when the jacks are ~130 ms or faster (Arcadia's 125 ms bursts 69.6%). Was 3.8★ on 12-09, about 5.9★ at the break (July 2025) |
| Scroll speed / universal offset | 35 (BPM scaling off) / −30 ms |
| Knock list | Jack: HaL feat. riri - Arcadia -幻眠る- (`sl9`, 6.00). 2026-12-13: 93.42%, its 125 ms chordjack bursts 69.6%. Measure the bursts, not the total |
| Mean hit error / UR (replay) | **2026-12-13 (11 plays, 3.4–5.3★): first third on time up to 24 nps (16–20 0.0, 20–24 +2.7), last third +9 to +12. Space alone at ≥12 nps +12.6 (12-12 +27.5). Left fingers 7–9 ms behind the right at 12–24 nps (12-12 4–6), mostly S and D.** Since 12-10: on time below ~16 nps, late above it, the last third later than the first. At peak: about −5 to +6 ms, UR 150–210 |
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

### Day 3 — 2026-12-11
Minutes: ~60 · Hands: not tired (player, 20:28) · The planned rest day, used for the Day 4 chart list instead (all but Dog Ear), then three familiar and two new 5–5.5★ charts, and one 4.65★ to finish.

Evening set (19:32–20:02, ~30 min). Acc and timing from the replays (`sessionreport.py`, `sections.py`). Peak = best earlier replay of the same chart.

| Day | Map | SR | Rate / mods | Acc | MAX:300 | UR / mean | Miss | Note |
|---|---|---|---|---|---|---|---|---|
| E | KB_Ondin / Tamago&WHO - Chit-Chat [7Key Another] (`sl0`) | 3.37 | 1.0 | **97.56** | 880:501 | 217 / +6.0 ms | 2 | Warm-up. Peak 98.72%, UR 165, −9.4 ms (2024-03). Thirds +0.8 / +6.5 / +10.8 |
| E | litmus* + Sound Souler - TwoPhace [SP Another] (`sl0`) | 3.47 | 1.0 | **97.74** | 774:465 | 209 / +4.4 ms | 6 | Warm-up. Peak 99.57%, UR 140, +1.2 ms (2024-03). Thirds +0.6 / +8.4 / +4.2 |
| C | 7mai - Boxel Adventure (`sl0`) | 3.31 | 1.0 | **97.40** | 886:464 | 214 / −1.2 ms | 8 | New. Thumb drill: Space +10.6 vs left fingers −1.7, right −5.7 |
| B | ag obj.screw - Right Back (`sl0`) | 3.33 | 1.0 | **98.92** | 766:344 | 174 / −6.5 ms | 0 | New. Full combo. Space −2.5, on time with the fingers |
| A | マフラーアカペンギン - Garefowl [Another] (`sl0`) | 3.50 | 1.0 | **98.46** | 828:371 | 189 / −3.3 ms | 5 | New |
| C | HOUJIROU - H∀TE [ANOTHER] (`sl0`) | 3.81 | 1.0 | 96.08 | 779:506 | 228 / **+10.3 ms** | 9 | New, wall map (eSR 4.6). Thirds +6.2 / +4.2 / **+20.4**. Space +24.2. Stream 95.4%, chordstream 94.8% |
| E | Sakamiya feat.前野 - 翼の折れた天使たちのレクイエム [Another] (`sl0`) | 3.87 | 1.0 | **97.99** | 942:481 | 187 / +6.5 ms | 7 | New. Chordstream |
| C | EBIMAYO - GOODWORLD [A] (`sl0`) | 3.85 | 1.0 | 96.66 | 859:545 | 223 / +5.7 ms | 11 | New, wall map (eSR 4.65). Thirds −0.5 / +6.5 / +11.1. Stream 96.3% (7 of 11 misses), chordstream 94.8% |
| C | 帽子屋 - ALICE IN PICOPICO NIGHT (SP Another) (`sl0`) | 3.81 | 1.0 | 96.35 | 840:448 | 226 / +6.8 ms | 7 | New, wall map (eSR 4.5). Thirds +2.0 / +6.4 / +12.1. Space +17.3. Stream 95.9%, chordstream 96.3% |
| E | ETIA. feat. Jenga - XVOTO [ZOI] (`sl3`) | 4.41 | 1.0 | **98.25** | 1217:506 | 188 / +1.3 ms | 6 | **Gate met.** Peak 98.88%, UR 180, −2.3 ms (2025-04). Since return 93.31, 95.08. Thirds flat (+1.9 / +0.6 / +1.3). Chordstream **97.1%** (12-10: 92.7%, peak 98.3%), stream 99.8% and jack 99.1% = peak |

**Pooled timing, 10 plays (mean hit error, ms):**

| Notes/s | 1st third | 2nd third | Last third | L fingers | Space | R fingers |
|---|---|---|---|---|---|---|
| < 12 | −3.5 | −0.2 | +0.2 | −1.2 | +3.7 | −3.9 |
| 12–16 | +1.8 | +3.7 | +4.4 | +4.0 | +11.8 | −0.6 |
| 16–20 | +7.6 | +8.0 | +14.5 | +9.9 | +22.3 | +8.7 |
| 20–24 | (23 hits) | +6.4 | +7.5 | +9.1 | +16.9 | +4.3 |

- **XVOTO 98.25%, the best result since the return.** It's within 0.6% of peak, with UR 188 vs 180 and the mean on time (+1.3 ms), and there's no drift through the map. Its chordstream went from 92.7% to 97.1% in one day. This is the gate set on Day 2, so the re-entry test is open.
- **Every play was ≥96%, and all 8 new charts were ≥96% on the first try.** The three wall maps (eSR 4.5–4.65) gave 96.1–96.7%, above the expected 93–96%.
- **The speed wall hasn't moved.** Hits are on time below 16 notes/s (−3.5 to +4.4 ms) and +8 to +15 ms late at 16–20, the same as on 12-10. **Fatigue drift is unchanged too:** at 16–20 nps, first third +7.6, last third +14.5. All three wall maps passed the +10 ms drift mark in their last third (H∀TE +20.4). So their accuracy is fine, but their timing isn't yet.
- **The thumb is still the late finger.** At ≥12 nps, Space is +20.0 ms alone, +18.0 with right-hand notes only, +13.3 with left-hand notes and +4.9 with both hands (12-10: +17 alone, +6.5 with the left fingers). On Boxel Adventure, the thumb drill, Space ran 12 ms behind the left fingers even though the chart never goes above 15.5 nps. One session wasn't expected to fix it. Without the thumb, the left fingers are 1–5 ms behind the right (12-10: 3–6 ms).
- **Misses are again in thin stream** (GOODWORLD 7 of 11), not chords.
- **Plan checks:** none under 95%, 1 play per chart, ~30 min (Week 1 budget 30–45; Day 3 was meant to be rest or 20 easy minutes). Every chart was on the plan's list. **C rule met:** ≥96% on 3+ maps at or above the top of the band on two days (12-10: Program 4.01, Like an Orange 4.72, Mizu Hasu 4.91, dan Speed 2nd and Tech 3rd; 12-11: Boxel 4.1 eSR, Right Back 4.0, XVOTO 4.41 and the three wall maps). **C +0.2★ → ≈ 4.2–4.4★.**

Second set (20:08–20:16, ~8 min), straight after the first. All three are familiar charts (1–5 earlier passes each), played once at 1.0x.

| Day | Map | SR | Rate / mods | Acc | MAX:300 | UR / mean | Miss | Note |
|---|---|---|---|---|---|---|---|---|
| E | HOLY SAMBA MASTER 佐藤 -SATOH- - ホーリーサンバランド [White Another] (`sl4`) | 5.08 | 1.0 | 96.53 | 1336:831 | 233 / +3.8 ms | 11 | Peak 98.78%, UR 174, −6.3 ms (2024-03); 96.85% in 2025-02. Chordstream 95.4% (peak 99.0%), stream 95.7%, chordjack 96.7% (peak 100%) |
| E | anubasu-anubasu - Materialize Anything [Black Another] | 5.54 | 1.0 | **97.00** | 1257:583 | 211 / +5.4 ms | 8 | **Re-entry chart 1.** Peak 99.11%, UR 150, −4.0 ms (2025-06): **−2.1%**, inside the 4% rule. Chordstream 98.0% (peak 99.1%), **chordjack 93.8%** (peak 98.8%). Thirds +1.5 / +3.9 / +10.9 |
| E | れおん - Kirby in Luminous Land (short ver.) [ZOI] (`sl6`) | 5.27 | 1.0 | 94.25 | 1199:617 | 260 / +6.2 ms | 29 | Peak 97.44%, UR 211, −2.8 ms (2025-02). Thirds −6.8 / +6.8 / **+18.8**. **Stream 87.3%** (23.7 nps; peak 93.7%, 14 of 29 misses), chordstream 93.9% (peak 97.1%) |

- **Familiar 5.1–5.5★ charts are now 2–3% below peak.** On Days 1–2 they were 6–12% below (空想都市 5.50★ 91.48%, RENAISSANCE 5.82★ 86.13%, suffruti 5.29★ 90.68%). Today it's Materialize Black Another 5.54★ **97.00%**, Holy Sambaland 5.08★ 96.53%, Kirby 5.27★ 94.25%. That's the biggest single jump since the return.
- **Re-entry chart 1 counts.** It was one try, NoMod, after a 35-minute warm-up, and it came in 2.1% below peak. So the test goes on to chart 2 (New World) next time.
- **The timing curve is the same as the 12-10 late set:** <12 nps about −6 ms, 16–20 about 0, 20–24 +4 to +12, 24+ +10 to +19. Dense parts still land ~23 ms later than light parts, and the last third is still later than the first. The light parts are early, so the "wall" shows up at 20 nps instead of 16 on these charts. That's the curve shifted earlier, not a faster wall. Space: +21.5 ms alone, +6.7 with both hands (unchanged).
- **What broke:** fast thin stream above 20 nps (Kirby stream 87.3%, peak 93.7%, so already the weakest section pre-break) and long chordjack (Materialize 93.8% vs 98.8%). Chordstream held up: 95–98%.
- **Off-plan:** three maps at eSR 5.1–5.5, which is the push band (C+0.7 to C+1.1). Week 1 has no push plays. Kirby (94.25%) is under Week 1's 95% floor. Day total ≈ 45 min, the top of Week 1's budget, on a planned rest day.

Third set (20:20–20:27, ~8 min). Two unfamiliar charts, first plays on record. Player: not tired yet.

| Day | Map | SR | Rate / mods | Acc | MAX:300 | UR / mean | Miss | Note |
|---|---|---|---|---|---|---|---|---|
| E | にっすぃー - dimension wanderer [ZOI] (`sl6`) | 5.43 | 1.0 | 96.44 | 1010:652 | 241 / +0.5 ms | 21 | **New, on time.** Chordstream 95.1% (23.4 nps), chordjack 95.2%, stream 94.8%, jack 100%. Thirds −6.8 / +3.3 / +5.0 |
| E | LisicA - イナリッチ [MONEY] (`sl9`) | 5.42 | 1.0 | 94.33 | 1317:862 | 258 / **+10.7 ms** | 30 | New. 21.6 s of chordstream at 25.2 nps: **92.5%** (14 of 30 misses). Stream 95.8%, chordjack 95.2%. Late from the start (+8.1 / +10.9 / +13.2). Space +19.3 |

- **dimension wanderer at 96.44% on sight, at eSR 5.43**, is the best unfamiliar result so far, about 1★ above the C set this morning. C for unfamiliar charts is probably above 4.2–4.4★. The re-entry test should settle it.
- **イナリッチ breaks where the wall says it would.** Its long chordstream runs at 25 nps, and timing there was +17 ms (pooled 24+ nps: +14 to +17 in every third). dimension wanderer's dense parts are shorter bursts, and it stayed on time.
- Pooled curve for the two: <12 nps −11 ms, 16–20 about 0, 20–24 +6 to +11, 24+ +14 to +17. Same shape as the second set: early in light parts, late in dense ones. Space +18 to +22 ms unless both hands are in the row (+6.8).
- **Off-plan:** two more push-band maps (eSR 5.4). イナリッチ (94.33%) is under Week 1's 95% floor. Day total ≈ 55 min against Week 1's 30–45, on a planned rest day, after ~115 min on Day 2.

Last play (20:34–20:35), one of the three suggested cool-down picks:

| Day | Map | SR | Rate / mods | Acc | MAX:300 | UR / mean | Miss | Note |
|---|---|---|---|---|---|---|---|---|
| E | HOUJIROU/obj_jakko - Soul of Deep-sea Fish [queER7] (`sl4`) | 4.65 | 1.0 | 96.92 | 1027:634 | 225 / +3.0 ms | 11 | New. Chordstream **97.1%** (24.7 s at 17.6 nps), stream 97.8%, light 95.4% (5 misses). Thirds −1.8 / +2.8 / +8.0. Space +13.6 |

- On time overall, and the chordstream held 97% for 25 seconds. That's a 4th unfamiliar chart ≥96% at eSR 4.5–4.65 today. Space was still the late column (+19.5 to +23.9 ms at 16–24 nps).

**Session summary (2026-12-11).** 16 plays, ~60 minutes (19:32–20:35), 14 of them ≥95%. The XVOTO gate is met, and re-entry chart 1 is done at 97.00%. Familiar 5–5.5★ charts are back to 2–3% below peak. Unfamiliar charts gave 96–97% at eSR 4.5–4.65 (5 charts) and 96.44% at 5.43★ (dimension wanderer). The timing slope from light to dense, the drift through a map and the late thumb haven't changed. Long chordstream above ~24 nps is where accuracy breaks.

**Focus for the next session (Day 4, 2026-12-12): re-entry test, charts 2–5.**
1. **Fresh hands only.** This was the 3rd playing day in a row (Day 2 ~115 min, Day 3 ~60). If your hands or forearms feel tired, rest on 12-12 and test on 12-13. Cap: 45 minutes.
2. **15-minute warm-up:** Chit-Chat, TwoPhace, Right Back, Garefowl at ≥98%. These don't count.
3. **Re-entry test charts 2→5, one try each, NoMod** (chart 1 done: 97.00%). Stop at the first chart more than 4% below its peak: under **95.0%** on New World [Black Another] (6.20★), **93.7%** on Materialize Anything [Extra] (6.53★, failed at 62% on Day 1), **93.6%** on Alice in Misanthrope, **89.5%** on Ascension to Heaven. I'll score each by section type and set C from the test.
4. **If there's time left, 2 consolidation maps at eSR 4.2–4.4:** Est - Dog Ear [ZOI] (`sl1`, 4.21, chord-heavy, not played yet) and Disco Balls -Twilight- (4.10). No wall maps on the test day.
5. **Next speed day:** H∀TE, GOODWORLD and ALICE again. The measure is timing, not acc: the last third within +10 ms of the first. Once all three pass, move to Blood Castle -Bloody- (3.95, peak 20.5). Kirby's 23.7 nps stream waits until those are on time. Cue unchanged: the thumb is a fourth left finger, and hits go on the beat.

**Plan change (2026-12-11, player's decision): volume ramp one step faster, plan v1.2.** Week 1 stays at 30–45 min. Then Week 2 60–75 min, Week 3 ~90 min, Week 4 1.5–2 h, all in 2 blocks. If the Section 1 fatigue or pain rule fires, go back to the v1.1 ramp.

### Day 4 — 2026-12-12
Minutes: ~38 · Hands: ? · 4th playing day in a row. Re-entry test day.

Afternoon set (13:54–14:10, ~16 min). Acc and timing from the replays (`sessionreport.py`), section types from `sections.py`. Peak = best earlier replay of the same chart.

| Day | Map | SR | Rate / mods | Acc | MAX:300 | UR / mean | Miss | Note |
|---|---|---|---|---|---|---|---|---|
| E | TamaDo - Triumphal Return [Hyper] | 3.41 | 1.0 | **98.42** | 1008:450 | 197 / +3.5 ms | 0 | Warm-up, full combo. First pass on record. 260 BPM |
| E | Colorful Sound Port - Fuujin Raijin [BMS LV.03 wawather [Jump Stream -Beginner-]] | 4.62 | 1.0 | **97.47** | 837:497 | 204 / +9.5 ms | 2 | Warm-up. Peak 99.46%, UR 165, −0.0 ms (2024-02). 47 s of chordstream at 20.2 nps: 97.0% (peak 99.3%), chordjack 96.9% (peak 99.5%). Space +19.4 |
| E | Kuwagata - Bittersweet Magic [Chocolate] (`sl2`) | 4.81 | 1.0 | **97.48** | 1146:445 | 196 / +4.4 ms | 9 | Warm-up. Peak 99.31%, UR 152, −0.3 ms (2025-05). Thirds −2.5 / +4.8 / +11.0 |
| E | nora2r - New World [Black Another] | 6.20 | 1.0 | **97.62** | 1330:642 | 189 / +4.1 ms | 18 | **Re-entry chart 2.** Peak 99.01%, UR 143, −5.5 ms (2024-03): **−1.4%**, inside the 4% rule. Chordstream 97.3% (peak 98.7%), chordjack 98.8% (peak 99.4%), **stream 85.4%** (79 notes, 6 misses; peak 95.4%). Thirds −4.7 / +3.8 / +13.1 |
| E | arranged by Yamajet / obj:980円の人 - Lapis -The Heavens Remix- [Max] (`sl5`) | 5.21 | 1.0 | 96.49 | 939:663 | 228 / +6.6 ms | 18 | **New, eSR 5.6–6.0.** Chordstream 98.6%, chordjack 96.7% (6 misses), stream 94.6% (5), light 97.2% (4). Thirds +5.0 / +5.9 / +8.9. Space +15.6 |

**Pooled timing, 5 plays (mean hit error, ms):**

| Notes/s | 1st third | 2nd third | Last third | L fingers | Space | R fingers |
|---|---|---|---|---|---|---|
| < 12 | −2.1 | −1.4 | +2.7 | −0.4 | +1.7 | −3.0 |
| 12–16 | 0.0 | −1.5 | +7.0 | +2.8 | +7.2 | −2.6 |
| 16–20 | +1.6 | +5.6 | +6.1 | +5.6 | +8.7 | +1.7 |
| 20–24 | +9.4 | +10.2 | +11.6 | +12.5 | +19.5 | +6.1 |
| 24+ | +4.9 (96 hits) | +16.8 | +18.4 | +16.6 | +15.2 | +16.1 |

- **Re-entry chart 2: 97.62%, 1.4% below peak.** Chart 1 was 2.1% below on 12-11. UR is 189 against 143 at peak (+32%). Most of the loss is in New World's short thin-stream bursts (31 nps for 1.4 s): 85.4% against 95.4% at peak. Chordstream and chordjack are within 0.5–1.5% of peak. The test goes on to chart 3.
- **Lapis on sight at 96.49%.** The chart table calls it speed (eSR 6.01). Its 381 chordjack notes make it a mix, and the plan's smaller-offset rule then gives eSR 5.6. Either way it's the highest unfamiliar eSR at ≥96% so far (dimension wanderer 5.43 on 12-11). With New World at 97.62% on 6.20★, C is likely well above the logged 4.2–4.4★. The test sets it.
- **The wall may have moved up toward 20 nps.** At 16–20 nps the hits were +1.6 / +5.6 / +6.1 ms by thirds (12-11: +7.6 / +8.0 / +14.5), and the light parts were at −2 ms, not shifted early as in the 12-11 late sets. Above 20 nps it's unchanged: +9 to +12 at 20–24, +17 to +18 at 24+. Today's charts were mostly chordstream, so check it on the thin-stream wall maps (H∀TE, GOODWORLD, ALICE) before counting it.
- **Drift through a map is unchanged on the longer maps:** New World −4.7 → +13.1 ms, Bittersweet Magic −2.5 → +11.0. Pooled at 12–16 nps, the last third is +7.0 against 0.0 in the first.
- **The thumb is still the late finger, and worse when alone.** At ≥12 nps Space is **+27.5 ms alone** (12-11: +20.0), +14.0 with left-hand notes, +14.5 with right-hand notes only, +4.7 with both hands. Without the thumb, the left fingers are 4–6 ms behind the right at 12–24 nps (12-11: 1–5).
- **Plan checks:** all 5 plays ≥96%, one play per chart, ~16 min. The warm-up was 3 maps in ~7 min, two of them at 4.6–4.8★, instead of 15 min of the listed ≤3.5★ charts; both still came in at 97.5%. **Off-plan:** Lapis (eSR 5.6–6.0) is push band or above (C+0.8 to C+1.2 = 5.0–5.6), and Week 1 has no push plays. It was played between charts 2 and 3 of the test.

**Focus for the rest of the day (or 2026-12-13 if your hands are tired):**
1. **About 30 minutes left** under today's 45-minute cap. If your hands or forearms feel tired, stop and finish the test on 12-13 after a 15-minute warm-up.
2. After a break of more than 20 minutes, warm up again with 1–2 maps at ≤4★.
3. **Re-entry charts 3→5, one try each, NoMod.** Stop at the first one under its floor: Materialize Anything [Extra] 6.53★ under **93.7%** (failed at 62% on Day 1), Alice in Misanthrope 6.69★ under **93.6%**, Ascension to Heaven 7.28★ under **89.5%**.
4. **No push maps until the test is done.** If there's time after it: Est - Dog Ear [ZOI] (`sl1`, 4.21) and Disco Balls -Twilight- (4.10).
5. Cues: the thumb is a fourth left finger, and short fast bursts stay on the beat.

Second set (14:12–14:18, ~6 min), straight after the first.

| Day | Map | SR | Rate / mods | Acc | MAX:300 | UR / mean | Miss | Note |
|---|---|---|---|---|---|---|---|---|
| E | Se-U-Ra - QSHELL －拒色のシェルル－ [ZOI] (`sl5`) | 5.74 | 1.0 | 96.15 | 1044:594 | 234 / +0.4 ms | 19 | **New, eSR 5.74 (chordstream), on time.** Chordstream 96.5%, chordjack 94.2%, stream 92.8%, jack 81.5% (27 notes, 4 misses). Thirds −3.6 / −0.9 / +5.7 |
| E | anubasu-anubasu - Materialize Anything [Extra] | 6.53 | 1.0 | 91.20 | 1288:833 | **301** / +6.3 ms | 62 | **Re-entry chart 3: stop.** Peak 97.72%, UR 186, −1.2 ms (2023-10): **−6.5%**, past the 4% rule (floor 93.7%). Day 1: failed at 62% of the notes. **Chordjack 89.5%** (1967 of 2545 notes, 49 misses, UR 323; peak 97.0%, UR 198), chordstream 91.8%, light 98.7%. Thirds flat (+6.2 / +6.7 / +6.0). Player: "really difficult, reading and timing aren't back to that level" |

- **The re-entry test stops at chart 3.** The ceiling is between New World (6.20★, −1.4%) and Materialize Extra (6.53★, −6.5%).
- **That step is bigger than the SR gap.** Materialize Extra is 77% chordjack: long sections at 23–30 notes/s with 3.8–4.4 notes a row and jacks at 134 ms. With the plan's jack offset its eSR is **6.9**, against 6.2 for New World. Its chordjack held up worst in every replay since the return (Black Another 93.8% on 12-11, here 89.5%).
- **The loss is spread, not late.** The mean is +6.3 ms and flat through the map. Centring the hits would add only 0.6% (91.76%). The UR in chordjack is 323 against 198 at peak. So it's the precision and reading of thick chords that isn't back, which fits what you felt. It isn't a late bias or fatigue.
- **QSHELL on sight at 96.15% and on time (+0.4 ms).** That's a 3rd unfamiliar chart at 96.1–96.5% at eSR 5.4–6.0 (with dimension wanderer and Lapis). Its jack (81.5%) and chordjack (94.2%) were its worst sections.
- **Plan checks:** Materialize Extra is under Week 1's 95% floor, but it's a test chart and the test stopped there as it should. **Off-plan:** QSHELL (eSR 5.74) is a push map played before the test was done.

**C from the re-entry test (2026-12-12): ≈ 5.2★.** Unfamiliar charts give 96.1–96.5% at eSR 5.4–6.0 and ~97% at 4.4–4.9. Familiar charts hold ≥97% up to 6.2★ (New World). Materialize Extra gives 91.2% at eSR 6.9. A line through those puts 97% at about 5.2 and 93% at about 6.4, which matches the plan's band widths (push = C+0.8 to C+1.2 at ~93%). **Jack is the weakest axis:** long chordjack sits 3–8% below peak, chordstream 0.5–1.5%.

New bands at C ≈ 5.2: warm-up 3.7–4.2, consolidation 4.9–5.2, push 6.0–6.4 (from Week 2).

Third set (14:37–14:51, ~14 min), after a ~20-minute break. For the HT play, timing is in real time; its section accuracies are from `sections.py`.

| Day | Map | SR | Rate / mods | Acc | MAX:300 | UR / mean | Miss | Note |
|---|---|---|---|---|---|---|---|---|
| E | Gekikara Mania - Deublithick [Insane] | 5.36 | 1.0 | 95.70 | 1158:638 | 236 / +5.9 ms | 13 | Familiar (1 pass). Peak 98.67%, UR 137, −2.0 ms (2024-03): −3.0%. 228 BPM. Chordstream 93.1% (peak 98.2%), stream 91.7% (peak 97.3%), light 99.1%. Thirds +0.5 / +2.0 / **+15.1**: the 25–27 nps stream and chordstream are all in the last 30 s |
| D | 7777's 7key practice pack 28 [Twin-Tails - Twintail Dreamer! (yukichang BPM200 Edit) [st3 Bracket]] | 5.79 at HT (7.43 NM) | **HT (0.75x)** | 94.34 | 3618:1695 | 239 / +8.4 ms (real time) | 91 | Stamina: 6027 notes, ~5 min, chordstream at ~27 nps real time for 10–19 s at a stretch. Only earlier pass: NM 88.13% (2025-04), so not comparable. Chordstream 91.1% (68 of 75 section misses), chordjack 96.9%, light 99.3%. Thirds +5.6 / +10.5 / +9.1 |

- **Deublithick: familiar, 3% below peak.** That's in line with the other familiar 5–5.5★ charts since 12-11 (2–3% below). The loss is in the dense ending, 25–27 notes/s stream and chordstream, which is the same wall as on 12-11 (Kirby 87.3%, イナリッチ 92.5% above 24 nps).
- **Fatigue drift shows at the same density:** at 20–24 nps Deublithick's hits were −2.1 ms in the middle third and **+18.5 in the last third**. At 24+ nps they were +16 to +25. Space alone at ≥12 nps: +24.3 ms (with other notes +7 to +9).
- **Twintail Dreamer at HT: 94.34% over 5 minutes**, with the late bias steady after the first third (+10.5 → +9.1 ms, no further drift). The misses are almost all in the long chordstream runs.
- **Plan checks:** day total ~38 min, inside today's 45-minute cap. **Off-plan:** Twintail Dreamer is an HT stamina map at 94.34%, under Week 1's 95% floor. The stamina finisher starts in Week 2, at about C−0.5★ (≈ 4.7) and NoMod, not at 5.8 on HT.

**Session summary (2026-12-12).** 9 plays, ~38 minutes (13:54–14:51, with a 20-minute break). Re-entry test: chart 1 97.00%, chart 2 97.62%, chart 3 91.20% (stop). C set to ≈ 5.2★. Unfamiliar charts at eSR 5.4–6.0 come in at 96.1–96.5%, and familiar 5–5.5★ charts are 2–3% below peak. Long thick chordjack is the clearest gap. Above ~24 notes/s, and in the last third of a map, hits still go 15–25 ms late. The left thumb is still late when it plays alone (+24 to +28 ms at ≥12 notes/s).

**Focus for the next session:**
1. **Rest on 2026-12-13.** Days 1–4 were played back to back (about 115, 60 and 38 minutes on the last three), and Week 1 has had no rest day yet.
2. **Next playing day (2026-12-14): Week 1 Days 4–5 template at the new C, 30–45 min.** Warm-up at 3.7–4.2 (Bittersweet Magic, Fuujin Raijin, XVOTO), then one consolidation map per type at eSR 4.9–5.3, new charts:
   - Jack: Hazel-D - Snow Black -Vendetta- (`sl2`, 4.50 / eSR 4.9), then mrt - Term of Atrophy [ANOTHER] (`sl5`, 4.87 / eSR 5.27)
   - Tech: suki - ファンファーレ [INSANE] (`sl4`, 5.09)
   - Speed: G.G - zodiac(ANOTHER7) (`sl2`, 4.22 / eSR 5.02)
   - Chordstream: Cosine - Is This Your Memory? [ZOI] (`sl4`, 5.08)
3. **Jack gets the extra slot** for now: chordjack maps on every playing day, with chord size going up before speed. Long chordjack at 0.85x is the repair drill when a section breaks.
4. Speed day: still H∀TE, GOODWORLD and ALICE for timing (last third within +10 ms of the first).
5. **Week 2 starts 2026-12-16** (60–75 min, 2 blocks, push plays at eSR 6.0–6.4). The Week 1 review is due on the rest day before it.

### Day 5 — 2026-12-13
Minutes: ~57 · Hands: ? · 5th playing day in a row (12-13 was planned as rest). The Day 4 focus list for 12-14, played a day early: all five consolidation picks, plus four other charts in the band. Then four of the Week 2 push maps.

Midday set (12:28–13:04, ~36 min). Acc and timing from the replays (`sessionreport.py`), section types from `sections.py`. Peak = best earlier replay of the same chart.

| Day | Map | SR | Rate / mods | Acc | MAX:300 | UR / mean | Miss | Note |
|---|---|---|---|---|---|---|---|---|
| E | HyuN - Infinity Heaven [Present] | 3.76 | 1.0 | **98.65** | 910:376 | 177 / +1.7 ms | 1 | Warm-up. Peak 99.07%, UR 161, +2.6 ms (2025-05) |
| E | Lime - Selenadia [Hard] | 3.35 | 1.0 | **98.92** | 1041:390 | 179 / +1.4 ms | 2 | Warm-up. Peak 99.64%, UR 147, −1.1 ms (2024-03) |
| C | eoll feat.白羽美依 - パステルプラネット [ZOI] (`sl2`) | 4.53 | 1.0 | 96.63 | 971:612 | 229 / +6.4 ms | 7 | New, eSR 5.33 (speed). Stream 97.5%, chordstream 95.4%, jack 91.9% (179 notes). Thirds +0.2 / +8.6 / +10.4. Columns 1–2 +10.2 / +15.8 |
| E | TAK/A-zert - Trinity [Maniac] (★5 ≈ `sl3`) | 4.77 | 1.0 | 94.24 | 655:520 | 257 / +6.5 ms | 24 | Peak 98.30%, UR 199, +3.7 ms (2025-05). 12-10: 92.90%, UR 268, +13.1 ms. Chordstream 91.7% (12-10 87.6%, peak 97.4%), stream 94.2% (93.8%, peak 98.0%). Thirds −5.6 / +8.7 / **+16.4**. Column 1 +15.9 |
| E | 卯月 - Blooming Jump! [SP あなざー] (`sl2`) | 4.75 | 1.0 | 96.47 | 1049:689 | 225 / +3.8 ms | 22 | Familiar (4 passes). Peak 98.94%, UR 166, −0.8 ms (2025-05): −2.5%. Chordjack 94.4% (peak 98.6%), chordstream 96.9% (peak 99.0%), stream 96.3% |
| A | Hazel-D feat. Ms.Valentine / obj: 0samil0 - Snow Black -Vendetta- [Finale] (`sl2`) | 4.50 | 1.0 | **99.45** | 1081:603 | 163 / +6.4 ms | 1 | New, eSR 4.9 (jack). Chordjack 99.3% (3–5-note chords, jacks at 168 ms), chordstream 99.6%. Thirds −3.0 / +7.7 / **+14.6** |
| B | suki - ファンファーレ [INSANE] (`sl4`) | 5.09 | 1.0 | 95.10 | 1131:621 | 266 / +3.2 ms | 17 | New, eSR 5.09 (chordstream with the tech flag; 5.8 if counted as tech). Chordstream 94.8% (10 misses; two 16 s runs at 23 nps), stream 93.2%. Thirds flat (+4.8 / +2.7 / +2.2). Columns 1–2 +12.9 / +10.8 |
| E | G.G obj:mattun - zodiac -Extra- (★11 ≈ `sl6`–`sl7`) | 5.28 | 1.0 | 95.28 | 1548:765 | 236 / +4.4 ms | 39 | New, eSR 5.28 (chordstream + chordjack). **Chordjack 98.5%** (4.4–4.7-note rows, jacks at 203 ms). Chordstream 93.2% (27 of 39 misses; the last 39 s at 24.7 nps). Thirds −4.7 / +5.1 / **+12.8** |
| C | G.G - zodiac(ANOTHER7) (`sl2`) | 4.22 | 1.0 | **98.10** | 932:449 | 195 / +4.6 ms | 1 | New, eSR 5.02 (speed). Stream 98.0%, chordstream 96.0%. Thirds +1.3 / +1.5 / **+10.9** |
| E | Cosine - Is This Your Memory? [ZOI] (`sl4`) | 5.08 | 1.0 | **98.53** | 1345:647 | 188 / −0.4 ms | 9 | New, eSR 5.08 (chordstream). **On time.** Chordstream 97.6%, chordjack 99.8%, stream 98.4%. Thirds −3.8 / +0.5 / +2.0 |
| A | mrt - Term of Atrophy [ANOTHER] (`sl5`) | 4.87 | 1.0 | 96.16 | 1153:642 | 234 / +5.8 ms | 19 | New, eSR 5.27 (jack). **Chordjack 92.7%** (14 of 19 misses; jacks at 130 ms, up to 70% of rows), chordstream 97.1%, stream 98.7% |

**Pooled timing, 11 plays (mean hit error, ms):**

| Notes/s | 1st third | 2nd third | Last third | L fingers | Space | R fingers |
|---|---|---|---|---|---|---|
| < 12 | −3.1 | −0.4 | +2.9 | +0.1 | −1.0 | −2.0 |
| 12–16 | −3.4 | +2.9 | +3.4 | +4.1 | +3.8 | −3.0 |
| 16–20 | 0.0 | +5.9 | +9.4 | +8.4 | +5.5 | +0.7 |
| 20–24 | +2.7 | +7.9 | +12.0 | +12.7 | +9.0 | +3.6 |
| 24+ | +11.9 (220 hits) | +14.5 | +12.1 | +17.5 | +9.6 | +8.0 |

- **The consolidation band holds at C ≈ 5.2.** New charts gave **98.10% and 98.53% at eSR 5.02–5.08** (zodiac ANOTHER7, Is This Your Memory?) and 96.2–96.6% at 5.27–5.33 (Term of Atrophy, パステルプラネット). All 9 non-warm-up charts were ≥95% except Trinity, and all 7 new ones were ≥95% on the first try.
- **The jack gap is jack speed, not chord size.** Thick chords at slow jack speed held: zodiac Extra chordjack 98.5% with 4.4–4.7-note rows at 203 ms, Snow Black 99.3% at 168 ms, Is This Your Memory? 99.8% at 180 ms. At **130 ms** (Term of Atrophy) chordjack fell to **92.7%**, which is the speed where Materialize Extra broke on 12-12 (134 ms, 89.5%). The Jack dan songs sit at 104–124 ms.
- **The thumb caught up; the left fingers fell behind.** Space alone at ≥12 nps was **+12.6 ms** (12-12 +27.5, 12-11 +20.0), with left only +5.8, right only +7.8, both hands +3.0. The Space column is now earlier than the left fingers at every density. But the left fingers are **7–9 ms behind the right** at 12–24 nps (12-12: 4–6, 12-11: 1–5), mostly columns 1–2 (S, D): +10 to +16 ms on パステルプラネット, Trinity, ファンファーレ, Blooming Jump and Term of Atrophy.
- **Fresh hands are on time up to 24 nps; the drift through a map is the bigger problem now.** First third: 16–20 nps 0.0, 20–24 +2.7 (12-12: +1.6, +9.4). Last third: +9.4 and +12.0. 5 of 11 maps passed +10 ms in their last third (Trinity +16.4, Snow Black +14.6, zodiac Extra +12.8, zodiac ANOTHER7 +10.9, パステルプラネット +10.4). Snow Black did it at 15 nps.
- **Misses are in long chordstream above 23 nps and in fast chordjack,** not thin stream: zodiac Extra 27 of 39 in chordstream, ファンファーレ 10 of 17, Term of Atrophy 14 of 19 in chordjack. Thin stream was 96–99% on 5 of the 7 charts that have it.
- **Trinity, repeated:** 92.90 → 94.24%, mean +13.1 → +6.5 ms, UR 268 → 257, chordstream 87.6 → 91.7%. Still 4.1% below peak, the furthest of any familiar chart under 5★. Blooming Jump (−2.5%) is in line with the other familiar charts.
- **Plan checks:** 11 plays, ~36 min (Week 1: 30–45). One play per chart. One under the 95% floor (Trinity, 94.24%), none under 90%. Every map in the warm-up or consolidation band (eSR 4.75–5.33). No push plays, no dan. **C rule, day 1 of 2:** ≥96% on 4 different new maps at eSR 5.02–5.33. One more such day → C 5.4. **Off-plan:** 12-13 was the planned rest day, so Week 1 had no rest day across its 5 playing days. The listed warm-up (Bittersweet Magic, Fuujin Raijin, XVOTO) was swapped for Infinity Heaven and Selenadia, and four charts were added to the list (all in the band).

Late play (13:14–13:16), the first of the Week 2 push picks, tried early:

| Day | Map | SR | Rate / mods | Acc | MAX:300 | UR / mean | Miss | Note |
|---|---|---|---|---|---|---|---|---|
| E | HaL feat. riri - Arcadia -幻眠る- (`sl9`) | 6.00 | 1.0 | 93.42 | 1053:680 | 273 / +3.2 ms | 41 | New, eSR 6.0 (chordstream), push band. Chordstream 94.2% (1610 notes, 23 misses), **chordjack 69.6%** (129 notes, **16 misses**, UR 534), light 99.6%. Thirds +0.7 / +0.5 / +8.3 |

- **The two chordjack bursts decide the chart.** Each is 1.9 s at 34 nps, 4–5-note chords, with jacks at **125 ms** (1/4 at 120 BPM). They hold 6% of the notes and 39% of the misses. At chordstream accuracy they would add about 1.6%, so the rest of the chart plays at about 95%. Player: this pattern was hard before the break too, which fits the pre-break Jack axis (5th, the lowest with Tech, and Overworld 88.55% at 104 ms).
- **Same jack speed as the other breaks:** Term of Atrophy 130 ms (92.7%), Materialize Extra 134 ms (89.5%), Arcadia 125 ms (69.6%). Chordjack at 168–203 ms is 98.5–99.8%.
- 93.42% is on the push target (~93%), so it isn't a failed push. **Off-plan:** a push play in Week 1, and under the 95% floor (expected for a push map).

Second push play (13:20–13:22):

| Day | Map | SR | Rate / mods | Acc | MAX:300 | UR / mean | Miss | Note |
|---|---|---|---|---|---|---|---|---|
| E | KAH - energy night [JOY] (`sl7`) | 6.04 | 1.0 | 95.43 | 1346:777 | 243 / −3.1 ms | 36 | New, eSR 6.04 (chordstream), push band. Chordstream 94.8% (1494 notes, 20 misses, 22–25 nps), chordjack 98.4% (192 ms jacks), stream 94.6%, light 97.2% (8 misses). Thirds −8.4 / −4.4 / +3.5. Player: "doesn't feel too hard" |

- **Chordstream at eSR 6.0 is above the push target:** 95.43% against the ~93% aim. With dimension wanderer (5.43, 96.44%), QSHELL (5.74, 96.15%) and Lapis (5.6–6.0, 96.49%), chordstream-led charts sit about 0.4–0.6★ above the overall C ≈ 5.2. Pre-break, Stream was the highest axis (7th, Out Of The Blue 97.97% at 6.39★). So C differs by axis: chordstream is ahead and jack is behind.
- **Early, not late, for once:** light parts and 12–20 nps at −8 to −16 ms, and only the 24+ nps parts late (+4.5 to +6.6 after the first third). The left fingers were still late at 24+ nps (+11.9 vs right +1.5). Light parts lost 8 misses, probably from rushing ahead of the slow parts.

Third push play (13:24–13:26). Per-bar accuracy from the replay with a scratch script on top of `sections.py`:

| Day | Map | SR | Rate / mods | Acc | MAX:300 | UR / mean | Miss | Note |
|---|---|---|---|---|---|---|---|---|
| C | Epic Sprite vs S.C.T.L - MK-ULTRA [isocosa's 7k Insane] (`sl5`) | 5.20 | 1.0 | 96.08 | 1427:914 | 250 / +2.8 ms | 24 | New, eSR 6.00 (speed), push band. Stream 96.7%, chordstream 94.4%, light 97.6%. Thirds −1.0 / +3.9 / +5.4. **Six burst bars 84%**, the rest ~97%. Player: "the occasional fast bursts caught me off guard" |

- **The bursts are where it broke.** The chart runs at 1/4 (about 16 rows a bar at 161 BPM), then jumps to 1/8 rolls or dense chord bars for one bar: 43 s (32 rows), 95 s, 101 s (23 rows), 109 s (28 nps with 4-note chords), 128 s and 143 s (25 rows). Those 6 bars are 9% of the notes and 9 of the 24 misses, at **84%**. The rest of the chart is about **97.3%**.
- **The timing at the bursts goes both ways:** the first one (43 s) was hit **25 ms early** (the roll rushed), and the later ones 13–23 ms late (101 s +23, 113 s +19, 95 s +13). That's a reading problem with the change of snap, not a speed limit: the 1/4 stream around them is on time. It's tech by the plan's definition (snap changes), and the pre-break Tech axis was the lowest with Jack (3rd).
- **Both thin-stream and chordstream pushes at eSR 6.0 came in above the ~93% target** (MK-ULTRA 96.08%, energy night 95.43%). For speed that's the second hint, after zodiac ANOTHER7 (98.10% at 5.02), that the +0.8 speed offset may be too large for you. The plan checks the offsets after 4 weeks; noted here.

Last play (13:32–13:34), one of the eSR 6.3 chordstream picks from the 12-16 list:

| Day | Map | SR | Rate / mods | Acc | MAX:300 | UR / mean | Miss | Note |
|---|---|---|---|---|---|---|---|---|
| B | Squar / 差分 赤い人 - Elina (feat. Reislaufer) [INFERNO] (`st0`) | 6.30 | 1.0 | 87.32 | 1180:951 | **348 / +11.0 ms** | 105 | New. Chordstream + tech: eSR 6.3 by the plan's mixed-map rule, **7.0 if counted as tech**. Chordstream 86.0% (2336 notes, 73 section misses), stream 89.8%, light 96.9%. Thirds +5.4 / +13.0 / **+14.7**. Left fingers +15.8. Player: "more tech than chordstream; dense chords with fast bursts like MK-ULTRA" |

- **You read it right: the chart tables flag it as tech** (rhythm changes 40 vs 12–23 on the other CS picks, snap changes 2.51 vs 0.8–1.4). Each 2 s bar at 120 BPM goes between 15 and 36 rows, so 1/8 bursts keep cutting into the chords. I picked it by eSR and chordjack share and didn't filter out the tech flag. My mistake.
- **It's also much denser than energy night:** 25–27 nps for 50 s and again for 32 s (energy night: 22–25 nps in shorter runs). That's above the ~24 nps wall. The first 18 s of chordstream went fine (bars at 96–98%, on time), then from 36 s the hits went **+15 to +33 ms late** and stayed there, burst bars or not. The worst bars were at the end (126 s: 61.8%, 7 misses). It was also the 15th play, ~57 minutes in.
- **Under 90%, so the "too hard" rule applies:** drop it for now, or 0.8–0.9x later. The same song has an easier chart, Elina [HARDEST] (`sl6`, 5.44, also tech-flagged), which is the plan's "map built on that pattern" for later.
- **Mixed tech maps may need the tech offset, not the smaller one.** At eSR 7.0, 87% fits the line through Materialize Extra (91.2% at 6.9). One chart, so noted for the 4-week offset check.

**Session summary (2026-12-13).** 15 plays, ~57 minutes (12:28–13:34), 12 of them ≥95%. All five listed consolidation picks passed, two at ≥98%. Four Week 2 push maps were tried early: Arcadia 93.42% (its 125 ms chordjack bursts 69.6%), energy night 95.43% (chordstream, felt easy), MK-ULTRA 96.08% (one-bar 1/8 bursts 84%) and Elina [INFERNO] 87.32% (tech chordstream at 25–27 nps). **The day ran ~12 minutes over Week 1's 45-minute cap**, and the last four plays were push maps, which Week 1 doesn't have yet. Regular chordstream and speed are ahead of C. Fast jacks (≤130 ms), snap changes and sustained density above 24 nps are behind. The jack gap narrowed to jack speed (fine at ≥168 ms, breaks at 130 ms). The thumb is much closer to on time. The left fingers S and D and the last third of each map are now where the timing goes late.

**Focus for the next session:**
1. **Rest on 2026-12-14 and 12-15.** Week 1 has had its 5 playing days (12-09 to 12-13) back to back. Do the **Week 1 review** on one of the rest days (plan Section 6).
2. **2026-12-16, Week 2 Day 1: 60–75 min in 2 blocks**, with at least 10 min off the keyboard between them. Block 1 (30–40 min): warm-up 2 maps at 3.7–4.2, then **2–3 push plays at eSR 6.0–6.4**, fresh, new charts, aiming for ~93%. **Chordstream pushes move up to eSR 6.2–6.3** (energy night gave 95.43% at 6.04), **regular rhythm only (no tech flag)**: siqlo - wholeheartedly [lightray] (`sl11`, 6.21, rhythm 20) and honey princess - LOVE★BEAM (orange summer mix) -MANIAC- (`sl9`, 6.23, rhythm 15). Then CELLON. - The island of albatross -8bit Style RMX- (`sl11`, 6.30, regular but 90% of it above 19 nps: a test of the 24 nps wall). None has chordjack sections. Elina [INFERNO] (87.32% on 12-13) is dropped: it's tech-flagged and above the wall. **Speed pushes move to eSR 6.3–6.4 too** (MK-ULTRA gave 96.08% at 6.00): Lian - Remembrance [INSANE] (`sl7`, 5.52 / 6.32, 180 BPM) or Azel - Astraia [Another] (`sl4`, 5.61 / 6.41, 192 BPM). Under 90% → 0.9x or drop it. For the bursts, the cue is to hear the snap change coming: the 1/8 roll is twice the notes on the same beat, so keep the beat and let the fingers go double, rather than rushing into it. **Arcadia goes on the knock list as the jack target** (3 tries a day at most): the measure is its two 125 ms chordjack bursts (69.6% on 12-13), not the total.
3. **Block 2:** one consolidation map per type at eSR 4.9–5.3. Jack: o.s.gate - リジットXXパラダイス -Hope- (`sl2`, 5.00 / 5.4), and **Term of Atrophy at 0.85x** as the jack-speed repair drill (its 130 ms chordjack is 153 ms at 0.85x). Then the **stamina finisher**: one ~4-minute constant-density map at about 4.7★, NoMod (the BMS tables have none that long; use a 7777 practice pack chart).
4. **Cues:** on dense passages, let S and D land with J K L. Keep the thumb on Space as a fourth left finger: it's working. Stand up for 5 minutes between blocks, because the last third is where the timing drifts.

## Weekly reviews

### Week 1 review
- New C:
- Weakest axis:
- Mean hit error / offset change:
- UR trend:
- Hands:
- Knock list changes:
