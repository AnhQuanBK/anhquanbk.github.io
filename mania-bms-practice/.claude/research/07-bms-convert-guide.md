# 07: "7K BMS Convert Grinding Guide" (community guide), reviewed

Source: *7K BMS CONVERT GRINDING GUIDE*, a public Google Doc (https://docs.google.com/document/d/1MUeP757QEbdLJKOd2BfnUyWdGvpbcYZ6j67RnFzEGj0). The author is not named in the text; edits by several players are credited. Changelog runs 2021-12 to 2026-03-22, when the "Delay Masterclass" was added. Read on 2026-12-10 from the plain-text export, **so the images are missing**: the finger-combination charts, the Line Method examples and the delay screenshots.

Everything in this file is **[C] community opinion** from one guide unless it is marked **[local]**, meaning measured from the player's own `osu!.db` / `scores.db` / replays on 2026-12-10 (scripts in the session scratchpad, built on `tools/osudb.py` and `tools/hiterr.py`).

## What the guide is
A ladder of osu! 7K converts of the **legacy insane ★ levels** ("Lv.00–Lv.24", meaning ★0–★24), then **Stella st0–st5**. It lists about 825 charts by level, with tags and a one-line comment each. Main packs: **Davteezy** and **Doorknob** (originally from ReTLoM). Higher levels add Snow Note, stupud man and sankansuki converts. The intended entry level is a player who scores 725K on ranked 4★ maps.

Tags: **(MUST)** = get 725K on it before moving on; **(HARD)** = much harder than its level, skip if you can't pass; **(EZ)** = should become easy; **(JACK)** = jack map, play these regularly anyway; **(SV)** = scroll-speed gimmicks.

**[local] You already have these packs:** 726 Davteezy and 140 Doorknob 7K charts in the library, plus stupud man (49), sankansuki (29) and Snow Note (28). 736 of the guide's 825 entries match an installed chart by title and level. The matched list, with SR and your best NoMod accuracy, is in [research_notes/bms-convert-guide-maps.csv](research_notes/bms-convert-guide-maps.csv). The match is by the first 10 letters of the title, so spot-check a chart before relying on it.

## Calibration: guide level → osu! SR → your level [local]
Median SR of the installed Davteezy/Doorknob charts per level, set against the Stellaverse table (03-bms.md) and your own calibration (baseline.md):

| Guide region | Levels | Median SR | ≈ sl/st (your calibration) | Guide's dan label | Dan by peaks (SR, bursts) | Dan by sustained density |
|---|---|---|---|---|---|---|
| The Introduction | lv00–02 | 4.05–4.68 | sl0–sl2 | ~1st | below 5th | — |
| The Hop | lv03–04 | 4.74–4.87 | sl2–sl4 | ~2nd | below 5th | — |
| The Leap | lv05–09 | 5.02–5.25 | sl4–sl5 | 3rd–4th | ~5th | — |
| The Spike | lv10–13 | 5.52–5.92 | sl6–sl8 | 5th–6th | 6th–7th | ~5th |
| BMS Mountain | lv14–19 | 6.08–6.46 | sl9–sl12 | 7th–9th | **7.5th–8.5th** | **6th–7th** |
| The Easy Pass | lv20–22 (+ st0–st2) | 6.66–7.02 | st0–st1 | ~10th | 9th–10th | ~8th |
| Struggle City | lv23–24 (+ st3–st5) | 7.37–7.69 | st2–st3 | ~Gamma | 10th–Gamma | ~10th |
| Stars and Above | st6+ | — | — | ~Azimuth | — | — |

- lv.N lines up with ★N: lv02–03 (4.68–4.74) ≈ sl2 (★2–4, 4.63); lv20 (6.66) ≈ st0 (★19–20, 6.67). The guide says the same: "Air lv.20 = same as st0".
- **The guide's dan labels match the dans' peak difficulty, but run about one dan high for sustained density.** See the check below. *Correction (2026-12-10): the first version of this note called the labels "1–2 dans too high". That compared map SR with **course** SR, which comes from a course's hardest section (7th course 6.43★ against 5.88★ for its average song). Against the dan **songs**, the SR labels hold.*

## Check: are lv14–19 really "7th–9th dan"? [local]
Method: [`tools/danpattern.py`](../tools/danpattern.py) metrics on all 491 installed Davteezy/Doorknob charts from lv10 to lv24 (LN < 20%), 179 of them lv14–19, compared with the 7K Regular Dan songs from [06-dan-difficulty.md](06-dan-difficulty.md).
1. Each convert gets the category of its 3 nearest dan songs by shape (single%, chord, jack%, rhythm change, snap variety). Left-one-out on the 36 dan songs (5th–Azimuth), this picks the right category 31 times out of 36.
2. Then it is placed on that category's dan ladder with a straight-line fit over the 5th–Gamma songs. 06 found that within one category, both SR and density rank the tiers in order. Tier scale: 7 = 7th, 8 = 8th, 11 = Gamma.

**lv14–19 by category** (median, n = 179):

| Category | n | By SR in its category | By sustained density (s30) | By the category's own measure |
|---|---|---|---|---|
| Stream | 87 | 7.0 (6.33★) | 6.2 (27.4 notes/s) | BPM 172 → 7.1 (7th song 170 BPM, 8th 188) |
| Tech | 52 | 8.4 (6.19★) | 6.8 (23.8) | — |
| Speed | 31 | 8.1 (6.03★) | 7.1 (25.8) | hand 13.5 rows/s → 8.6 (8th song 13.5) |
| Jack | 9 | 8.6 (6.61★) | 7.9 (26.4) | — |
| **All** | 179 | **7.4** | **6.6** | |

By level (all categories): SR places lv14 at 7.2, lv15–17 at 7.3, lv18 at 7.9, lv19 at 8.2. Sustained density places lv14 at 5.9, lv15 at 6.7, lv16 at 6.2, lv17 at 6.4, and lv18–19 at 7.0. Without categories, median SR against the average dan-song SR of each tier gives lv14 7.6, lv17 7.9, lv19 8.5. Burst density (pk4, best 4 s) on lv14–19: 73% reach the 7th-tier average, 38% the 8th, 18% the 9th.

Share of lv14–19 maps at or above their own category's dan song on sustained density (s30):

| Category | 6th | 7th | 8th | 9th |
|---|---|---|---|---|
| Stream | 67% | 25% | 5% | 0% |
| Speed | 71% | 35% | 0% | 10% |
| Tech | 63% | 38% | 37% | 27% |
| Jack | 67% | 56% | 67% | 56% |

**Verdict:**
- **Partly true.** By peak difficulty (SR, 4-s bursts, hand speed on speed maps), lv14–19 is about **7th–8.5th dan**. The guide's 7th–9th is right at the bottom and slightly generous at the top.
- By density held over 30 s, it is about **6th–7th**. Only about half the maps fall inside 7th–9th, and 46% fall below. Stream maps fall shortest: 5% reach the 8th-dan stream song's density, none the 9th's.
- Why: converts are **burstier**. Their 30-s density is 0.83 of their 4-s peak; the dan songs run at 0.84–0.88. So a convert reaches dan-level peaks with less sustained load in between. A dan course also strings 4 songs (about 8 minutes) at 96%.
- The same pattern holds elsewhere. Peaks: lv20–22 at 9th–10th (guide: ~10th), lv23–24 at 10th–Gamma (guide: ~Gamma). Sustained density: about one dan lower.

**Use:** take a guide level's dan label as "has parts as hard as dan X", not "at 96% here you can pass dan X". To prepare a dan, pick converts labelled about one dan higher, or check s30 with `danpattern.py --maps`. For **8th dan (block 1)** that means lv17–19 for peaks and lv20–22 for sustained density. Weak axes need care: tech and jack maps reach dan density more often than stream maps.

**Limits:** one dan song per category per tier, so the fits use 7 points each. The category is wrong about 1 time in 7. Level comes from the chart names (Davteezy "Lv.N", Doorknob "Lvl N"). Your own accuracy can't be compared: you have only 18 NoMod passes on lv14–19 charts.
- **For you now** (C ≈ 3.8★ on 2026-12-09): the derust band 4.0–4.5★ is **lv00–lv01**, 4.5–5.0★ is **lv02–lv04**. C at the break (5.9★) was about **lv13**. Your push band before the break (6.5–7.0★) was **lv19–lv22**.
- Jack-tagged maps sit **0.3–1.0★ below** the median SR of their level (e.g. Lostlove lv06 4.16★, Brain Analysis lv10 4.73★, Glittering moment lv18 5.45★). This supports the plan's +0.4 eSR offset for jack maps, and maybe a bigger one.

## Claim checked: "all of the maps are like 15–25 ms late"
The guide warns that its converts are 15–25 ms off, which matters if you calibrate your universal offset on them.

**[local] Your replays don't show it.** Median of each replay's mean hit error, NoMod passes, 2024-01 to 2025-07:

| SR band | Ranked | 5ynt3ck | Davteezy | Doorknob |
|---|---|---|---|---|
| 4.5–5.5★ | +0.0 ms (n=38) | −0.4 (431) | −1.5 (15) | −0.9 (10) |
| 5.5–6.5★ | +0.4 (25) | +1.3 (538) | +3.9 (22) | — |
| 6.5–8★ | +2.6 (11) | +1.5 (369) | +4.0 (6) | +5.7 (8) |

Davteezy/Doorknob are at most about 3 ms later than ranked maps, and the samples are small. 5ynt3ck's pack is within about 1 ms of ranked. Possible reasons: you read the notes rather than follow the audio, or the offset is specific to some charts. **So the plan's Week 1 offset check can use 5ynt3ck converts.** For the few charts the guide gives a local offset for (below), check your own hit error before applying it.

## Methods worth using (ordered by relevance to your gaps)

**1. Jacks (weak axis: Jack 8th 88.6%).**
- Don't skip jack maps. The guide warns that 7K mains who avoid them end up with a chordstream-heavy, lopsided skill set and lack hand/wrist speed at the later levels. That matches your profile.
- **Hard vs soft jacks:** *hard* = fingers locked, the tap comes from the wrist; *soft* = wrist locked, finger taps. The two use largely separate muscles. Train both: using only one strains it, and switching between them is what makes fast jacks sustainable.
- **Line Method** for minijacks inside streams: instead of reading a minijack as "same column twice", group the surrounding notes into diagonal lines and play those lines. The pattern then flows like a roll, not a stutter. If a group still feels clunky, read the first minijack normally and only the next one as a line. *The example images are missing from the text export, so the exact groupings are not recorded here.*
- Jack-tagged maps by SR, from your library (★ = MUST). Good Day A material at the derust/consolidation levels:
  - **3.9–4.5★:** CHRONO TRIGGER ~Tokino Kairou~ (lv02, 3.93), Lostlove★ (lv06, 4.16), Silver Heaven (lv04, 4.25), HAL -Eternal Girl- (lv04, 4.33, HARD)
  - **4.5–5.0★:** Brain Analysis (lv10, 4.73, left-hand jacks), Lights★ (lv06, 4.79), Wicked plot (lv04, 4.86, HARD), Salad (lv02, 4.88, HARD), Heart To Heart (lv09, 4.93, minijacks)
  - **5.0–5.5★:** Atomic Bomb (lv05, 5.03), Kyrka (lv17, 5.04), Gogo no Koishi-chan★ (lv05, 5.08), cosmo terminal★ (lv05, 5.16, minijacks in chordstream), SIREN OF DAWN (lv17, 5.25), ERIS (lv13, 5.28, chordjack), Born / HAL (lv16, 5.37), DRAGONLADY (lv04, 5.42), Glittering moment★ (lv18, 5.45)
  - **5.5–6.0★:** FF7 Sarani Tatakau★ (lv11, 5.50, slow chordjack; you have 96.8%), Gravitronic 3 (lv19, 5.54, long jacks), Dynamo★ (lv10, 5.59), Theme of Maia (lv22, 5.62), Forceful Beat (lv12, 5.67), Wondering Fortune★ (lv20, 5.70), B-T (lv11, 5.84), Seikendensetsu★ (lv20, 5.93), CHRONO CROSS★ (lv16, 6.00, chordjack speed), Colorful Sounds Cutter★ (lv21, 6.00)
  - 6.0★+: Vorota★, Makoto. Sennen Joou★, Sou Ryuu Piasora★, Samba Land★ (also your 10th-dan jack anchor) and more in the CSV.

**2. Cleaning up accuracy (UR is 40–50% wider than at peak).** If you keep getting 200s on simple stairs, double stairs and brackets, play **HR + ScoreV2 for 2+ weeks**. HR narrows the timing windows, and ScoreV2 accuracy counts MAX above 300, so near-misses become visible. The guide says this "irons out" the flaws that the barely-pass grind creates. *(HR window factor and the ScoreV2 MAX weighting are not checked against a primary source here; see 05-open-questions.)* Possible fit: a phase after the derust, once UR has stopped falling on its own.

**3. Warm-up shaped like the day.** The author ramps from about 8 levels below their peak, one play per level, with repeats near the top (15, 16, …, 23, 23, 24, 24). They also claim that **the kind of map you warm up on decides what you're sharpest at that session, and carries into the next one**. That fits the plan's day types: warm up on easy maps of the day's axis (easy jack maps on Day A, easy streams on Day C).

**4. Coordination off the game.**
- Tap double stairs and brackets on the desk or keyboard in spare time, both directions (starting left and starting right), until they feel natural.
- Drill every 4-finger and 3-finger combination one hand can make. The guide calls the **standard bracket** "the base of all chordstreaming". *(The combination chart is an image and is missing.)*

**5. Reading.**
- **Chordstream, "fill in the blanks":** in a jack-free chordstream the next notes can only land in the columns the current chord leaves empty. Focus on the big chords (≥3 notes) and let the in-between notes take care of themselves. This fails when jacks appear inside the chordstream (CSJ).
- **Chunking:** in irregular chordstreams, group adjacent notes into chunks and use them as anchors. Hitting 2 of 3 notes of a chord is already 2/3 of the work.
- **Stairs:** read a stair together with the notes right next to it as one chunk. A stair read alone tends to drop 2–3 of the accompanying notes.
- **Double stairs** (two notes a step, one column gap) run through all of BMS. Use them as a reference point for the flow of a chordstream, but don't read the passage *as* a double stair, or you'll drop the notes in between.

**6. Delay (zure) — Day B/tech material.** Basic delay has two snaps: the normal snap (e.g. 1/4) and the delay snap (e.g. 1/8). Delay comes in **full speed** (connected notes, i.e. fast 1/8 stairs, a physical problem) and **half speed** (1/4 stairs interleaved, a coordination problem). Reading rule: **assume half speed by default and watch for full-speed groups.** Worked example in the guide: Moon-gate (lv21). Delay-tagged maps on its lists include FF4 Kyojin no Danjon (lv12, 5.11★), FFIX Saigo no Tatakai (lv12, 5.04★), Hitsugi to Futago (lv11, 5.33★), Dusk Recapture (lv14, 5.34★), Nuclear Fusion (lv20, 6.23★), FF6 Shitou (lv22, 6.17★) and Yozakura (lv21, 6.59★; Yozakura is also the 8th-dan speed anchor, in another chart). Delay maps rate low in SR for their difficulty, like tech.

**7. Speed and stamina periodisation (the author's untested theory).** Cycle: max intensity 1–2 days → rest 1–2 days → weight training 1 day → 70–80% intensity 2 days (coordination maps, not speed or jacks) → rest 1 day. A comment cites another player: compound lifts (bench, deadlift, squat, pull-ups) cover the wrists, so wrist curls aren't needed. The author was going to try the cycle; no result is reported. The guide also points to "anti/dressurf's method" for gaining speed with rates, but that was in screenshots, which the export doesn't include.

## Where it conflicts with this project
- **Difficulty band.** The guide's grind is to play the level you *barely pass*, and move up once you reach about 725K. That is far harder than the plan's consolidation band (95–97%). The author admits it "creates a lot of flaws" and needs an HR+V2 cleanup phase. Keep the plan's bands. Use the guide's lists for *what* to play, not *how hard*.
- **LN.** It recommends 2 BMS maps : 1 LN map, so you don't become rice-only. The project puts rice first, so this is not adopted. Revisit only if you ask.
- **Dan labels** are generous (see the calibration table).

## Practical notes for using the lists
- **Broken or odd converts:** Satori ~3rd EyEs (lv18) has scratch notes on the space column and is unplayable. Harutoman (lv19) doesn't load. Bloody Malie (lv09) is a double-thumb map. Fate/fete (lv14), Ancient Memory (lv17/22), SOLROS (lv15) and Espresso shots (st0) are "thumb-sided": the guide suggests Mirror for one thumb. Which thumb you press Space with is not recorded yet.
- **Per-chart offsets the guide suggests** (check your own hit error first): Enaji^Sutori^mu lv10 −85 ms; Angelic layer lv12 −20; sensitive lv12 −25; Total Eclipse of the Sun lv23 +20; Apollo st1 +15; Tuk Tuk Boshi st4 +25; Colorbar st4 +5; Bangin' Dumpin' st4 +20.
- **SV maps** (Destined Marionette, happy century, Qliphoth, Leonids, Kimono Sugata, Zan, Garden of Monolith, …) are tagged (SV). The project avoids soflan, so skip them.
- Levels are inconsistent because the scratch lane was removed ("7K+1" charts lose notes). The guide says to treat its HARD/EZ tags as corrections. Your SR column does the same job.
