---
name: rate-gen
description: Make rate-edited copies (0.85x, 0.9x, 1.05x...) and OD/HP-edited copies of osu!mania 7K charts in the player's osu! stable library, in batch, with .claude/tools/rategen.py and ffmpeg (what osu-trainer does one map at a time). Takes one chart by name, a .osu path, or a whole collection, and can add the copies to a collection. Use when the player types /rate-gen, or asks to make, add or generate rates or rate copies of a chart or collection, to slow down or speed up a map for practice, or to raise a chart's OD or HP for stricter timing or harsher punishment of mistakes.
---

# Make rate and OD/HP copies

The player trains for osu!mania 7K. osu! stable only has HT (0.75x) and DT (1.5x), and the plan works in 0.05x steps, so other rates need a rate-edited copy: a new `.osu` with every time divided by the rate, plus a stretched audio file. `rategen.py` makes them in batch. osu-trainer still works for one-off copies on the PC.

## 1. Find the osu! folder and ffmpeg

The folder is `F:/osu!` on the player's Windows PC. Check both:

```bash
python -c "import os, shutil; print(os.path.isfile('F:/osu!/osu!.db'), shutil.which('ffmpeg'))"
```

- `False` for the folder (for example, this session runs on the Mac): stop. Say the library can't be reached from this machine, and ask the player to run it on the PC, or to give the folder's path if it moved.
- `None` for ffmpeg: the PC has ffmpeg installed (player, 2026-12-11), so it's just not on PATH. Find `ffmpeg.exe` and pass it with `--ffmpeg "<path>"`.

## 2. Settle what to make

- **Charts.** One chart by words from its name, one `.osu` path (from `chartinfo.py` or the log), or every chart in a collection (`--collection "C Speed"`, matched by part of the name; existing rate copies in it are skipped).
- **Rates.** Use the ones the player names. If they name none, use the plan (`.claude/plan/training-plan.md`, Section 1): the next step is **+0.05x** after a rate is held at ≥96% (≥98% for long stamina maps) on 2 days, and **−0.1 to −0.2x** when a map is under 90%. For a new chart, `chartinfo.py` gives SR at 0.75–0.95x; with the C from the log's Current values, the rate that puts its eSR in the right band is the one to make. Say which rates you picked and why in one line. Don't ask when the plan settles it.
- **Pitch.** Default keeps the pitch (like osu-trainer and DT). `--pitch` makes it follow the rate (nightcore-style) only if the player asks.
- **OD and HP.** Kept by default, so the hit windows and the health bar are the same as on the original chart. Change them only when the player asks: see step 3b.

## 3. Dry run, then make them

```bash
python -I -X utf8 .claude/tools/rategen.py "F:/osu!" "<words from the title>" --rates 0.85,0.9 --dry-run
```

With several matches it lists them, numbered: pick one with `--pick N`, or ask when it's unclear. The dry run shows each copy's diff name, the estimated SR at that rate (from osu!.db: linear between HT and NoMod below 1.0x, between NoMod and DT above), and whether the `.osu` and audio exist already. Then run the same line without `--dry-run`.

To put the copies in a collection, add `--add-to "<collection name>"` (made if missing; a backup of `collection.db` is written next to it first). **osu! must be closed** for this, or it overwrites `collection.db` when it exits; the script refuses while `osu!.exe` is running. Otherwise skip it, and the player adds them with Collection Manager or in game.

## 3b. Stricter timing and harsher HP (OD/HP edits)

osu-trainer can also raise a chart's OD and HP, and so can the script: `--od N` and `--hp N` (0–10, decimals allowed). Use them alone at `--rates 1.0` (no new audio, so no ffmpeg needed), or together with a rate:

```bash
python -I -X utf8 .claude/tools/rategen.py "F:/osu!" "<words>" --rates 1.0 --od 9 --hp 9 --dry-run
python -I -X utf8 .claude/tools/rategen.py "F:/osu!" "<words>" --rates 0.9 --od 9
```

The diff name gets ` OD9` / ` HP9` (only for the values that actually change), so `chartinfo.py "<title> OD9"` finds the copy. The dry run prints the chart's current OD and HP: start from those.

What each one does (from [02-osu-mania.md](../../research/02-osu-mania.md)):
- **OD** narrows every hit window except MAX by **3 ms per OD point**: 300 is ±(64 − 3·OD) ms, 200 ±(97 − 3·OD), 100 ±(127 − 3·OD), miss ±(188 − 3·OD). MAX stays ±16 ms at any OD. So at OD 8 → 9 → 10 the 300 window is ±40 → ±37 → ±34 ms. MAX and 300 both count 100% for accuracy, so a higher OD mostly turns late or early 300s into 200s. It's a check on spread (UR), not on MAX rate.
- **HP** sets how hard judgements hit the health bar. mania has no passive drain, so only misses and bad hits empty it. A higher HP makes a short run of misses fail the play, which only matters without NF. The exact amounts per judgement aren't in the research notes; don't quote numbers.
- **HR** (built in) also raises OD, but the research notes don't give its exact effect in mania. An OD edit gives an exact, known window.

When explaining or suggesting values:
- Raise OD **0.5–1 point at a time**: one point is 3 ms on every window.
- **Plays on an OD/HP-edited copy aren't comparable with plays at the chart's own OD.** The plan's accuracy rules (the ≥96% rate step, raising C, the 96% dan pass) assume the chart's own OD. The log files these plays with the OD/HP in the `Rate / mods` column (for example `1.0x OD9`), and they don't count toward those rules.

## What the script does

So you can explain it:
- The copy goes in the chart's own Songs folder, named like osu-trainer's: `[<diff> 0.9x (162bpm)]`. `chartinfo.py "<title> 0.9x"` finds it after osu! has read it.
- Times divided by the rate: notes and hold ends (whole ms), timing points and red-line beat lengths, breaks, storyboard samples, PreviewTime. At 1.0x no time is touched. BeatmapID is set to 0. Keys stay; OD and HP stay unless `--od` / `--hp` is given.
- Audio: ffmpeg `atempo`, one file per source audio and rate, shared by every diff of the song.
- Files that exist are **left alone**, because scores.db keys scores by the file's md5. `--force` rebuilds them. The output is deterministic, so a rebuilt copy has the same md5 unless the source changed.
- Keysound-only converts (no audio file) get copies with no music and a warning; say so if it happens. Storyboard commands aren't retimed (counted in the output; converts rarely have them).

## 4. After making them

Tell the player:
- press **F5** in song select (or restart osu!) to load the copies; osu! then computes their real SR;
- **on the first copy made this way**, check that the music is in sync: play a few seconds and compare the hit error with a 1.0x play. MP3 encoding can add a short delay at the start. If the copy is late or early by a constant amount, remake it with `--format ogg --force` and say which one was in sync. Note the result in `training-plan.md`, Section 2 (the osu-trainer line), so the check isn't repeated.

## 5. Reply

In chat: one line per chart with the copies made (or skipped as existing), the estimated SR at each rate, the OD/HP if changed (with the 300 window in ms), where the files went, and whether they were added to a collection. Then the F5 line, and the sync check if it's still open. Rate copies need no entry in the session log until they're played; `/log-session` files them like any other chart (the rate goes in the `Rate / mods` column).
