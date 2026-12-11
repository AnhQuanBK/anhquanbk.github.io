# How the 7K Regular Dans scale difficulty, per skill (5th → Stellium)

Question: star rating (SR) is a weak guide in 7K. How do the Regular Dan courses make each tier harder, in each skill category, and what should we use instead of SR?

**Method.** Every Regular Dan from 5th to Stellium has 4 songs: jack, speed, tech, and a fourth slot that is **stream** (5th, 7th, 10th, Zenith, Stellium) or **stamina** (6th, 8th, 9th, Gamma, Azimuth). The four "7K Regular Dan {Jack, Tech, Speed, Stream/Stamina} Practice" packs (beatmapsets 1877617, 1877625, 1877636, 1877727) contain each course song as its own map. Their note counts add up exactly to the course files (Phase II/III/IV), so they are the real course songs. All 40 charts were parsed from the local Songs folder with [`../tools/danpattern.py`](../tools/danpattern.py). SR is osu! stable NoMod from `osu!.db`; "best" is the player's best NoMod accuracy from `scores.db`. Data date: 2026-12-09.

Metric short names (full definitions are in the script header):
- **s30 / s60**: most notes in any 30 s / 60 s window, per second. The sustained density.
- **pk4**: same over 4 s. The burst density.
- **chord**: notes per row (a row = notes starting at the same time). **single%**: rows with one note.
- **rows/s**, **hand**: rhythm events per second; *hand* is the busiest hand's rows/s over 2 s (centre column excluded).
- **finger**: the busiest single column's notes/s over 2 s.
- **jack%**: notes that repeat a column from the previous row. **jack speed**: median gap of those repeats, as BPM of 1/4 notes (15000 / ms). **run**: longest chain of rows sharing a column.
- **rhy**: share of row gaps that change by more than 15% from the previous gap. **snapH**: entropy of gap lengths in beats (snap variety).

## Answer in one paragraph

**Every category climbs mainly by note density, and the category decides what shape that density takes.** Sustained density (s30) rises about +2 to +4 notes/s per tier in all four categories: about 22 at 5th, 31 at 10th, 44 at Stellium. Inside one category SR also ranks the tiers almost perfectly (rank correlation 0.93–1.00). SR fails **across** categories. At the same dan tier, the designers put speed and tech songs about **0.7–0.8★ lower in SR** than the stream/stamina song, with 3–4 notes/s less density. They are judging that thin fast streams, irregular rhythms and long/fast minijacks are worth the density they lack, and SR doesn't see that. Use the **category-specific metric** below, plus the dan song of that category, as the yardstick.

## Tier anchors (mean of the 4 songs)

| Tier | SR | s30 (notes/s) | pk4 (notes/s) |
|---|---|---|---|
| 5th | 5.24 | 22.3 | 25.3 |
| 6th | 5.53 | 24.3 | 27.8 |
| 7th | 5.88 | 26.4 | 30.3 |
| 8th | 6.33 | 27.4 | 32.7 |
| 9th | 6.58 | 28.6 | 34.2 |
| 10th | 6.86 | 31.2 | 35.6 |
| Gamma | 7.60 | 34.0 | 39.0 |
| Azimuth | 8.02 | 35.2 | 41.5 |
| Zenith | 8.57 | 39.5 | 45.6 |
| Stellium | 9.40 | 44.2 | 49.5 |

The tier mean SR is lower than the course SR (10th: 6.86 mean vs 7.56 course), because the course SR is set by its hardest section. Average offset from the tier mean, by category: **SR**: stream/stamina +0.46, jack +0.07, tech −0.20, speed −0.33. **s30**: stream/stamina +3.4, speed −0.9, jack −1.2, tech −1.3.

## Jack: thicker chords and longer runs at the same jack speed

| Tier | Song | SR | s30 | chord | jack% | jack speed | run | finger | best |
|---|---|---|---|---|---|---|---|---|---|
| 5th | AciculignosA [Scent] | 5.20 | 20.8 | 2.18 | 22 | 144 | 5 | 5.5 | 96.63 |
| 6th | Gabberse Town [Silva Edit] | 5.82 | 24.4 | 2.42 | 29 | 140 | **40** | 5.5 | 93.75 |
| 7th | Sudden Romance [Koi] | 6.21 | 25.5 | 2.83 | 26 | 121 | 13 | 8.0 | 94.92 |
| 8th | Overworld [Nivrad's Streams] | **5.73** | 23.5 | 2.49 | **33** | 144 | 17 | 7.5 | **88.55** |
| 9th | gazer [lv.17] | 6.38 | 26.1 | 2.79 | 25 | 125 | 13 | 7.5 | 92.27 |
| 10th | SAMBA LAND [SAMBAJACK] | 7.05 | 30.8 | 3.21 | 28 | 132 | 11 | 6.5 | 91.59 |
| Gamma | Identity Part 4 [Identity Jack] | 7.88 | 34.7 | 3.35 | 32 | 140 | 9 | 7.5 | 86.95 |
| Azimuth | TENSHI [sp10] | 7.96 | 31.6 | 2.80 | 32 | 135 | 17 | 8.5 | — |
| Zenith | Icicle Stinger [Shards] | 9.26 | 39.8 | 2.76 | 35 | 143 | 10 | 8.5 | — |
| Stellium | EXILE [Downfall] | 9.27 | 43.5 | 3.12 | 26 | 156 | 8 | 9.0 | — |

- **Jack speed barely moves:** the median repeat is 96–124 ms (about 120–155 BPM 1/4) from 5th to Stellium. The 5th song is already as fast as Zenith's.
- What grows is **how many fingers jack at once** (chord 2.2 → 3.1–3.4; chordjack rows about 15% at 5th, 20–32% at 10th–Zenith), **density** (s30 21 → 44), and the busiest finger's load (5.5 → 9 notes/s for 2 s).
- Azimuth and Zenith mix jacks into 270–285 BPM songs (shortest common gap 27–55 ms), so they test jacks inside fast streams, not slow chordjack walls.
- **SR blind spots:** 6th (a 40-row one-column jack) and especially **8th** (33% of notes are minijacks inside 193 BPM streams; SR 5.73, the lowest of its tier) are rated by pattern, not density. The player's worst jack result is exactly this 8th song.

## Speed: rows per second on thin patterns

| Tier | Song | SR | s30 | rows/s | single% | chord | hand | best |
|---|---|---|---|---|---|---|---|---|
| 5th | Speed of Link [Limit Lv.10] | 4.84 | 21.5 | 14.2 | 76 | 1.26 | 11.5 | 95.53 |
| 6th | 44river [Delayanother] | 4.97 | 23.5 | 15.2 | 79 | 1.28 | 11.5 | 97.40 |
| 7th | Witches Brew [DERAY POTION] | 5.47 | 26.4 | 13.0 | 63 | 1.60 | 12.0 | 95.21 |
| 8th | Yozakura [Lv.16] | 6.39 | 30.2 | 12.1 | 54 | 1.81 | 13.5 | 94.49 |
| 9th | Mario Paint [SHD] | 6.36 | 28.9 | 13.2 | 38 | 1.96 | 13.0 | 93.68 |
| 10th | Blue-White Crazystars [Stellar] | 6.59 | 30.3 | 17.0 | 68 | 1.54 | 15.0 | 90.75 |
| Gamma | Vertex GAMMA [Tachyon] | 7.31 | 32.9 | 15.0 | 65 | 1.56 | 15.0 | 87.62 |
| Azimuth | Nijuu [ichi no mae] | 8.09 | 34.6 | 16.7 | 61 | 1.64 | 16.0 | — |
| Zenith | Der Wald [Geschwindigkeiten] | 7.90 | 35.6 | 19.5 | 75 | 1.41 | 19.0 | — |
| Stellium | P8107 [Apocalypse] | 8.74 | 40.6 | 22.1 | 76 | 1.42 | 19.5 | — |

- Speed songs stay **thin** (mostly 60–80% single-note rows, 9th 38%; chord ≤ 2.0) and almost jack-free (0–5%).
- The driver is **hand speed**: the busiest hand's rows/s goes 11.5 (5th) → 15 (10th) → 19.5 (Zenith, Stellium) (rank correlation 0.98 with tier). The shortest common gap halves, 43 ms → 21 ms.
- 7th–9th are the exception: they slow down (12–13 rows/s) but thicken (chord 1.6–2.0), i.e. fast light chordstream. 10th and above go back to very fast thin streams.
- Speed is the category SR underrates most: about **0.8★ below the stream song of the same tier**. Speed 5th–7th sit at 4.8–5.5★, yet the player scored 95–97% on them, which on the player's general curve is the accuracy of a ~6★ map.

## Tech: irregular rhythm is the entry ticket, density is the ladder

| Tier | Song | SR | s30 | rhy % | snapH | chord | best |
|---|---|---|---|---|---|---|---|
| 5th | Passage D [Forbidden Path] | 5.50 | 21.6 | 32 | 2.34 | 1.55 | — |
| 6th | Isometry [Extra] | 5.53 | 22.8 | 20 | 2.25 | 1.48 | — |
| 7th | Rengoku [Lv.16.6] | 5.45 | 24.6 | 38 | 2.32 | 1.61 | — |
| 8th | Bangin' Burst [Rage!!] | 6.25 | 24.9 | 28 | 1.91 | 2.13 | 94.69 |
| 9th | Ubiquity [Another] | 6.22 | 26.5 | 19 | 1.29 | 2.21 | 92.69 |
| 10th | Toki (maidable Remix) [Glitched] | 6.25 | 28.3 | **53** | **2.85** | 1.99 | 90.38 |
| Gamma | EGOISM 440 [EGOMANIA] | 7.23 | 32.3 | 49 | 2.62 | 2.49 | 88.47 |
| Azimuth | najimi breakers [Immunity] | 7.66 | 35.9 | 28 | 1.69 | 2.29 | — |
| Zenith | Rinjuu [Death-] | 8.26 | 39.8 | 48 | 2.73 | 1.88 | — |
| Stellium | Wanderflux [Annihilation+ 315 BPM] | 9.64 | 43.5 | 24 | 1.64 | 2.21 | — |

- Tech songs have far more rhythm change than stream songs (rhy 19–53% vs 6–25%; snapH 1.3–2.9 vs 0.7–1.6), but that irregularity **does not grow with tier**. The ladder is again density (s30 rank correlation 1.00).
- **SR is flat across three tiers twice:** 5th–7th are all 5.45–5.53★ and 8th–10th all 6.22–6.25★. The player's accuracy still fell 94.7 → 92.7 → 90.4% across 8th → 10th, so the tiers are real. 10th's extra difficulty is mostly rhythm (Toki has the most irregular rhythm of all 40 songs) with a little more density.
- Stellium's tech song is mostly raw speed: a 315 BPM chart.

## Stream and stamina: chordstream at rising BPM, held for 2+ minutes

| Tier | Slot | Song | SR | BPM | len | s30 | s60 | chord | best |
|---|---|---|---|---|---|---|---|---|---|
| 5th | Stream | Blue Planet [Blue Another] | 5.42 | 147 | 2:02 | 25.2 | 20.2 | 2.15 | 98.98 |
| 6th | Stamina | Imperishable Night 2006 [2016 Lunatic] | 5.80 | 161 | 2:07 | 26.4 | 25.3 | 2.38 | 97.50 |
| 7th | Stream | Out Of The Blue [Ex Nihilo] | 6.39 | 170 | 2:18 | 28.9 | 23.6 | 2.32 | 97.97 |
| 8th | Stamina | Tiny Tales Continue [Recollections] | 6.93 | 188 | 1:57 | 31.2 | 26.8 | 2.37 | 94.65 |
| 9th | Stamina | The Solace of Oblivion [Ephemerality] | 7.36 | 195 | 1:59 | 33.0 | 30.4 | 2.63 | 93.73 |
| 10th | Stream | Fox4-Raize- [BMSAVITY] | 7.57 | 200 | 1:55 | 35.2 | 29.7 | 2.87 | 88.71 |
| Gamma | Stamina | Paraclete [Sacred] | 8.00 | 210 | 2:18 | 36.3 | 34.6 | 2.63 | 86.06 |
| Azimuth | Stamina | Finixe [The End+] | 8.38 | 222 | 2:31 | 38.8 | 33.7 | 2.61 | — |
| Zenith | Stream | We Want To Run [Ascend] | 8.86 | 243 | 3:19 | 42.8 | 40.5 | 2.62 | — |
| Stellium | Stream | Triumphal Return [Victory] | 9.95 | 260 | 2:18 | 49.1 | 39.1 | 2.68 | — |

- The cleanest ladder of the four: **BPM rises every tier** (147 → 260; rank correlation 1.00), chords stay at 2.2–2.9 notes, jacks stay low (4–14%), and rhythm stays regular.
- Stamina songs differ from stream songs by being **flatter**: s60 is 0.86–0.96 of s30 (stream songs mostly 0.80–0.84), so the density holds for the whole song. Song length barely changes (about 2 minutes, Zenith 3:19); stamina is scaled by density held, not by duration.
- This is the slot SR rates most generously, and the player's strongest skill relative to SR.

## How to use this instead of SR

1. **Compare maps only within a category.** Within one skill SR is usable (it ranks the dan songs in order). Across skills, subtract the offsets: a speed map at X★ plays like a stream map at about X + 0.8★; tech at about X + 0.6★.
2. **Use each category's own measure to pick practice maps** (all in `danpattern.py`):
   - Jack: chord size and chordjack share at roughly 120–155 BPM 1/4, plus longest one-column run. Watch for minijacks inside fast streams (the 8th-dan type).
   - Speed: busiest-hand rows/s (2 s). 10th ≈ 15, Gamma ≈ 15, Zenith/Stellium ≈ 19.5.
   - Tech: s30 density, with rhythm-change share above ~30% to count as tech.
   - Stream/stamina: BPM of the chordstream and s60 (density held for a minute).
3. **Use the dan song of the category as the anchor.** "Can I hold 96% on Speed 8th (Yozakura)?" is a better progression check than an SR number.
4. **If a chart mixes section types, rate each type on its own** (next section). Whole-chart numbers blend them.

## Section analysis: charts that mix skills

Many charts, especially BMS converts, alternate section types: chordstream, then chordjack, then chordstream. The whole-chart numbers (SR, s30, jack%) average them, so a chart can look like "10th dan, 23% jacks" when it is really a Gamma-level chordstream plus a 9th-level chordjack. [`../tools/sections.py`](../tools/sections.py) splits the chart, measures each type against the matching dan slot, and scores your saved replays per type.

```
python -X utf8 sections.py "F:/osu!" "<path to .osu>" [--rate 0.75] [--bars]
```

**Method**
1. **Bars.** Cut the chart into bars of 4 beats from each red timing point. Per bar: notes/s, chord (notes per row), jack% and chordjack-row share.
2. **Label each bar.** *light* if notes/s is under 0.75 × the chart's s30 (breaks, intros, thin fills). Otherwise jack% ≥ 25 → **chordjack** (chord ≥ 2.5) or **jack**; jack% < 25 → **chordstream** (chord ≥ 2.0) or **stream**. A one-bar blip between two bars of the same label takes their label. Consecutive bars with the same label form a section. `--light` and `--jack` change the thresholds; `--bars` prints the bar table to check them.
3. **Measure each section** with the same metrics as above, plus the chord-size mix (share of rows with 1, 2, … 7 notes). The mix shows *how* a section is dense: the dan stream songs are mostly 2–3-note chords, while many converts alternate 5–6-note chords with single notes.
4. **Compare like with like.** Take the type's longest section (at least 8 s, at most 30 s) and measure every dan song of the matching slot over its densest window of the **same length**: chordstream → stream/stamina pack, chordjack and jack → jack pack, thin stream → speed pack. Comparing an 18 s section with a song's 30 s average would flatter the section. The tool prints the ladder with the section placed by notes/s, and your best NoMod accuracy on each dan song.
5. **Score the replays per type.** Every saved replay of that .osu (Random/Mirror skipped) is re-judged per note, and accuracy, misses and UR are summed per section type. HT/DT replays use hit windows scaled by the rate, because osu! stable judges in real time. Replay accuracy lands within about 0.5% of the recorded score.

**How to read it**
- The **dan level of a section** is where its notes/s falls on the ladder, then adjusted for shape: check the chord mix, the jack gap (ms) and the busiest finger against the neighbouring dan songs.
- The **dan level for you** is where your accuracy on that section type falls among your own dan bests. When the two disagree, the pattern shape is the gap.
- The section type with the lowest replay accuracy is what to drill. The rate where it drops sharply is the practice rate.
- `--rate` measures the chart at a rate (0.75 = HT). It does not change which replays are read: those always come from that .osu file. Rate-edit files have their own replays, so run the tool on them separately.

**Worked example: edge of bravery [Persist in Devastation] st3** (200 BPM, SR 7.83, whole chart "10th–Gamma jack"):

| Type | Sections | Longest section (18 s) | Dan ladder | Your 2025 NoMod replays |
|---|---|---|---|---|
| Chordstream | 4 (7, 3.5, 18, 7 s) | 35.8 notes/s, 12.7 rows/s; 48% single notes and 36% 5–6-note chords, each chord followed by the single note it leaves out | 9th–10th stream (Solace 34.4, Fox4 37.3). The shorter sections reach 39–41 notes/s over 7 s, but that is not a like-for-like window | **81–83%**, UR ~400. Below your Fox4 (88.71) and Paraclete (86.06) bests |
| Chordjack | 3 (8, 18, 15 s) | 29.9 notes/s; chord 3.83; 55% chordjack rows; jacks 150 ms apart | 9th–10th jack (gazer 26.4, SAMBA LAND 31.5). Thicker chords than any dan jack song, but slower jacks than all of them (104–123 ms) | **92–93%**, UR ~260. About your 9th–10th jack bests (92.27, 91.59) |

At HT both types score 96–98%, and the 0.8x rate edit scores 96.4% on the chordstream. So the chordstream breaks down between 0.8x and 1.0x, and it is the part of this map to drill. That is not what the whole-chart jack% suggested.

## Caveats

- One song per tier per category: a single song's quirks (e.g. Azimuth jack at 270 BPM) move a row a lot. The trends hold across tiers; the per-tier numbers are examples, not standards.
- The designers did not publish a numeric method (see [the dan research notes](<research_notes/7K rice training methodologies/7k_technique_and_dans.md>)). The "rated by pattern, not density" reading is inferred from the data.
- Section analysis assumes 4/4 bars and fixed thresholds. Check `--bars` when a chart has odd meters, or when its sections don't split as you'd expect from playing it.
- Mapping "speed 5★ ≈ 6★ map for this player" uses the accuracy curve in [../profile/baseline.md](../profile/baseline.md). It is approximate.
