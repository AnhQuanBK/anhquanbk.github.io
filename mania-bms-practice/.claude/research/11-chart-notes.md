# 11: Chart notes (single-chart analyses)

One section per chart, newest at the bottom. Each one is written by the [`chart-analysis` skill](../skills/chart-analysis/SKILL.md) from the local osu! files:
- the profile from [`../tools/chartinfo.py`](../tools/chartinfo.py), with the same numbers as the collection CSVs of docs 08–10;
- sections, dan-ladder placement and replays per section type from [`../tools/sections.py`](../tools/sections.py).

The method and dan reference values are in [06-dan-difficulty.md](06-dan-difficulty.md). Its worked example (edge of bravery [Persist in Devastation], st3) is the model for these notes.

Sections are numbers only. Practice recommendations appear only under a "Practice notes (asked …)" heading, when they were asked for.

## Road to Azimuth Packs 1–3 (gary061014, beatmapsets 2205699 / 2206125 / 2289027) — 2026-12-11

A pack, not one chart: 30 original charts (10 per pack), plus 5 rate copies made by the player pre-break. Measured with `collscan.chart_row` and `danpattern.py --maps`, not per-chart `sections.py`. Question asked: is this good material for reaching Azimuth dan? Compared with the four Azimuth course songs (doc 06).

**Own plays:** 7 plays on 6 diffs, all 2025-03 to 2025-06. NoMod passes only on rate copies: IDOL 0.9x **90.85%**, REINCARNATION 0.85x **92.35%**, Einherjar Joker 0.88x **92.77%**. Wonderful Paradise, bEyond and Einherjar Joker 1.0x were played once each without a pass. No post-break plays.

| Profile (30 originals) | Pack | Azimuth reference |
|---|---|---|
| SR | 7.00–9.16, mean **8.26** (packs 8.06 / 8.43 / 8.29) | tier mean 8.02; stamina song (Finixe) 8.38; Zenith mean 8.57 |
| eSR | 7.79–9.62; 25 of 30 between 7.8 and 9.2 | — |
| s30 | 28.3–41.2, median **≈37** | tier 35.2; Finixe 38.8; Zenith 39.5 |
| pk4 | 35.0–53.2 | tier 41.5; Stellium 49.5 |
| Type split | chordstream **18**, speed **7**, jack **5**; 9 tech-flagged (by snapH, none with rhy > 35%) | course: 1 jack, 1 speed, 1 tech, 1 stamina |
| Time at ≥16 / ≥19 notes/s | **85–100% / 80–100%** of notes | player wall: ~16 notes/s |

| Course slot | Azimuth song: key measure | Closest pack charts | Off-type / outliers |
|---|---|---|---|
| Stamina | Finixe: s30 38.8, s60 33.7, 222 BPM, 2:31 | Kamui 41.1/37.3, Vehicle No.0 41.2/33.5, Amnehilesie 39.7/34.5, Boxel 39.3/36.9 | +ERABY+E CONNEC+10N (4:27, s60 38.8) and Arche (4:39, s60 37.2) hold Finixe's density for almost twice as long |
| Speed | Nijuu: busiest hand 16.0, 16.7 rows/s | theyaremanycolors 15.5 / 18.7, EOS 16.5 / 14.3 | Schwerkraft hand **24.5** (Stellium 19.5), BPM 999 (SV gimmick); World Ender 23.5 |
| Jack | TENSHI: chord 2.80, cj 25.5%, 270 BPM, jacks in streams | Can you hear me? 2.86 / 28.7% / 255 BPM | Ena 3.71 / **58%** at 128 BPM, Erebus 3.38 / 42% at 135: slow chordjack walls, the Gamma (Identity Jack) shape but denser |
| Tech | najimi breakers: s30 35.9, rhy 28, snapH 1.69 | c0pyf0x, ANU (rhy 21–29, snapH 2.5–2.6) | no chart has the rhythm-change share of Gamma tech (EGOISM rhy 49) |

| Difficulty label | n | mean SR | mean eSR |
|---|---|---|---|
| Azi- | 11 | 8.22 | 8.47 |
| Azi | 7 | 8.22 | 8.22 |
| Azi+ | 6 | 8.32 | 8.52 |
| Gamma+ | 3 | 8.05 | 8.52 |

- **The pack sits at Azimuth, not below it.** Mean SR 8.26 and median s30 ≈37 are between the Azimuth tier mean and the Azimuth stamina song. Only 3 originals are under 7.5★ (theyaremanycolors 7.00, I'm Kidding 7.16, EOS 7.32), and all three are speed charts (eSR 7.8–8.1). Nothing is at 10th or early Gamma, so the "road" has no ramp up to Azimuth.
- **The labels don't order the charts.** Azi- and Azi average the same SR; Azi- has the second-highest burst in the pack (World Ender pk4 **53.2**, above the Stellium anchor) and Schwerkraft (eSR 9.13). The "Gamma+" +ERABY+E CONNEC+10N is eSR **9.53**, the second-hardest chart.
- **It covers the stamina slot well and the other three slots thinly.** 18 of 30 are chordstream at the Finixe level or above. The jack charts are mostly slow chordjack walls, a different shape from TENSHI's jacks inside 270 BPM streams. Only one chart (Can you hear me?) matches TENSHI.
- **For this player now, every chart is almost entirely above the speed wall:** 85–100% of notes are at ≥16 notes/s local density. Comfort C is 4.2–4.4★; the pack starts about 3.5★ higher.
