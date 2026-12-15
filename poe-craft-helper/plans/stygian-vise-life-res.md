# Craft plan: Stygian Vise with life and triple elemental resistance

| | |
|---|---|
| Written for | PoE 1 patch 3.30 (Covens of Umbra), 2026-12-15 |
| Prices | poe.ninja, Covens, 2026-12-15 (1 Divine = 253.5 Chaos) |
| Play mode | Trade |
| Status | Draft. Numbers checked; not yet crafted in game. |

## Goal

A solid league belt: 100+ life and all three elemental resistances, about 107% resistance or more in total. It keeps the Stygian Vise's abyss socket.

| Side | Mod | Minimum | Tier | Must have? |
|---|---|---|---|---|
| Prefix | + to maximum Life | 100 | T3 or better (T3 100–114, T2 115–129, T1 130–144) | Must |
| Suffix | + to Cold Resistance | 42 | T2, from the Essence | Must |
| Suffix | + to Fire **or** Lightning Resistance | 36 | T3 or better | Must |
| Suffix | the other of Fire / Lightning | 29 | bench craft 29–35 | Must |
| Prefix | Energy Shield, Mana or Armour | T4 or better | — | Nice to have |

**Buy instead?** Check trade for a Stygian Vise with 100+ life and 3 resistances totalling ~107%+. If it costs less than about 2 Divine, buy it. The craft averages ~2 Divine and can run to ~4.7.

## Base

| | |
|---|---|
| Base item | Stygian Vise (abyss socket implicit) |
| Item level | **84 or higher.** At 84 the T1 resistances join the pool. Lower costs more: 2.2 Div on average at 84, 2.8 at 75, 4.8 at 68. ilvl 60 is the bare minimum for T3 resistances. |
| Influence / fractured | None |
| Where to get it | Any normal or rare Stygian Vise; it doesn't matter what it already rolled |
| Price | Not on poe.ninja; usually a few Chaos on trade |

## Summary

| | Average | Budget for 90% |
|---|---|---|
| Total cost | ~2.0 Divine (~520 Chaos) | ~4.7 Divine (~1,190 Chaos) |
| Shrieking Essences of Hatred | ~236 | ~544 |

Most of the cost is step 1. Steps 2 and 3 cost a few Chaos.

## Steps

### Step 1: Shrieking Essence of Hatred until life + a second resistance + room for the third

- **Do**: use Shrieking Essence of Hatred on the belt, normal or rare. Each use gives a cold resistance of 42–45% (T2) and rerolls everything else. Shrieking and Deafening Essences can reforge a rare directly, so no Scouring is needed between tries (poedb: "Upgrades a normal item to rare or reforges a rare item").
- **Stop when** either is true:
  - (a) life 100+ **and** fire or lightning resistance 36%+ **and** only 2 suffixes on the belt (one suffix slot empty), or
  - (b) life 100+ **and** both fire and lightning resistance 36%+ (all three resistances rolled; skip step 2).
- **Chance per try**: (a) 0.386% + (b) 0.037% = **0.42%** → average **236** tries; 50% done by 164; 90% done by 544.
- **Cost per try**: 2.17 Chaos (one Shrieking Essence of Hatred) → average ~2.0 Divine, 90% budget ~4.7 Divine.
- **Commands**:
  - `python3 -m poecraft odds "Stygian Vise" --ilvl 84 --method essence --essence Hatred --essence-level shrieking --want "maximum Life@T3" --want "Fire Resistance@T3|Lightning Resistance@T3" --open-suffix 1`
  - `python3 -m poecraft odds "Stygian Vise" --ilvl 84 --method essence --essence Hatred --essence-level shrieking --want "maximum Life@T3" --want "Fire Resistance@T3" --want "Lightning Resistance@T3"`
- **If it fails**: use the next Essence. Nothing is lost except the Essence.
- **Traps**:
  - A belt with life + cold + fire + a useless third suffix is **not** a success: the bench can't add a fourth suffix. Keep going.
  - Count suffixes carefully. Many belt suffixes look harmless (Stun Threshold, Flask Charges); each one fills a slot.
  - If T2 life (115+) shows up but the resistances miss, don't keep it: the resistances are the hard part.

### Step 2: bench craft the missing resistance (case (a) only)

- **Do**: at the crafting bench, add "+(29–35)% to Fire Resistance" or "...Lightning Resistance", whichever is missing. Cost: 3 Chaos. Recipe found in Doedre's Cesspool (`python3 -m poecraft bench "Resistance" --class Belt`).
- **Chance**: certain.
- **If it fails**: can't fail. To change it later, "Remove Crafted Mods" costs 1 Orb of Scouring.
- **Traps**: the bench allows one crafted mod. The "Can have up to 3 Crafted Modifiers" option costs 2 Divine: not worth it on this belt.

### Step 3 (optional): Exalted Orb for an extra prefix

- **Do**: if the belt has 1 or 2 prefixes, use an Exalted Orb. The suffixes are full after step 2, so the new mod must be a prefix.
- **Chance per try**: 28.9% to add Energy Shield, Mana or Armour at T4 or better (with life as the only prefix). A miss still adds a prefix, usually harmless (Flask recovery and similar).
- **Cost per try**: 1.32 Chaos.
- **Command**: `python3 -m poecraft odds "Stygian Vise" --method exalt --keep "maximum Life@T3" --keep "Cold Resistance@T2" --keep "Fire Resistance@T3" --keep "Lightning Resistance@T8" --want "maximum Energy Shield@T4|maximum Mana@T4|Armour@T4"`
- **Traps**: do step 2 **before** step 3. An Exalt while a suffix slot is still open can put a useless mod there and ruin the belt for the bench craft.

## Other ways to do step 1

Same goal (life T3+ and 2 of 3 resistances T3+ with a suffix slot free), ilvl 86, same prices:

| Method | Chance per try | Cost per try | Average | 90% budget |
|---|---|---|---|---|
| **Shrieking Essence of Hatred** | 0.38% | 2.2c | **2.3 Div** | 5.2 Div |
| Shrieking Essence of Anger | 0.37% | 2.9c | 3.1 Div | 7.1 Div |
| Alchemy + Scouring | 0.068% | 0.8c | 4.7 Div | 10.8 Div |
| Harvest reforge Cold (50 Vivid) | 0.149% | 1.9c | 5.0 Div | 11.6 Div |
| Chaos Orb | 0.068% | 1.0c | 5.8 Div | 13.4 Div |
| Deafening Essence of Anger | 0.37% | 10.3c | 11.1 Div | 25.5 Div |
| Harvest reforge Life (75 Wild) | 0.099% | 3.2c | 12.7 Div | 29.2 Div |
| Prismatic Fossil | 0.175% | 11.1c | 24.9 Div | 57.3 Div |

Why the Essence wins: it gives one resistance for free, so only one more needs to roll. The Shrieking tier (42–45) is already better than the T3 target, and Shrieking Essences of Hatred are cheap this league. The ranking depends on prices; rerun the commands if Essence prices move.

Asking for T2 on everything (life 115+, resistances 42+) makes every method 4–10 times more expensive: Alchemy + Scouring ~19 Div, Chaos ~24 Div. That is rarely worth it for a belt.

## Risks

- **Bad luck**: 1 run in 10 needs more than 544 Essences (~4.7 Div). Stop-loss: if you pass ~600 Essences, compare with the trade price before going on. Past tries don't make the next one more likely.
- **Prices move**: Shrieking Essence of Hatred has a thin market. If it rises above ~3 Chaos, Shrieking Essence of Anger or Alchemy + Scouring may become cheaper.
- **Supply**: 236 Essences on average is a lot to buy. Buy in bulk (Currency Exchange) rather than one by one.

## What is not modelled

- The Abyss socket and jewel are ignored. They don't affect the mod odds.
- The optional prefix in step 3 isn't priced into the totals. It costs a few Chaos.
- Odds assume the game's standard rare mod count (4/5/6 mods at 8:3:1, the weights Craft of Exile uses).

## Sources

- Mod weights: Craft of Exile data via poecraft. Belt totals match poedb (51,550 prefix / 67,000 suffix). Chaos odds match Craft of Exile's calculator; see [research/calculator-check.md](../research/calculator-check.md).
- Essence behaviour: poedb item pages.
- Bench cost: poedb Crafting Bench.
- Prices: poe.ninja, Covens, 2026-12-15.
