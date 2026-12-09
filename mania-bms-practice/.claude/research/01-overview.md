# 01: Overview of 7-key play

> **Project focus:** osu!mania 7K is the training target. BMS is used only as a **practice-chart source**: BMS charts converted to osu!mania 7K with the scratch lane removed, picked by BMS difficulty-table level. The BMS-only rows below (scratch, gauges, lamps, empty POOR) are context, not training goals.

## The two games

**osu!mania** is the vertical-scrolling "piano" mode of osu!. The client is either stable or lazer. Notes fall toward a judgement line and you press the matching column's key. The number of keys varies by map; this project targets **7K**. 4K is the mode's largest community, so many guides and much terminology are written for 4K first.

**BMS (Be-Music Source)** is a chart file format modelled on Konami's beatmania IIDX, played in free clients. The current standard client is **beatoraja**; **Lunatic Rave 2 (LR2)** is the legacy one. The 7-key mode is **SP (Single Play): 7 keys plus a turntable (scratch) lane**, usually written **7K+1**. There is also DP (Double Play, 14 keys and 2 scratches), 5K, and PMS (9 buttons, pop'n-style), but this project focuses on 7K SP.

Sources: https://osu.ppy.sh/wiki/en/Game_mode/osu!mania , https://en.wikipedia.org/wiki/Be-Music_Source , https://github.com/exch-bms2/beatoraja

## Layout

```
osu!mania 7K          K1  K2  K3  K4  K5  K6  K7
                      (K4 is the centre column, usually the thumb)

BMS / IIDX SP 7K+1   [SC] 1   2   3   4   5   6   7      ← 1P side (scratch on the left)
                          1   2   3   4   5   6   7 [SC] ← 2P side (scratch on the right)
```

On an IIDX controller, keys 1/3/5/7 are white and 2/4/6 are black, so the cabinet lane colours alternate white/blue.

### Keyboard bindings
- **osu!mania 7K default ("Symmetrical")**: `S D F Space J K L`. The wiki also lists a legacy IIDX-like "Left to Right" style for 7K: `Z S X D C F V`. (osu! wiki, Game mode page)
- **BMS on keyboard**: there is no single standard. Common choices are the IIDX-shaped `Z S X D C F V` with Left Shift/Ctrl as scratch, or a symmetric layout like osu!'s with a spare key as scratch **(community knowledge)**.
- **Recommendation for this project:** use the *same physical finger mapping for keys 1–7 in both games*, so motor skill transfers. Add the scratch on a key only the left pinky (1P) or a thumb reaches.

## Key differences that matter for training

| Aspect | osu!mania 7K | BMS 7K+1 |
|---|---|---|
| Scratch lane | None | Yes. Scratch + key combos (皿複合) are a separate skill. |
| Timing windows | Depend on map OD. Tightest (PERFECT/MAX) is ±16 ms. | Depend on #RANK. beatoraja PGREAT is about ±15–20 ms at the common ranks. |
| Score emphasis | Accuracy % (MAX and 300 both count 100% in ScoreV1 accuracy). pp ranking. | EX SCORE (PG=2, GR=1), DJ LEVEL, and **clear lamps** on increasingly harsh gauges. |
| Fail model | HP bar, no passive drain. Most players use No Fail freely. | Gauges matter: EASY/NORMAL need ≥80% at the end; HARD/EX-HARD fail at 0%. Clearing is the main goal. |
| Lane randomisation | Random mod exists, but is rarely used in ranked play | RANDOM / S-RANDOM / MIRROR are normal and expected. Reading random patterns is a core skill. |
| Difficulty scale | Star rating (SR). Community 7K dan courses. | Community difficulty tables (☆, ★, sl, st) plus dan courses (段位認定). |
| Extra presses | Pressing on an empty column does not break combo | **Empty POOR (空POOR)**: stray presses near notes are penalised on the gauge. |
| Charts | Mapped by players. Often no keysounds. | Keysounded (each note plays a sample). Many charts are made by the composers themselves. |

### What this means for training
- **The skills that matter are rice skills:** reading density, chord accuracy, stairs/trills/jacks/denims, stamina, and timing consistency. All of these are trained in osu!mania 7K, on ranked maps and BMS converts alike. LN skills (holds, inverse, release timing) are low priority.
- **BMS converts suit the rice focus.** Insane/Satellite/Stella charts are overwhelmingly tap-note charts. Skip the BMS LN tables.
- **Why BMS converts are useful:**
  - There is a huge pool of keysounded, IIDX-style charts.
  - The **Satellite (sl) and Stella (st)** tables give a maintained, **graded ladder** that is independent of osu! star rating, which is unreliable for 7K. The old insane ★ table is no longer updated.
  - The BMS community's "kaiden" advice largely transfers: read horizontally, train on varied patterns, and value consistency over memorisation.
- **Caveat when converting:** removing the scratch lane leaves gaps and odd rhythms where scratch notes were. Scratch-heavy charts convert poorly, so prefer key-heavy charts.
- **Borrowed BMS idea worth using in osu!:** the **Random** and **Mirror** mods (like BMS RANDOM/MIRROR) for reading practice on maps you have memorised.
- **Out of scope:** scratch technique, BMS gauges and lamps, LN/CN/HCN modes, and beatoraja setup.
