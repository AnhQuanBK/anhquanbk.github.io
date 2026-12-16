# Recombinators (PoE 1, patch 3.30 Covens of Umbra)

Researched 2026-12-16. Main sources:
- GGG's 3.30.0 patch notes and the 3.30.0e bug fix, read on poedb.
- GGG's Covens of Umbra FAQ.
- Two community guides written during 3.30, with odds that players measured.
- Older guides (3.25 and 3.29) for the parts 3.30 didn't change.

The PoE Wiki page and the Reddit data threads block automated fetches, so they weren't read. Confidence marks follow [README.md](README.md). This note adds one: **[community 3.30]**, measured by players during 3.30 but not confirmed by GGG.

## 1. What it is

- A bench that **destroys two items and makes one**. The new item has one of the two bases and a random mix of the two items' mods. **[old guide]**
- **Where**: in Kingsmarch, at Rog's Disenchanting building. It can also be placed in the hideout. **[old guide]** poedb lists it as a hideout item. **[poedb]**
- **Unlocks** (3.25 guide, not rechecked for 3.30): Rog's building ranks unlock it piece by piece. **[old guide]**

  | Rank | Gold | Thaumaturgic Dust | Unlocks |
  |---|---|---|---|
  | 1 | 585 | 500 | Recombination machine |
  | 2 | 5,030 | 1,000 | Armour recombination |
  | 3 | 13,905 | 5,000 | Jewellery recombination |
  | 4 | 21,795 | 50,000 | 25% lower recombination cost |
  | 5 | 25,320 | 100,000 | 5% chance for a mod to gain a tier |
  | 6 | 44,115 | 250,000 | Rarer mods are more likely to be kept |

- **Cost per use**: Gold plus **Thaumaturgic Dust**. The cost goes up with the item levels of the two items, and crafted mods raise the Dust cost. **[old guide]** Exact numbers: **not known**.
- **Inputs**: two **magic or rare** items of the **same item class** (two body armours, two axes, and so on). **[old guide]**
- **Two modes**: **[old guide]** (3.29 guide)
  - **Unpredictable**: always gives an item, and the mods are picked at random. This is the mode the 3.30 notes changed.
  - **Predictable**: you choose the mods to keep, and the game shows a success chance. If it fails, you get nothing and lose both items. The 3.29 guide says success for isolating mods dropped from 40–50% in 3.27 to about 8% in 3.29.

## 2. How Unpredictable recombination works

**[old guide]** for the steps; the ★ points are **[3.30]**.

1. **Pick the base.** Each item has a 50% chance to be the base. The base keeps:
   - its base type and item level (★ 3.30: the result always has the chosen base's item level)
   - influence, implicits, enchants, anoints, quality, sockets and links

   It loses imprints, Crucible trees and similar extras.
2. **Pool the mods.** All prefixes from both items go into one pool and all suffixes into another. The two pools are handled separately with the same rules.
   - ★ **[3.30]** Mods that **can't roll on the chosen base** no longer count toward the pool size. The notes give armour mods on an evasion base as an example.
3. **Roll how many mods the result keeps**, from the pool size (table in §3).
4. **Pick that many mods** from the pool, with the exclusive rule (§4).
   - If removed mods leave fewer than the rolled count, everything left goes onto the result.
5. **Maybe add a mod.** Sometimes a mod from the **recombinator-only** list is added (§6). **[poedb]**
6. **Both input items are destroyed.**

★ **[3.30]** Corrupted items can't be used, even ones with "Can be modified while Corrupted".

## 3. How many mods are kept

The pool is the **total** number of prefixes (or of suffixes) on both items. Each column is how many the result keeps.

### 3.30: pools of 1–3 **[community 3.30]**

About 300 recombines per row (buypoecurrency guide, 2026-11-17, citing Reddit testers). A second 3.30 write-up (note.com, 2026-11-26) gives the same pool-2 numbers.

| Pool | Keep 0 | Keep 1 | Keep 2 | Keep 3 |
|---|---|---|---|---|
| 1 | 53% | 47% | | |
| 2 | 15% | **81%** | **4%** | |
| 3 | 0% | 51% | 43% | **6%** |

### Pools of 4–6, unchanged in 3.30

The 3.30 notes say the average for 4+ is unchanged. **[3.30]** The numbers below come from a 3.29 guide, which credits a player's research. **[old guide]** Maxroll (3.25) gives 31% for keeping 3 from a pool of 4, which agrees.

| Pool | Keep 1 | Keep 2 | Keep 3 |
|---|---|---|---|
| 4 | 10% | 60% | **30%** |
| 5 | | 43% | **57%** |
| 6 | | 30% | **70%** |

### Before 3.30, for comparison **[old guide]**

| Pool | Keep 0 | Keep 1 | Keep 2 | Keep 3 |
|---|---|---|---|---|
| 1 | 41% | 59% | | |
| 2 | | 66.7% | 33.3% | |
| 3 | | 40% | 50% | 10% |

poedb gives 30/50/20 for a pool of 3, so the old sources don't agree there. **[unverified]**

What this means:
- **1+1 is dead.** Two single-mod items now give a 2-mod result only **4%** of the time (was ~33%). That's about 25 recombines for one success, against 3 before. **[community 3.30]**
- **The game now favours big pools.** At 4+ the result usually has 2–3 mods. The trick is getting the pool to 4+ without the extra mods pushing out the ones you want.
- Keeping all 3 wanted mods from a pool of exactly 3 is **6%**.

## 4. Exclusive and non-native mods

### Exclusive mods **[old guide]**

- The result can have **only one exclusive mod**. Once one is picked, every other exclusive mod is removed from **both** pools.
- Exclusive mods include:
  - Essence-only mods (the special mods with no tier when you hold Alt; tiered Essence mods act like normal mods)
  - Beast aspects
  - Breach, Incursion and Delve mods
  - Elevated influence mods
  - Veiled mods and the unveiled bench crafts ("Chosen", "of the Order")
  - meta-crafts ("Can have up to 3 Crafted Modifiers" and similar)
  - many other bench crafts
- ★ **[3.30, 0e]** "Fixed a bug where some Crafting Bench modifiers were not being counted as Exclusive." Some crafts that counted as normal mods before 0e now count as exclusive. The notes don't say which.

### Non-native mods **[3.30]** and the FAQ

- 3.30 stops counting mods that **can't roll on the chosen base** toward the pool size. That kills the old **NNN** trick: padding the pool with mods the result can't keep, so that the wanted mods filled the rolled count. **[community 3.30]**
- GGG's FAQ: mods that **can't be rolled at all** (example: Grasping Mail mods) still move to other bases. As before, **only one** such mod can stay on the result. **[3.30]** (FAQ, 2026-11-10)
- Fractured mods don't move. They stay only if the fractured item is the one picked as the base. **[old guide]**

## 5. Strategies that still work in 3.30

All **[community 3.30]** unless marked. Prices for the Cannot Be Changed crafts are **[3.30]**.

### A. Pad to a pool of 4 with matching normal crafts

- **How**: give both items the **same non-exclusive bench craft** on the side you're merging. Then 1 wanted mod + 1 craft on each item makes a pool of 4, not 2. Remove the craft at the bench afterwards.
- Crafts the guides name as non-exclusive:
  - lowest-tier Maximum Life
  - a matching Attribute or Resistance craft
  - "Warcries cannot Exert"
  - the new **1/2 Prefixes (or Suffixes) Cannot Be Changed** crafts, which cost 1 Divine (1 mod) or 2 Divine (2 mods)
- **Odds**: two wanted mods of weight ~1000 plus two matching crafts give about **40%** to keep both wanted mods (buypoecurrency).
- ⚠ **Status unclear after 3.30.0e.** The 0e fix made some bench crafts exclusive. The note.com author says a method was "fixed in 3.30.0e and is now impossible", most likely this one. Before you commit good items, **test it on cheap items** with the exact craft you plan to use. **[unverified]**
- ⚠ An exclusive craft doesn't add to the pool the same way, and it hurts your odds.
- ⚠ Only the crafts listed above count twice. Note.com warns that any other craft counts as **one** mod, even if both items have it.

### B. Weapons

- On weapons almost every craft is exclusive, except the Cannot Be Changed meta-crafts. That makes padding expensive.
- **Alternative**:
  1. Item 1: the wanted prefix plus a natural low-tier prefix that also exists as a bench craft.
  2. Item 2: the wanted prefix plus that same mod, crafted.
  3. Recombine. This gives about **30%** for a 3-mod result, about **18–19%** overall, or roughly **7–8 feeder items** per clean 2-mod result.

### C. Moving one mod

- One item with only a prefix and one with only a suffix (1p0s + 0p1s): about **33%** to move one mod cleanly.

### D. Old tricks that no longer work

| Trick | Why it's dead | Mark |
|---|---|---|
| Chain 1+1 → 2-mod → 3-mod (A+B, B+C, then AB+BC) | 1+1 is 4% now | **[community 3.30]** |
| Raise item level with an ilvl 86 partner | The result keeps the chosen base's ilvl | **[3.30]** |
| NNN padding | Mods the base can't roll don't count | **[3.30]** |
| Recombine corrupted items | Blocked | **[3.30]** |

### When to recombine (trade league)

- It pays off when you need **two or three low-weight mods on one base**, each easy to get alone on a magic item (Alteration spam), but very unlikely together. A 3.25 guide's 3-prefix axe plan needed about 36 single-mod bases and a few thousand Alterations. With 3.30's 1–3 pool odds, that number is now much higher.
- Before starting, compare:
  - **Buy**: the finished item on trade
  - **Fracture**: a fractured base with the hardest mod, then normal crafting (methods card #12)
  - **Recombine**: number of feeder items × (Alterations + Regal + padding crafts + Dust)

  1 Divine per padding craft adds up fast at ~25 tries.
- **Keep failed results.** They can feed later recombines, especially ones that carry an exclusive or non-rollable mod you want. **[old guide]**
- **Annulment** (normal or Eldritch) can remove a junk mod that appears partway through. **[old guide]**

## 6. Recombinator-only mods **[poedb]**

Step 5 can add a mod that only the Recombinator makes. poedb lists **52**, all needing **item level 68**. Most useful:

| Slot | Mod |
|---|---|
| Body armours (suffix) | A **keystone**: Acrobatics, Ancestral Bond, Avatar of Fire, Blood Magic, Call to Arms, Crimson Dance, Divine Shield, Eldritch Battery, Elemental Equilibrium, Elemental Overload, Ghost Dance, Ghost Reaver, Hex Master, Iron Grip, Iron Will, Lethe Shade, Magebane, Minion Instability, Pain Attunement, Perfect Agony, Point Blank, Resolute Technique, Runebinder, Solipsism, Supreme Ego, The Agnostic, The Impaler, Vaal Pact, Versatile Combatant |
| Rings (prefix) | +1 to Maximum Endurance, Frenzy or Power Charges |
| Amulets (suffix) | 15–20% increased effect of Non-Curse Auras from your Skills |
| Helmets (suffix) | Cold can Ignite (Str), Fire can Shock (Dex), Lightning can Freeze (Int) |
| Gloves (prefix) | Socketed gems supported by Level 4 Empower (Str), Enhance (Dex) or Enlighten (Int) |
| Boots (prefix) | Adds cold/fire/lightning damage to attacks per 10 Dex/Str/Int |
| Weapons (suffix) | Increased effect of Arcane Surge or Onslaught on you; enemies taunted by your Warcries take increased damage |
| Belts (prefix) | 20–25% increased effect of Magic Utility Flasks applied to you |
| Quivers (suffix) | 30–40% increased effect of your Marks |
| Shields (prefix) | Socketed Triggered Skills deal Double Damage |

How often a recombinator-only mod is added is **not known**.

## 7. Patch history

- **3.18 Sentinel**: Recombinators added as league items. **[known]**
- **3.25 Settlers of Kalguur**: back as a bench at Rog's building in Kingsmarch, paid with Gold and Thaumaturgic Dust. **[old guide]**
- **3.29**: the 3.29 guide describes the result's item level as the average of the two items + 2, capped at the higher one. **[old guide]**
- **3.30.0**: **[3.30]**
  - The result keeps the chosen base's item level.
  - Pools of 1–3 now keep fewer mods; 4+ unchanged.
  - Mods that can't roll on the base no longer count toward the pool.
  - Corrupted items are blocked.
- **3.30.0e**: some bench crafts now count as exclusive. **[3.30]**
- **3.30.0f**: no Recombinator change. **[3.30]**

## 8. Not known yet

- Gold and Dust cost per recombine, and how it scales.
- Which bench crafts became exclusive in 0e. Whether the matching-craft padding (§5A) still works.
- 3.30-measured odds for pools of 4–6. The notes say the average is unchanged, but the split might not be.
- How often a recombinator-only mod is added, and whether the Rog rank 5 and 6 bonuses changed.
- Whether Thaumaturgic Dust can be bought. It isn't in the cached poe.ninja currency data.

## Sources

- GGG 3.30.0 patch notes, read on [poedb: Version 3.30.0](https://poedb.tw/us/Version_3.30.0). Also [3.30.0E](https://poedb.tw/us/Version_3.30.0E) and [3.30.0F](https://poedb.tw/us/Version_3.30.0F); the official [3.30.0f thread](https://www.pathofexile.com/forum/view-thread/4023682/page/1) has no Recombinator line
- [GGG: Covens of Umbra FAQ](https://www.pathofexile.com/forum/view-thread/4013527) (2026-11-10, updated 2026-11-12)
- [poedb: Recombinator](https://poedb.tw/us/Recombinator): mechanics summary and the 52 recombinator-only mods
- [buypoecurrency: 3.30 Recombinator Odds, Nerfs, and Working Strategies](https://buypoecurrency.com/path-of-exile-3-30-recombinator-odds-strategies) (2026-11-17). A currency seller's site, citing Reddit testers
- [note.com: Recombinators in 3.30 (Dead)](https://note.com/v5axekyp2rk4hrbs/n/nabc4d6725031?hl=en) (2026-11-26, updated 11-30; machine-translated from Japanese)
- [aoeah: 3.29 Recombinator guide](https://www.aoeah.com/news/4757--poe-329-recombinator-guide-modes-odds-unpredictable--predictable-recomb-tips) (2026-08-12). Another currency seller; source of the 4–6 pool table
- [Maxroll: Recombination guide](https://maxroll.gg/poe/resources/recombination-guide) (2024-11-19, written for 3.25): exclusive mods, Rog ranks
- Not read (blocked): [PoE Wiki: Recombinator](https://www.poewiki.net/wiki/Recombinator), [Reddit: 3.30 Recombinator Updated Odds/Strategies](https://www.reddit.com/r/pathofexile/comments/1xxt2jr/330_recombinator_updated_oddsstrategies/). Save these by hand to fill §8
