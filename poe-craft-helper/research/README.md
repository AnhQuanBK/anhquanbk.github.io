# Path of Exile — research notes

Researched 2026-12-15. These notes back the crafting instructions this project produces.

**Target: PoE 1, patch 3.30 Covens of Umbra** (chosen 2026-12-15). Every crafting plan follows the 3.30 rules in [poe1-crafting.md](poe1-crafting.md). The PoE 2 notes are kept for reference only.

| File | What it covers |
|---|---|
| [README.md](README.md) | The game, the two titles, the current leagues, and where to check facts |
| [poe1-crafting.md](poe1-crafting.md) | PoE 1 item and affix rules, every crafting currency and method, 3.30 changes |
| [beastcrafting.md](beastcrafting.md) | PoE 1 beastcraft recipes, 3.30 changes, beast prices, which crafts are worth it |
| [reflecting-mist.md](reflecting-mist.md) | PoE 1 Reflecting Mist: what it does to rare jewellery, scaling, inverted mods, strategy, price |
| [focused-amulet.md](focused-amulet.md) | PoE 1 Focused Amulet (Experimented base): 2 prefix + 1 suffix at double value, +4 gem-level targets, odds, how to get it |
| [recombinators.md](recombinators.md) | PoE 1 Recombinator: how it works, 3.30 mod-count odds, exclusive mods, strategies that still work |
| [influence-orbs.md](influence-orbs.md) | PoE 1 Shaper's/Elder's/Conqueror's Exalted Orbs, Awakener's Orb, Orb of Dominance and Elevated mods: rules, odds, prices, buy-vs-craft |
| [poe2-crafting.md](poe2-crafting.md) | PoE 2 crafting, how it differs from PoE 1, 1.0 changes |
| [data-sources.md](data-sources.md) | Where to get mod weights and prices (Craft of Exile, poedb), the file formats, and rules for using them |

## How sure each fact is

Each section in the crafting files carries one of these marks:

- **[3.30]**: confirmed in GGG's official PoE 1 patch notes (3.30.0 through 3.30.0f Hotfix, read 2026-12-15).
- **[unchanged]**: a PoE 1 system the 3.30 notes don't mention, so it works as it did in 3.29.
- **[1.0]**: read in a third-party source written for PoE 2 1.0.
- **[community 3.30]**: measured by players during 3.30 (guides or Reddit data), not confirmed by GGG.
- **[wiki 3.29]**: read on PoE Wiki in a version last edited during 3.29, with no 3.30 change found.
- **[poedb]**: read on poedb.tw, which shows current game data, but not confirmed in the 3.30 patch notes.
- **[old guide]**: read in a guide last updated before the current patch (mostly 3.24, March 2024). Probably still true, but check.
- **[known]**: long-standing game rules from general knowledge, not re-read this time. Check numbers before building a craft on them.
- **[unverified]**: sources disagreed, or none covered it.

The PoE 1 notes were checked against GGG's official 3.30 patch notes and all hotfixes up to 3.30.0f. The PoE 2 notes still rely on third-party summaries. Data credits are in [../CREDITS.md](../CREDITS.md).

## The game

Path of Exile is a free-to-play action RPG by Grinding Gear Games (GGG), New Zealand. There are two separate games, and each has its own crafting system:

| | Path of Exile (PoE 1) | Path of Exile 2 (PoE 2) |
|---|---|---|
| Released | 2013 | Early Access Dec 2024; full release (1.0) on 2026-12-11 |
| Current league | **3.30 Covens of Umbra**, started 2026-11-13 | **Conquerors of Wraeclast** (1.0), started 2026-12-11 |
| League end | Not announced. Third-party estimates say mid to late March 2027 | Not announced |
| Crafting | Deep and many-layered: bench, essences, fossils, Harvest, Eldritch, influence, recombinators, meta-crafts | Simpler and more random. No PoE 1-style bench, no Scouring or Alteration. One-mod-at-a-time currency plus Omens, Essences, Desecration and fracturing |

### Leagues

Every 3–4 months each game starts a new **league**: a fresh economy where everyone starts at level 1, plus a temporary mechanic. Popular mechanics are later added to the core game. Characters from an ended league move to **Standard**. Crafting rules can change with every league, so every craft plan should say which patch it was written for.

Variants: Softcore, Hardcore (death sends the character to Standard), and Solo Self-Found (SSF, no trading). SSF changes crafting advice a lot: no buying bases or currency, so the plan must use what drops.

### Words used in crafting

- **Base type**: the item before mods (e.g. Stygian Vise, Hubris Circlet). It sets the implicit, defences and which mods can roll.
- **Item level (ilvl)**: set by the level of the area where it dropped. It decides which mod tiers can roll.
- **Rarity**: Normal (white, no mods), Magic (blue, up to 1 prefix + 1 suffix), Rare (yellow, up to 3 prefixes + 3 suffixes), Unique (fixed mods).
- **Prefix / suffix**: the two kinds of explicit mod. Each side has its own limit.
- **Implicit**: the mod above the line, from the base (or from corruption, Eldritch currency, synthesis).
- **Tier (T1, T2…)**: the value range of a mod. T1 is best. Hold Alt in game to see tiers.
- **Weight**: how likely a mod is to roll compared with others. Rare, high-value mods have low weights.
- **Mod group**: an item can have only one mod from each group. A bench-crafted mod can "block" a group.
- **Tags**: labels on mods (fire, life, attack, caster…). Fossils, Harvest and Essences work through tags.
- **Deterministic crafting**: steps whose result is guaranteed or nearly so, as opposed to spamming currency and hoping.
- **Brick**: to ruin an item (usually by corruption).

### Tools the crafting community uses

- **Craft of Exile** (craftofexile.com): crafting simulator with mod weights per base and ilvl, and odds per method. The main tool for working out odds. Covers PoE 1 and PoE 2.
- **poedb.tw**: full data dump of mods, tiers, weights and ilvl per base.
- **PoE Wiki** (poewiki.net): mechanics reference. Blocked automated fetches during this research.
- **poe.ninja**: market prices, to cost a craft.
- **Path of Building** (PoB): build planner, to decide which mods are worth the most.
- **Official trade site**: buy bases and finished items; compare the cost of crafting against buying.

## Sources

- [Path of Exile 2 — Wikipedia](https://en.wikipedia.org/wiki/Path_of_Exile_2), [Path of Exile — Wikipedia](https://en.wikipedia.org/wiki/Path_of_Exile)
- [WipeTracker: PoE league dates](https://www.wipetracker.com/path-of-exile), [SeasonDex](https://seasondex.com/poe), [GGSeason: PoE 2 leagues](https://ggseason.com/blog/path-of-exile-2-all-leagues-dates/)
- [Maxroll: 3.30 Covens of Umbra patch notes](https://maxroll.gg/poe/news/3-30-covens-of-umbra-patch-notes) (written before the hotfixes)
- [poe.how: Covens of Umbra guide](https://poe.how/guides/covens-of-umbra) (covers patches up to 3.30.0d)
- [Maxroll: PoE crafting resources](https://maxroll.gg/poe/resources/crafting-resources), [Maxroll: Fossils & Resonators](https://maxroll.gg/poe/crafting/fossils-resonators), [Maxroll: Harvest crafting guide](https://maxroll.gg/poe/crafting/harvest-crafting-guide)
- [Maxroll: PoE 2 crafting overview](https://maxroll.gg/poe2/resources/path-of-exile-2-crafting-overview) (Early Access, June 2026)
- [ExiledBench: PoE 2 1.0 crafting changes](https://www.exiledbench.com/blog/poe2-1-0-crafting-changes)
- [Elyxir: PoE 2 craft limit and Jeweller's Orbs](https://www.elyxir.gg/news/path-of-exile-2/path-of-exile-2-crafting-changes-explained-skill-sockets-jeweler-orbs-and-the-new-craft-limit) (0.5 era)
- Official GGG notes (read 2026-12-15): [3.30.0](https://www.pathofexile.com/forum/view-thread/4013680), [3.30.0b](https://www.pathofexile.com/forum/view-thread/4014963), [0b Hotfix 2](https://www.pathofexile.com/forum/view-thread/4015564), [0b Hotfix 4](https://www.pathofexile.com/forum/view-thread/4016174), [3.30.0c](https://www.pathofexile.com/forum/view-thread/4017172), [3.30.0d](https://www.pathofexile.com/forum/view-thread/4017726), [3.30.0e](https://www.pathofexile.com/forum/view-thread/4021247), [3.30.0f](https://www.pathofexile.com/forum/view-thread/4023682), and the other hotfixes in the [patch notes forum](https://www.pathofexile.com/forum/view-forum/patch-notes)
- [poedb: Gwennen's craft outcomes](https://poedb.tw/us/Gwennen%2C_the_Gambler)
- [poedb: Bestiary Recipe list](https://poedb.tw/us/Bestiary_Recipe) (78 recipes; still shows the old yellow-beast slots)
