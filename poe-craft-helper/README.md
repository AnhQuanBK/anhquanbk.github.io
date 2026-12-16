# PoE craft helper

Crafting instructions for **Path of Exile 1, patch 3.30 (Covens of Umbra), trade league**, backed by real mod weights and current prices. Plans assume currency and bases can be bought, and compare the craft cost with buying the finished item.

- [methods/](methods/README.md): library of craft methods (when to use, steps, odds, traps), and [which fit each item type](methods/by-item-type.md).
- [plans/](plans/): craft plans in a standard format ([TEMPLATE.md](plans/TEMPLATE.md)). Examples: [Stygian Vise, life + triple resistance](plans/stygian-vise-life-res.md), [Twilight Regalia, double ES + Mana Reservation Efficiency](plans/twilight-regalia-es-reservation.md).
- [research/](research/README.md): game and crafting notes (checked against GGG's official 3.30 patch notes), where the data comes from, and the [calculator check against Craft of Exile](research/calculator-check.md).
- `poecraft/`: odds and cost calculator (Python 3.10+, standard library only).
- [CREDITS.md](CREDITS.md): data sources and licences.

## Plan

| Phase | What | Status |
|---|---|---|
| 1 | Confirm the 3.30 rules against the official patch notes | Done ([research/poe1-crafting.md](research/poe1-crafting.md)) |
| 2 | Mod data (weights, tiers, item level, groups, tags) | Done: Craft of Exile data, checked against poedb |
| 3 | Prices | Done: live poe.ninja prices (currency, Essences, Fossils, Resonators, Lifeforce), bench costs from poedb |
| 4 | Odds calculator | Done (this README), checked against Craft of Exile |
| 5 | Library of craft methods and a standard plan format | Done: [methods/](methods/README.md), [plans/](plans/) |

## Calculator

### Setup

```bash
python3 -m poecraft fetch
```

This downloads three things into `.cache/`, which git ignores, so no data is ever committed:
- Craft of Exile's mod data (~9 MB)
- poedb's crafting bench table
- poe.ninja prices for the current league

Prices refresh on their own when they are more than 12 hours old. If poe.ninja can't be reached, Craft of Exile's price snapshot is used instead, with a warning; it can be far out of date. Run `fetch` again after a patch, or `fetch --prices-only` to refresh prices now.

### Commands

```bash
python3 -m poecraft items "vise"
```
Find base items.

```bash
python3 -m poecraft mods "Stygian Vise" --ilvl 86
```
Every mod that can roll on the base, with its weight, its share of its side, and its best tier at that item level. Add `--influence Hunter`, `--fossil Pristine,Dense` or `--side suffix` to narrow the list.

```bash
python3 -m poecraft price "fossil"
```
Prices in Chaos for the current league.

```bash
python3 -m poecraft bench "Cold Resistance" --class Belt
```
Bench crafts with their cost in currency and in Chaos, and where the recipe is found. Item classes: Belt, Ring, Amulet, Helmet, Gloves, Boots, Body Armour, Shield, Quiver, One Hand Melee, Two Hand Melee, One Hand Ranged, Two Hand Ranged.

```bash
python3 -m poecraft odds "Stygian Vise" --method chaos --want "maximum Life@T1" --want "Fire Resistance@T2"
```
Chance per try, number of tries (average, 50%, 90%), and cost.

### `odds` options

| Option | Meaning |
|---|---|
| `--method` | One of the methods below |
| `--want "TEXT[@Tn]"` | Target mod, at tier *n* or better. Repeat the option; **all** targets must hit |
| `--want "A\|B"` | Either A or B counts (e.g. `"Cold Resistance@T2\|Lightning Resistance@T2"`) |
| `--want "2 of A\|B\|C"` | At least 2 different mods from the list |
| `--open-prefix N`, `--open-suffix N` | Success also needs N empty prefix / suffix slots (for a bench craft or Exalt later) |
| `--keep "TEXT[@Tn]"` | A mod that stays through the method (fractured, or protected by a bench lock). `@Tn` = its exact tier; default is the best tier |
| `--ilvl` | Item level (default 86) |
| `--influence` | Shaper, Elder, Crusader, Hunter, Redeemer, Warlord (repeat or comma-separate) |
| `--fossil` | Up to 4, comma separated (`fossil` method) |
| `--essence`, `--essence-level` | e.g. `--essence Greed --essence-level shrieking` (default deafening) |
| `--tag` | Harvest reforge tag: Life, Fire, Cold, Lightning, Physical, Chaos, Defences, Attack, Caster, Speed, Critical, Minion… |
| `--no-attack`, `--no-caster` | The item has the "Cannot roll Attack/Caster Modifiers" bench craft (adding methods only) |
| `--price "NAME=CHAOS"` | Add or override a price |
| `--cost CHAOS` | Set the cost per try directly |
| `--trials`, `--seed` | Simulation size (default 100,000) and random seed |
| `--league` | Price league, e.g. `"Hardcore Covens"` |

**Mod text**: any part of the mod's text, matched on whole words ("maximum Life", "Cold Resistance"). If several mods match, normal mods win over Fossil-only or influence ones, and single-stat mods win over hybrids. If it's still unclear, the error lists the matches. Use `source:text` (e.g. `crafted:maximum Life`) or `id:1775` to be exact.

### Methods

| Method | What it models | Cost per try |
|---|---|---|
| `chaos` | Reroll a rare: 4/5/6 mods with chance 2/3, 1/4, 1/12 | Chaos Orb |
| `alch` | Same roll from a normal item | Alchemy + Scouring |
| `essence` | Guaranteed Essence mod, rest rerolled | Essence |
| `fossil` | Reroll with Fossil weight changes; Fossil-only mods join the pool | Fossils + Resonator |
| `harvest` | Reforge "including a *tag* modifier": the first new mod is forced to have the tag | Lifeforce or Rancour (poedb costs) |
| `alt` | Reroll a magic item: 1 or 2 mods, half the time each | Alteration |
| `exalt` | Add 1 mod to a rare (**exact**, not simulated) | Exalted Orb |
| `aug` | Add 1 mod to a magic item (exact) | Augmentation |
| `regal` | Magic → rare plus 1 mod (exact) | Regal Orb |

### How the numbers are worked out

The mod data and the 4/5/6 mod-count weights come from Craft of Exile. Unlike Craft of Exile's calculator, which uses fixed formulas, poecraft rolls mods one at a time, as the game does. The two agree for plain rerolls but differ for fossils and "either" targets ([details](research/calculator-check.md)).

- **Picking mods**: mods are picked one at a time. Each pick is weighted by the mod's total weight, among the mods that still fit: the prefix or suffix limit isn't reached, and no chosen mod shares a mod group. The tier is then chosen by tier weight. Only tiers at or below the item level count.
- **Fossils**:
  - Positive multipliers on the same tag **add up**: two ×10 Fossils on one tag give ×20. This is Craft of Exile's default.
  - Multipliers below 1 multiply together.
  - A weight of 0 or a blocked tag removes the mod.
- **Experimented bases**: "±N Prefix/Suffix Modifier(s) allowed" implicits shift the normal limits (1+1 magic, 3+3 rare). Picking stops when no slot is left, so a rare Focused Amulet (2+1) always rolls exactly 3 mods and a magic one none. The output prints a note with the limits. Where a base has more magic slots than 2 (Composite and Ratcheting Rings: 4 on one side), Alteration still rolls 1 or 2 mods; whether the game does the same isn't checked.
- **Rerolls** are simulated. The output gives a 95% range. With the default 100,000 tries the error is small, but add `--trials` for very rare targets (fewer than about 30 hits triggers a warning).
- **Tests** (`python3 -m unittest discover -s tests -v`):
  - Stygian Vise weights match poedb's belt table (prefix total 51,550, suffix total 67,000).
  - The exalt result equals the hand ratio.
  - The Alteration simulation matches a hand calculation.
  - The Chaos and Fossil simulations match an exact walk through every pick order (including the Pristine + Scorched case where Craft of Exile's calculator is off).
  - "Either", "N of" and open-slot targets.
  - Experimented-base limits (Focused/Simplex Amulet, Helical/Composite Rings…) and Focused Amulet rerolls against the exact walk.

### Not modelled yet

- **Jewels**, abyss jewels and cluster jewels (different affix rules).
- **Sanctified, Glyphic and Hollow Fossils**: their special effects are ignored, with a warning.
- **Bench crafts and meta-crafts** as methods. To model them, list the mods they protect with `--keep`, then use `harvest`, `exalt`, etc. Chaos, Essence and Fossil rerolls ignore bench locks in the game, so only use `--keep` with them for **fractured** mods.
- **Multi-step plans**: run each step separately and add up the costs (see [plans/](plans/)).
- **Flasks**: only `alt` and `aug` (flasks can't be rare).
- Eldritch currency, Awakener's Orb, Recombinators, Beasts, Gwennen, Veiled mods, corruption.
- **Memory Strands and Modifier Tier Rating**: these affect drops, not currency.
- **Essences and item level**: the Essence mod's tier is taken as given at any item level.
