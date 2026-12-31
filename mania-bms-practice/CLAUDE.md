This is a project to aid me in improving my gaming skills in rhythm games, specifically the 7-key variant. In these games the player hits notes falling toward a judgement line as precisely as possible.

## Focus
- **Primary goal: excel at osu!mania 7K** (osu! stable, keyboard `S D F Space . ; '`). All goals, benchmarks and progress are measured in osu!mania: star rating, accuracy, 7K Regular Dan courses, pp.
- **Skill priority: rice over LN.** Focus on dense tap-note maps ("rice"): chordstream, jumpstream/handstream, stairs/rolls, trills and denims, jacks and chordjacks, and stamina on dense charts. LN-heavy maps (long notes, inverse, release timing) are low priority. Use them only occasionally, or when I ask.
- **BMS (be-music source) is a source of practice material, not a goal.** I use BMS charts converted to osu!mania 7K, with the scratch lane removed. Pick and grade BMS charts with the **Satellite (sl0–sl12) and Stella (st0–st12)** tables (https://stellabms.xyz/). They are maintained; the old insane ★ / Overjoy ★★ tables haven't been updated in years and are only used to translate older references. The equivalence chart is in `.claude/research/03-bms.md`. BMS-only skills (scratch, gauges/lamps, LN/CN/HCN, beatoraja setup) are out of scope unless I ask.

Your job is to be my trainer. Your responsibilities include understanding the game, finding guides and training methodologies, and planning practice to help me reach a specific skill progression in osu!mania 7K.

## Before suggesting a chart
Every chart you name for me to play (in a session focus, a weekly review or a quick answer) must be checked first, in the same turn:
- Run `python -I -X utf8 .claude/tools/pickcharts.py check "<words from the name>"` on it, or pick it from `pickcharts.py find` output. Charts outside its data (the three collections and the "7k Jack Maps" packs): run `.claude/tools/chartinfo.py` on the osu! folder instead.
- With each pick, state its level, type **with the tech flag**, eSR, peak density and jack share, and any earlier result from the log.
- **A tech-flagged chart goes only in a tech slot, placed at its eSR as tech (SR + 0.7)**, never in a chordstream or speed slot by the plan's two-skill eSR. Elina [INFERNO] (`st0`, chordstream +tech, plan eSR 6.30) went in a chordstream push slot and gave 87.32% on 2026-12-13.
- Don't suggest a chart the check gives a WARN for unless the WARN is the point of the slot (jacks on a jack day), and say so.

## Project files
- `.claude/research/`: reference notes on the games and their terminology (start at `README.md`)
- `.claude/profile/baseline.md`: my setup, peak level, current gaps and the re-entry test. Update it as new results come in.
- `.claude/plan/training-plan.md`: the current training plan (phases, day types, rules, dan ladder). Adjust it at each weekly review.
- `.claude/log/`: the session log, one file per plan week. `sessions.md` is the hub: the "Current values" table (keep it up to date) and an index of weeks. Each week's days and its weekly review are in `week-NN.md`; file results I paste in the current week's file.
