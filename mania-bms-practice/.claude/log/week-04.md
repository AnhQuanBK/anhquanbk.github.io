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
Minutes: ~22 · Hands: fine (player) · Week 4 schedule: C step, then stream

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

**Session summary (Day 23):** 7 plays, 6 charts, all new, ~22 minutes. Hands fine, no sign of the 12-30 left-hand tiredness. C step 2 of 3 (C stays 5.6), missed on Rigel's 115 ms repeats. Stream at 12–15 rows/s is 1–2% short of the aim.

**Focus for the next session:**
1. **01-01, rest.**
2. **01-02, jack slot, then one push.** Materialize Anything [Almighty] (`sl7`, jack, no tech flag, eSR 6.16, peak 28.5, cj 24.4%, 134 ms, never played; the jacks are the point), aim ≥95%; compare left and right. Then one push: HOUJIROU / obj:marquee - MOREЯAVES [EX] (`sl12`, chordstream, no tech flag, eSR 6.29, peak 33.5, cj 2.6%, never played), aim ~93%.
3. **01-03, re-entry test, charts 1–5,** 01-04 rest, 01-05 7th dan attempt.
4. **NS18 waits.** It has the same 12–15 rows/s at a much higher eSR (6.25). First, in Week 5, a fresh stream chart at today's level: Fly up to : the Sky [Insane] (`sl3`, stream, no tech flag, eSR 5.59, peak 28.0, cj 1.1%, never played), then DJ Ash Ketchum - LOSTSILVER .EXE (`sl9`, stream, no tech flag, eSR 5.41, peak 27.5, cj 1.4%, never played).
5. **C step again in Week 5,** 3 new charts. Don't replay Rigel or XIX. Jack speed: 120–125 ms before 111–115 ms.

## Week 4 review
