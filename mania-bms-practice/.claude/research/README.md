# Research notes: 7-key rhythm games (osu!mania 7K and BMS)

Reference material for the training project. Step 1 (files 01–05) describes the games and their vocabulary. Step 2 (`reports/`) covers training methodology. The training plan is in [../plan/training-plan.md](../plan/training-plan.md) and the session log in [../log/sessions.md](../log/sessions.md) (Current values and an index of the week files).

**Project focus:** the goal is **osu!mania 7K**. Within 7K the priority is **rice (dense tap-note maps) over LN**. BMS matters only as a source of practice charts, played as 7K converts in osu! with the scratch lane removed. Read [02-osu-mania.md](02-osu-mania.md) and [04-glossary.md](04-glossary.md) first. In [03-bms.md](03-bms.md), only the difficulty-table section is directly useful; the rest is background.

| File | What's in it |
|---|---|
| [01-overview.md](01-overview.md) | What the two games are, how 7K is laid out, how osu!mania and BMS differ, and what that means for training |
| [02-osu-mania.md](02-osu-mania.md) | osu!mania mechanics: judgements and hit windows, scoring, accuracy, HP, mods, scroll speed, ranking |
| [03-bms.md](03-bms.md) | BMS mechanics: clients, judgements, EX score, DJ LEVEL, gauges, clear lamps, note types, options, difficulty tables, dan courses |
| [04-glossary.md](04-glossary.md) | Pattern and community vocabulary in English and Japanese, shared across both games |
| [05-open-questions.md](05-open-questions.md) | What is still unverified, and what to research next |
| [06-dan-difficulty.md](06-dan-difficulty.md) | How the 7K Regular Dans (5th → Stellium) scale difficulty in each skill category (jack, speed, tech, stream/stamina), measured from the course songs, and what to use instead of SR. Also the **section analysis** method for charts that mix skills (e.g. chordstream + chordjack): split by section type, place each type on its dan ladder, and score your replays per type with [`../tools/sections.py`](../tools/sections.py) |
| [07-bms-convert-guide.md](07-bms-convert-guide.md) | Review of the community "7K BMS Convert Grinding Guide" (Davteezy/Doorknob lv.00–24 + st0–st5 lists). Guide level → SR calibration from your library, a pattern check of its dan labels against the dan songs (right for peaks, about one dan high for sustained density), a check of its "converts are late" claim against your replays, jack/reading/delay methods, jack-tagged maps by SR, and where it conflicts with the plan. Matched map list: [research_notes/bms-convert-guide-maps.csv](research_notes/bms-convert-guide-maps.csv) |
| [08-stratosphere-charts.md](08-stratosphere-charts.md) | **Chart analysis of the Stratosphere collection** (sl0–sl6, 663 charts): type (chordstream / stream / jack, tech flag), eSR, density peaks and time above the 16 notes/s speed wall, single-Space (thumb) notes, your best pre- and post-break. Level summary, post-break results, practice-role lists for the current C, and every chart by level. Full data: [research_notes/stratosphere-charts.csv](research_notes/stratosphere-charts.csv). Refresh with `tools/collscan.py` + `tools/colldoc.py` |
| [09-orbital-space-charts.md](09-orbital-space-charts.md) | **Orbital Space** (sl7–sl12, 447 charts): the same analysis plus **rate columns** (HT SR, eSR at 0.9 / 0.85 / 0.75x, the rate that reaches C, the wall rate). When the collection becomes usable at each C and rate, jack charts as push targets at HT. Data: [research_notes/orbital-space-charts.csv](research_notes/orbital-space-charts.csv) |
| [10-sea-of-stars-charts.md](10-sea-of-stars-charts.md) | **The Sea of Stars** (st0–st4, 756 charts), same format as 09. The main jack supply (152 jack-heavy charts) once C reaches ~5.5. Data: [research_notes/sea-of-stars-charts.csv](research_notes/sea-of-stars-charts.csv) |
| [11-chart-notes.md](11-chart-notes.md) | **Single-chart analyses**, one section per chart, written by the `chart-analysis` skill: profile and eSR ([`../tools/chartinfo.py`](../tools/chartinfo.py)), sections on the dan ladders and replays per section type ([`../tools/sections.py`](../tools/sections.py)). Numbers only, unless recommendations were asked for |
| [12-hand-posture.md](12-hand-posture.md) | **Hand posture on the keyboard**: recommended starting posture, typing and piano studies, player opinions (resting vs floating, jacks, thumb), and how to test a change against the hit-error data |
| [`../tools/pickcharts.py`](../tools/pickcharts.py) | **Chart picker and pre-suggestion check** over the three collection CSVs (08–10), the jack packs and the session log. `check "<name words>"` prints type with the tech flag, eSR by the plan and as tech, density, jack share, LN, BPM changes and logged results, with WARN lines; `find --axis … --esr LO HI` lists candidates for a slot, leaving out tech-flagged charts unless asked. Used by the `pick-charts` and `log-session` skills, and required by CLAUDE.md before any chart is suggested |
| [research_notes/jack-packs-charts.csv](research_notes/jack-packs-charts.csv) | **The "7k Jack Maps" osu! packs** (365 charts, 2024.11 to 2026.11, SR 3.6–13.2, incl. 13 of the player's rate copies): the collection columns plus main jack gap (ms), left/right note share and busiest key. Read by `pickcharts.py`. Refresh, also after importing a new pack, with [`../tools/packscan.py`](../tools/packscan.py) |
| [research_notes/missing-table-charts.csv](research_notes/missing-table-charts.csv) | **Satellite sl0–sl12 and Stella st0–st3 charts not in the Stratosphere / Orbital Space / Sea of Stars collections** (2,090 of 3,785, tables as of 2026-12-11). Level, notes, BPM, Stellaverse pattern tags, whether another diff of the song is already owned, and Stellaverse / song / diff links. Curated rice picks from it, plus 2026 osu! 7K rice maps by mapper, are in the claude.ai doc [7K rice practice charts: new picks](https://claude.ai/artifact/SBdsHk2Ecd9DppgyncKbYx) |
| [reports/7K rice training methodologies.md](<reports/7K rice training methodologies.md>) | **Step 2: training methodology.** Accuracy bands, rate steps, repeat limits, session template, post-break volume ramp, the 7K Regular Dan ladder (96% pass rule), how to use BMS converts and tools, and open gaps |
| [research_notes/7K rice training methodologies/](<research_notes/7K rice training methodologies/>) | Sourced notes behind that report: VSRG rice training, 7K technique and dans, BMS/IIDX kaiden practice, motor-learning science, practice tooling |

Player profile: [../profile/baseline.md](../profile/baseline.md)

## Confidence labels

- The step 2 report uses its own tags: **[E]** evidence (research), **[P]** primary source, **[C]** community opinion, **[I]** inference.
- No label: taken from a primary source (osu! wiki, beatoraja source code, Stellaverse site, iidx.org), cited in each file.
- **(community knowledge)**: widely repeated in the community but not checked against a primary source in this pass.
- **(unverified)**: plausible but not confirmed. Check it before relying on it.

Research date: 2026-12-09.
