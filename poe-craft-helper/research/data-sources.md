# Data sources for mod data, odds and prices

Checked 2026-12-15. Both sites are on **3.30 Covens of Umbra**, and both can be read with a plain HTTP request (no browser, no login).

## Summary

| Need | Use | Why |
|---|---|---|
| Mod weights, tiers, item level, groups, tags (for odds) | **Craft of Exile** `poec_data.json` | One file for all bases, already shaped for odds: weight per tier per base, Fossil tag multipliers, Essence tables |
| Checking a mod, reading the patch, special mod pools | **poedb** item-class pages | Updates fast (3.30.0F), shows every mod source (bench, essence, influence, veiled, eldritch, delve…) on one page |
| Prices | **Craft of Exile** `poec_prices.json` (taken from poe.ninja) | Already has the current league's currency, Fossil and Resonator prices in Chaos |
| Checking odds by hand | Craft of Exile calculator / simulator in the browser | To check my numbers against theirs |

## Craft of Exile (craftofexile.com)

- The home page says current patch **3.30 Covens**, with "data update for patch has been done including jewel veiled modifiers".
- The site recommends its new version at `beta.craftofexile.com`. Its data endpoints weren't checked yet.
- Data files the page loads (`?v=` is a cache-busting version number):

| File | Size | What's in it |
|---|---|---|
| `/json/data/main/poec_data.json` | 8.7 MB | Everything below |
| `/json/data/prices/poec_prices.json` | 5 KB | Current-league prices in Chaos: 102 currencies, 25 Fossils, 4 Resonators. Essences, beasts and Harvest are empty |
| `/json/data/poec_common.json` | 124 KB | Shared lookups |
| `/json/data/lang/poec_lang.us.json` | | English text |
| `/json/data/affinities/…`, `/exdata/…`, `/poec_guides.json` | | Older files (2023–2024 versions) |

- Format: JavaScript, `poecd={...}` (prices: `poecp={...}`). Remove everything up to the first `=` and parse the rest as JSON.
- Main keys in `poec_data.json`:
  - `bitems` (1028 base items) and `bases` (181 base groups); `bgroups` (19 groups such as Body Armours or Jewellery)
  - `modifiers` (4964): each has `modgroup`/`modgroups` (mod group), `affix` (prefix or suffix), `mtypes` (tag ids), and the mod text
  - `tiers[mod_id][base_id]`: list of `{ilvl, weighting, nvalues}`, the weight for each tier on each base. **This is what odds are computed from.**
  - `basemods[base_id]`: which mods can roll on a base
  - `fossils` (21): `more_list` / `less_list` / `block_list` of tag ids, plus multipliers in `mod_data`
  - `essences` (25 types): the mod each Essence gives per item slot
  - `catalysts`, `mgroups`, `mtypes` (38 tags), `maeven`, `aliases`
- Example: price snapshot on 2026-12-15 (Covens softcore): Divine 104.9c, Exalted 2c, Annulment 3.9c, Alteration 0.18c, Fracturing 159.6c, Hinekora's Lock 4426c.

## poedb (poedb.tw/us)

- Home page shows **3.30, versions 3.30.0B–3.30.0F**. That's newer than the research notes, which only cover hotfixes up to 3.30.0D. Its patch pages are the quickest way to see what E and F changed.
- Each item-class page (e.g. `https://poedb.tw/us/Belts`) has a `ModifiersCalc` tab. The full data is built into the HTML as `new ModsView({...})`, which can be parsed as JSON.
  - Mod sources, each a list: `normal`, `master` (bench), `essence`, `delve` (Fossil-only mods), `incursion`, `veiled`, `bestiary`, `elder`/`shaper`/`crusader`/`redeemer`/`hunter`/`warlord`, `synthesis`, `searing`/`eater` (Eldritch), `corrupted`, `scourgeup`/`scourgedown`, `perfect_essence`, `desecrated`, and others
  - Each tier: `Level` (min item level), `DropChance` (weight), `ModGenerationTypeID` (1 = prefix, 2 = suffix), `ModFamilyList` (mod group), `fossil_no` (tags), `spawn_no` (base tags it can spawn on), `str` (text and values)
  - Example, Belts: 141 normal tiers, 89 bench, 106 essence, 15 delve, 16 veiled, 18–26 per influence
- Pages are per item class. Armour is split by attribute (str, dex, int and hybrid bases), so check `spawn_no` against the base's tags to filter.
- Bench craft **costs** weren't in this data. Look for them on poedb's Crafting Bench page.
- Licence: footer says CC BY-NC-SA 3.0. If we keep data from it, give credit and use it non-commercially.

## Beasts

- **Recipes**: poedb `https://poedb.tw/us/Bestiary_Recipe`. Each row is a recipe; the named beasts are links (`/us/<Beast_Name>`), and the filler slots are `<img data-bs-title="Any Rare Creature">`. Those fillers are the old yellow-beast slots, which 3.30 removed, so ignore them.
- **Prices**: poe.ninja `https://poe.ninja/poe1/api/economy/stash/current/item/overview?league=Covens&type=Beast` (51 beasts, `chaosValue` and `divineValue`). The older `/api/data/itemoverview` endpoint returns 404.

## Used by the calculator

`poecraft/` caches everything under `.cache/` (git-ignored):
- `craftofexile/`: `poec_data.json` (mods) and `poec_prices.json`, the fallback prices.
- `poeninja/<league>/`: live prices from `https://poe.ninja/poe1/api/economy/exchange/current/overview?league=<league>&type=<Currency|Fossil|Resonator|Essence>`. Refreshed after 12 hours.
- `poedb/Crafting_Bench.html`: bench options, costs and recipe locations.

Rules taken from Craft of Exile's `packages/package.js`:
- Rare reroll mod count: 4/5/6 with chance 2/3, 1/4, 1/12 (the outer weights of `affNumProbs`).
- Magic reroll: 1 or 2 mods, half the time each.
- Fossils: positive multipliers add up (`poec_cFosMode = "a"`); multipliers below 1 multiply; weight 0 or a block-list tag removes the mod.

Craft of Exile's calculator then uses fixed formulas in the prefix share x (`affNumProbs`). poecraft instead rolls one mod at a time, as the game does, so the two differ when one mod dominates the pool ([calculator-check.md](calculator-check.md)).

Harvest reforge costs come from poedb's Horticrafting page. See the [project README](../README.md).

Price note: on 2026-12-15, Craft of Exile's snapshot had Divine = 105c while poe.ninja had 253.5c. The snapshot can lag far behind; poe.ninja is the default.

## Rules for using them

- **Don't commit their data files to git.** This repo is a GitHub Pages site and probably public, and Craft of Exile states no licence for its data. Download into a local cache folder listed in `.gitignore`, and fetch again when a patch comes out.
- Make few requests: download once per patch (or per day for prices), never once per calculation.
- When the two sites disagree, trust poedb for "what's in the game now" (it updated to the latest hotfix first). Use Craft of Exile's numbers for odds.
- Each craft plan should record the data versions it used (Craft of Exile `?v=` number, poedb patch version).
