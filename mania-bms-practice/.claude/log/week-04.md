# Week 4: 2026-12-30 to 2027-01-05

Phase 2 (rebuild), Week 4: 45–60 minutes a day in 2 blocks (plan v1.6), jack in the extra slot, re-entry test and one 7th dan attempt at the end of the week. Part of the [session log](sessions.md): Current values and how to log are there. Plan: [training-plan.md](../plan/training-plan.md). The week's schedule is at the end of [week-03.md](week-03.md).

## Day 22 — 2026-12-30
Minutes: ~40 · Hands: left hand tired much faster than usual on NS20 (player) · Week 4 Day A, jacks only. Derve and NS20 were added to the schedule on the day, because Unshakable (200 ms) and LOSTAIR (173 ms) have slow jacks and the weak spot is about 144 ms and faster

Evening set (19:41–20:00, ~19 min). Acc and timing from the replays (`sessionreport.py --since 2026-12-30T00:00`), chart profiles from `pickcharts.py check`. Accuracy by hand, section and jack gap from a scratch script on `hiterr.py` and `sections.py`. "Jacked note" = its column was also in the row before. Re-judged scores can differ a little from the game's (NS20: 88.83 against 90.23), so compare the parts with each other.

| Day | Map | SR | Rate / mods | Acc | MAX:300 | UR / mean | Miss | Note |
|---|---|---|---|---|---|---|---|---|
| E | 影虎。 - Reimei [Futabather] (`sl1`) | 4.51 | 1.0 | **98.80** | 1185:465 | 164 / +4.6 ms | 7 | Warm-up, new, chordstream, no tech flag, eSR 4.51 |
| A | RiraN / obj.7zs - Unshakable [Spiral Horn] (`sl3`) | 5.14 | 1.0 | **97.13** | 855:491 | 218 / −3.5 ms | 11 | New, jack, no tech flag, eSR 5.54. Chordjack 96.59%. **Space 92.16%** (8 of the 11 misses). Thirds −14.6 / −1.2 / +5.3 |
| A | Nardis - LOSTAIR -SA- (`sl3`) | 5.20 | 1.0 | **98.07** | 1043:685 | 197 / −7.5 ms | 11 | New, jack, no tech flag, eSR 5.60. Chordjack 98.66%, its 20 s run 99.55%. Thirds −14.8 / −3.1 / −4.6 |
| A | Fl00t - Derve [Grief] (`sl5`) | 5.13 | 1.0 | **98.39** | 1408:727 | 191 / +4.2 ms | 6 | New, jack, no tech flag, eSR 5.53. Chordjack 99.66%. Chordstream 89–95 s (26 nps, 12.8 rows/s, 2-note rows) 89.10%, UR 303. Thirds +0.3 / +1.9 / +10.2 |
| A | 3034 - NS20 [7key CHAOSDEATH] (`sl10`) | 5.17 | 1.0 | 90.23 | 929:782 | 336 / +9.2 ms | 72 | New, jack, no tech flag, eSR 5.57. **Left hand 83.41%, right 95.32%.** Jack 82.38% (27 misses), chordjack 79.93, chordstream 87.37, light 93.69. Thirds +3.1 / +3.7 / **+20.8** |

**NS20 by hand:**

| | Share of notes | Jacked notes | Acc | Miss | UR | Mean (ms) | Thirds, acc |
|---|---|---|---|---|---|---|---|
| Left (S D F) | **50.2%** | 352 | **83.41** | 53 | 376 | **+17.1** | 90.55 / 88.13 / **75.21** |
| Space | 11.6% | 55 | 90.98 | 6 | 324 | +4.9 | |
| Right (. ; ') | 38.2% | 177 | 95.32 | 9 | 252 | +0.5 | 96.77 / 95.59 / 93.76 |

**Jacked notes by gap, all four jack charts:**

| Gap | Chart | Notes | Acc | Left | Right |
|---|---|---|---|---|---|
| 200 ms | Unshakable | 402 | 97.35 | 99.78 | 98.88 |
| 173 ms | LOSTAIR | 384 | 98.61 | 100.00 | 98.92 |
| 155 ms | Derve | 298 | 99.33 | 100.00 | 98.71 |
| 140 ms | NS20 | 497 | **76.93** | **70.82** | 90.80 |
| 100 ms | Unshakable | 102 | 82.03 | 81.16 | 85.76 |

- **NS20 is left-heavy, as the player said, and it's mostly one key.** The S key alone has 28.2% of the notes (an even share is 14.3%) and gave 79.12% with 38 of the 72 misses, +23.2 ms late. The left hand's 50.2% is above the 95th percentile (49.9%) of 329 sampled 7K converts; the median is 43.5%. It also has twice as many jacked notes as the right.
- **Tiredness is part of it, not all of it.** The left hand fell to 59.05% in the closing 125–132 s, the right held 90.07%. But the left was already at 75.00% at 41–45 s, and back at 93.59% at 112–117 s, a run with fewer jacks. The closing part is also the chart's most jack-heavy, so one play can't split load from fatigue.
- **Jacks are solid down to 155 ms.** 97.4–99.3% on three charts, the left hand at 99.8–100%. NS20 at 140 ms is the first drop in this set; see the second set for faster jacks.
- **The 140 ms figure is too low as a general jack score,** because the left hand's 70.82% mixes speed with the S-key load. Don't compare NS20 with balanced jack charts.
- **100 ms repeats inside Unshakable were late again:** 82.03% at +36.4 ms, like the 112 ms ones in the lost dedicated (12-22).
- **Plan checks:** warm-up ≥98% ✓, 1 play per chart ✓, nothing under 90% ✓ (NS20 by 0.23), jacks only ✓. ~19 minutes for this set.
- **C step: not counted.** Three new charts at eSR 5.53–5.60 made ≥96%, so the rule's wording is met for one day. But their raw SR is 5.13–5.20 and their jacks are slow, so the +0.4 jack offset flatters them, as `sl1` tech Asgard's did on 12-26. The player agreed (2026-12-30).

Second set (20:05–20:10, ~5 min), about 5 minutes after NS20: two osu! chordjack maps of the player's own choice. Same sources (`--since 2026-12-30T20:00:40`), profiles from `chartinfo.py`.

| Day | Map | SR | Rate / mods | Acc | MAX:300 | UR / mean | Miss | Note |
|---|---|---|---|---|---|---|---|---|
| A | Various Artists - 7k Jack Maps in 2025.6 Part1 [[chordjack]Umiyuri Kanteitan // reg6] | 6.00 | 1.0 | 95.94 | 1642:857 | 239 / −0.9 ms | 33 | New, osu! map, chordjack, eSR 6.40, peak 33.0, cj 27.2%, push. Chordjack 93.98% (1725 notes, 30 misses, UR 274; a 29.9 s run at 27.0 nps), light 99.33 |
| A | Various Artists - 7k Jack Maps in 2025.1 Part2 [[chordjack]SUBCUL CiTY // reg8] | 6.18 | 1.0 | 94.37 | 1359:975 | 268 / −0.2 ms | 45 | New, osu! map, chordjack, eSR 6.58, peak 34.0, cj 25.4%, push. Chordjack 91.03% (1122 notes, 28 misses, UR 310; a 22.9 s run at 28.8 nps), chordstream 95.20, light 99.00. Thirds −7.7 / +6.9 / +0.1 |

| | Jack gap | Jacked notes, acc | Jacked, left / right | All notes, left / right | Left share of notes |
|---|---|---|---|---|---|
| Umiyuri Kanteitan | 125 ms | 90.50% (649) | 88.94 / 95.46 | 95.12 / 97.86 | 46.1% |
| SUBCUL CiTY | 120 ms | 83.72% (511) | 80.05 / 92.27 | 92.23 / 97.25 | 47.2% |

- **Best new jack results since the return.** cranberry city [reg8] (eSR 6.44) gave 93.80% in Week 2; these gave 95.94% at 6.40 and 94.37% at 6.58, both over the ~93% push aim.
- **This corrects the reading of NS20.** Jacks don't break at 140 ms: faster ones (120–125 ms) held 83.7–90.5% here, against 76.93% on NS20. NS20's low score comes mostly from its S-key load, not from its jack speed.
- **The left hand is the gap in fast jacks.** It's 6.5% behind the right on jacked notes in Umiyuri and 12.2% in SUBCUL, and the left has only 5–6 points more of the notes. Both came right after NS20 tired the left hand, so part of it can be fatigue.
- **Repeats still land late:** +16.5 and +24.5 ms on jacked notes, against −6.0 and −5.4 ms on the others.
- **Against the dan:** their chordjack runs are close to Sudden Romance's in speed and density (123 ms; 25.7 and 27.2 nps over the same lengths, 3.5 notes a row). Chordjack was 84.00% inside the dan on 12-29, and 93.98 and 91.03% here.
- **Off-plan:** two pushes on a jacks-only, no-push day, with a tired left hand. Nothing under 90% ✓, 1 play per chart ✓.

Third set (20:13–20:15, one map), about 3 minutes later: cranberry city again, 14 days after its first play. Source `--since 2026-12-30T20:10:50`; both replays scored with the same script.

| Day | Map | SR | Rate / mods | Acc | MAX:300 | UR / mean | Miss | Note |
|---|---|---|---|---|---|---|---|---|
| A | Various Artists - 7k Jack Maps in 2024.12 Part2 [[midjack]cranberry city // reg8] | 6.04 | 1.0 | 94.80 | 1235:1048 | 266 / −4.6 ms | 41 | osu! map, jack, eSR 6.44, push. **12-16: 93.80%, UR 279, 0.0 ms, 52 misses (+1.00%)** |

| cranberry city | 12-16 | 12-30 | Misses |
|---|---|---|---|
| Left hand | 91.67 | **93.75** | 30 → 20 |
| Space | 91.57 | 90.87 | 9 → 11 |
| Right hand | 96.65 | 97.16 | 11 → 7 |
| 109 ms repeats (418 notes) | 81.62 | **84.65** | 33 → 17 |
| 217 ms repeats (321 notes) | 99.27 | 97.98 | 1 → 3 |
| Chordstream | 92.40 | 94.58 | 14 → 6 |
| Chordjack | 93.14 | 94.03 | 35 → 32 |

- **Most of the gain is the left hand, +2.08%.** The gap to the right went from 5.0 to 3.4 points. It came after NS20 and two pushes, so tiredness didn't stop it.
- **The left-hand gap isn't only today's fatigue:** it was already there on 12-16, before NS20.
- **109 ms repeats: half the misses,** and a little less late (+27.3 → +21.0 ms). Still the weakest part.
- **Space didn't improve, and it now lands early:** −12.5 ms (12-16: −0.1), 11 of the 41 misses. It was early with the other notes too, not only alone.
- **Plan checks:** over the ~93% push aim ✓, 1 play of the chart today ✓. Third push on a no-push day (**off-plan**, player's choice).

Fourth set (20:19–20:21, one map), about 3 minutes later: the player's last map of the day. Source `--since 2026-12-30T20:15:50`, same script, profile from `chartinfo.py`.

| Day | Map | SR | Rate / mods | Acc | MAX:300 | UR / mean | Miss | Note |
|---|---|---|---|---|---|---|---|---|
| A | Various Artists - 7k Jack Maps in 2024.12 Part2 [[chordjack]deep in abyss // reg9] | 6.46 | 1.0 | 90.86 | 1443:1125 | 297 / +1.8 ms | 121 | New, osu! map, chordjack, eSR 6.86, peak 36.0, cj 28.2%, push. Chordjack 87.56% (1569 notes, UR 324), chordstream 92.71, light 98.18. Thirds −2.9 / +2.0 / +6.2 |

| Chart | BPM | Main jack gap | Average nps | Repeats at that gap | Left / right on them |
|---|---|---|---|---|---|
| Umiyuri Kanteitan | 120 | 125 ms | 19.2 | 90.50% | 88.94 / 95.46 |
| SUBCUL CiTY | 125 | 120 ms | 20.9 | 83.72% | 80.05 / 92.27 |
| deep in abyss | 135 | 111 ms | 23.81 | **73.30%** | 73.54 / **76.35** |

- **"My hands and reading can't keep up yet" (player).** The chart is 8–13% faster in BPM than the two chordjack pushes, and denser. cranberry city is as fast (109 ms), but has 418 such repeats against 626 here.
- **It's the repeats.** They gave 73.30% at +31.5 ms late and took about four in five of the misses. All other notes held 95.34%.
- **Both hands break here.** The right hand's repeats fell from 92–95% to 76.35%, level with the left. So 111 ms is past the current limit for both, not only the left-hand gap. It was also the fifth hard map in a row, so tiredness counts too.
- **It fell in the long chordjack runs:** 87.00% at 34–53 s and 80.49% at 91–105 s, against 94.42% in the first run.
- **Reading:** a replay can't separate it from the hands. The 95.34% on the other notes suggests hand speed is the bigger part.
- **Plan checks:** nothing under 90% ✓ (by 0.86), 1 play ✓. Fourth push on a no-push day (**off-plan**, player's choice).

**Session summary (Day 22):** 9 plays, 8 of them new charts, ~40 minutes. Jacks at 155 ms and slower are at 97–99%. Two chordjack pushes at 120–125 ms gave 95.94 and 94.37%, and cranberry city rose from 93.80 to 94.80%. deep in abyss, at 111 ms, gave 90.86% and is past the limit for now. The left hand is what loses points on fast jacks, most of all on NS20.

**Focus for the next session:**
1. **12-31, C step, then stream, as scheduled, if the left hand feels normal in the warm-up.** If it's still tired, rest and move the day; with pain or numbness, stop (plan Section 1).
2. **C step, ≥96% on all three:** Umiai - End Point [ZOI] (`sl4`, chordstream, no tech flag, eSR 5.42, peak 30.0, cj 1.7%), sak feat.みゅい - ハニエルのうた [ZOI] (`sl4`, chordstream, no tech flag, eSR 5.55, peak 31.0, cj 4.8%), ridis /obj. laner - Rigel [laner] (`sl12`, chordstream, no tech flag, eSR 5.58, peak 28.5, cj 0.6%). Rigel is the hard one: about 256 repeated keys at 115 ms.
3. **Stream, ≥95% with UR under 250:** Is-m // あまね - 虹夜パレッド -Rainbow- (`sl5`, stream, no tech flag, eSR 5.55, peak 28.0, cj 2.1%) and しらいし - XIX [MM] (`sl8`, stream, no tech flag, eSR 5.68, peak 27.5, cj 0.5%). All five charts for the day are balanced: the left hand has 41–46% of the notes in every version checked.
4. **01-02, second jack slot:** anubasu-anubasu - Materialize Anything [Almighty] (`sl7`, jack, no tech flag, eSR 6.16, peak 28.5, cj 24.4%, never played; the jacks are the point). Its jacks are 134 ms and even between the hands (left 43%, right 41%), so it shows the left hand without NS20's S-key load, and on a fresh hand. One play, aim ≥95%, since harder and faster jacks gave 94–96% today; compare left and right.
5. **Jack speed, step by step:** build at 120–125 ms on fresh, balanced charts first. Go back to 111 ms when those repeats hold about 90% in both hands (12-30: left 80–89%, right 92–95%). Don't replay deep in abyss before that; a 0.9x copy (about 124 ms) is optional.
6. **Don't replay NS20.** Check the left-hand share as well as the jack gap when picking jack charts.

## Week 4 review
