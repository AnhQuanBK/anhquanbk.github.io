# Influence orbs: Shaper/Elder/Conqueror Exalts, Awakener's Orb, Orb of Dominance (PoE 1, patch 3.30 Covens of Umbra)

Researched 2026-12-16. Main sources: poedb item pages and its Influenced item and metamods pages (orb text, drop sources, the 481-entry Elevated modifier list), GGG's 3.30.0 patch notes and hotfixes up to 3.30.0F (read on poedb), Craft of Exile mod weights (through this project's `poecraft` engine), poe.ninja Covens prices, and older guides (Maxroll's double-influence guide, 3.23 era; an exiledbench metacraft guide updated 2026-11-19). The PoE Wiki blocks automated fetches. Its Awakener's Orb (edited 2026-07-31) and Orb of Dominance (edited 2026-08-07) pages were read from copies saved by the user, marked **[wiki 3.29]**. Other wiki pages were read only through search snippets, marked **[wiki snippet]**. Confidence marks follow [README.md](README.md).

Prices are poe.ninja Covens softcore on 2026-12-16, **1 Divine ≈ 249 Chaos**.

**3.30 in one line**: none of these orbs changed. The 3.30 notes touch them only through drop rates (Atlas Drops, Atlas tree rework) and the Fated influenced items fix (§6). **[3.30]**

## 1. The six influence Exalted Orbs

"Shaper-boss" Exalts are the **Shaper's** and **Elder's Exalted Orbs**. They work exactly like the four **Conqueror's Exalted Orbs** (Crusader's, Hunter's, Redeemer's, Warlord's), so this note treats all six together.

- **Text**: "Adds [X] influence and a new [X] modifier to a rare item". Use it on "a high-level rare item with **no influence**". **[poedb]**
- **What you get**: the item gains that influence **and one mod from that influence's pool only**. It can't hit a normal mod. **[poedb]**
- **Can't be used on**: influenced, **fractured** or **synthesised** items, or items with **Eldritch implicits**. Rare equipment only: no jewels or flasks (they have no influence pools). **[poedb]** (Influenced item page) and **[wiki snippet]**
- **One per item**: the item now has an influence, so no influence Exalt (of any kind) works on it again. To get a second influence you need an Awakener's Orb (§2). **[poedb]**
- **Like an Exalted Orb**: it adds one mod, needs a free slot on the side it rolls, and never removes a mod. It respects Cannot Roll Attack/Caster meta-crafts. **[poedb]** (metamods page)
- **Item level matters**: influenced mods have their own level thresholds (most from ilvl 68, the best tiers 75–85). Use ilvl 86 bases. **[poedb]** (from the Elevated list, which shows each mod's level)
- **Drops** **[poedb]**:

  | Orb | Dropped by |
  |---|---|
  | Shaper's Exalted Orb | The Shaper **[wiki snippet]**. Whether Uber Shaper drops it: **[unverified]** |
  | Elder's Exalted Orb | The Elder and Uber Elder **[wiki snippet]** |
  | Crusader's Exalted Orb | Baran, the Crusader |
  | Hunter's Exalted Orb | Al-Hezmin, the Hunter |
  | Redeemer's Exalted Orb | Veritania, the Redeemer |
  | Warlord's Exalted Orb | Drox, the Warlord |

  Shaper's and Elder's Exalted Orbs were added in **3.26.0**. **[poedb]** (3.26.0 patch notes)

  ★ **[3.30]** Map "Item Quantity" became **Atlas Drops**, which also raises the chance of extra drops from specific monsters, "such as the chance to drop a Conqueror's Exalted Orb from a Conqueror Boss".

### Odds: the pools are small, so one Exalt is a big roll

Odds = the wanted mod's weight ÷ the total weight of that influence's mods that fit the item (open prefix/suffix, item level, item class). Craft of Exile weights, ilvl 86, both sides open:

| Base | Influence | Mods in the pool | Wanted mod | Chance per Exalt | Expected cost |
|---|---|---|---|---|---|
| Sorcerer Gloves | Hunter | 11 (total weight 8,250) | +% Fire DoT Multiplier | 1,000 ÷ 8,250 = **12.1%** | ~8.3 × 52c ≈ **430c (1.7 Div)** |
| Sorcerer Gloves | Shaper | 12 (total weight 15,400) | +% Cold DoT Multiplier | 400 ÷ 15,400 = **2.6%** | ~38 × 29c ≈ **1,120c (4.5 Div)** |
| Vermillion Ring | Elder | 7 (total weight 11,200) | +% Global Crit Multiplier | 2,400 ÷ 11,200 = **21.4%** | ~4.7 × 14c ≈ **65c** |

Each failed try also uses up a **non-influenced rare base**, because the item is now influenced. Add the base cost per try.

- **Block a side** to raise the odds: if the wanted mod is a suffix, fill the prefixes first (or bench-craft a prefix). Only the open side can roll. **[known]**
- **Model**: the engine's `--influence X` adds the influence pool **on top of** the normal pool. That is right for a **regular** Exalt or a Harvest/fossil reroll on an item that already has the influence, but **wrong for an influence Exalt**, which only rolls influenced mods. For an influence Exalt, use `mods <base> --influence X` and divide the wanted mod's weight by the total weight of the `[X]` lines yourself (as in the table above).

### Cheaper way to add more influenced mods: beastcraft

Once the item has the influence, regular **Exalted Orbs**, Harvest reforges and fossils can roll its influenced mods too (mixed with the normal pool; this is what the engine's `--influence` models). Cheapest for one influenced mod: **Craicic Maw + the influence's partner beast** (~3c in all) adds a mod from that influence's pool. It's far cheaper than a fresh Exalt and keeps the item. See [beastcrafting.md](beastcrafting.md). **[known]**

So the usual route is:
1. One influence Exalt on a good non-influenced rare, to give it the influence.
2. Annul or block, then **beastcraft** until the wanted influenced mod hits.

## 2. Awakener's Orb

- **Text**: "Destroys an item, applying its influence to another of the same item class. The second item is reforged as a rare item with both influence types and new modifiers." **[poedb]**
- **Use**: right-click the orb, click the **donor** (destroyed), then the **target** (kept). Same item class, **different** influences. **[poedb]**
- **The target keeps**: base type, item level, sockets, links, **quality and enchantments**. **[wiki 3.29]** Implicits stay (they come from the base). **[known]**
- **Kept mods keep their tier**, but the value can reroll within that tier. **[wiki 3.29]**
- **Mods**: **one influenced ("signature") mod from each item is guaranteed** on the result. Everything else is new random mods. **[poedb]**
  - If an item has **two or more** influenced mods, **one is picked at random**. So each item should have **exactly one** influenced mod: the one you want. **[poedb]**
  - If the two kept mods are in the **same mod group**, one is thrown away at random. Since 3.10, curse-on-hit ring mods are one group, and so are all "Physical Damage taken as Fire/Cold/Lightning/Chaos" mods: you can't merge two of either. Since 3.19 a mod can be in several groups, so more pairs clash than the names suggest. Check the groups on poedb before you start. **[wiki 3.29]**
  - Elevated mods (§3) count as influenced mods and **can be moved** with an Awakener's Orb. **[poedb]**
- **Restrictions**: each item has **exactly one** influence, and they differ. Neither can be **corrupted**. **[wiki 3.29]** Mirrored, fractured and synthesised items and items with Eldritch implicits can't be influenced at all, so they can't take part either. **[poedb]** (Influenced item page) / **[wiki snippet]**
- **Locks don't help**: it ignores Prefixes/Suffixes Cannot Be Changed (since 3.9.1b). **[wiki 3.29]**
- **Undo**: an Imprint can roll back the **target**, not the destroyed donor. **[wiki 3.29]** The beastcraft Imprint only works on magic items (see [beastcrafting.md](beastcrafting.md)), so for a rare target this means a real Imprint.
- **Preview with Hinekora's Lock** **[wiki 3.29]**: the result is partly fixed in advance.
  - The mod kept from the **target** never changes, whatever donor you use.
  - The random new mods depend on how many influenced prefixes and suffixes the donor has. A different donor with the same counts gives almost the same result (a donor-pool mod switches to the matching mod of the new influence, e.g. Crusader Intelligence → Warlord Strength).
  - So a Lock (~220+ Div) lets you see the result and swap donors before you commit. Only worth it on very expensive items.
- **Drops** from **Sirus, Awakener of Worlds** only. Not in Ruthless. **[poedb]** / **[wiki 3.29]**
- **History**: added 3.9.0. **[wiki 3.29]**

### Standard two-influence craft

1. **Item A**: influence Exalt (or a bought single-influence item) with **one** wanted influenced mod and no other influenced mod.
2. **Item B**: the same, with a **different** influence and a wanted mod from a **different** mod group.
3. **Awakener's Orb**: A into B. The result has both mods plus 4 random mods.
4. **Finish**: the other mods are random, so expect to fix them: annul (with locks), Harvest/Eldritch-free methods, or the bench. Plan the finish before spending 2.8 Div.

## 3. Orb of Dominance (formerly Maven's Orb)

- **Text** **[poedb]**:
  - "Removes one Influenced Modifier from an item with at least two Influenced Modifiers and upgrades another Influenced Modifier."
  - Upgrading a **top-tier** mod turns it into an **Elevated** mod. Using it on an Elevated mod **rerolls its values**.
  - **Only on Body Armours, Boots, Gloves and Helmets.** Not on jewellery, weapons, shields or quivers.
- **Random on both counts**: it doesn't care which influence a mod is from. It picks any eligible influenced mod to upgrade and any other to remove. **[wiki 3.29]**
- **Upgrade goes one tier**: T3 → T2, T2 → T1, T1 → Elevated. There is **no item-level requirement** for the new tier. **[poedb]**
- **Mods that "can't be changed" are ignored**: legacy mods, and mods on a side protected by "Prefixes/Suffixes Cannot Be Changed". **[poedb]** The metamods page confirms locked mods are neither removed nor upgraded. Cannot Roll Attack/Caster do nothing here.
- **Influence stays**: the item keeps its influence even if every influenced mod is gone (influence also survives Scouring). Works on single-influence items. **[poedb]**
- **Magic and rare items** both work, as long as they have 2+ influenced mods. A magic item can have exactly two (one prefix, one suffix). **[wiki 3.29]**
- **Not Eldritch mods**: Searing Exarch / Eater of Worlds implicits are untouched; they need an Orb of Conflict. **[wiki 3.29]**
- **Drops** from **Sirus, the Shaper, the Elder and Uber Elder**. **[poedb]** The wiki marks the Elder drop as unconfirmed. Not in Ruthless. **[wiki 3.29]**
- **History**: added 3.13.0 as Maven's Orb; renamed in 3.17.0, when it stopped dropping from the Maven. **[wiki 3.29]**

### What Elevated mods look like

Elevated mods are **hybrid**: the top tier's stat, rolled higher, plus a second line. poedb lists 481. Examples **[poedb]** (poedb doesn't say which slot each one rolls on):

| Influence | Mod (T1 → Elevated) | Extra line on the Elevated version |
|---|---|---|
| Shaper | +1 to Level of Socketed Skill Gems | +(5–10)% Quality of Socketed Skill Gems |
| Elder | +1 to Level of Socketed Support Gems | +(5–10)% Quality of Socketed Support Gems |
| Elder | (9–12)% increased Strength | +1 to Level of Socketed Strength Gems |
| Elder | (9–12)% increased maximum Life → (13–15)% | (none) |
| Elder (Fire), Shaper (Cold, Lightning), Hunter (Chaos) | (13–15)% of Physical Damage taken as that element → (16–18)% | (7–10)% of that damage Recouped as Life; Hunter's gives +1% max Chaos Res instead |
| Crusader | +2% max Cold or Lightning Resistance | +3% |
| Warlord | +1 Maximum Power / Frenzy Charges | 10% chance to gain charges up to the maximum |
| Redeemer | (21–25)% Non-Curse Aura effect → (26–30)% | (none) |
| Crusader | +(4.2–5) maximum Fortification | +500 Armour while Fortified |
| Shaper/Elder/Redeemer | (7–10)% chance for a Power/Frenzy Charge on Kill → (11–15)% | 50% increased charge duration |

Mods often targeted, by slot (from the Conqueror poedb pages; how popular each is in 3.30 is **[unverified]**, no 3.30 trade data read):

| Slot | Targets |
|---|---|
| Helmet | Nearby enemies −% Fire/Cold/Lightning/Chaos Resistance (T1 −9% at ilvl 85, Elevated −12%); Elder nearby enemies take increased Physical damage; Shaper increased Elemental damage; Warlord +1 max Power Charge; Hunter Conflux |
| Gloves | Warlord +1 max Frenzy Charge; Hunter DoT multipliers; Shaper/Elder attack or cast speed; Crusader +max Cold Res; Crusader phys converted to an element |
| Boots | Hunter Tailwind; Redeemer Elusive; Redeemer Onslaught on kill; Warlord +1 max Endurance Charge; Crusader +max Fire Res; +2 socketed (element) gems |
| Body armour | Warlord +all Elemental Res and +1% all max Res; Hunter "You can apply an additional Curse"; Redeemer non-curse aura effect; +1 socketed Skill/Support Gems; Hunter +% max Life |

### Odds and how to control them

With **n** eligible influenced mods, the one you want is upgraded with chance **1 ÷ n**, and each other one is removed with chance **1 ÷ (n − 1)** after that. **[poedb]** (follows from "random")

- **Two mods, 50/50**: keep exactly two eligible influenced mods: the target and one **fodder** mod you don't mind losing. 50% the target is upgraded (good), 50% it is removed (bad: the item loses its best mod).
- **Getting T1 → Elevated needs the target at T1 first.** Each Orb is one tier at most. A T3 mod needs three successes in a row.
- **Refill the fodder** after each success with the Craicic Maw beastcraft (~3c), so each try costs one Orb (~4.3 Div) plus ~3c.
- **Protect other good mods with locks**: Prefixes or Suffixes Cannot Be Changed takes the locked side out of play, so you can leave exactly 2 eligible influenced mods. The lock can't protect the target itself (locked mods aren't upgraded either). ★ **[3.30]** The new partial locks (1 mod: 1 Div, 2 mods: 2 Div) lock mods **chosen at random** when the side has more mods than the lock covers, per one 3.30 guide. Use them only on a side with 1–2 mods. **[community 3.30]**
- **Imprint method** (Maxroll, 3.23 era; still mentioned by 3.30 guides): a **magic** item with one influenced prefix (the target) and one influenced suffix (fodder, or the other way round). **Craicic Croaker Imprint** (~400c) → Orb of Dominance → if the wrong mod was upgraded, restore the Imprint and try again → on success, Regal and finish. Each miss costs one Orb, not the item. Get the magic base by Alteration-spamming a magic **influenced** base until both affixes are influenced. **[old guide]** The wiki confirms magic items work. **[wiki 3.29]**
- **Then two influences**: an Elevated mod moves with an Awakener's Orb like any influenced mod. **[poedb]**

## 4. Prices

poe.ninja Covens softcore, 2026-12-16 (1 Div = 249.1c). poedb's market snapshot from the same day in brackets.

| Orb | Chaos | Divine | Volume note |
|---|---|---|---|
| Orb of Dominance | **1,070c** | **4.30** | (poedb 4.09 Div) |
| Awakener's Orb | **703c** | **2.82** | (poedb 2.87 Div) |
| Warlord's Exalted Orb | 63.4c | 0.25 | |
| Hunter's Exalted Orb | 52.2c | 0.21 | |
| Shaper's Exalted Orb | 29.1c | 0.12 | (poedb 27.9c) |
| Crusader's Exalted Orb | 28.4c | 0.11 | (poedb 31c) |
| Redeemer's Exalted Orb | 19.7c | 0.08 | Thin market (lowest volume of the six) |
| Elder's Exalted Orb | 13.6c | 0.05 | Thin market |
| Craicic Maw (beast) | ~2c | | From [beastcrafting.md](beastcrafting.md) |

The methods card's old "Conqueror Exalts 20–62c" range still holds.

## 5. Buy or craft?

You play trade, so check trade before crafting:

- **Single influenced mod on a good rare**: usually **craft**. One influence Exalt is 14–63c, and the beastcraft follow-up is ~3c a try. Only the thinnest pools (≈2–3% per Exalt, e.g. Shaper DoT multi on gloves) cost more than a few Divines.
- **Two influences**: the Awakener alone is **~2.8 Div**, plus two prepared items, plus fixing the random rest. If a finished item with both mods and usable rest costs **under ~5 Div** on trade, **buy it**.
- **Elevated mods**: at **~4.3 Div per Orb** and 50% per try at best, one Elevated upgrade from T1 takes **2 Orbs on average (~8.6 Div)**. Without an Imprint, each miss also loses the T1 mod. With the magic-item Imprint method, add ~1.6 Div per Imprint (one per try), so **~11–12 Div** on average, before the Regal and the rest of the craft. Elevated gear on trade is often cheaper than that unless you also need the rest of the item to be perfect. **Always check trade first.**

## 6. Patch notes and 3.30 changes **[3.30]**

- **No direct change** to any of these orbs, Sirus, the Shaper or the Elder in 3.30.0–3.30.0F.
- **Atlas Drops** replace map Item Quantity, and also raise extra drops from specific monsters, including Conqueror's Exalted Orbs from Conquerors.
- **Atlas tree reworked**; Uber Elder now gives 4 Atlas points (was 1).
- **Altar of Corruption** can no longer make a "Corrupted influenced item". That outcome now destroys the item.
- **Shaper, Elder and Conqueror Fragments** no longer add Item Quantity to maps and are no longer used up with a map.
- (0F) **Fated influenced items** now really guarantee an influenced mod. "Fated" items are unidentified rares from unique bosses empowered by a Fate (the league mechanic). On identification they get a higher-tier mod from a chosen tag (or that tag is blocked). When the boss drops influenced items (e.g. a Fate-empowered Guardian dropping Shaper items), the Fated drops are influenced. That makes them a possible source of influenced bases with a good influenced mod. **[wiki snippet]**
- **Vial of Dominance / Vial of Awakening** (Temple of Atzoatl vials, unrelated to these orbs) no longer drop.

## 7. Not known yet

- Whether Uber Shaper drops the Shaper's Exalted Orb, and the drop rates of all these orbs.
- Whether the Elder really drops the Orb of Dominance (the wiki marks it unconfirmed).
- Whether 3.30 changed anything not in the patch notes. Both wiki pages are from 3.29.
- Whether 3.30 partial locks pick mods at random (one source).
- Which Elevated mods sell best in 3.30. Check trade before crafting.

## Sources

- poedb: [Awakener's Orb](https://poedb.tw/us/Awakeners_Orb), [Orb of Dominance](https://poedb.tw/us/Orb_of_Dominance) (with the Elevated modifier list), [Shaper's Exalted Orb](https://poedb.tw/us/Shapers_Exalted_Orb), [Elder's Exalted Orb](https://poedb.tw/us/Elders_Exalted_Orb), [Crusader's](https://poedb.tw/us/Crusaders_Exalted_Orb), [Hunter's](https://poedb.tw/us/Hunters_Exalted_Orb), [Redeemer's](https://poedb.tw/us/Redeemers_Exalted_Orb), [Warlord's](https://poedb.tw/us/Warlords_Exalted_Orb) Exalted Orb (read 2026-12-16)
- GGG patch notes on poedb: [3.30.0](https://poedb.tw/us/Version_3.30.0) through [3.30.0F](https://poedb.tw/us/Version_3.30.0F)
- Mod weights: Craft of Exile `poec_data.json` via `python3 -m poecraft mods <base> --influence <X>`
- poedb: [Influenced item](https://poedb.tw/us/Influenced_item), [metamods](https://poedb.tw/us/metamods), [3.26.0 patch notes](https://poedb.tw/us/Version_3.26.0)
- PoE Wiki: [Awakener's Orb](https://www.poewiki.net/wiki/Awakener%27s_Orb) (edited 2026-07-31) and [Orb of Dominance](https://www.poewiki.net/wiki/Orb_of_Dominance) (edited 2026-08-07), read from copies saved by the user on 2026-12-16
- PoE Wiki search snippets: [Shaper's Exalted Orb](https://www.poewiki.net/wiki/Shaper's_Exalted_Orb), [Elder's Exalted Orb](https://www.poewiki.net/wiki/Elder's_Exalted_Orb), [Fate](https://www.poewiki.net/wiki/Fate)
- [Maxroll: double-influence crafting](https://maxroll.gg/poe/crafting/double-influence-crafting) (3.23 era)
- [exiledbench: metacrafting locks](https://www.exiledbench.com/blog/metacrafting-locking-prefixes-suffixes) (updated 2026-11-19)
- poe.ninja Covens currency, cached in `.cache/poeninja/Covens/Currency.json`
