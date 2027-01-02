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

## Day 23 — 2026-12-31
Minutes: ~71 (afternoon ~22, evening ~49 with breaks, ~20 of it playing) · Hands: fine after both the afternoon and the evening set (player) · Week 4 schedule: C step, then stream; the evening was the player's own choice of old maps

Afternoon set, block 1 (16:12–16:22, ~10 min): warm-up and C step. Acc and timing from the replays (`sessionreport.py --since 2026-12-31T00:00`), sections from `sections.py`, repeats by gap from a scratch script on `hiterr.py` (same method as Day 22, on re-judged scores).

| Day | Map | SR | Rate / mods | Acc | MAX:300 | UR / mean | Miss | Note |
|---|---|---|---|---|---|---|---|---|
| E | 竜。 feat.結月ゆかり - あのね、涙は。[月と星] (`sl1`) | 4.32 | 1.0 | **98.64** | 889:337 | 182 / −0.1 ms | 2 | Warm-up, new, chordstream, no tech flag, eSR 4.32 |
| E | Umiai - End Point [ZOI] (`sl4`) | 5.42 | 1.0 | 96.87 | 1126:653 | 210 / +7.4 ms | 17 | C step, new, chordstream, no tech flag, eSR 5.42. Chordstream 96.13% (12 misses), stream 97.65% at about 12 rows/s, light 99.02. Thirds +3.2 / +4.7 / +14.4 |
| E | sak feat.みゅい - ハニエルのうた [ZOI] (`sl4`) | 5.55 | 1.0 | **97.69** | 1040:566 | 205 / −3.9 ms | 8 | C step, new, chordstream, no tech flag, eSR 5.55. Chordstream 97.50%, stream 96.65. Thirds −8.6 / −2.6 / −0.6 |
| E | ridis /obj. laner - Rigel [laner] (`sl12`) | 5.58 | 1.0 | 94.59 | 1458:879 | 255 / +4.9 ms | 36 | C step, new, chordstream, no tech flag, eSR 5.58. Chordstream 93.66% (UR 264; runs of 59 s and 29 s at 25 nps), light 99.25. Thirds +3.9 / +6.7 / +4.2 |

**Rigel's repeated keys against the Day 22 jack maps** (repeat = the key was also in the row before):

| Chart | BPM | Gap | Repeats | Share of notes | Acc on them | Left / right | Mean | Other notes, acc |
|---|---|---|---|---|---|---|---|---|
| Umiyuri Kanteitan | 120 | 125 ms | 649 | 24% | 90.50% | 88.94 / 95.46 | +16.5 | |
| SUBCUL CiTY | 125 | 120 ms | 511 | 19% | 83.72% | 80.05 / 92.27 | +24.5 | |
| **Rigel** | **130** | **115 ms** | **256** | **10%** | **73.37%** | **77.88 / 71.37** | **+35.0** | **96.8%** |
| deep in abyss | 135 | 111 ms | 626 | 20% | 73.30% | 73.54 / 76.35 | +31.5 | 95.3% |
| cranberry city | 138 | 109 ms | 418 | 16% | 84.65% | 82.24 / 89.26 | +21.0 | |

- **C step: 2 of 3, so the day doesn't count.** End Point and ハニエルのうた passed, Rigel missed by 1.41%. C stays 5.6.
- **Rigel sits inside the Day 22 jack range (player's observation):** 130 BPM, between SUBCUL CiTY and deep in abyss. Its 115 ms repeats took about half of the lost accuracy and 23 of the 35 re-judged misses with only 10% of the notes. Everything else held 96.8%.
- **So Rigel missed on jack speed, not on chordstream reading.** It is the same weak spot as in the jack maps, in a chart with almost no chordjack (cj 0.6%).
- **It isn't a left-hand problem here.** The left was a little better than the right on the repeats (77.88 / 71.37) and level overall (94.96 / 94.60).
- **Gap alone doesn't explain the score:** cranberry city's faster 109 ms repeats held 84.65%, and already 81.62% when it was new (12-16). Rigel's repeats are scattered in chordstream instead of being the main pattern, which may make them harder to see coming. That's a guess from one play.
- **Timing by density as before:** −6 to +1 ms below 20 notes/s, +7 to +14 ms above 24 (L +11.6 / R +7.0). Space alone +12.5 ms (169 hits).
- **Plan checks:** warm-up ≥98% ✓, 1 play per chart ✓, nothing under 90% ✓, no pushes ✓.

Afternoon set, block 2 (16:26–16:34, ~8 min), about 4 minutes after block 1: stream. Same sources (`--since 2026-12-31T16:23`).

| Day | Map | SR | Rate / mods | Acc | MAX:300 | UR / mean | Miss | Note |
|---|---|---|---|---|---|---|---|---|
| C | Is-m // あまね（COOL&CREATE） - 虹夜パレッド -Rainbow- (`sl5`) | 5.25 | 1.0 | 95.13 | 1333:983 | 247 / +9.6 ms | 19 | New, stream, no tech flag, eSR 5.55. **Stream 93.37%, UR 275** (14 misses), chordstream 93.48, chordjack (150 ms) 98.04, light 99.45. Thirds +4.5 / +8.1 / **+16.3** |
| C | しらいし - XIX [MM] (`sl8`) | 5.38 | 1.0 | 94.66 | 975:758 | 252 / +8.7 ms | 29 | New, stream, no tech flag, eSR 5.68. **Stream 94.00%, UR 255** (15 misses), chordstream 92.93, light 97.27. Thirds +5.0 / +14.4 / +6.8 |
| C | しらいし - XIX [MM] (`sl8`) | 5.38 | 1.0 | 95.67 | 1051:721 | 244 / +5.9 ms | 21 | Second play, straight after. Stream 94.26%, UR 258 (14 misses), chordstream 94.84, light 98.74. Thirds +4.6 / +7.1 / +6.0 |

- **Stream aim not met yet.** The aim was ≥95% with stream UR under 250. Rainbow made the accuracy (95.13%) but not the UR (275). XIX missed both on its first play (94.66%, UR 255), the one that counts.
- **It's close, and far better than at 17.5 rows/s:** 93.4–94.3% on stream at 12–15 rows/s, against 84.51% on ΩXIII (12-29).
- **The repeat of XIX added 1.01%, but not on the stream:** stream 94.00 → 94.26% with the same UR. The gain is in the chordstream (+1.9%) and the light parts (+1.5%).
- **Late above 20 notes/s in every third of the map** (+9 to +14 ms), close to on time below 16. On Rainbow the lateness grew through the map (+4.5 to +16.3 ms); centred it would be 95.89%.
- **Hands level** above 24 notes/s (L +11.3 / R +14.9). Space alone +13.9 ms (192 hits).
- **Plan checks:** nothing under 90% ✓. **Off-plan:** XIX played twice (rule: 1 play a day), and the break between blocks was ~4 minutes, not 10.

Evening set (21:21–22:10, ~49 min with breaks): maps the player used to play. Acc and timing from the replays (`sessionreport.py --since 2026-12-31T21:00`), sections from `sections.py`, chart profiles from `pickcharts.py check` (the two osu! maps without an eSR aren't in its data). Accuracy by hand and repeats by gap from a scratch script on `hiterr.py`, on re-judged scores, old replays included. 8 of the 10 are old maps; シレノ and Effervescence have no earlier play on record.

| Day | Map | SR | Rate / mods | Acc | MAX:300 | UR / mean | Miss | Note |
|---|---|---|---|---|---|---|---|---|
| E | Nanamori-chu*Gorakubu - Acchu~ma Seishun! [Maximum] | 3.78 | 1.0 | **99.00** | 766:307 | 168 / +1.4 ms | 0 | Warm-up, osu! map, mostly chordstream. Peak 99.37%, UR 148, −4.0 ms (2025-04) |
| E | Various Artists - 7k Jack Maps in 2025.1 Part1 [[chordjack]Ascalon // reg2] | 4.82 | 1.0 | **99.47** | 1185:540 | 164 / +2.2 ms | 2 | osu! map, jack, no tech flag, eSR 5.22, 162 ms jacks. Peak 99.69%, UR 125, −4.0 ms (2025-06). 12-10: 98.91 |
| E | qfeileadh - シレノ [SP INSANE] (`sl3`) | 4.72 | 1.0 | **97.38** | 1201:619 | 206 / +4.3 ms | 14 | New, chordstream +tech, eSR as tech 5.42. Stream 95.41% (UR 252, about 15 rows/s), chordstream 97.65, chordjack 98.75 |
| E | ねこみみ魔法使い - ★LittlE HearTs★ [ZOI] (`sl3`) | 4.88 | 1.0 | **97.43** | 1246:741 | 197 / +8.4 ms | 12 | Chordstream, no tech flag, eSR 4.88. Peak 99.39%, UR 142, −2.7 ms (2024-03). Stream 95.34% (peak 99.34), chordstream 97.98. Thirds +3.4 / +9.3 / +12.3 |
| E | Kuwagata / obj:MineC24 - シグナルほっぴんぐ [Signal] | 5.60 | 1.0 | 96.14 | 1135:581 | 221 / +3.8 ms | 25 | Convert, mostly chordstream. Peak 97.33%, UR 210, +0.4 ms (2025-05). Chordstream 95.31% (peak 96.69), **Space 90.61%** (peak 96.13) |
| E | Hatsune Miku - Program invocation of love for LamazeP ShortPV [koi] | 4.01 | 1.0 | **99.37** | 736:307 | 167 / +1.2 ms | 1 | osu! map, mostly stream at 9–10 rows/s. Peak 99.65%, UR 153, −0.4 ms (2025-03). 12-10: 98.55. Stream 99.30% |
| A | Various Artists - 7k Jack Maps in 2026.5 Part1 [[midjack]Effervescence // reg3] | 5.00 | 1.0 | **99.10** | 1669:630 | 165 / +3.6 ms | 3 | New, osu! map, jack, no tech flag, eSR 5.40, 133 ms jacks. Chordjack 98.72% |
| E | shimizushi - LIGHTNING STAIRWAY [SPIRAL++] (`sl11`) | 5.58 | 1.0 | 92.18 | 866:584 | 293 / +4.8 ms | 36 | Chordstream, no tech flag, eSR 5.58, BPM changes. **Pre-break best 92.14%**, UR 274, +8.9 ms (2025-03): matched. Chordstream 92.42%, 1.5 s of 101 ms chordjack 76.39 |
| B | TAK / 差分　赤い人 - Trinity [DELAYMASTER] (`sl11`) | 5.83 | 1.0 | 90.67 | 807:544 | 310 / +6.4 ms | 51 | Stream +tech, eSR as tech 6.53. Peak 95.56%, UR 247, −1.0 ms (2024-03). **Stream 89.11%, UR 323** (peak 94.76), 18–19 rows/s. Thirds −0.8 / +3.9 / **+15.9** |
| B | * (Asterisk) / obj:スノート - Lonely Cat [雨] (`sl11`) | 5.97 | 1.0 | 93.32 | 1452:907 | 279 / +3.5 ms | 55 | Chordstream +tech, eSR as tech 6.67, push. Peak 94.19%, UR 267, +0.4 ms (2024-03). Chordstream 92.00% (peak 92.67), light 98.10. Space 88.12%. Thirds +0.1 / +0.8 / +9.6 |

**Against the pre-break bests:**

| Map | Best | 12-31 | Gap |
|---|---|---|---|
| LIGHTNING STAIRWAY | 92.14 | 92.18 | **+0.04** |
| Ascalon | 99.69 | 99.47 | −0.22 |
| LamazeP | 99.65 | 99.37 | −0.28 |
| Acchu~ma Seishun! | 99.37 | 99.00 | −0.37 |
| Lonely Cat [雨] | 94.19 | 93.32 | −0.87 |
| シグナルほっぴんぐ [Signal] | 97.33 | 96.14 | −1.19 |
| LittlE HearTs | 99.39 | 97.43 | −1.96 |
| **Trinity** | **95.56** | **90.67** | **−4.89** |

**Accuracy by hand on the harder maps** (Space has about 14–16% of the notes):

| Map | Left | Space | Right | Space misses |
|---|---|---|---|---|
| シグナルほっぴんぐ [Signal] | 97.13 | **90.61** (05-2025: 96.13) | 97.39 | 13 of 22 |
| LIGHTNING STAIRWAY | 91.42 | 89.55 (03-2025: 92.08) | 94.09 | 7 of 30 |
| Trinity | 91.05 | **86.39** (03-2024: 93.33) | 92.18 | 13 of 41 |
| Lonely Cat [雨] | 93.70 | **88.12** (03-2024: 90.83) | 95.12 | 18 of 44 |

- **7 of the 8 old maps are within 2 points of the pre-break best, 5 of them within 1.** The average gap is 1.2 points, 0.7 without Trinity. The hits are still less even: UR is 4–39% above the best play on every one.
- **Trinity is the exception, and it's the known gap:** single-note stream at 18–19 rows/s, 89.11% at UR 323. The lateness grew to +15.9 ms in the last third, but centring only gives 91.32%, so uneven hits cost more than late ones. The 2024 best was also well above the three 2025 plays (92.3–93.7% re-judged, against 90.86% tonight).
- **Space is the weakest key on all four harder maps,** 2–7 points behind both hands. It was also the weakest on Trinity and Lonely Cat before the break; on Signal the drop is new. It's uneven more than late (UR 293–354, mean −0.5 to +4.8 ms).
- **133 ms jacks held:** Effervescence's 341 repeats gave 97.17% (left 97.22 / right 98.52), +14.9 ms late. That is the best result so far at 144 ms and faster, on an easy, even chart.
- **100–104 ms repeats are better than in 2025, but still past the limit:** 70.6% on LIGHTNING STAIRWAY against 63.1% in 2025-03, +36 ms late. Its other notes were a little worse (94.81 against 95.72%).
- **Two easy maps rose since 12-10:** LamazeP 98.55 → 99.37%, Ascalon 98.91 → 99.47%.
- **Timing by density as before:** −7 to −2 ms below 12 notes/s, +7 to +12 ms above 24 (L +9.3 / R +11.5). Space alone +13.1 ms (465 hits).
- **C step: no change.** Signal made 96.14% but isn't new. Effervescence is new at eSR 5.40, but its raw SR is 5.00 and the jack offset flatters it, as on 12-30.
- **Plan checks:** warm-up ≥98% ✓, 1 play per chart ✓, nothing under 90% ✓ (Trinity by 0.67), Lonely Cat over the ~93% push aim ✓.
- **Off-plan:** two tech pushes on a no-push day, Trinity at 18+ rows/s before the NS18 gate, and ~71 minutes against 45–60 (about 40 of actual play).

**Session summary (Day 23):** 17 plays, 16 charts, 8 of them new, ~71 minutes. C step 2 of 3 (C stays 5.6), missed on Rigel's 115 ms repeats. Stream at 12–15 rows/s is 1–2% short of the aim. In the evening, old maps came back to about 1 point below their pre-break bests, except the 18–19 rows/s stream of Trinity.

**Focus for the next session:**
1. **01-01, rest,** a full one: 12-31 went over the time budget with two tech pushes at the end.
2. **01-02, jack slot, then one push.** Materialize Anything [Almighty] (`sl7`, jack, no tech flag, eSR 6.16, peak 28.5, cj 24.4%, 134 ms, never played; the jacks are the point), aim ≥95%; compare left and right. Then one push: HOUJIROU / obj:marquee - MOREЯAVES [EX] (`sl12`, chordstream, no tech flag, eSR 6.29, peak 33.5, cj 2.6%, never played), aim ~93%.
3. **01-03, re-entry test, charts 1–5,** 01-04 rest, 01-05 7th dan attempt. The old maps suggest most of the re-entry charts can land within about 1–2 points of their peak; chart 3 (134 ms chordjack) is the one to watch.
4. **NS18 waits.** It has the same 12–15 rows/s at a much higher eSR (6.25). First, in Week 5, a fresh stream chart at today's level: Fly up to : the Sky [Insane] (`sl3`, stream, no tech flag, eSR 5.59, peak 28.0, cj 1.1%, never played), then DJ Ash Ketchum - LOSTSILVER .EXE (`sl9`, stream, no tech flag, eSR 5.41, peak 27.5, cj 1.4%, never played).
5. **C step again in Week 5,** 3 new charts. Don't replay Rigel or XIX. Jack speed: 120–125 ms before 111–115 ms.
6. **Watch Space on dense parts.** It loses more than either hand; compare Space with left and right on both 01-02 charts.
7. **Don't replay Trinity or other 17+ rows/s stream** before NS18 reaches about 93%.

## Day 24 — 2027-01-02
Minutes: ~38 · Hands: fine after blocks 1 to 3 (player), not reported after blocks 4 and 5 · Week 4 schedule: second jack slot, then one push; 01-01 was a rest day

Evening set, block 1 (20:20–20:33, ~13 min): warm-up and jacks. Acc and timing from the replays (`sessionreport.py --since 2027-01-02T00:00`), sections from `sections.py`, hands and repeats from a scratch script on `hiterr.py` (same method as Days 22–23, on re-judged scores).

| Day | Map | SR | Rate / mods | Acc | MAX:300 | UR / mean | Miss | Note |
|---|---|---|---|---|---|---|---|---|
| E | Aliesrite* (Ym1024 feat. lamie*) - twinkle white* [snow memory] (`sl1`) | 4.47 | 1.0 | **98.60** | 973:384 | 179 / −0.9 ms | 3 | Warm-up, new, chordstream, no tech flag, eSR 4.47 |
| E | qfeileadh - 夜間飛行トラベラー [SP AMNESIA] (`sl2`) | 4.46 | 1.0 | **98.90** | 1488:538 | 180 / +1.0 ms | 6 | Warm-up, new, chordstream, no tech flag, eSR 4.46. Thirds −5.0 / +3.7 / +4.5 |
| A | Various Artists - 7k Jack Maps in 2026.4 Part1 [[midjack]Narazumono // reg3] | 5.06 | 1.0 | **98.21** | 525:347 | 200 / +1.9 ms | 4 | New, osu! map, jack, no tech flag, eSR 5.46, 136 ms jacks. Chordjack 98.14%. Thirds −5.8 / +4.3 / +7.3 |
| A | anubasu-anubasu - Materialize Anything [Almighty] (`sl7`) | 5.76 | 1.0 | **97.64** | 1285:653 | 214 / −0.3 ms | 9 | New, jack, no tech flag, eSR 6.16, 134 ms jacks. Chordjack 96.36% (1057 notes, 6 misses, UR 244), chordstream 98.74, light 99.43 |

**Repeated keys by hand** (repeat = the key was also in the row before):

| Chart | Gap | Repeats | Acc on them | Left | Space | Right | Other notes, acc |
|---|---|---|---|---|---|---|---|
| Materialize Anything | 134 ms | 431 | 95.44% | 94.69 | 92.42 | 97.52 | 98.23 |
| Narazumono | 136 ms | 290 | 97.01% | 96.64 | 96.90 | 97.46 | 98.77 |

- **Jack aim beaten: 97.64% against ≥95%.** It's the best result so far on a jack chart at eSR 6+ since the return, and only 9 misses.
- **Jacks at 134–137 ms now hold 95–97%** on the repeats in two even charts. That confirms the Day 22 correction: NS20's 76.93% at 140 ms came mostly from its S-key load.
- **The left-hand gap is small here:** 2.8 points on Materialize's repeats and 0.8 on Narazumono's, against 6.5 and 12.2 at 125 and 120 ms (12-30). Speed and the rest day can both explain it.
- **Space is the weakest on Materialize's repeats:** 92.42%, UR 337, but on time (+3.1 ms). That's only 77 notes. On the other notes it held 97.99%.
- **Repeats land less late:** +7.6 and +12.4 ms, against +16.5 and +24.5 ms on the faster 12-30 pushes. Above 24 notes/s both hands are +8.5 ms late.
- **C step: not counted.** It was a jack slot, and Narazumono's raw SR is 5.06, so the jack offset flatters it. Materialize's 97.64% at raw SR 5.76 is a good sign for 5.8.
- **Plan checks:** warm-ups ≥98% ✓, 1 play per chart ✓, nothing under 90% ✓.

Evening set, block 2 (20:36–20:38, one map), about 3 minutes after block 1: the push. Same sources (`--since 2027-01-02T20:34`).

| Day | Map | SR | Rate / mods | Acc | MAX:300 | UR / mean | Miss | Note |
|---|---|---|---|---|---|---|---|---|
| D | HOUJIROU / obj:marquee - MOREЯAVES [EX] (`sl12`) | 6.29 | 1.0 | 93.43 | 1289:916 | 255 / **+12.1 ms** | 41 | New, chordstream, no tech flag, eSR 6.29, peak 33.5, push. Chordstream 92.24% (1583 notes, 26 misses, UR 266; runs of 24 s and 30 s at 29–30 nps), light 95.70. Thirds +7.1 / +13.8 / +15.4 |

| MOREЯAVES | Notes | Acc | Miss (re-judged) | UR | Mean (ms) |
|---|---|---|---|---|---|
| Left | 1075 | 93.49 | 6 | 256 | +15.5 |
| **Space** | 368 | **86.78** | **17** | 319 | +15.3 |
| Right | 1121 | 95.87 | 12 | 224 | +7.8 |

- **Push aim met: 93.43% against ~93%.** New chordstream pushes at eSR 6.2–6.4 in Week 3 gave 90.97–95.41%.
- **Lateness cost more than usual.** Centred, the play would be 94.98% instead of 93.56% (re-judged), so about 1.4 points. Hits above 24 notes/s were +10.0 ms late in the first third and +16 to +18 ms after it.
- **Space is the main accuracy gap.** It has 14% of the notes but 17 of the 35 re-judged misses and about 29% of the lost accuracy. It's 7–9 points behind the hands, as on the four harder maps of 12-31, and it's both late and uneven.
- **Not a jack problem:** the chart has only 100 repeats (83.17%). The other notes held 93.99%.
- **Density:** its 30 s run (28.7 nps) is just under the densest 30 s of the 7th dan's Out Of The Blue (29.0), which gave 94.29% inside the dan on 12-29.
- **Plan checks:** push aim ✓, 1 play ✓, nothing under 90% ✓, one push only ✓. **Off-plan:** the break was ~3 minutes, not 10, so some of the lateness can be tiredness.

Evening set, block 3 (20:44–20:54, ~10 min), about 6 minutes after the push: two maps of the player's own choice. Same sources (`--since 2027-01-02T20:39`).

| Day | Map | SR | Rate / mods | Acc | MAX:300 | UR / mean | Miss | Note |
|---|---|---|---|---|---|---|---|---|
| D | ptar124 - PANIC! BOUNCE!! ATTACK!!! [SP UNKNOWN] (`sl11`) | 5.86 | 1.0 | 92.50 | 992:799 | 300 / +4.3 ms | 40 | Chordstream, no tech flag, eSR 5.86, 248 BPM. **12-19: 89.67%, UR 334, +7.5 ms, 61 misses (+2.83%).** Peak 93.75%, UR 276, −1.7 ms (2024-03): −1.25%. Chordstream 93.33% (12-19: 90.53), stream 89.09 (85.39), light 92.77 |
| B | Cataclysmic Order - VENDeTTA [INSANE] (`sl11`) | 5.92 | 1.0 | 92.44 | 1012:945 | 291 / **+10.3 ms** | 45 | New, stream +tech, eSR as tech 6.62, peak 31.0, push. Chordstream 95.65%, **stream 89.07%** (1067 notes, 28 misses, UR 317), chordjack 85.29 (128 notes), light 97.45. Thirds +11.3 / +5.6 / +13.9 |

**VENDeTTA's three long stream runs:**

| Run | Rows/s | Nps | Acc | Miss | UR | Mean (ms) |
|---|---|---|---|---|---|---|
| 44.7–61.1 s | 14.1 | 23.0 | **94.33** | 5 | 247 | +8.3 |
| 98.2–111.3 s | 14.4 | 25.9 | 90.02 | 5 | 316 | +15.2 |
| 115.6–124.4 s | **20.1** | 28.1 | **81.38** | 14 | 374 | +19.8 |

- **PANIC is up 2.83% in two weeks,** with a third fewer misses. Re-judged it's 92.19%, level with the lowest of the three 2024 plays (92.21–93.62%). Both hands gained about 3 points, Space 1.5.
- **VENDeTTA shows the stream limit in one chart.** At 14 rows/s it held 94.33% while fresh. The same speed gave 90.02% later, denser and after more playing. At 20 rows/s it broke: 81.38%, 14 of the 37 re-judged misses, +19.8 ms late.
- **Same picture as before:** 93–94% at 12–15 rows/s (12-31), 89.11% at 18–19 (Trinity), 84.51% at 17.5 (ΩXIII).
- **Space is less of an outlier here:** 90.15 and 90.78%, 1–3 points behind the hands, against 7–9 on MOREЯAVES.
- **Plan checks:** 1 play per chart today ✓, nothing under 90% ✓. VENDeTTA is just under the ~93% push aim as tech. **Off-plan:** two more hard maps after the push, on the evening before the re-entry test, one of them with stream at 18+ rows/s.

Evening set, block 4 (20:59–21:04, ~5 min), about 5 minutes after block 3: re-entry charts 3 and 4, a day early (player's choice). Same sources (`--since 2027-01-02T20:55`).

| Day | Map | SR | Rate / mods | Acc | MAX:300 | UR / mean | Miss | Note |
|---|---|---|---|---|---|---|---|---|
| E | anubasu-anubasu - Materialize Anything [Extra] | 6.53 | 1.0 | 94.41 | 1385:878 | 251 / +5.0 ms | 40 | **Re-entry chart 3: inside the 4% rule** (floor 93.7). Jack, eSR 6.93. Peak 97.72%, UR 186, −1.2 ms (2023-10): **−3.3%**. **12-12: 91.20%, UR 301, 62 misses (+3.21%).** Chordjack 93.09% (12-12: 89.48; peak 97.03), chordstream 97.70, light 99.38 |
| E | LeaF - Alice in Misanthrope -Ensei Alice- [Alice in Wonderland] | 6.69 | 1.0 | 94.97 | 1697:996 | 235 / +1.4 ms | 42 | **Re-entry chart 4: inside the 4% rule** (floor 93.6), first play since the return. Chordstream, BPM changes, LN 10.8%. Peak 97.63%, UR 185, −3.4 ms (2023-10): **−2.7%**. Chordstream 95.24% (peak 98.12), chordjack 95.92 (98.78), stream 90.99 (93.13). Thirds −3.0 / −1.3 / +8.3 |

**By hand:**

| Chart | Play | Left | Space | Right | Repeats |
|---|---|---|---|---|---|
| Materialize Extra | Peak (2023-10) | 96.09 | 98.14 | 98.89 | 97.41 |
| | 12-12 | 89.01 | 86.72 | 94.77 | 87.04 |
| | **01-02** | **93.33** | **89.17** | **97.17** | **91.59** |
| Alice in Wonderland | Peak (2023-10) | 97.72 | 97.17 | 98.05 | 98.23 |
| | **01-02** | **95.32** | **90.42** | **96.23** | **95.30** |

- **Both count as the re-entry results for charts 3 and 4.** One try each, NoMod, as the test asks. Chart 1 was also taken after other play (12-11). They came after 7 other plays, so if anything they're low.
- **Chart 3 went from a stop to a pass in three weeks.** The left hand gained most (+4.3 points), and repeats at 134 ms rose from 87.04 to 91.59%.
- **Space is the biggest gap to the peak on both:** 9.0 points on Extra and 6.8 on Alice, against 1.7–2.8 for the hands. On Extra it took 18 of the 38 re-judged misses with 13% of the notes, more misses than on 12-12 (7), although its accuracy rose.
- **Fast stream held better than on VENDeTTA:** Alice's stream parts, mostly the closing 10 s run at 18.7 rows/s, gave 90.99% at UR 312. It's a familiar chart.
- **R1 (charts 1–4 within 1% of peak) is not met:** charts 3 and 4 are 3.3 and 2.7 points short.
- **Plan checks:** 1 play per chart ✓, nothing under 90% ✓. **Off-plan:** test charts played at the end of a long evening instead of fresh on 01-03.

Evening set, block 5 (21:04–21:09, one map), straight after Alice in Wonderland: re-entry chart 5. Same sources (`--since 2027-01-02T21:05`; the replay is an exported fail). Parts scored with a scratch script on `hiterr.py`.

| Day | Map | SR | Rate / mods | Acc | MAX:300 | UR / mean | Miss | Note |
|---|---|---|---|---|---|---|---|---|
| E | xi - Ascension to Heaven [Elysium] | 7.28 | 1.0 | 90.54 | 2093:1585 | 287 / +3.8 ms | 104 | **Failed** at 4628/5062 notes (91%), 269 s into 299 s. Acc covers only the notes reached. **Re-entry chart 5: not passed.** Chordstream, 200 BPM, eSR 7.28. Peak 93.51%, UR 246, −2.9 ms (2024-03); that play stood at 94.48% (re-judged) at the same point |

| Part of the chart | Nps | 2024-03 | 01-02 | UR, 01-02 | Mean, 01-02 |
|---|---|---|---|---|---|
| Up to 198 s | 17.1 | 95.29 | 92.28 | 274 | +3.5 |
| 198–203 s, chordstream burst | 33.3 | 90.00 | 81.25 | 398 | +14.9 |
| 203–241 s, easy part | 7.2 | 94.87 | 94.32 | 210 | −14.2 |
| **Ending, 241–246 s** | 30.2 | 95.70 | **97.35** | 189 | −0.5 |
| 246–251 s | 29.6 | 95.72 | 90.20 | 310 | +7.1 |
| 251–256 s | 29.8 | 94.30 | 85.79 | 279 | +19.2 |
| 256–261 s | 31.7 | 85.19 | 83.82 | 343 | +13.2 |
| 261–264 s, thinner | 25.4 | 91.80 | 85.79 | 260 | +19.1 |
| 264 s to the fail | 27.7 | 89.18 | 59.08 | 398 | +3.5 |

- **The player expected it:** the 200 BPM chordstream ending is the hardest part, and the speed isn't back at that level yet. The ending is where it failed.
- **The speed is there for about 5 seconds, then it can't be held.** After the easy part, the first 5 s of the ending gave 97.35% at UR 189, on time and above both old plays. Ten seconds in, hits were +19 ms late, and it broke about 25 s in.
- **So the gap in this ending is holding the speed, more than reaching it.** It's one play, at the end of a long evening and with no break after Alice, so tiredness counts too.
- **Space went first again:** 81.25% at 246–251 s, against 92.47 and 91.40% for the hands. Up to 198 s it was 86.76%, against 92.75 and 93.61.
- **Player's decision: the re-entry test is charts 1–4 from now on.** That matches rung R1, which only asks for charts 1–4. Chart 5 (eSR 7.28) is 1.7★ above C.
- **Off-plan:** fifth hard block of the evening, no break before a 5-minute map.

**Session summary (Day 24):** 10 plays, 6 of them new charts, ~38 minutes. Every planned aim was met: warm-ups 98.60 and 98.90%, jacks 98.21 and 97.64%, push 93.43%. Two extra maps gave 92.50% (PANIC, +2.83% since 12-19) and 92.44% (VENDeTTA). Re-entry charts 3 and 4 came in at 94.41 and 94.97%, both inside the 4% rule; chart 5 failed in its 200 BPM ending, and the test is now charts 1–4. Jacks at about 135 ms are solid. The gaps are Space on dense chordstream, holding speed above 24 notes/s (hits go late), and stream at 18+ rows/s.

**Focus for the next session:**
1. **01-03, finish the re-entry test: charts 1 and 2.** Charts 3 and 4 are done (01-02) and chart 5 is dropped (player); none of them is replayed. One try each, in this order, NoMod, scroll speed 35. Rest 1–2 minutes between charts. No pushes or other hard maps before or after it. If the hands are tired or sore, or both chordstream warm-ups come in under 98%, move the test to 01-04 and the dan to 01-06.
2. **Warm-up, ~10 minutes, ≥98%:** くるぶっこちゃん - DIGITAL DIVER 20XX［FUTURE］ (`sl1`, chordstream, no tech flag, eSR 4.35, peak 22.5, cj 2.6%, never played), saaa - HARDCORE UNDERSTAND [ANOTHER] (`sl3`, chordstream, no tech flag, eSR 4.34, peak 21.5, cj 3.6%, never played), then 7k Jack Maps in 2026.5 Part1 [[midjack]Ray // reg2] (jack, no tech flag, eSR 5.21, peak 26.5, cj 22.5%, 153 ms, never played; the jacks are the point: charts 1 and 2 are 19–24% chordjack by time).
3. **Stop at the first chart under its floor** (4% below peak):

   | # | Chart | SR / eSR | Type | Peak nps | cj | Best | Dec 2026 | Floor |
   |---|---|---|---|---|---|---|---|---|
   | 1 | Materialize Anything [Black Another] | 5.54 / 5.54 | chordstream | 28.0 | 15.8% | 99.11 | 97.00 | **95.1** |
   | 2 | New World [Black Another] | 6.20 / 6.20 | chordstream | 34.5 | 19.2% | 99.01 | 97.62 | **95.0** |

4. **Then stop.** Nothing hard after chart 2. Set C and propose the baseline updates from charts 1–4.
5. **01-04 rest, 01-05 7th dan attempt** and the Week 4 review.
6. **For Week 5: a Space slot and a speed-holding slot.** Space: fresh chordstream at C to C+0.3 with many single Space notes, measured against the hands. Holding: fresh chordstream with runs of 20–60 s at about 25–29 nps; compare the first 5 s of a run with the rest.

## Week 4 review
