# 7K rice training plan (v1)

Written 2026-12-09. Not started yet: **Week 1 starts on the first day you play.** Write that date here: `Start: ____`.

Built from [the step 2 report](<../research/reports/7K rice training methodologies.md>) and [baseline.md](../profile/baseline.md). The tags **[C]** (community practice), **[E]** (research) and **[I]** (my inference) mean the same as in the report. Every number in this plan is a starting value. The weekly review is where we change them.

**Assumptions** (tell me if they're wrong and I'll rescale):
- 5 playing days a week and 2 rest days. At steady state, about 90 minutes a day in two blocks.
- osu! stable, NoMod unless a step says otherwise, fixed scroll speed.

**Fewer days?** With 3 days, merge the day types in pairs (A+B, C+D, E) and keep the same rules.

---

## 1. The rules (one card)

| Rule | Value |
|---|---|
| Comfort SR, **C** | The highest SR where you currently get **≥97%**. Set it from the re-entry test, and update it every week. All the bands below hang off C. |
| Warm-up | Maps at C−1.5 to C−1.0★, ≥98%. The first 1–2 plays of the day never count as a measure of skill. |
| Consolidation (about 60% of plays) | Maps at C−0.3 to C★, aiming for 95–97% |
| Push / knock (about 25%) | Maps at C+0.8 to C+1.2★, aiming for about 93% |
| Stamina (about 15%) | One 4–6 minute constant-density map a day, no pausing |
| Too hard | Under 90%: lower the rate 0.1–0.2x, or drop the map. Never mash. |
| Same chart | 2–3 full plays a day at most (stamina benchmark maps excepted) |
| Dan attempts | 1 a day, 2 a week at most. Fresh: after the warm-up and before the skill block. NoMod, no pausing inside a song. |
| After a failed push | Don't retry the whole map. Replay the broken part at 0.85x, or find a map built on that pattern. |
| Rests | 10 s to 2 min between maps. Stand up for 5 minutes every 20–30 minutes of dense play. |
| Stop the day | Numbness, tingling, loss of finger control, or pain that lasts into the next day |

Sources: [C] midgy, Makise, matarin, Siimamu, komainu, iidx.org; [E] Duke 2009, Bönstrup 2019, Adams 1961. The 60/25/15 split and the C-relative bands are [I].

### Moving the bands up or down
| Signal | Action |
|---|---|
| ≥96% on **3 different maps** at the top of the consolidation band, on **2 separate days** | Raise C by 0.2★ |
| A rate copy held at ≥96% (≥98% for long stamina maps) on 2 days | Next rate step, +0.05x |
| First plays of the day (after warm-up) drop ≥2% below normal for 2 days in a row | Fatigue: drop one volume step for a week |
| No rise in C for 3 weeks | Plateau: spend 1 week on C−0.5★ material (matarin's fix), and give more time to the weakest axis |
| Pain that lasts into the next day | 2 rest days, then come back one volume step lower |

---

## 2. Phase 0: setup (before Week 1, about 1 hour, no playing)

- [ ] Restore your old setup **before** changing anything: keyboard, `S D F Space J K L`, skin, scroll speed, offset. [E] Skill comes back best in the same context it was learned in.
- [ ] Options: turn off "Scale osu!mania scroll speed with BPM". Write down your scroll speed and universal offset in `baseline.md`.
- [ ] Download the dan packs: [Phase II 451788](https://osu.ppy.sh/beatmapsets/451788) (4th–8th) and [Phase III 930218](https://osu.ppy.sh/beatmapsets/930218) (9th, 10th, Gamma, Azimuth, Zenith).
- [ ] Download the BMS converts: [5ynt3ck's pack, topic 1628820](https://osu.ppy.sh/community/forums/topics/1628820). The full pack is about 10.9 GB, so to save space take only the **Satellite** and **Stella** folders first.
- [ ] Install [Collection Manager](https://github.com/Piotrekol/CollectionManager) and create these empty collections: `0 Warm-up`, `1 Re-entry`, `A Jack`, `B Tech`, `C Speed`, `D Endurance`, `K Knock`, `S Stamina`. Fill them as you play; Section 5 says what goes in each.
- [ ] Optional: install [osu-trainer](https://github.com/FunOrange/osu-trainer) (rates on stable). Test it once on a single convert at 0.9x, and check that the OD is unchanged and the keys stay 7K. It is unmaintained since 2023.
- [ ] Optional: install [tosu](https://github.com/tosuapp/tosu), which shows accuracy, UR and hit error live.
- [ ] Open [the session log](../log/sessions.md).

---

## 3. Phase 1: derust (Weeks 1–2)

Goal: timing and reading back, hands reconditioned, re-entry test logged. **No dan attempts in Week 1, and no maps under 95%.** [C] derust advice; [I] ramp.

### Week 1: about 30–45 minutes a day, 4–5 days

| Day | Content |
|---|---|
| 1 | 10 minutes on maps around 4.5–5.0★, then 20 minutes at 5.0–5.5★: your old easy top plays and sl6–sl8 converts. Just play; nothing counts yet. Check that your offset feels right (mean hit error near 0). |
| 2 | 15-minute warm-up, then the **re-entry test, charts 1–5 only**, one try each (see baseline.md). Stop early at the 4% rule. Log it, then set **C**. |
| 3 | Rest, or 20 easy minutes |
| 4–5 | Warm-up, then consolidation at C−0.3 to C★: one map of each type (jack, tech, speed, chordstream) a day, from your own old maps or sl converts at the right SR |

### Week 2: about 45–60 minutes a day, 5 days

- Same as Week 1, days 4–5, plus **2–3 push plays a day** at C+0.8★ (starting points: re-entry charts 4–5, or st1–st2 converts at that SR).
- Add the **stamina finisher**: one 4-minute map at about C−0.5★, no pausing.
- **Last day of Week 2:** one **7th dan attempt** (6.43★), done fresh. Log the accuracy, and where it dropped: which of the 4 songs (jack, tech, speed, endurance)?

---

## 4. Phase 2: rebuild (Weeks 3–4)

Goal: rung **R1** (re-entry charts 1–4 within 1% of peak) and **R2** (7th dan at 96%).

| Week | Time | Content |
|---|---|---|
| 3 | 60–90 minutes, 2 blocks | Start the day-type rotation (Section 5), at a shorter length: 10-minute warm-up, 25-minute skill block, 15-minute push, 5-minute stamina. One 7th dan attempt on Day E. |
| 4 | 75–120 minutes, 2 blocks | Full rotation. End of week: **re-entry test again (charts 1–5)**, plus one 7th dan attempt (or 8th if 7th is already passed). Compare with Week 1. |

**Exit:** R1 and R2 both met → Phase 3. Otherwise repeat Week 4 (at most twice), then reassess together.

---

## 5. Phase 3: climb (from Week 5, 4-week blocks)

### Block targets (the ladder)

| Block | Rung | Target | Course SR | Ready when (single maps) |
|---|---|---|---|---|
| 1 | R3 | **8th at 96%** | 6.97 | 97% at about 6.5–6.9★, 96% at about 7.3★ |
| 2 | R4 + R5 | **9th, then 10th, at 96%** (only +0.20★ apart, so work on them together) | 7.36 / 7.56 | 97% at about 7.1–7.5★, 96% at about 7.9★ |
| 3+ | R6 | **Extra Gamma**: survive first, then 96% | 8.19 | 97% at about 7.7–8.1★ |
| later | R7 | Azimuth (8.74), MWC 7K rice pools | 8.74+ | |

"Ready when" is an untested rule of thumb [I] from your peak profile: comfort ≈ course SR, and pass-ready ≈ course SR + 0.3–0.5★. Attempt the dan anyway when you're close. A failed attempt tells you which axis to work on.

### Block shape
- **Weeks 1–3: build.** The full rotation below.
- **Week 4: lighter and test.** About 70% of the volume, no new knock targets, a re-entry or checkpoint retest, and one dan attempt on the block target when you're fresh. [I] Lighter weeks before a test are standard load-management practice; no rhythm-game data exists on it.
- **Moving on:** when the rung is passed, start the next block early. If it isn't passed after the block, run another block with the weakest axis doubled.

### Day types (5 a week, in this order, 2 rest days placed as you like)

Each day uses the same template: **warm-up 10–15 min → skill block 30–40 min → 10-min break → push/knock 20–25 min → stamina 5–10 min → log 2 min.** The skill block changes by day:

| Day | Axis | Skill block (C−0.3 to C★, 95–97%) | Push / knock (C+0.8 to C+1.2★) |
|---|---|---|---|
| **A** | Jack / chordjack | Chordjack and minijack maps. One 0.85x repair drill on centre-thumb (Space) minijacks and jacks next to the centre. No vibro except as a cool-down. | Chordjack-heavy maps. BMS jack picks: ★15 Vantablack, ★15 Endymion [Selene], ★18 Whiteout, ★14 E reviver (Siimamu, others) |
| **B** | Tech | Stairs, rolls, brackets, trills and denims across the middle. Maps by spoonguy ("skill checks"). Converts on **Random**, except stair and symmetric charts. | Skill-check maps above C |
| **C** | Speed | Fast streams and bursts. Maps by qodtjr (dense streams). Drill: a one-hand trill at half the target stream speed. Then **1–2 overspeed plays at 1.1x** of a consolidation map, followed by the same map at 1.0x. | Burst-heavy maps; dense BMS picks: ★14 Angelic Snow, ★18 図書室のエルザ, ★18 Kreuz |
| **D** | Endurance | Chordstream, jumpstream and handstream. Long maps at C−0.5★. | **Stamina block is longer (15–20 min):** 4–6 min constant-density maps, chordjack maps first. Progress by BPM or rate, not by length. Later blocks: ★22 ヴェリエル, Happico, ロッカー |
| **E** | Mixed / test | New maps and converts on Random at C. One **checkpoint**: a Satellite/Stella 4-chart level course as a collection, where "level done" means 3 of 4 at ≥96%. | **Dan attempt** (fresh, before the skill block), or the knock list |

BMS chart names come from Japanese kaiden players' lists [C]. They are rated by BMS table level, so **check each one's osu! SR in the convert pack** before placing it in a band. If a chart isn't in the pack, skip it.

### The knock list (ノック式, from komainu)
- Keep **3–5 target maps** at C+0.8 to C+1.2★ in the `K Knock` collection, at least one per axis.
- **No more than 3 tries per map per day.** Stop the push block when your focus goes.
- When a target reaches 93%+, replace it with a harder one; it moves down into consolidation later.

### Where the convert levels fit (starting guess [I], recalibrate after 4 weeks)
| Level | Role |
|---|---|
| sl6–sl9 | Warm-up and derust volume |
| sl10–st1 | Consolidation |
| st2–st4 | Knock and push targets. Matarin's st3/st4 stamina lists are later-block targets. |

Always place a convert by its **osu! SR**, not its table level. Log both, so we can build your own sl/st ↔ SR table. Skip charts that lost many notes in conversion (scratch-heavy), LN charts, and charts with big BPM changes. Fix the offset on desynced charts, or drop them.

---

## 6. Weekly review (10 minutes, on a rest day)

Paste the week's log to me, or fill this in yourself in `log/sessions.md`:
1. New **C**? (Section 1 rule)
2. Weakest axis this week (lowest accuracy relative to SR, or the dan song where accuracy dropped). It gets an extra slot next week.
3. Mean hit error: if it stays more than about 3 ms early or late, fix the universal offset. Don't fix it by changing how you play.
4. UR trend on repeated maps. Lower means more consistent.
5. Hands: any pain lasting into the next day? → volume rule.
6. Knock list: any target at 93%+? Replace it.

---

## 7. What we'll learn and adjust

These are untested starting values [I]. We'll test them against your log:
- The 60/25/15 split. After two blocks, we can try 50/35/15 if C stalls while push accuracy rises.
- Whether 1.1x overspeed bursts help. Compare the Day C maps' accuracy at 1.0x before and after.
- The rule "pass-ready ≈ course SR + 0.3–0.5★"
- Your sl/st ↔ SR calibration
