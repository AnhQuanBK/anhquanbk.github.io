---
name: log-session
description: File an osu!mania 7K practice session into the week's log file (.claude/log/week-NN.md), read from the player's local osu! stable files (replays in Data/r, scores.db, osu!.db). Adds the log table rows, a replay timing breakdown, checks against the training plan's rules and a focus for the next session, and updates the Current values table in .claude/log/sessions.md. Use when the player types /log-session, says they just played or finished a set or session, or asks to log, file or analyse today's plays.
---

# Log a practice session

The player trains for osu!mania 7K. The log is split by plan week: `.claude/log/sessions.md` is the hub (Current values, how to log, an index of weeks), and each week's days and its weekly review are in `.claude/log/week-NN.md` (week 1 = `week-01.md`). The rules come from `.claude/plan/training-plan.md`. You're the trainer: file the facts, read what they mean, and say what to do next.

**Source of results: the osu! files only.** Don't log results from memory, from chat text or from screenshots. If the files can't be reached, stop and say so (step 1).

## 1. Find the osu! folder

The folder is `F:/osu!` on the player's Windows PC; every tool in `.claude/tools/` takes it as the first argument. Check it:

```bash
python -c "import os; print(os.path.isfile('F:/osu!/osu!.db'))"
```

If that prints `False` (for example, this session runs on the Mac, which has no osu! install), stop. Tell the player the files aren't reachable from this machine, and ask them to run `/log-session` on the PC, or to give the folder's path if it moved. Don't fill rows in by hand.

## 2. Read the context

- `sessions.md`: the **Current values** table and the **Weeks** index.
- The newest `week-NN.md`: the latest Day section, including its last set (the times in its heading) and its **Focus for the next session**. If the latest Day is a week back, the focus may be at the end of the previous week's file.
- `training-plan.md`: Section 1 (the rules card), and the section for the current phase and week (start date `2026-12-09`).
- `baseline.md` only when you need something there (setup, pre-break peaks, re-entry test charts).

## 3. Run the report

Pick the window: from the end of the last logged set (if it was today) or today 00:00, to now. Times are local, as in the log's set headings: osu! stores replay and score times in UTC, and the tools convert them to the PC's time zone.

```bash
python -I -X utf8 .claude/tools/sessionreport.py "F:/osu!" --since 2026-12-12T09:00
```

It prints, from the replays: the log rows ready to paste (Day column left as `?`), per-play detail (thirds, columns, left/Space/right, centred acc, the `.osu` path) and pooled tables (mean hit error by notes/s × third of the map, hands by density, Space by row context). Drop any play the log already has (same map and acc). If no replays are found, tell the player and stop. Don't guess.

For charts that need a closer look (unfamiliar ones, a big drop from peak, misses clustered somewhere), score the replay by section type with:

```bash
python -I -X utf8 .claude/tools/sections.py "F:/osu!" "<.osu path from the report>"
```

That gives acc, misses and UR per section type (stream, chordstream, chordjack, jack, light).

## 4. Fill in what the report can't

- **Day column:** the plan day type. Use the day's type (A jack, B tech, C speed, D endurance, E mixed/test) when the session followed one. Otherwise go by each map's main skill, and use E for warm-ups and mixed sets.
- **Table level** for converts the report didn't tag: look the title up in `.claude/research/research_notes/{stratosphere,orbital-space,sea-of-stars}-charts.csv` (columns `lv`, `type`, `esr`; `jack-packs-charts.csv` for the "7k Jack Maps" packs). Those files also give the chart type and **eSR** (SR + the plan's skill offset), which every band in the plan uses.
- **Familiarity:** "earlier passes" and the peak say whether a chart is familiar. Familiar and unfamiliar charts are judged differently (see the Day 2 notes in the log).
- If osu! hasn't written scores.db yet, that's fine: the report reads acc from the replay headers.

## 5. Write the log

Match the existing log exactly in format and voice: plain, short sentences, absolute dates, real numbers, key numbers in **bold**.

- **File and headings.** Day N = (date − 2026-12-09) + 1, week k = ceil(N / 7). Write into `.claude/log/week-NN.md`, with k as two digits (`week-02.md`, `week-10.md`). When a new week starts, create that file with the heading `# Week k: <start> to <end>`, a one-line phase note with the link back to `sessions.md` (copy the line from the previous week's file), and an empty `## Week k review` section at the end; then add its row to the **Weeks** table in `sessions.md`. Open `## Day N — YYYY-MM-DD` on the first set of a date, above the week's review section. `tools/pickcharts.py` reads the table rows under these Day headings for earlier results, so keep the heading form. Start the Day section with a line: `Minutes: ~M · Hands: ?` and anything about the setup. Then a set line, for example `Evening set (20:22–20:51, ~30 min).`, with the source of the numbers.
- **Table**, with the log's columns: `| Day | Map | SR | Rate / mods | Acc | MAX:300 | UR / mean | Miss | Note |`.
  - Map: `Artist - Title [Diff] (`slN`)`. Drop the `[[BMS] [sl_N]]` tag from the diff name, because the level goes in the backticks.
  - SR is at the rate played. For HT/DT: `5.02 at HT (6.42 NM)`, with the mean marked `(real time)`.
  - Bold the acc when it's ≥97%, and the mean when it's ≥ +10 ms late or ≤ −10 ms early.
  - Note: the peak (acc, UR and mean, with the month), earlier plays since the return, the thirds when they drift by more than ~8 ms, section-type acc when you ran `sections.py`, and `**Failed** at x/y notes` for exported fails.
- **Then 3–6 bullets** on what the set shows. Read the pooled tables against the known findings, and say whether each one moved:
  - the **speed wall** (hits go late above ~16 notes/s),
  - **fatigue drift** (last third later than the first at the same density),
  - **L–R gap** and the **late left thumb** (Space alone vs with left fingers),
  - **where the misses are** (thin stream vs chords),
  - repeated charts vs their earlier plays (acc, UR, mean).
- **Plan rule checks**, stated plainly with numbers: plays under the week's acc floor, plays under 90% ("too hard"), more than 1 play of one chart in a day (plan v1.4), minutes against the week's budget, maps outside the bands around C, dan attempt rules, and any **gate** that the log's focus set (for example the XVOTO ≥97% gate for the re-entry test). Put off-plan plays under an **Off-plan:** bullet. Don't scold.
- **Session summary** when it's the day's last set (total plays, minutes, the main finding), and a **Focus for the next session** with 3–5 concrete items: time cap, warm-up, main block with SR/eSR ranges and specific charts when you can pick them (the chart docs `research/08`–`10` list them by role), cues, and the plan's next day type. Use rest days the plan sets.
  - **Pick and check charts with `pickcharts.py`**, as in the `pick-charts` skill: `find --axis <axis> --esr <lo> <hi>` for candidates, then `check` on every chart you name. Give each its type with the tech flag. A tech-flagged chart goes only in a tech slot, at its eSR as tech (SR + 0.7).

## 6. Update Current values

Edit only rows the new results change, in `sessions.md`'s Current values table (it stays in the hub, not in the week files):
- **Comfort SR C:** change it only by the plan's rule (≥96% on 3 different maps at the top of the band on 2 separate days → +0.2★), or when a re-entry test sets it. Otherwise add the new evidence in a few words.
- **Mean hit error / UR:** put the newest result first, dated. Shrink older entries to one trend clause, so the cell doesn't keep growing. Aim for 3 sentences at most.
- **Axis levels:** update them when a 7K Regular Dan Practice song was played (≥96% holds the tier).
- **Highest 96% dan:** after a dan attempt.

## 7. Propose the rest; don't apply it

Don't edit `baseline.md` or `training-plan.md` yourself. If the results call for a change there (a setup change, a new peak or gap for the baseline, a band, rule or schedule change for the plan), list each proposed change in your reply, with the reason and the numbers behind it, and make the edits only after the player says yes.

## 8. Reply

Keep the chat reply short. The detail lives in the log. Give:
- one line on what was filed and where (a link to the week file, `.claude/log/week-NN.md`, plus the Day and set),
- 2–4 bullets with the main findings,
- the top items of the next focus,
- any proposed changes from step 7, as a question.

If a full week has passed since the last weekly review, mention that the review is due (plan Section 6). The review goes in that week's `## Week k review` section, and its one-line outcome in the Review column of the Weeks table in `sessions.md`.
