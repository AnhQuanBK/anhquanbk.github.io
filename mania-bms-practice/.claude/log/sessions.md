# Session log

Goes with [the training plan](../plan/training-plan.md). Short notes are fine. After playing, run `/log-session` on the PC with the osu! folder ([skill](../skills/log-session/SKILL.md)): it reads the replays with [`tools/sessionreport.py`](../tools/sessionreport.py) and files the set in the current week's file. Or fill it in yourself.

**Current values** (update at the weekly review)

| Item | Value |
|---|---|
| Plan week / phase | **Week 2, Phase 1 (derust), from 2026-12-16** (60–75 min a day in 2 blocks, 5 days, push plays, 7th dan attempt on the last day). Started 2026-12-09. Week 1 reviewed 2026-12-14. **Plan v1.4 from 2026-12-18: fresh maps instead of repeats** (1 play of a chart a day) |
| Comfort SR **C** | **≈ 5.4★ from 2026-12-16, by the +0.2★ rule**: ≥96% on 3 new charts at eSR 5.0–5.3 on 12-13 (98.10, 98.53, 96.16) and 12-16 (rough 97.61, Lucifuge Rofocale 96.61, Rin-Rin [W] 97.97, eSR 5.04–5.06). Bands: warm-up 3.9–4.4, consolidation 5.1–5.4, push 6.2–6.6, stamina ≈ 4.9. **Next step (→ 5.6), day 1 of 2 on 2026-12-17:** Angel dust 96.16, Dstorv 96.84, Immigrants From Fantasy 96.94 (as tech), all new at eSR 5.24–5.25; ametsuchi 98.23 at 5.33. **12-18 didn't qualify:** STAR OF ANDROMEDA 96.06, H∀TE [ANOTHER 2000Notes] 95.89, Altale 95.76 (as tech), new at 5.34–5.39; Luca [ABNORMAL] 98.76 at 5.49. Day 1 still needs a second day. 12-16: Hope 98.22% at eSR 5.40 (jack); pushes island dream 95.32% (6.15), Arcadia 95.17% (6.00), Deublithick 89.78% (6.28, back half at 26–32 nps). Was 5.2 from the re-entry test on 12-12 (chart 1 97.00%, New World 97.62%, Materialize Extra 91.20%: stop). 12-14: familiar 5.8–5.9★ 1.6–1.8% below peak; chordstream pushes at eSR 6.2 92.99% and 93.37% (on target), albatross 90.99% at 6.30 (30 nps runs of 3-note rows 87–89%); speed pushes at eSR 6.3–6.4 95.5–96.6% (above target). By axis: chordstream higher (energy night 95.43% at eSR 6.04), jack lower when the jacks are ~130 ms or faster (Arcadia's 125 ms bursts 69.6%). Was 3.8★ on 12-09, about 5.9★ at the break (July 2025) |
| Scroll speed / universal offset | 35 (BPM scaling off) / −30 ms |
| Knock list | Jack: HaL feat. riri - Arcadia -幻眠る- (`sl9`, 6.00). 2026-12-18: 94.66%, its 125 ms chordjack bursts 75.5% (12-16: 73.5%, 12-13: 69.6%). Measure the bursts; replace at 90% on them. Chordstream: The island of albatross [EX] (`sl11`, 6.30). 2026-12-14: 90.99%, 30 nps runs 87.5–88.9%. Since v1.4: repair with fresh chordstream maps at C to C+0.3 (0.85x copy optional). Tech: Spiritoso Killer [SP DEATH] (`sl10`, chordstream +tech, as tech 6.35), from 2026-12-18 in place of Elina [HARDEST] (95.45% on 12-17). 12-18: 91.99%, single-note stream at 24–26.5 nps 85.6%, chordjack 92.8%. Speed: Deublithick [HARDEST] (`sl12`, 5.98, eSR 6.28). 2026-12-16: 89.78%, its 53 s back half at 26–32 nps 80.7–86.0%. Since v1.4: repair with fresh thin-stream maps at C to C+0.3 (0.85x copy optional); one try a day on any knock map |
| Mean hit error / UR (replay) | **2026-12-18 (RT on): long runs above 24 nps still drift late (ブラーブルー [Etude] +5 → +22 ms over a 30 s run at 28.5 nps); short ones don't (Spiritoso Killer 7–9 s runs, early at −5.7). Consolidation maps: last third +9.5 to +10.6 on 3 of 4. Above 24 nps it's the fingers now (left +12.7, right +6.1, Space +1.4); Space alone +9.0 to +10.1, still improving.** 12-17: tinnitus +21.0 ms on 37 s of stream at 24.7 nps; Space alone +12.1. Since 12-10: late above ~20–24 nps, rising through long dense runs; Space was +16 to +21 alone on 12-16 with RT off or on. At peak: about −5 to +6 ms, UR 150–210 |
| Highest 96% dan | 7th (pre-break). 10th survived at 90.63% (2025-06-15) |
| Axis levels (highest dan song ≥96%, pre-break) | Jack 5th · Speed 6th · Tech 3rd (4th–7th not played; 8th 94.69%) · Stream 7th. **2026-12-10: Tech 3rd 96.23% (still ≥96), Speed 2nd 97.65%.** Re-test in Week 4. Anchors: plan Section 5 |
| eSR offsets | **Speed +0.3** (plan v1.3, 2026-12-14; was +0.8) · Tech +0.7 · Jack +0.4 · Stream/stamina 0. Speed re-checked at the Week 2 review, the rest after 4 weeks |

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

## Weeks

One file per plan week: its days, then its weekly review at the end. The newest week's last Day has the **Focus for the next session**.

| Week | Dates | Phase | File | Review |
|---|---|---|---|---|
| 1 | 2026-12-09 to 12-15 | Phase 1, derust (30–45 min) | [week-01.md](week-01.md) | Done 2026-12-14: C 5.2 unchanged, jack weakest, speed offset +0.8 → +0.3 (plan v1.3) |
| 2 | 2026-12-16 to 12-22 | Phase 1, derust (60–75 min, pushes, 7th dan on the last day) | [week-02.md](week-02.md) | Due at the end of the week |

A new week gets `week-NN.md` (two digits), a row here, and the heading `# Week N: <start> to <end>`. Days are `## Day N — YYYY-MM-DD` (N counted from 2026-12-09); `tools/pickcharts.py` reads the table rows under them for earlier results.
