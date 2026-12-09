# 02: osu!mania mechanics

Primary sources:
- https://osu.ppy.sh/wiki/en/Game_mode/osu!mania
- https://osu.ppy.sh/wiki/en/Gameplay/Judgement/osu!mania
- https://osu.ppy.sh/wiki/en/Gameplay/Score/ScoreV1/osu!mania
- https://osu.ppy.sh/wiki/en/Gameplay/Game_modifier
- Pattern pages under https://osu.ppy.sh/wiki/en/Beatmap/Pattern/osu!mania/

## Judgements and hit windows

The wiki names the judgements PERFECT / GREAT / GOOD / OK / MEH / MISS. Players usually call them by score value: **MAX (or 300g, rainbow 300)**, **300**, **200**, **100**, **50**, **Miss**.

The windows are ± values around the note, and **OD** is the map's Overall Difficulty (0–10):

| Judgement | Value | Accuracy weight | Max hit error (ms) | At OD 8 | At OD 9 |
|---|---|---|---|---|---|
| PERFECT (MAX) | 320 | 100% | 16 | 16 | 16 |
| GREAT (300) | 300 | 100% | 64 − 3·OD | 40 | 37 |
| GOOD (200) | 200 | 66.67% | 97 − 3·OD | 73 | 70 |
| OK (100) | 100 | 33.33% | 127 − 3·OD | 103 | 100 |
| MEH (50) | 50 | 16.67% | 151 − 3·OD | 127 | 124 |
| MISS | 0 | 0% | 188 − 3·OD | 164 | 161 |

- Converted maps (osu! standard maps auto-converted to mania) use fixed windows instead: GREAT 34, GOOD 67, OK 97, MEH 121, MISS 158 when OD > 4.
- Rate mods (DT/NC/HT) do **not** change the window durations in osu!mania.
- Pressing earlier than the MISS window does nothing. Pressing too early inside it gives a miss. A note you never hit becomes a miss once the OK window has passed.
- **Training implication:** in ScoreV1 accuracy, MAX and 300 both count 100%. Accuracy is therefore lost to 200s and worse, so **±40 ms consistency** matters more than ±16 ms perfection at typical ODs. MAX:300 ratio still matters for score and for ScoreV2/lazer.

### Long notes (hold notes, LN)
> Low priority for this project (rice focus). Kept for reference, because many 7K maps mix in some LNs.

Under standard (ScoreV1) rules, a hold gets **one** judgement, combining head press error and tail release error:
- PERFECT: head ≤ 16×1.2 ms **and** head+tail error ≤ 16×2.4 ms
- GREAT: head ≤ GREAT×1.1 **and** combined ≤ GREAT×2.2
- GOOD / OK: head within that window and combined ≤ 2× that window
- Releasing during the body caps the note at MEH.

Under **ScoreV2** (and lazer's default behaviour is similar, **unverified**), the head and tail are judged as **two separate notes**, and the tail release windows are 1.5× longer. PERFECT also tightens to `22.4 − 0.6·OD` (OD ≤ 5) or `24.9 − 1.1·OD` (OD ≥ 5).

## Score and accuracy (ScoreV1)
- Score is out of 1,000,000: 50% base score from judgements, plus 50% bonus score that depends on a running "bonus" meter. The meter goes up with MAX (+2) and 300 (+1) and down with 200 and worse.
  - `Base  = (1e6 × modMult × 0.5 / notes) × (HitValue / 320)`
  - `Bonus = (1e6 × modMult × 0.5 / notes) × (HitBonusValue × √bonus / 320)`
- This is why **score rewards MAXes** even though accuracy treats MAX and 300 the same.
- Combo does not affect score in mania.
- Grades: SS = 100% accuracy (silver SS with HD/FL); S, A, B, C, D below that.

## Health (HP)
- No passive HP drain in mania. Only judgements move the bar, and HP regenerates slowly while you hold an LN.
- Pressing an empty column does **not** break combo (unlike BMS empty POOR).

## Mods relevant to 7K
| Mod | Effect | Notes |
|---|---|---|
| No Fail (NF) | Can't fail | 0.5× score. Commonly used for practice. |
| Easy (EZ) / Half Time (HT) | Easier / 0.75× rate | 0.5× score |
| Double Time (DT) / Nightcore (NC) | 1.5× rate | Hit windows unchanged in ms. Useful for speed training. |
| Hard Rock (HR) | Harder OD | |
| Fade In (FI) / Hidden (HD) / Flashlight (FL) | Limit the visible area | Like BMS SUDDEN+ / HIDDEN+. Mostly a reading challenge. |
| Mirror (MR) / Random (RD) | Flip or shuffle columns | Useful to break memorisation and train reading, like BMS RANDOM. |
| 1K–9K (xK) | Force key count on converts | Up to 0.66× penalty on converts. No penalty on mania-specific maps. |
| Co-op | Two stages | |

Mod multipliers combine by multiplying. The full table is at https://osu.ppy.sh/wiki/en/Gameplay/Game_modifier/Summary (not read in this pass).

**Practice-tool note:** in stable, rate changes go through DT/HT. In lazer, **Rate Adjust** allows arbitrary rates such as 0.8×, 1.1× or 1.2× **(community knowledge)**. Arbitrary rates are the standard tool for gradual speed training.

## Scroll speed
- Set in-game with Ctrl/Shift + `+`/`-` (or F3/F4). Range 1–40.
- Two modes: **BPM-scaled** (legacy; the same number scrolls faster on high-BPM maps) and **fixed** (turn off "Scale osu!mania scroll speed with BPM"). **Fixed scaling is strongly preferred**, so reading speed stays constant across maps.
- In lazer, the scroll speed display also shows the note on-screen time in ms **(community knowledge)**. That value is the osu! counterpart of the BMS "green number". Matching the two across games makes reading feel the same.

## Difficulty and ranking
- **Star rating (SR)** estimates a map's difficulty. For 7K it is less reliable than for 4K: it under- or over-rates LN-heavy and chord-heavy maps **(community knowledge)**.
- **pp** comes from SR and accuracy. Profiles show separate **4K and 7K variant ranks** for mania **(community knowledge)**.
- **7K dan courses**: community-made course maps that chain several songs. Passing all of them certifies a level, like BMS dan. Names, tiers and pass conditions are **unverified**; see [05-open-questions.md](05-open-questions.md).
