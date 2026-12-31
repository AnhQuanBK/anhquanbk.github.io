---
name: pick-charts
description: Pick osu!mania 7K practice charts for a slot (warm-up, consolidation, push, knock; chordstream, speed, jack or tech axis) from the player's Stratosphere, Orbital Space, Sea of Stars and 7k Jack Maps pack data, or check charts before suggesting them: type with the tech flag, eSR, density, jack share and earlier results. Use when the player types /pick-charts, asks what to play next, asks for charts or maps for a day, block or eSR range, or asks whether a chart fits a slot.
---

# Pick or check practice charts

The player trains for osu!mania 7K (rice first). Charts come from three collections whose metrics are in `.claude/research/research_notes/{stratosphere,orbital-space,sea-of-stars}-charts.csv`, and from the "7k Jack Maps" osu! packs (`jack-packs-charts.csv`, refreshed with `packscan.py`). For pack charts the tool also gives the main jack gap in ms and the left/right note share: use them for jack slots. The tool `.claude/tools/pickcharts.py` reads them and the session log. It needs no osu! folder.

## 1. Work out the slot

From the request, or from the log (`.claude/log/sessions.md`, Current values: comfort SR **C**; the newest `.claude/log/week-NN.md`, the latest **Focus for the next session**) and `.claude/plan/training-plan.md` (Section 1 bands, Section 5 day types):
- **Axis:** chordstream, speed (stream), jack, or tech. Endurance/stamina days use chordstream.
- **eSR range:** from the plan's bands around C (consolidation C−0.3 to C, push C+0.8 to C+1.2, or what the focus set).
- **Limits** the focus or log set, e.g. "no chordjack sections", a density wall, fresh charts only.

## 2. List candidates

```bash
python -I -X utf8 .claude/tools/pickcharts.py find --axis chordstream --esr 6.2 6.3 --fresh
```

Options: `--fresh` (never played, not in the log), `--lv sl9 sl10` (table levels), `--max-peak 30` (peak notes/s), `--max-cj 3` (chordjack % of notes), `--max-ln 5`, `--tech` (keep tech-flagged charts on a non-tech axis), `--top 15`.

By default it leaves out tech-flagged charts (unless `--axis tech`), BPM changes, LN-heavy charts and rate copies. A tech-flagged chart is placed by its **eSR as tech** (SR + 0.7) when that is higher than the plan's two-skill eSR.

Pick 2–4 that differ from each other (level, BPM, density profile) and match the slot's limits. Prefer a chart's own rhythm (`rhy`) and section shares over its type label: labels are heuristics.

## 3. Check every pick

Before naming a chart, including ones you thought of without `find` and ones from the plan or log:

```bash
python -I -X utf8 .claude/tools/pickcharts.py check "elina inferno" "wholeheartedly"
```

Drop or move any chart whose WARN lines conflict with the slot:
- **tech-flagged** → tech slot only, at its eSR as tech;
- **chordjack/jack** share → not where the slot says no chordjacks;
- **BPM changes, LN-heavy** → skip (plan Section 5);
- a **LOG** row under 90% → it's "too hard" by the plan: pick a fresh map with the same pattern 0.2–0.4★ lower instead (a 0.8–0.9x copy is optional), not a repeat at 1.0x;
- a **LOG** row from today → the plan allows 1 play of a chart a day (v1.4): pick another. Prefer charts the player hasn't played for drills too: repeats make them nervous.

Charts outside the CSVs (other osu! maps, dan practice packs) aren't found: run `.claude/tools/chartinfo.py "F:/osu!" "<words>"` for their profile, on the PC only.

## 4. Reply

For each pick, one line: `Artist - Title [Diff]` (`level`), type with the tech flag, SR / eSR, peak notes/s, jack share if any, earlier result if any, and why it fits the slot. Note what the check ruled out, briefly. Don't write the picks into the log or plan unless the player asks, or `/log-session` is calling this for its focus.
