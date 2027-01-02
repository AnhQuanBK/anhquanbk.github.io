# Player baseline

Recorded 2026-12-09. Sources:
- The player's own answers.
- Public best scores from the osu! API at https://osu.ppy.sh/users/9637110/scores/best?mode=mania. The profile stats page needs a sign-in, so rank, total pp and play count are not recorded here.
- **Local osu! stable databases** (`F:\osu!\osu!.db`, `F:\osu!\scores.db`, `osu!.Admin.cfg`, and `collection.db` from 2026-12-10), read on 2026-12-09 with [`tools/osudb.py`](../tools/osudb.py). They hold 3,698 local 7K passes on 1,990 charts (2021-04 to 2025-07). That is far more than the API shows, because most of the 2025 play was on unranked BMS converts and was played offline.

**Caveats on the local data.** `scores.db` keeps completed plays. Fails and quits are not saved, so accuracy at high SR is a little better than it really was. **Exception:** exporting the replay of a failed play from the fail screen saves it to `scores.db` (and `Data/r/`), with accuracy over only the notes reached. The player does this on purpose to get fails analysed (first: Materialize Anything [Extra], 2026-12-09). `tools/osudb.py` leaves these out of the pass statistics and `tools/hiterr.py` marks them "failed at". Four older exported fails exist (2022–2025, mostly practice packs). The pre-break tables below were computed before this filter, so they may include them: at most 4 of about 1,990 charts. About 93% of the local scores have a blank player name and no online ID (offline play). They are counted as the player's own because they are on this machine. Scores under other names (imported replays) are left out. Star ratings in `osu!.db` match the current API values (checked on Materialize Anything).

## Goal
**Excel at osu!mania 7K.** Every target and benchmark is an osu!mania measure: star rating, accuracy, 7K Regular Dan, pp.

**Skill priority: rice (dense tap-note maps) over LN.** Training targets chordstream, jumpstream/handstream, stairs/rolls, trills/denims, jacks/chordjacks and dense stamina. LN-heavy maps are low priority. The Regular Dan line (rice) is the benchmark, not the LN dans. BMS charts converted to 7K (no scratch) are used only as **practice material**. Real BMS play in beatoraja (scratch, gauges, lamps) is out of scope for now.

## Setup
| Item | Value |
|---|---|
| Client | osu! stable (build b20261118 installed). beatoraja is installed, but it is not a training target. |
| Input | Keyboard, `S D F Space . ; '` (**left** thumb on Space: the left hand covers 4 columns, the right 3). Corrected by the player on 2026-12-25; earlier notes that say `J K L` mean `. ; '` (columns 5–7), and the per-column results are unaffected. The player tried `Z X C` for the left hand to ease the wrist (it was in the config saved 2026-12-23; the logged 2026-12-23 session was played on `S D F`). The config saved 2026-12-25 19:08 is back to `S D F` |
| Keyboard | **ATK RS7** (Hall effect, rapid trigger; exact variant not recorded). **Pre-break config found (2026-12-13):** two ATK driver exports, `E:\Mania.atk-keyboard-config` and `E:\Mania (1).atk-keyboard-config`, saved 2025-05-16 (peak period). Values, the same on all 96 keys: trigger travel **1.5 mm**, **RT on, press 0.5 / lift 0.5 mm**, dead zones 0.16 / 0.16 mm, NKRO on. No SOCD, DKS, tap-dance or macro was bound to a play key. The two files differ only in F1, which `(1)` remaps to Left Win. So the old first-press point equals the current one (1.5 mm), which explains the matching latency (Latch +0.6 ms now, −0.9 ms before). The only difference is RT sensitivity: 0.5 / 0.5 then, 0.25 / 0.15 now. The values look like driver defaults with RT switched on. **Current values (driver screenshot, 2026-12-10):** trigger travel **1.500 mm**, RT **off** (inactive values 0.5 / 0.5 mm), dead zones 0.160 mm press / 0.160 mm lift. Plan: keep the 1.5 mm travel and dead zones; turn RT on at press 0.25 / lift 0.15 mm on the 7 play keys only (first-press timing stays at 1.5 mm, so taps and the offset don't change; only repeat presses like jacks change); run the wiggle test; save to the onboard profile; then freeze it until the re-entry phase ends. **First check (2026-12-10, RT on at 0.25 / 0.15 mm, confirmed):** Run!Cat!Run! 99.32%, −3.1 ms, UR 143, and シグナルほっぴんぐ 98.59%, +2.1 ms, UR 181. Timing on both is unchanged from before the break, so the offset stays at −30 ms. **2026-12-14: RT turned off on Space only** (player). The other 6 play keys keep RT 0.25 / 0.15 mm; travel stays 1.5 mm on all 7, so Space's first press is unchanged and only repeat presses on Space (jacks, trills through the thumb) now need a full release. First 4 plays after it (5.8–6.2★): Space alone at ≥12 nps +15.7 ms (12-13, RT on: +12.6), Space column +15.6 at 24+ nps against +14.1 / +14.6 for the left / right fingers. Too few plays to judge yet. Four sets with RT off on Space (12-14 to 12-16 midday): Space alone +15.7 to +16.7 ms. **2026-12-16 evening: RT turned back on for Space** (player), so all 7 play keys have RT 0.25 / 0.15 mm again. First 5 plays after it: Space alone at ≥12 nps **+20.8 ms** (with the right hand only +26.0, with the left only +9.2), and +15.8 on We Want To Run the same night. RT doesn't change when a first press lands (travel is 1.5 mm either way), so the late Space alone is the thumb, not the switch. Keep this setup until the Week 2 review. |
| Hand posture | **Left wrist bent outward, toward the little finger, more than the right** (player, 2026-12-25). One photo from above, left hand only (2026-12-25): the forearm comes in diagonally from the left (elbow out) and the hand turns back at the wrist, very roughly 10–20° by eye; forearm appears to rest on the desk mat; thumb reaches well out to Space; little finger curled near Caps/A. The other hand may have held the phone, so confirm in play. **Right hand: fine, no change** (player, with a photo, 2026-12-25): all three fingers curled, index on `.` one row below `;` and `'`. Keep `.`: on `L` the index would be too straight (player). Backward bend, keyboard feet and chair height not recorded. Test: [12-hand-posture.md](../research/12-hand-posture.md) |
| Scroll speed | **35**, "Scale scroll speed with BPM" **off**, per-beatmap speed off (from `osu!.Admin.cfg`) |
| Universal offset | **−30 ms** |
| Display | 1920×1080 fullscreen, frame limiter Unlimited, background dim 100%, beatmap skins ignored, hit error meter on (scale 0.75) |
| Skin | `-   #YuSeol's Wide Variant` |
| Rate tool | **osu-trainer**, installed long ago and still works for making new rate copies of a chart (player, 2026-12-11; version not recorded). HT (0.75x) is the only rate built into stable, so osu-trainer is how to get 0.8–0.95x and 1.05x+ copies. Rate copies are new local maps with their own hash and are practice only. |
| Break | **Last local play 2025-07-29**, so about **16 months off** as of 2026-12-09. osu! last visit 2025-10-12. The last online top play is 2024-03-23, but the player kept playing offline through Feb–Jul 2025. |

## Peak level (before the break)

### Practice history (local scores)
| Period | 7K passes | Active days | Typical day |
|---|---|---|---|
| 2021–2023 | ~500 | scattered | |
| Feb–Mar 2024 | 735 | 31 | 23 passes, ~50 min of chart time |
| **Feb–Jul 2025** | **2,454** | **121** | **19 passes, ~42 min of chart time** (most 136 min) |

About 99% of plays were rice: maps with over 30% LNs make up 1% of scores. About 62% were BMS converts. 269 plays in 2025 were on rate-edited maps (0.84x–1.16x). Mods were almost always NoMod. HT (162 plays) and RD (147 plays) appear occasionally.

### Accuracy curve by SR (best NoMod pass per chart)
| SR band | 2021–23 median | 2024 median | Jun–Jul 2025 median | Jun–Jul 2025 share ≥96% / ≥93% |
|---|---|---|---|---|
| 5.0–5.5★ | 97.9% | 97.9% | **98.5%** | 96% / 100% |
| 5.5–6.0★ | 97.0% | 96.6% | **97.2%** | 82% / 99% |
| 6.0–6.5★ | 95.0% | 95.1% | **96.1%** | 52% / 93% |
| 6.5–7.0★ | 94.6% | 93.7% | **93.7%** | 3% / 60% |
| 7.0–7.5★ | 92.3% | 92.4% | **91.6%** | 2% / 25% |
| 7.5–8.0★ | 91.1% | 87.0% | **89.1%** | 0% / 0% |

Reading the curve (2025, 5.5–7.5★): **accuracy ≈ 94.0% − 3.4% per ★ above 6.45★.**
- **97% line (comfort SR C): about 5.9★** at the break.
- **96% line (dan pass standard): about 6.2–6.3★.** About half of 6.0–6.5★ charts reached 96%.
- **93% line: about 6.8–7.0★.**
- The curve was **almost flat from 2021 to 2025**, despite about 2,450 passes in 2025. Only the 6.0–6.5★ band improved (about +1%). More volume without structure did not move the ceiling, which is the main argument for the structured plan.

### Local best scores (NoMod)
| | Chart | SR | Acc | Date |
|---|---|---|---|---|
| Highest SR at ≥96% | Silentroom - NULCTRL [NUL] (st0) | 7.21 | 96.87% | 2025-05-05 |
| | Feryquitous - Strahv -Despair & Hope- (st0) | 7.00 | 96.60% | 2025-06-16 |
| | Kato Megumi - M flat [Megumi 180] | 6.95 | 96.43% | 2025-05-25 |
| | C.T.C. [c.t.c.] (st1) | 6.85 | 96.94% | 2025-05-03 |
| Highest SR at ≥93% | Materialize Anything [Jinjin's Synthesis] | 7.78 | 93.98% | 2023-10-28 |
| | sola [Other] (st2) | 7.73 | 93.54% | 2025-05-05 |
| | 月と狼と砂糖菓子 [Lunatic] (st1) | 7.63 | 93.98% | 2024-03-14 |
| | Cosmogazer [3099.10.13] (st2) | 7.52 | 93.85% | 2025-05-03 |

Last month before the break (Jul 2025): best results were Rigid Paradise [Bracket Paradise 180] 7.26★ 91.1%, ロリキート (st0) 6.90★ 92.8%, Happiness 202%!!! [drug 0.9x] 6.83★ 95.5%, and Gardens Under A Spring Sky [Blocko's Daylight] 6.61★ 96.2%.

### osu!mania 7K dans
- **7th Regular Dan**: passed with > 96% accuracy (player's report). **This is the official peak.** The pass is not in the local `scores.db`, which may be from an older install or an older course version.
- **7th Regular Dan, 2026-12-21 (after the break): 90.21%**, a survive. See Current state below for the song split.
- **10th Regular Dan (Phase III)**, local scores: **89.07%** (2023-10-23) and **90.63%** (2025-06-15). Both are survives, not passes; the current rules need **96%** with no pauses inside a song. The curve above predicts about 90% at 7.56★, so 10th matched general form.
- **8th Dan (Phase II, marathon)**, local: 90.83% (2021), 91.17% (2022). This is an older course version, not Jinjin's current 8th.
- 8th and 9th on the current courses: not in the local data.
- Course SRs today: 7th 6.43, 8th 6.97, 9th 7.36, 10th 7.56, Extra Gamma 8.19. See the step 2 report for the full ladder.

### Skillset profile (new from local data)
Two independent measures agree.

**1. The "7K Regular Dan {Stream, Jack, Speed, Tech} Practice" packs** (best NoMod acc, any year). These are the course songs. The 4th slot is stream at 7th/10th and **stamina** at 8th/9th/Gamma (marked *). See [../research/06-dan-difficulty.md](../research/06-dan-difficulty.md) for how each category scales:

| Dan level | Stream / Stamina* | Jack | Speed | Tech |
|---|---|---|---|---|
| 7th | 97.97% (6.39★) | 94.92% (6.21★) | 95.21% (**5.47★**) | — |
| 8th | 94.65%* (6.93★) | 88.55% (**5.73★**) | 94.49% (6.39★) | 94.69% (6.25★) |
| 9th | 93.73%* (7.36★) | 92.27% (6.38★) | 93.68% (6.36★) | 92.69% (6.22★) |
| 10th | 88.71% (7.57★) | 91.59% (7.05★) | 90.75% (6.59★) | 90.38% (6.25★) |
| Gamma | 86.06%* (8.00★) | 86.95% (7.88★) | 87.62% (7.31★) | 88.47% (7.23★) |

At the same dan level, the stream/stamina maps are rated 0.5–1.3★ higher than the others, yet they score the same or better. This is partly by design: across all dans 5th–Stellium the designers rate speed about 0.8★ and tech about 0.7★ lower in SR than the stream/stamina song of the same tier (06-dan-difficulty.md), so SR understates speed and tech for everyone, not only for this player. Relative to SR, **stream/chordstream is the strongest skill**. **Speed, tech and jack are weaker.** The two outliers are Speed 7th (only 93–95% at 5.47★) and Jack 8th (88.6% at 5.73★).

**Caveat (2026-12-09).** Measured against the **dan tier** instead of SR, the four skills are close: within about 1–3% of each other at 8th, 9th, 10th and Gamma. The exceptions are Jack 8th (minijacks inside 193 BPM streams), which is low, and Stream 7th, which is high. At 10th and Gamma the stream/stamina song is actually the lowest or near-lowest. Part of the "speed is weak at equal SR" signal (here and in measure 2) is probably SR's own bias against thin fast patterns, which affects every player. Test the gaps against the dan song of each category, not against SR.

**2. Note patterns parsed from 868 played charts** (2025, 5.5–7.6★, LN < 20%), comparing accuracy at equal SR:
- **Rows per second (how fast note rows arrive, whatever the chord size) is the clearest weakness:** −1.0% accuracy for each +1.6 rows/s at the same SR. The fastest third of charts scored 0.9% below the curve, and the slowest third 0.5% above it.
- Chord density: thin charts (mostly single notes) scored 0.7% below the curve, and chord-heavy charts 0.4% above it.
- Jack share: little effect once SR is held fixed (jack-heavy charts were slightly *above* the curve). The jack weakness in the practice packs is probably specific to fast or long jack sections, not jacks in general.
- Chart length (2–3 minutes typical): no effect.

**Summary:** strong at **dense chord material** (chordstream, jumpstream/handstream, chordjacks inside streams). Weak at **fast, thin patterns**: high-BPM single streams, trills/rolls, fast bursts and fast tech. This matches the Day C (Speed) and Day B (Tech) skill blocks in the plan. Treat it as a strong hint, not a measurement; the Week 1–2 logs should confirm it.

### BMS table level → osu! SR → accuracy (calibration, local data)
Best NoMod pass per chart, all years. SR is the osu! 7K convert rating.

| Level | Charts | Median SR [middle half] | Median acc | ≥96% | ≥93% |
|---|---|---|---|---|---|
| sl0 | 30 | 3.79 [3.59–4.04] | 99.2% | 100% | 100% |
| sl2 | 45 | 4.63 [4.43–4.76] | 98.8% | 98% | 100% |
| sl4 | 46 | 4.98 [4.89–5.11] | 98.5% | 100% | 100% |
| sl5 | 37 | 5.23 [5.01–5.49] | 97.9% | 92% | 97% |
| sl6 | 32 | 5.43 [5.22–5.62] | 97.7% | 88% | 100% |
| sl7 | 46 | 5.61 [5.40–5.91] | 97.2% | 80% | 100% |
| sl8 | 49 | 5.82 [5.70–6.05] | 96.6% | 73% | 96% |
| sl9 | 23 | 5.99 [5.85–6.18] | 96.2% | 65% | 96% |
| sl10 | 38 | 6.03 [5.83–6.26] | 96.1% | 53% | 100% |
| sl11 | 40 | 6.19 [5.99–6.39] | 95.4% | 28% | 88% |
| sl12 | 43 | 6.26 [5.97–6.52] | 94.5% | 26% | 72% |
| st0 | 82 | 6.67 [6.38–6.90] | 93.8% | 9% | 62% |
| st1 | 115 | 6.75 [6.45–6.92] | 92.9% | 2% | 45% |
| st2 | 54 | 7.11 [6.78–7.32] | 91.2% | 0% | 19% |
| st3 | 39 | 7.33 [6.93–7.50] | 89.6% | 5% | 18% |
| st4 | 12 | 7.18 [6.87–7.61] | 89.0% | 0% | 0% |

Use: **sl7–sl8 ≈ comfort (C)**, **sl10–sl12 ≈ the 96%/7th-dan band**, **st0–st1 ≈ the 93% band (8th–9th dan SR)**, **st2–st3 = push**. The SR spread inside one level is wide (±0.3★), so pick by SR first and use the level as a tie-breaker. The upper end of the table range is st4 (12 charts) and one st6, above the st3 the player reported.

### In-game collections (`F:\osu!\collection.db`)
Read on 2026-12-10 with `tools/osudb.py --collections`. Chart-by-chart pattern analysis: [Stratosphere](../research/08-stratosphere-charts.md), [Orbital Space](../research/09-orbital-space-charts.md) and [The Sea of Stars](../research/10-sea-of-stars-charts.md) (the last two with SR and eSR at slower rates) (add `--list <name part>` for every chart in a collection with SR, LN % and best NoMod acc). "Played" = has a completed NoMod pass; acc is the best pass, any year. The table-level collections cover far more charts than have been played, so they are the main pool for picking practice maps by level.

| Collection | Contents | Charts | SR range (median) | Played | Best ≥96% | Median best acc by SR |
|---|---|---|---|---|---|---|
| 0 Chordstream Planet | Hand-picked chordstream: singles, 7K Chordstream Practice Pack, 7777's practice packs 23/25/27, High BPM pack. 5 LN-heavy charts (>30% LN), e.g. phony [antipathy world]: skip on rice days | 228 | 4.78–9.83 (7.54) | 58 | 14 | 6.0★ 95.4%, 6.5★ 94.4%, 7.0★ 90.1%; one pass ≥7.5★ |
| 1 Stratosphere | Satellite **sl0–sl6** | 663 | 3.31–6.12 (4.74) | 234 | 224 | 98–99% at every band |
| 2 Orbital Space | Satellite **sl7–sl12** | 447 | 4.08–7.13 (6.03) | 229 | 122 | 5.5★ 96.4%, 6.0★ 95.9%, 6.5★ 94.7% |
| 3 The Sea of Stars | Stella **st0–st4** | 757 | 5.12–8.74 (6.97) | 273 | 11 | 6.0★ 93.3%, 6.5★ 92.7%, 7.0★ 91.7%, 7.5★ 89.8% |
| 4 Echoes of Fallen Civilizations | Stella **st5–st12** + a few Dystopia dy0–dy4. 薄雲 [六角形的+] (st7) is rated 27.36★ by osu! (SR artefact, ignore); one chart missing from osu!.db | 456 | 6.53–10.61 (8.12) | 1 | 0 | — |
| 5–7 VNMC Finals / Round 16 / Semi | 4K tournament pools (LN-heavy). Out of scope | 43 | 2.6–7.0 (4K) | 0 | — | — |

Pre-break reading: Stratosphere was cleared, **Orbital Space was the 96% edge**, Sea of Stars was the push zone (~92%), Echoes was untouched. Unplayed charts in Orbital Space (about half) and Stratosphere (about 2/3) are the supply of **unfamiliar** charts for sight-reading checks such as the re-entry gate.

## Assessment
**Strengths**
- High-level 7K reading and accuracy at its peak. A 96% 7th dan pass, 10th survived twice (~90%), and ≥93% on several 7.5–7.8★ charts put the player in an advanced bracket.
- **Dense chord material** (chordstream, jumpstream) is clearly the strongest skill relative to SR.
- A large, well-used practice library: about 1,200 BMS convert charts played from sl0 to st4, with a calibrated level-to-SR table above.
- Good practice habits already: about 120 active days in H1 2025, with consistent daily volume.

**Gaps and risks**
1. **Rust after a ~16-month break.** Current level is unknown. A rough expectation is to lose some speed and stamina first, with reading holding up better. Peak skill usually comes back much faster than it took to learn. This is an estimate, not a measurement; the re-entry test below measures it.
2. **Speed and thin fast patterns** (high-BPM streams, trills/rolls, fast tech) lag behind the player's SR level. Jack and tech practice maps also scored below stream maps of the same dan.
3. **Plateau before the break.** The accuracy curve barely moved from 2021 to mid-2025 despite heavy volume. The gap between the 96% line (~6.25★) and the 10th-dan SR (7.56★) is about 1.3★. 8th dan at 96% (6.97★) is the realistic next rung; 10th at 96% is a long-term goal.

## Current state (first session, 2026-12-09)
Five saved plays, all NoMod, compared with the same charts before the break. Timing is from the local replays ([`tools/hiterr.py`](../tools/hiterr.py)); "nps" is notes per second over the whole chart.

| Order | Chart | SR | nps | Acc now / before | Mean hit error now / before | UR now / before |
|---|---|---|---|---|---|---|
| 1 | XVOTO [ZOI] (sl3), first play of the day | 4.41 | 13.2 | 93.3% / 98.9% | **+13.6** / −2.3 ms | 249 / 180 |
| 2 | Latch [Spinner+] (sl1) | 3.78 | 12.8 | **97.9%** / 99.6% | **+0.6** / −0.9 ms | 207 / 151 |
| 3 | 5億円が欲しいRENAISSANCE [ZOI] (sl5), 192 BPM | 5.82 | 17.5 | 86.1% / 97.5% | **+23.3** / +6.2 ms | 315 / 208 |
| 4 | Materialize Anything [Extra] (re-entry chart 3) | 6.53 | 19.4 | **Failed** at 62% of the notes (88.0% up to there) / 97.7% | **+14.1** / −1.2 ms | 297 / 186 |
| 5 | 空想都市トーキョー -Dreaming- (sl5) | 5.50 | 14.6 | 91.5% / 97.7% | **+7.7** / −5.1 ms | 305 / 209 |

- **The late timing is not a constant offset.** On the easiest chart (Latch, 3.78★, once warmed up) the mean was +0.6 ms, on time. Lateness grows with note speed: +8 ms at 14.6 nps, +14 ms at 19.4 nps, +23 ms at 17.5 nps / 192 BPM. On RENAISSANCE it got worse through the map (+7 → +27 → +36 ms by thirds): the hands fall behind the notes and can't catch up. That is lost speed, not a timing setting. **Keep the −30 ms offset.** (The player first said the setup was unchanged since 2025, but on 2026-12-10 said the keyboard's key config was lost. Latch's near-zero mean shows the current config's latency is close to the old one.)
- **The spread is about 40–50% wider everywhere** (UR 207–315 against 150–210), even at 3.78★. That is the general rust, and it comes back with easy volume.
- XVOTO (+13.6 ms) was the first play of the day, cold. The plan does not count the first 1–2 plays.
- This fits the pre-break profile: fast, thin patterns were already the weakest skill, and they are the first to go.
- **Comfort SR C (97%) ≈ 3.8★ today** (Latch 97.9% at 3.78★), against about 5.9★ at the break. **93% is around 4.5–5.0★**, and 5.5–6.5★ gives 86–92%.
- **Day 2 (2026-12-10, RT on):** five plays at 3.0–4.8★, all within ±3 ms, UR 143–194 (10–30% above peak). Latch 98.36% (Day 1 97.91%). Chordjack Ascalon reg2 98.92% at 4.82★ (peak 99.69%). A later set the same day revised this. Unfamiliar stream converts at 4.4–5.3★ still came in at 90–95%, +12 to +17 ms late (XVOTO 95.08%, suffruti 90.68% vs 98.38% peak). The Space column ran 7–10 ms behind the other columns. An HT st3 attempt (bioluminescence, 5.81★ at HT) gave 86.36%. **Provisional C ≈ 4.0–4.2★ on unfamiliar converts. Re-entry test postponed** until XVOTO, or another 4.0–4.5★ stream convert, reaches ≥97%. Details in the log.
- **Day 2 evening (2026-12-10):** seven more plays (3.0–4.85★, plus Sangenshoku at HT). Pooled by local density: **on time below ~16 notes/s, +11 to +20 ms late above it**, and at the same density the last third of a map is 2–3× later than the first (fatigue). The left hand (S D F + left thumb on Space) is still 3–6 ms behind the right, mostly from the thumb: Space +10 ms at 12–16 nps against +3 for the left fingers, and +25 ms when it is a single note in a stream. Misses come mostly from thin, fast stream; chordjack is close to peak (Shiny chordjack 99.6%). Unfamiliar sl3 宵桜回廊 (4.05★) 95.90%: gate not met, C unchanged.
- **Day 2 late set (2026-12-10), dan-practice songs:** Speed 2nd 97.65% (peak 99.18%), Tech 3rd 96.23% (peak 98.96%, still at the pre-break Tech axis level), Mizu Hasu Lv.07 97.99%, Oceanus 95.43%. Hits moved about 6 ms earlier at every density (light parts now ~−10 ms), but dense parts are still ~23 ms later than light parts, as before, and the last third of a map is still later than the first. The left thumb is late when Space is alone or with right-hand notes (+17 ms), not when it is played with the left fingers (+6.5 ms).
- **6–7★ maps (st0–st3) are out of range for now.** Expect a fast recovery (weeks, not years), but that is an estimate to check against the log.
- **C ≈ 5.4★ from 2026-12-16** (Week 2 Day 1), by the plan's +0.2★ rule: ≥96% on 3 new charts at eSR 5.0–5.3 on 12-13 (98.10, 98.53, 96.16%) and 12-16 (97.61, 96.61, 97.97%). Before that, C ≈ 5.2★ from the re-entry test on 12-12. At the break it was about 5.9★. Gaps at 5.4: jack speed (chordjack at ≤134 ms 70–93%, at 153–217 ms 93–99%); the 24 notes/s wall (hits +13 to +21 ms late above it, on chordstream and speed charts alike); Space played alone +16 to +20 ms late; left fingers 6–8 ms behind the right on dense charts. Details in the log.
- **New gap from 2026-12-19: thin single-note stream at ≥17 rows/s.** On stream that is mostly single notes, the rows a second set the limit, not the notes a second. It breaks at only 21 notes/s: Speed of Link (5th Speed dan song) stream 91.9% (17–20 rows/s, 77–92% single notes; its chordstream 98.8%). シグナルほっぴんぐ [Delay] stream 83.7% (19–20 rows/s), Spiritoso Killer [SP DEATH] 85.6% (19.5 rows/s) and Altale [the story] 94.8% (18 rows/s) show the same. Chordstream at 10–12 rows/s holds 94–96% at 22–26 notes/s. This is the narrower form of gap 2 above. By 12-19 two other gaps had shrunk: Space alone is now about +10 ms late, and the left–right gap is about 2–4 ms.
- **7th Regular Dan since the return (2026-12-21): 90.21%**, NoMod, fresh after a warm-up, first attempt (pre-break: passed at >96%). By song: **Sudden Romance (jack) 85.90%**, Rengoku (tech) 90.24%, Witches Brew (speed) 91.74%, Out Of The Blue (stream) 93.31%. Alone before the break the jack, speed and stream songs were 94.92, 95.21 and 97.97%. **New gap: chordjack.** Sudden Romance's chordjack (25 nps, 3–4 note rows, 132 ms jacks) gave 80.60% at +22 ms late, and lost 3.66 of the run's 9.79 points; it matches Arcadia's 125 ms chordjack bursts on the knock list (75.5% on 12-18). Thin stream is second (Rengoku's stream 85.97%). Hits were late from the first dense bar: +19 ms above 20 nps in the first third, +13.6 ms overall (92.33% if centred). Σnergy -яevolution- right after it, on fatigued hands, held 96.08% for 81 s and then 92.00% on its 51 s run at 24 nps.


## Re-entry test (to measure current state)
Play each once after a short warm-up, with **no rate mods** and **the same scroll speed as before (35, BPM scaling off, offset −30 ms)**. Then record the results in the table below. Charts are taken from your own best scores, so each has a known peak to compare against. Peak acc is the best of the API and local scores.

| # | Chart (osu! stable) | SR | Peak acc | Now acc | Notes |
|---|---|---|---|---|---|
| 1 | Materialize Anything [7K] Black Another | 5.54 | 99.11% (2025-06) | **97.00%** (2026-12-11) | −2.1%. UR 211 (peak 150), +5.4 ms. Chordjack 93.8% (peak 98.8%), chordstream 98.0% |
| 2 | New World [7K] Black Another | 6.20 | 99.01% (2024-03) | **97.62%** (2026-12-12) | −1.4%. UR 189 (peak 143), +4.1 ms. Its short thin-stream bursts at 31 nps 85.4% (peak 95.4%); chordstream and chordjack within 0.5–1.5% |
| 3 | Materialize Anything [7K] Extra | 6.53 | 97.72% (2023-10) | 91.20% (2026-12-12) | **Stop:** −6.5%, past the 4% rule. 77% chordjack (134 ms jacks, eSR 6.9): chordjack 89.5%, UR 323 (peak 198). Mean +6.3 ms, flat. Failed at 62% on 12-09 |
| 4 | Alice in Misanthrope [7K] Alice in Wonderland | 6.69 | 97.63% (2023-10) | — | Not played: the test stopped at chart 3 |
| ~~5~~ | Ascension to Heaven [7K] Elysium | 7.28 | 93.51% (2024-03) | Failed at 91% of the notes, 90.54% up to there (2027-01-02) | **Dropped from the test on 2027-01-02** (player, plan v1.7). Not played in December: the test stopped at chart 3 |
| 6 | 7K Regular Dan 7th | 6.43 | > 96% | | 96% = pass |
| 7 | 7K Regular Dan 10th | 7.56 | 90.63% (2025-06, survive) | | 96% = pass |

Stop going up the list once accuracy falls more than about 4% below the peak. That point marks the current ceiling.

**Result (2026-12-11 to 12-12):** the ceiling is between New World (6.20★, −1.4%) and Materialize Extra (6.53★, eSR 6.9 as jack, −6.5%). That set **C ≈ 5.2★**. Raised to 5.4★ on 2026-12-16 by the plan's rule (see Current state). The retest (rows 1–4 since plan v1.7) is at the end of Week 4.

Timing (see [the training plan](../plan/training-plan.md)): do charts 1–5 on day 2 of Week 1, after a 15-minute warm-up, not on day 1. Leave the dans (rows 6–7) for later: 7th at the end of Week 2, and 10th once 8th is passed. Repeat charts 1–4 at the end of Week 4 (v1.7; was 1–5).

Reference for setting **C** after the test: at the break, C was about **5.9★** (sl7–sl8).

## Still to record
- Whether the 8th or 9th dan runs (current courses) reached 96%. That sets the true official peak.
- Current 7K rank and pp, from the profile page while signed in
- Refresh the local-data sections after Week 4: re-run `tools/osudb.py` and compare the accuracy curve with the pre-break one.
