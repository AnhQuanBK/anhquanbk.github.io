---
name: chart-analysis
description: Analyse one or a few osu!mania 7K charts from the player's osu! library, read from the local osu! stable files: pattern profile, eSR, section split, placement on the 7K Regular Dan ladders, and the player's replays scored per section. Reports the numbers in chat and appends them to .claude/research/11-chart-notes.md. Numbers only: recommendations only if the player asks for them. Use when the player types /chart-analysis, or asks to analyse, break down or measure a chart, asks what a chart is made of, which dan level a chart or its sections are, or where they lose accuracy on a chart.
---

# Analyse a chart

The player trains for osu!mania 7K (rice first). This skill measures **single charts from their library**. Whole collections are done with `collscan.py` + `colldoc.py`, and the dan songs with `danpattern.py`; this skill doesn't redo those.

**Numbers only.** Report what the chart is and how the player scores on it. Don't say what to do with it (role, rate, drills, which plan day). At the end, ask whether they want recommendations. Give them only after they say yes.

## 1. Find the osu! folder

The folder is `F:/osu!` on the player's Windows PC. Check it:

```bash
python -c "import os; print(os.path.isfile('F:/osu!/osu!.db'))"
```

If that prints `False` (for example, this session runs on the Mac), stop. Say the library can't be reached from this machine, and ask the player to run it on the PC, or to give the folder's path if it moved.

## 2. Find the chart

```bash
python -I -X utf8 .claude/tools/chartinfo.py "F:/osu!" "<words from the title>"
```

Every word must appear in `artist - title [diff]`. With several matches it lists them, numbered. Pick the one the player meant with `--pick N`, or ask when it's unclear: rate-edited copies (`0.9x` in the name) and other difficulties of the same song are separate charts. Not found means it's not in the library. Say so and stop.

`chartinfo.py` prints:
- the chart's profile: the same numbers as a row of the collection CSVs, so it matches docs 08–10;
- SR and peak density at 0.75–0.95x;
- every own play of that `.osu` (pre or post break);
- the `.osu` path.

## 3. Split it into sections

```bash
python -I -X utf8 .claude/tools/sections.py "F:/osu!" "<.osu path>"
```

This gives:
- the sections by type (chordstream, chordjack, jack, stream, light) with their density and shape,
- the dan ladder for each type, with the chart placed on it,
- every saved replay scored per section type.

Add `--bars` when the split looks wrong (odd meters, or sections that don't match how the chart plays). Add `--rate 0.75` (or the rate played) to measure the chart at a rate. Rate-edited copies have their own replays, so run `chartinfo.py` and `sections.py` on those files separately.

To compare the whole chart with the dan songs on every metric, also run:

```bash
python -I -X utf8 .claude/tools/danpattern.py "F:/osu!" --maps "<.osu path>"
```

## 4. Read the numbers

Use the method and the reference values in `.claude/research/06-dan-difficulty.md`. Its section analysis has a worked example (edge of bravery). In short:
- **Whole chart:** SR, eSR and its type. Then the type's own measure, compared with the dan songs of that category:
  - jack: chord size, chordjack share, jack gap and the longest run;
  - speed: the busiest hand's rows/s;
  - tech: rhy above ~30%, then s30;
  - stream/stamina: BPM and s60.
- **Per section type:** dan placement by notes/s over a window of the same length, adjusted for shape (chord mix, jack gap, busiest finger).
- **Player-specific cuts**, from the log's findings:
  - time at ≥16 and ≥19 notes/s (the speed wall);
  - single Space notes per minute (the late thumb);
  - the replays' accuracy per section type, compared with the player's own dan-song bests of that type.
- **History:** pre-break best, post-break plays, and the gap between them.

State what the numbers show, including when the type's measure and SR disagree (for example, SR rating the chart lower than its pattern). Stop at describing.

## 5. Save to the notes file

Append the analysis to `.claude/research/11-chart-notes.md`, newest at the bottom. Use one section per chart, in this format:

```markdown
## Artist - Title [Diff] (`sl3`) — 2026-12-12

SR 4.41 (HT 3.50) · eSR 4.81 · type · BPM · length · own plays: pre-break best x% (YYYY-MM), post-break: x%, y%

| Profile | Value | Dan reference |
|---|---|---|
(the metrics that matter for this chart's type, each with the dan songs it sits between)

| Section type | Sections (s) | Longest: notes/s, chord, jack gap | Dan ladder | Your replays (acc / miss / UR) |
|---|---|---|---|---|

- 2–5 bullets: what the numbers show.
```

- If the chart already has a section in the file, add a dated `### Update YYYY-MM-DD` under it instead of a new section.
- If recommendations are given later (only on request), add them under `### Practice notes (asked YYYY-MM-DD)`.
- Match the research docs' style: plain, short sentences, real numbers, key numbers in **bold**. Don't paste the tools' raw output.

## 6. Reply

In chat:
- one line on the chart (SR, eSR, type), and the section table or its main rows;
- 2–4 bullets with what stands out;
- a link to the section in `11-chart-notes.md`;
- then ask: **"Want recommendations for how to use this chart?"**

If the player says yes, base them on `.claude/plan/training-plan.md` (the bands around the current C from the log's Current values, rates, day types, the knock list), and add them to the notes file as above.
