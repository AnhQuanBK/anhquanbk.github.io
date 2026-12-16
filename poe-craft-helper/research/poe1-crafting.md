# PoE 1 crafting reference (patch 3.30 Covens of Umbra)

Checked against GGG's official patch notes on 2026-12-15: 3.30.0 and every patch and hotfix up to **3.30.0f Hotfix**. See [README.md](README.md) for what the confidence marks mean and for sources.

★ = changed in 3.30. **[3.30]** = in the official notes. Systems the notes don't mention are marked **[unchanged]**: they were left as they were in 3.29.

## 1. Item and affix rules

**[known]** unless marked.

- **Affix limits**: Magic = 1 prefix + 1 suffix. Rare = 3 prefixes + 3 suffixes. Jewels = 2 + 2. Abyss and cluster jewels have their own rules (look them up on poedb).
- **Mod count when an item becomes rare** (Alchemy, Chaos, Essence, Fossil): 4 mods is most common, then 5, then 6 (usual figures about 8/12, 3/12, 1/12). Jewels roll 3 or 4.
- **Item level** gates tiers. Most top tiers need ilvl 75–86, and ilvl 86 unlocks almost every top tier, including influenced ones. Check the exact item level per mod in the data ([data-sources.md](data-sources.md)).
- **Mod groups**: one mod per group. A cheap bench mod in a group blocks that group, which raises the odds of everything else.
- **Weights and tags**: chance of a mod = its weight ÷ total weight of every mod that can still roll. Fossils and Harvest change weights by tag.
- **Crafted** (bench) mods: one per item, unless the item has multimod.
- **Fractured** mods: locked forever. Not changed by Chaos, Divine, Annulment or corruption.
- **Influenced mods** (Shaper, Elder, the four Conquerors) exist only on items with that influence. ★ **[3.30, 0f]** Fated influenced items now really guarantee an influenced mod.
- **Veiled** mods: unveiled by choosing 1 of 3, which also unlocks bench recipes. ★ **[3.30]** Veiled items no longer drop from non-Betrayal content.

### ★ Item Tiers and Modifier Tier Rating (new item drop system) [3.30]

- From Act 6, Magic and Rare drops can have an **Item Tier from 2 to 5**. A higher tier gives a higher **Modifier Tier Rating** (better mod tiers when identified). It also raises the chance of a higher-level base, quality, sockets and links. Your Item Rarity raises the chance of tiered drops.
- Tier 5 items can drop with **+1 item level**, or as **Fractured Magic** items. That makes Tier 5 drops a cheap source of fractured bases.
- Some bases now drop only from a minimum Item Tier:
  - Stygian Vise needs Tier 5. Steel Ring needs Tier 3+.
  - Also gated: Apothecary's Gloves, Artillery Quiver, Blue Pearl Amulet, Bone Helmet, Cerulean Ring, Crystal Belt, Fingerless Silk Gloves, Fugitive Boots, Gripped Gloves, Iolite Ring, Marble Amulet, Opal Ring, Seaglass Amulet, Spiked Gloves, Two-Toned Boots, Vanguard Belt, Vermillion Ring.
- New in the core drop pool (also tier-gated): Astrolabe Amulet, Cogwork, Composite, Geodesic, Helical, Manifold and Ratcheting Rings, Cord Belt, Focused Amulet, Simplex Amulet, Stygian Vise.
- **Modifier Tier Rating was reworked**:
  - It no longer changes *which type* of mod appears. For example, high rating no longer cuts the chance of % physical damage.
  - Every point now helps a little; there are no more breakpoints.
  - → The old community table of Memory Strand breakpoints (e.g. "10–21 strands = 7 tiers") is **out of date**.
  - Mods per strand count need retesting. The Originator Voidstone no longer adds strands to drops (Originator-influenced maps still drop stranded items).
- Fewer fractured items: many league sources of fractured items were removed (Legion, Ritual, Heist, Blight, Delirium, Delve, Incursion, Expedition remnants, Exceptional Rogue Exiles, Maven invitations). Delve-only mods are less often fractured.
- Incursion Architect mods no longer appear on Magic or Rare items.

## 2. Currency

**[known]** for the basic effect. ★ rows are **[3.30]**.

| Currency | Effect |
|---|---|
| Transmutation | Normal → Magic, 1–2 mods. ★ Buy for 1 Augmentation |
| Augmentation | Adds 1 mod to a Magic item |
| Alteration | Rerolls a Magic item. ★ Bench options that cost Chance now cost the same number of Alterations |
| Regal | Magic → Rare + 1 mod |
| Alchemy | Normal → Rare. ★ More common (Binding removed) |
| Chaos | Rerolls a Rare. ★ Vendor 2 same-name rares → 1 Chaos (quality ignored) |
| Exalted | Adds 1 mod to a Rare. ★ Vendor 3 same-name rares → 1 Exalted |
| Annulment | Removes 1 random mod. ★ Cannot roll Attack/Caster meta-crafts **no longer protect** mods from it |
| Scouring | Removes all mods. ★ Vendor recipe costs 4 Fusing |
| Divine / Blessed | Reroll explicit / implicit values |
| Sacred | Rerolls armour base defences. ★ More common |
| Chance | ★ Much rarer and not sold by vendors, but **far more likely to make a Unique**. Same for the bench option that rerolls a non-Unique's rarity. Vendoring N/M/R/U of one base now gives 1 Chance (was 5) |
| Binding | ★ No longer drops. Existing ones still work. The 2-Binding beast recipe now makes 2 Orbs of Regret |
| Vaal | Corrupt: new implicit / white sockets / reroll into a random rare / nothing. ★ Vendor recipe: 5 Vaal skill gems (was 7 + Sacrifice fragment) |
| Fracturing Orb | Locks 1 random mod on a rare with 4+ mods. ★ Also a Fate jackpot reward |
| Veiled Exalted / Veiled Chaos | ★ Moved to the league tab of the currency stash. ★ (0b HF4) Veiled Chaos works on an item that already has a veiled mod, unless fracturing or a meta-craft protects that mod |
| Hinekora's Lock | Previews the next currency. ★ Mirroring or Imprinting no longer removes the preview. Also a Fate jackpot reward |
| Mirror / Eternal Orb (Imprint) | ★ No longer count as "modifying", so they can't be used on "Can be modified while Corrupted" items |
| Foulborn Exalted / Regal / Augmentation | ★ (0d) In the core drop pool: they add a mutated (Foulborn) mod |
| Originator's Exalted | ★ (0d) **Maps only**: removes a suffix, adds a rare-only map mod |
| Primordial Exalted | ★ (0d) Click to reveal a random Exotic Exalted Orb |

### Influence and Eldritch [unchanged]

- **Influence Exalted Orbs** (Shaper's, Elder's and the four Conqueror ones) add their influence + a mod from that influence's pool only, to a non-influenced rare.
- **Awakener's Orb** destroys item A and moves its influence (one influenced mod) onto item B of the same class. B is rerolled as a rare with both influences.
- **Orb of Dominance** (Maven's Orb), on an item with 2+ influenced mods, removes one at random and upgrades another one tier (T1 becomes an Elevated mod). **Body armour, helmet, gloves and boots only.**
- Full notes, odds and prices: [influence-orbs.md](influence-orbs.md).
- **Eldritch currency** (body, helmet, gloves, boots; not on Shaper, Elder or Conqueror items):
  - Embers (Exarch) and Ichors (Eater) add or reroll implicits. The higher-tier side is **dominant**.
  - Eldritch Chaos, Exalt and Annul touch **prefixes only** (Exarch dominant) or **suffixes only** (Eater dominant).
  - Orb of Conflict upgrades one side and downgrades the other.

## 3. Crafting methods

### Crafting bench [3.30]

- ★ Recipes are **no longer found in Unique Maps**. **All meta-craft recipes are now in Nightmare Maps.**
- ★ New **partial locks**:
  - 1 prefix cannot be changed: 1 Divine. 1 suffix: 1 Divine.
  - 2 prefixes cannot be changed: 2 Divine. 2 suffixes: 2 Divine.
- ★ **Whole-side locks** (Prefixes / Suffixes Cannot Be Changed) now cost:
  - Weapons: 4 Divine + 1 Sacred
  - Armour and quivers: 4 Divine + 4 Blessed
  - Jewellery: 4 Divine + 8 Exalted
- ★ New option: set all sockets white for 1 Scouring (+1 Vaal on corrupted items).
- ★ Fixed: the "reroll 1 or 3 random mods" options now respect meta-crafts and the wand's Cannot roll Caster implicit. (0f) "Remove Crafted Mods" now works on flasks.
- Unchanged meta-crafts: Cannot Roll Attack / Caster (block those tags from being *added*, no longer from Annulment), and multimod (up to 3 crafted mods).
- Bench costs for normal crafts aren't in our data yet (poedb Crafting Bench page).

### Essences [3.30]

- How Essences work is unchanged: a guaranteed mod, then a reroll of the rest.
- ★ Weeping Essences no longer spawn in yellow or red maps; Wailing no longer in red maps. More Essences per monster with higher Atlas Drops. New **Essence of Trickery**. Essence of Desolation and Trickery are on the Currency Exchange.

### Fossils and Resonators [unchanged]

- Tag-weighted rerolls: most Fossils multiply some tags by 10 and block others. Full tables are in Craft of Exile's `fossils` data.
- Fossils and Essences ignore meta-crafts.
- Fossil-only (Delve) mods still exist. ★ They are less often fractured on drops.

### Harvest [3.30]

- ★ The Grove sub-area is gone. **Sacred Flora** spawn inside maps; killing Sacred Fauna drops lifeforce, in bigger stacks than before.
  - The Horticrafting Station unlocks after your first Sacred Flora.
  - (0c) Wisps only reach Normal and Magic monsters unless you take the Bountiful Harvest atlas notable.
  - (0d) Lifeforce now drops at the base of the tree.
- ★ Swap resistance type: 300 lifeforce of **two different colours** (was 500 of one).
- ★ Swap damage type: 300 of two colours + Crystallised Rancour.
- ★ Divination card gamble: 1000 each of Primal, Wild and Vivid.
- ★ Removed: the craft that turns Sacrifice/Mortal fragments into other fragments.
- Unchanged:
  - Reforge by tag (50–150 lifeforce)
  - Reforge more / less likely (200 Wild)
  - Add-and-remove by tag (~15k–20k + 1 Sacred)
  - Harvest reforges still respect Prefixes/Suffixes Cannot Be Changed.

### Recombinators [3.30]

Full notes, odds and strategies: [recombinators.md](recombinators.md).

- ★ The result keeps the **chosen base's item level** (no longer an average).
- ★ When counting prefixes or suffixes for the result, mods that can't exist on the result base are now ignored. With 1–3 total on one side, the average result now has fewer. With 4+ the average is unchanged.
- ★ Not usable on corrupted items, even "Can be modified while Corrupted" ones.
- ★ (0e) Fixed: some bench mods now count as **Exclusive** mods during recombination. An item can keep only a limited number of Exclusive mods, so recombining with bench mods behaves differently from before 0e.

### Gwennen: "Take a Chance" [3.30]

- ★ Item gambling is gone. You hand her a **rare equipment item** and pay **1 Astragali**. She shows **3 pairs** of crafts. You choose a pair and pay its cost in **Broken Circle Artifacts**, and she applies **one of the two at random** (a coin flip).
- ★ (0b) Once you start, she keeps the item until you choose a pair. She refuses if you can't afford any pair. (0b HF2) The item **must have empty sockets**.
- Her possible outcomes (from game data, poedb, 45 in total). Good, bad and neutral are mixed together, which is why you pick pairs:
  - **Mods**: add or remove a random mod; add or remove a prefix or a suffix; add a prefix or suffix 3 or 5 times and keep the best; fill all empty mod slots; remove 1–3 random mods; remove all mods except one; remove the lowest-level mod; remove all mods
  - **Rerolls**: reroll mods; reroll prefixes; reroll suffixes (3 or 6 times, keep the best); reroll keeping one random mod; upgrade 1, 2 or 3 mods by one tier; lower a mod by one tier
  - **Values**: randomise values (or only those not at max); reroll one mod's values; reroll implicit values
  - **Special**: fracture a random mod; apply a Hinekora's Lock; add a random influence; add a Pantheon aspect suffix; corrupt; destroy
  - **Sockets and quality**: socket colour, link and socket-count rerolls (20–100 tries, keep the best); set quality to 20%
- Artifact cost per pair, and how often each outcome is offered: **not known**. The price looks like it changes with the outcomes offered.

### Rog [3.30]

- ★ Reroll-prefixes and reroll-suffixes deals now offer 1, 3 or 5 rerolls, keeping the best (was 3, 6 or 10). Deals with more rerolls appear less often, and **all tier-upgrade deals appear less often**.
- Fixed: "fill all empty mod slots" now respects the wand's Cannot roll Caster implicit.

### Beasts [3.30]

- ★ **Yellow beasts are no longer captured** and are no longer needed in any beastcraft. Existing yellow beasts were deleted.
- ★ Flask-mod beastcrafts now take any red beast. Lures no longer do anything.
- ★ Bestiary no longer spawns at random in maps: use Bestiary Threads or the Atlas passives.
- ★ Imprint no longer counts as modifying, so it keeps a Hinekora's Lock preview.
- There is **no Split recipe** any more: the old Split beast (Fenumal Plagued Arachnid) now does Talisman recipes.
- Full recipe list, beast prices and how to use them: [beastcrafting.md](beastcrafting.md).

### Corruption [3.30]

- ★ **Altar of Corruption** (Temple) and **Lapidary Lens** now corrupt an *already corrupted* equipment item or gem **a second time**, making it **Twice Corrupted** (no further use of these devices).
  - The **Lapidary Lens can destroy the item**.
  - The Altar's old "becomes a corrupted influenced item" outcome now **destroys** the item.
  - If the item already has 2 Vaal implicits, a new corruption implicit **replaces** one of them.
  - Gems are still capped at +1 level and 23% quality from corruption.
- ★ Djinn-Touched Vaal Orbs now make items Twice Corrupted (and still work on Twice Corrupted items).
- Outcome list and odds for the second corruption are **not published**. Older sources said Altar outcomes were equally likely; don't rely on that for 3.30.
- Temple changes:
  - Vials no longer drop, so **Vial uniques are gone**. Those uniques now drop in temples with a Cradle of Creation.
  - Sacrifice/Mortal fragments were removed; Mortal fragments became Royal Visages.

### Other league systems

- **Fates** (the league mechanic) can give jackpot rewards in high-tier maps: extra Divine Orbs, a Mirror Shard, a **Fracturing Orb**, a **Hinekora's Lock**, or amulets with a gem mod. (0d) Single Divine and single Annulment Fate rewards need 2 copies (was 3).
- **Betrayal**: Vorici Research now gives quality skill gems with a Soul Core applied (was a Chance/Scouring crafting spree).
- **Threads** replace Scarabs (no crafting effect).

## 4. Standard craft patterns, adjusted for 3.30

1. **Alt → Aug → Regal**, then the bench. Use a beast Imprint before the Regal. Alterations are now also bench currency.
2. **Essence spam**: unchanged. ★ Low-tier Essences (Weeping, Wailing) no longer spawn in red maps, so the Essences you farm there are Screaming or better.
3. **Fossil spam**: unchanged.
4. **Lock and reroll one side**:
   - ★ Cheaper when only 1–2 mods matter: lock them for 1–2 Divine instead of a whole side (4 Divine + extras).
   - Then Harvest-reforge, Scour or Veiled Exalt the rest.
   - Fossils and Essences still ignore the locks.
5. **Block and Exalt**: unchanged for adding mods. ★ Attack/Caster meta-crafts no longer stop Annulment, so they block what gets added but don't protect anything from being removed.
6. **Annul a bad mod**: protect good mods with partial or full locks (these still work against Annulment), then annul.
7. **Two influences**: Conqueror Exalts + Awakener's Orb (unchanged). ★ Fated influenced items now really guarantee an influenced mod.
8. **Eldritch** (armour): unchanged.
9. **Recombine**: ★ choose the base with the item level you want. Side totals of 1–3 now favour fewer mods. Bench mods count as Exclusive.
10. **Fractured bases**: ★ fewer from league content. Look at Tier 5 Fractured Magic drops and Fracturing Orbs (also a Fate reward).
11. **Finish**: Divine, bench craft, Hinekora's Lock before a risky last orb, then Vaal. ★ For mirror-tier items, a second corruption (Altar or Lens) can add a second implicit, but it can destroy the item.
12. **Gwennen**: ★ a gamble on a rare with empty sockets. Only worth it on items you'd accept losing (outcomes include "destroy", "remove all mods" and "corrupt"). Pick pairs where both sides are acceptable.

## 5. Still not known

- Second-corruption outcomes and odds (Altar of Corruption, Lapidary Lens).
- Gwennen's Broken Circle Artifact costs and how often each outcome is offered.
- How many tiers Memory Strands remove under the new Modifier Tier Rating.
- Exact mod weights per base. These come from Craft of Exile data at calculation time, not from these notes.
