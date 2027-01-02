# 7K rice training plan (v1.7)

Written 2026-12-09. `Start: 2026-12-09`.

**v1.1 (2026-12-09):** star rating is now corrected per skill (**effective SR**, Section 1), each axis has its own ladder of dan songs (**skill anchors**, Section 5), and a dan counts as ready from its four songs, not from SR. Why: [06-dan-difficulty.md](../research/06-dan-difficulty.md) found that the dan courses rate speed and tech songs 0.7–0.8★ below the stream song of the same tier, and that SR is flat across three tech tiers.

**v1.2 (2026-12-11):** the volume ramp is one step faster (player's decision). Week 2 is now 60–75 min, Week 3 about 90 min and Week 4 1.5–2 h, all in 2 blocks, so the full 1.5–2 h comes back in Week 4 instead of Week 5. Week 1 stays at 30–45 min. Why: recovery is faster than the plan assumed (familiar 5–5.5★ charts went from 6–12% to 2–3% below peak in 3 days; unfamiliar sl6 5.43★ 96.44% on Day 3), and there have been no signs of fatigue after ~115 min on Day 2 and ~60 min on Day 3. **Guardrail:** if the fatigue or pain rule in Section 1 fires, go back to the v1.1 ramp (45–60 / 60–90 / 75–120 min).

**v1.3 (2026-12-14, Week 1 review, player's decision):** the **speed offset goes from +0.8 to +0.3**, re-checked at the Week 2 review. Why: 4 of 4 speed charts played like chordstream at the same raw SR plus 0.2–0.3 (zodiac ANOTHER7 4.22 → 98.10%, MK-ULTRA 5.20 → 96.08%, Remembrance 5.52 → 95.47%, Astraia 5.61 → 96.55%; chordstream Lapis 5.21 → 96.49%, QSHELL 5.74 → 96.15%). These speed charts stay mostly under 24 nps; thin stream above it is still the weak spot. The Jack day's chord-size progression stays as written (player's choice).

**v1.4 (2026-12-18, Week 2 Day 3, player's decision):** **fresh maps instead of repeats.** The same chart is played once a day at most, failed pushes and drills are repaired with a new map built on the same pattern instead of a rate copy or a replay, and knock-list maps get one try a day. Rate copies stay available but optional. Why: the player gets nervous when repeating a map several times (2026-12-18), and the planned 0.85x copies went unplayed on 12-17 and 12-18. The library mostly has enough: on 12-18, `pickcharts.py find --fresh` gave 10–33 unplayed chordstream, speed and tech charts in a 0.2–0.4★ range around C. Jack is thin (none at 5.25–5.45, 4 at 5.0–5.6), so a jack drill may use a map last played long ago, or a rate copy.

**v1.5 (2026-12-26, Week 3, player's decision):** **tech and stream picks are checked by table level and row speed too, not eSR alone** (Section 1). Why: on 2026-12-26 four new tech charts at eSR 5.32–5.59 gave 98.38, 98.66 and 98.87% on `sl1`–`sl2` but 95.73% on the `sl5` (Marmot, 48 s and 39 s of stream at about 13 rows/s; Asgard's main section is about 9). The flat +0.7 offset hides that. Chordstream didn't show it: `sl4`, `sl5` and `sl6` at eSR 5.25–5.26 gave 96.85, 96.80 and 96.52% (2026-12-25). The offsets are unchanged until the review after Week 4.

**v1.6 (2026-12-29, Week 3 review, player's decision):** three changes. (1) **The C rule needs 3 new maps on each of 2 days,** as it was applied for both raises so far; the old wording could also mean 3 in total. (2) **Week 4 is 45–60 min in 2 blocks,** not 1.5–2 h: playing days averaged ~36 min in Week 2 and ~27 in Week 3, and skill still rose. Add time only once 45 min is normal. (3) **After a dan attempt, stop or play easy maps only:** Σnergy (12-21, 94.25%) and Apollo (12-29, 91.49%) both faded on their dense runs right after the dan.

**v1.7 (2027-01-02, Week 4, player's decision):** **the re-entry test is charts 1–4.** Chart 5 (Ascension to Heaven, eSR 7.28) is dropped. Why: rung R1 only asks for charts 1–4, and chart 5 is about 1.7★ above C; on 2027-01-02 it failed in its 200 BPM chordstream ending, where the speed held for about 5 s.

Built from [the step 2 report](<../research/reports/7K rice training methodologies.md>) and [baseline.md](../profile/baseline.md). The tags **[C]** (community practice), **[E]** (research) and **[I]** (my inference) mean the same as in the report. Every number in this plan is a starting value. The weekly review is where we change them.

**Assumptions** (tell me if they're wrong and I'll rescale):
- 5 playing days a week and 2 rest days. At steady state, about 90 minutes a day in two blocks.
- osu! stable, NoMod unless a step says otherwise, fixed scroll speed.

**Fewer days?** With 3 days, merge the day types in pairs (A+B, C+D, E) and keep the same rules.

---

## 1. The rules (one card)

| Rule | Value |
|---|---|
| Effective SR, **eSR** | SR plus an offset for the map's main skill: **speed** (thin fast streams) **+0.3** (v1.3; was +0.8), **tech** (irregular rhythm, snap changes) **+0.7**, **jack** (chordjack, minijacks) **+0.4**, **chordstream / stamina +0**. A map that mixes two skills takes the smaller offset. Use eSR everywhere this plan says ★. [I] from the dan courses' own calibration (06-dan-difficulty.md); your own offsets may differ, and the weekly review checks them. |
| Level and row speed (v1.5) | For **tech and stream** charts, also compare the table level and the row speed (rows/s of the main sections) before calling two charts equal. At the same eSR, treat the higher level or the faster rows as the harder chart, and don't mix levels like `sl1` and `sl5` as one step. [I], from one session. |
| Comfort SR, **C** | The highest **eSR** where you currently get **≥97%**. Set it from the re-entry test, and update it every week. All the bands below hang off C. |
| Warm-up | Maps at C−1.5 to C−1.0★, ≥98%. The first 1–2 plays of the day never count as a measure of skill. |
| Consolidation (about 60% of plays) | Maps at C−0.3 to C★, aiming for 95–97% |
| Push / knock (about 25%) | Maps at C+0.8 to C+1.2★, aiming for about 93% |
| Stamina (about 15%) | One 4–6 minute constant-density map a day, no pausing |
| Too hard | Under 90%: drop the map for the day and play a fresh map with the same pattern 0.2–0.4★ lower (v1.4; a rate copy 0.1–0.2x slower is optional). Never mash. |
| Same chart | 1 full play a day (v1.4; was 2–3). Stamina benchmark maps excepted |
| Dan attempts | 1 a day, 2 a week at most. Fresh: right after the warm-up. NoMod, no pausing inside a song. **Afterwards, stop or play easy maps only** (v1.6): no C step, no push, no skill block. |
| After a failed push | Don't retry the map that day. Find a fresh map built on the broken pattern at about C to C+0.3★ (`pickcharts.py find --fresh`). A 0.85x copy of the broken part is optional (v1.4). |
| Rests | 10 s to 2 min between maps. Stand up for 5 minutes every 20–30 minutes of dense play. |
| Stop the day | Numbness, tingling, loss of finger control, or pain that lasts into the next day |

Sources: [C] midgy, Makise, matarin, Siimamu, komainu, iidx.org; [E] Duke 2009, Bönstrup 2019, Adams 1961. The 60/25/15 split and the C-relative bands are [I].

### Moving the bands up or down
| Signal | Action |
|---|---|
| ≥96% on **3 different new maps** at the top of the consolidation band, on **each of 2 separate days** (v1.6) | Raise C by 0.2★ |
| A rate copy held at ≥96% (≥98% for long stamina maps) on 2 days, if you use rate copies (optional since v1.4) | Next rate step, +0.05x |
| First plays of the day (after warm-up) drop ≥2% below normal for 2 days in a row | Fatigue: drop one volume step for a week |
| No rise in C for 3 weeks | Plateau: spend 1 week on C−0.5★ material (matarin's fix), and give more time to the weakest axis |
| Pain that lasts into the next day | 2 rest days, then come back one volume step lower |

---

## 2. Phase 0: setup (before Week 1, about 1 hour, no playing)

- [ ] Restore your old setup **before** changing anything: keyboard, `S D F Space . ; '`, skin, scroll speed, offset. [E] Skill comes back best in the same context it was learned in.
- [ ] Options: turn off "Scale osu!mania scroll speed with BPM". Write down your scroll speed and universal offset in `baseline.md`.
- [ ] Download the dan packs: [Phase II 451788](https://osu.ppy.sh/beatmapsets/451788) (4th–8th) and [Phase III 930218](https://osu.ppy.sh/beatmapsets/930218) (9th, 10th, Gamma, Azimuth, Zenith).
- [ ] Download the BMS converts: [5ynt3ck's pack, topic 1628820](https://osu.ppy.sh/community/forums/topics/1628820). The full pack is about 10.9 GB, so to save space take only the **Satellite** and **Stella** folders first.
- [ ] Install [Collection Manager](https://github.com/Piotrekol/CollectionManager) and create these empty collections: `0 Warm-up`, `1 Re-entry`, `A Jack`, `B Tech`, `C Speed`, `D Endurance`, `K Knock`, `S Stamina`. Fill them as you play; Section 5 says what goes in each.
- [x] [osu-trainer](https://github.com/FunOrange/osu-trainer) (rates on stable): **already installed and working** (player, 2026-12-11). On the first new copy, check that the OD is unchanged and the keys stay 7K. It is unmaintained since 2023.
- [x] Batch rates: `.claude/tools/rategen.py` (the `/rate-gen` skill) makes rate copies of one chart or a whole collection with ffmpeg, same naming as osu-trainer, OD kept. Like osu-trainer, it can also raise OD/HP (`--od`, `--hp`). **On the first copy, check the music is in sync** (MP3 can add a start delay; `--format ogg` is the fallback) and note the result here. **Checked 2026-12-16: MP3 copies are in sync.** Term of Atrophy at 0.85x matched the 1.0x play to within 1–2 ms on light notes (left −8.0 vs −8.2 ms, right −15.4 vs −13.6), so `--format ogg` isn't needed.
- [ ] Optional: install [tosu](https://github.com/tosuapp/tosu), which shows accuracy, UR and hit error live.
- [ ] Open [the session log](../log/sessions.md).

---

## 3. Phase 1: derust (Weeks 1–2)

Goal: timing and reading back, hands reconditioned, re-entry test logged. **No dan attempts in Week 1, and no maps under 95%.** [C] derust advice; [I] ramp.

### Week 1: about 30–45 minutes a day, 4–5 days

| Day | Content |
|---|---|
| 1 | 10 minutes on maps around 3.5–4.0★, then 20 minutes at 4.0–4.5★: sl0–sl4 converts and old easy maps. Just play; nothing counts yet. **Lowered on 2026-12-09:** the first session gave 93.3% at 4.41★ with hits 13.6 ms late (see the log). Move up to 4.5–5.0★ only once 4.0–4.5★ maps are back at ≥97%. |
| 2 | 15-minute warm-up, then the **re-entry test, charts 1–5 only**, one try each (see baseline.md). Stop early at the 4% rule. Log it, then set **C**. If 4.0–4.5★ maps are still under 97% after day 2, push the test back a few days: chart 1 (5.54★) would only measure rust. |

**Timing check in Week 1 (from the 2026-12-09 replay: +13.6 ms late, UR 249, against −2 to +3 ms and UR ~180 at peak):**
1. **Setup: the keyboard's key config was lost (player, 2026-12-10)** and has been rebuilt: 1.5 mm travel, RT 0.25 / 0.15 mm. Latch timing (+0.6 ms on 12-09, +1.0 ms on 12-10, against −0.9 ms at peak) shows about the same latency as before the break, so the lateness is not hardware latency.
2. **Leave the −30 ms offset alone for now.** A late bias after a break is usually rust: you react to notes instead of anticipating them. Changing the offset would hide it, and the offset would then be wrong once the skill comes back. Fix it by playing: easy maps (≥97% band), listening to the music and hitting on the beat.
3. **Re-check at the Week 1 review** with `tools/hiterr.py`. If the mean is still more than +8 ms late on easy maps after 4–5 sessions, change the universal offset by 5 ms (from −30) in the direction that moves the hit error meter earlier. Check the direction on one easy map first, keep it for a week, and compare.
| 3 | Rest, or 20 easy minutes |
| 4–5 | Warm-up, then consolidation at C−0.3 to C★: one map of each type (jack, tech, speed, chordstream) a day, from your own old maps or sl converts at the right eSR |

### Week 2: about 60–75 minutes a day in 2 blocks, 5 days

(v1.2; was 45–60.) Two blocks of 30–40 min with at least 10 min off the keyboard between them. Put the push plays and the dan attempt in the first block, while you're fresh.

- Same as Week 1, days 4–5, plus **2–3 push plays a day** at C+0.8★ (starting points: re-entry charts 4–5, or st1–st2 converts at that eSR).
- Add the **stamina finisher**: one 4-minute map at about C−0.5★, no pausing.
- **Last day of Week 2:** one **7th dan attempt** (6.43★), done fresh. Log the accuracy, and where it dropped: which of the 4 songs (jack, tech, speed, stream)? The 7th row of the skill anchors (Section 5) lists them.

---

## 4. Phase 2: rebuild (Weeks 3–4)

Goal: rung **R1** (re-entry charts 1–4 within 1% of peak) and **R2** (7th dan at 96%).

| Week | Time | Content |
|---|---|---|
| 3 | About 90 minutes, 2 blocks (v1.2; was 60–90) | Start the day-type rotation (Section 5), close to full length: 10-minute warm-up, 30-minute skill block, 10-minute break, 20-minute push, 5–10-minute stamina. One 7th dan attempt on Day E. |
| 4 | 45–60 min, 2 blocks (v1.6; was 1.5–2 h) | The rotation, with jack in the extra slot. Add time only once 45 min is normal. End of week: **re-entry test again (charts 1–4, v1.7; was 1–5)**, plus one 7th dan attempt (or 8th if 7th is already passed). Compare with Week 1. |

**Exit:** R1 and R2 both met → Phase 3. Otherwise repeat Week 4 (at most twice), then reassess together.

---

## 5. Phase 3: climb (from Week 5, 4-week blocks)

### Block targets (the ladder)

| Block | Rung | Target | Course SR | Ready when |
|---|---|---|---|---|
| 1 | R3 | **8th at 96%** | 6.97 | All four 8th songs at ≥96% played alone (or 3 of 4, and the 4th ≥95%). Jack 8th (Overworld, 88.55%) is the one to watch. |
| 2 | R4 + R5 | **9th, then 10th, at 96%** (only +0.20★ apart, so work on them together) | 7.36 / 7.56 | The same rule on the 9th songs, then the 10th songs |
| 3+ | R6 | **Extra Gamma**: survive first, then 96% | 8.19 | Gamma songs at ≥93% alone to try a survive; the 96% rule for the pass |
| later | R7 | Azimuth (8.74), MWC 7K rice pools | 8.74+ | |

"Ready when" is an untested rule of thumb [I]: a full course adds fatigue, so each song needs to be at or above 96% on its own. Attempt the dan anyway when you're close. A failed attempt tells you which axis to work on. Course SR is listed for reference only: it is set by the hardest section and doesn't say which axis will break.

### Skill anchors (the dan songs, one ladder per axis)

Each course song also exists as a single map in the four "7K Regular Dan {Jack, Tech, Speed, Stream} Practice" packs (beatmapsets 1877617, 1877625, 1877636, 1877727), already in your Songs folder. Cells: song, SR, your best NoMod accuracy before the break. The 4th column is stamina (*) at 8th, 9th and Gamma.

| Tier | Jack | Speed | Tech | Stream / Stamina* |
|---|---|---|---|---|
| 7th | Sudden Romance 6.21★, 94.92% | Witches Brew 5.47★, 95.21% | Rengoku 5.45★, — | Out Of The Blue 6.39★, 97.97% |
| 8th | Overworld 5.73★, **88.55%** | Yozakura 6.39★, 94.49% | Bangin' Burst 6.25★, 94.69% | Tiny Tales Continue* 6.93★, 94.65% |
| 9th | gazer 6.38★, 92.27% | Mario Paint 6.36★, 93.68% | Ubiquity 6.22★, 92.69% | The Solace of Oblivion* 7.36★, 93.73% |
| 10th | SAMBA LAND 7.05★, 91.59% | Blue-White Crazystars 6.59★, 90.75% | Toki 6.25★, 90.38% | Fox4-Raize- 7.57★, 88.71% |
| Gamma | Identity Part 4 7.88★, 86.95% | Vertex GAMMA 7.31★, 87.62% | EGOISM 440 7.23★, 88.47% | Paraclete* 8.00★, 86.06% |

Rules [I]:
- **Axis level** = the highest tier whose anchor you hold at **≥96%**. Each axis has its own level, kept in the log's "Current values". The **weakest axis** is the one with the lowest level; on a tie, the one with the lowest accuracy on its next-tier song.
- **Anchors are tests, not practice material.** Play them in the Week 4 test (one try each, fresh, NoMod, up to each axis's next tier), and in Phases 1–2 only inside the 7th dan attempts. A song you replay daily gets memorised and stops measuring the skill. One exception: the next-tier anchor of an axis may sit in the knock list (1 try a day, v1.4).
- Practice volume still comes from other maps at the right eSR. To find maps that look like an anchor, compare their pattern numbers with `tools/danpattern.py --maps <folder>`.

### Block shape
- **Weeks 1–3: build.** The full rotation below.
- **Week 4: lighter and test.** About 70% of the volume, no new knock targets, a re-entry or checkpoint retest, and one dan attempt on the block target when you're fresh. [I] Lighter weeks before a test are standard load-management practice; no rhythm-game data exists on it.
- **Moving on:** when the rung is passed, start the next block early. If it isn't passed after the block, run another block with the weakest axis doubled.

### Day types (5 a week, in this order, 2 rest days placed as you like)

Each day uses the same template: **warm-up 10–15 min → skill block 30–40 min → 10-min break → push/knock 20–25 min → stamina 5–10 min → log 2 min.** The skill block changes by day:

| Day | Axis | Skill block (C−0.3 to C★, 95–97%) | Push / knock (C+0.8 to C+1.2★) |
|---|---|---|---|
| **A** | Jack / chordjack | Chordjack and minijack maps. Across the dans the jack speed stays at about 120–155 BPM 1/4; what grows is chord size (2.2 → 3.3 notes a row) and minijacks inside fast streams (the 8th-dan type). Progress by chord thickness and density, not by jack BPM, and include fast-stream minijack maps. One repair drill on centre-thumb (Space) minijacks and jacks next to the centre: a fresh map with that pattern below C (v1.4; a 0.85x copy is optional). No vibro except as a cool-down. | Chordjack-heavy maps. BMS jack picks: ★15 Vantablack, ★15 Endymion [Selene], ★18 Whiteout, ★14 E reviver (Siimamu, others) |
| **B** | Tech | Stairs, rolls, brackets, trills and denims across the middle, with frequent snap changes (1/3, 1/4, 1/6). The dans keep the rhythm irregular at every tier and add density, so progress by density at the same irregularity. Maps by spoonguy ("skill checks"). Converts on **Random**, except stair and symmetric charts. | Skill-check maps above C |
| **C** | Speed | Fast streams and bursts. Maps by qodtjr (dense streams). The dans scale speed by how fast one hand moves (`hand` in danpattern.py, rows/s): 8th ≈ 13.5, 10th ≈ 15, Zenith ≈ 19. Pick maps by that number. Drill: a one-hand trill at half the target stream speed. Then **1–2 overspeed plays at 1.1x** of a consolidation map, followed by a different consolidation map of the same pattern at 1.0x (v1.4). | Burst-heavy maps; dense BMS picks: ★14 Angelic Snow, ★18 図書室のエルザ, ★18 Kreuz |
| **D** | Endurance | Chordstream, jumpstream and handstream. Long maps at C−0.5★. | **Stamina block is longer (15–20 min):** 4–6 min constant-density maps, chordjack maps first. Progress by BPM or rate, not by length: the dan stream/stamina songs climb by BPM (8th 188, 9th 195, 10th 200, Gamma 210) at 2.4–2.9 notes a row, for about 2 minutes. Later blocks: ★22 ヴェリエル, Happico, ロッカー |
| **E** | Mixed / test | New maps and converts on Random at C. One **checkpoint**: a Satellite/Stella 4-chart level course as a collection, where "level done" means 3 of 4 at ≥96%. | **Dan attempt** (fresh, right after the warm-up; it replaces the skill block that day, v1.6), or the knock list |

BMS chart names come from Japanese kaiden players' lists [C]. They are rated by BMS table level, so **check each one's osu! SR in the convert pack** and add the skill offset before placing it in a band. If a chart isn't in the pack, skip it.

### The knock list (ノック式, from komainu)
- Keep **3–5 target maps** at C+0.8 to C+1.2★ in the `K Knock` collection, at least one per axis.
- **One try per map per day** (v1.4; was 3). If a knock map makes you nervous that day, swap it for a fresh map of the same axis and eSR. Stop the push block when your focus goes.
- When a target reaches 93%+, replace it with a harder one; it moves down into consolidation later.

### Where the convert levels fit (starting guess [I], recalibrate after 4 weeks)
| Level | Role |
|---|---|
| sl6–sl9 | Warm-up and derust volume |
| sl10–st1 | Consolidation |
| st2–st4 | Knock and push targets. Matarin's st3/st4 stamina lists are later-block targets. |

Always place a convert by its **eSR** (osu! SR plus the skill offset), not its table level. Log both, so we can build your own sl/st ↔ SR table. Skip charts that lost many notes in conversion (scratch-heavy), LN charts, and charts with big BPM changes. Fix the offset on desynced charts, or drop them.

---

## 6. Weekly review (10 minutes, on a rest day)

Paste the week's log to me, or fill this in yourself in the week's file (`log/week-NN.md`, its `## Week N review` section), with a one-line outcome in the Weeks table of `log/sessions.md`:
1. New **C**? (Section 1 rule)
2. Weakest axis: the lowest **axis level** (skill anchors, Section 5). Between tests, the axis with the lowest accuracy relative to eSR. It gets an extra slot next week.
3. Mean hit error: if it stays more than about 3 ms early or late, fix the universal offset. Don't fix it by changing how you play.
4. UR trend on comparable maps (same type, eSR within 0.2★). Lower means more consistent.
5. Hands: any pain lasting into the next day? → volume rule.
6. Knock list: any target at 93%+? Replace it.

---

## 7. What we'll learn and adjust

These are untested starting values [I]. We'll test them against your log:
- The 60/25/15 split. After two blocks, we can try 50/35/15 if C stalls while push accuracy rises.
- Whether 1.1x overspeed bursts help. Compare the Day C maps' accuracy at 1.0x before and after.
- The "ready when" rule: all four songs ≥96% alone before the course
- The eSR offsets (+0.3 speed since v1.3, +0.7 tech, +0.4 jack). After 4 weeks, compare your accuracy by axis at the same eSR. If one axis stays 1%+ below the others, either its offset is too small for you or it is a real weakness; the anchor test tells them apart.
- Your sl/st ↔ SR calibration
