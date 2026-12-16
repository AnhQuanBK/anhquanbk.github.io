# Focused Amulet (PoE 1, patch 3.30 Covens of Umbra)

Researched 2026-12-16. Main source: the [PoE Wiki page](https://www.poewiki.net/wiki/Focused_Amulet) (oldid 1742806, already has the 3.30.0 drop-pool change), saved by hand because the wiki blocks automated fetches. Mod pool and weights from Craft of Exile data through this project's `poecraft` engine (`.cache/craftofexile/data.json`). Prices are poe.ninja Covens on 2026-12-16, **1 Divine ≈ 249 Chaos**. Confidence marks follow [README.md](README.md).

## 1. The base

| | |
|---|---|
| Class | Amulet, **Experimented** base (from Heist) |
| Drop level | 80, requires level 24 |
| Implicit | **Implicit Modifiers Cannot Be Changed**; **100% increased Explicit Modifier magnitudes**; **-1 Prefix Modifier allowed**; **-2 Suffix Modifiers allowed** |
| Rare limits | **2 prefixes + 1 suffix** (3 mods max) |
| Magic limits | **0 mods** (1−1 prefix, 1−2 suffix) |
| Metadata | `Metadata/Items/Amulets/AmuletE3` |

**[wiki 3.29]** for the mechanics below, **[3.30]** for the drop-pool change.

- **Simplex Amulet is its mirror image**: same 100% magnitude implicit, but **-2 prefix / -1 suffix** (1 prefix + 2 suffixes). Pick Focused when the mods you want are prefixes, Simplex when they are suffixes. **[poedb]** (CoE data)
- The implicit can't be changed in any way: no corrupted implicit, no synthesis, no Talisman. It also **protects other implicits** the item gains, such as a Gilded Fossil implicit.

## 2. What the 100% does

- Every explicit mod rolls at **double value**. +1 to gem levels becomes **+2**. **[wiki 3.29]**
- **Catalyst quality adds to the 100%**: 20% catalyst quality → 120% increased → **2.2x**. **[wiki 3.29]**
- **Reflecting Mist stacks on top.** The Mist multiplier (1.3–1.6x) is applied first and rounded down, then the 100% applies. The wiki says a reflected Focused Amulet with two +gem mods can reach **+8** gem levels if both mods land above 2.0x. See [reflecting-mist.md](reflecting-mist.md). **[wiki 3.29]**
  - Reality check: the 3.30 currency Mist rolls 1.3–1.6x, so +1 → floor(1.6) = +1 → +2. Reaching +2 base (→ +4 per mod) needs a 2.0x multiplier, which only the **map encounter** (1.5–2.4x, per poedb) can give. The +8 example only works with the encounter, not the currency. **[unverified]**

## 3. Crafting rules on this base **[wiki 3.29]**

- **Transmutation, Alteration and Augmentation never add a mod.** Transmute makes an empty magic item. Scouring an empty magic item just makes it white again.
- **Chaos, Essences, Fossils and Harvest reforges always give exactly 3 mods** (2 prefixes + 1 suffix). There is no mod-count luck to worry about.
- **Awakener's Orb** can carry 2 chosen (influenced) mods and always rolls 1 random third mod.
- **Magic Focused Amulets can't take bench crafts.** So "scour to the one mod you want, bench a meta-craft, Imprint" does not work.
- **Bench crafts on a rare need a free slot**, which you only get by **Annulling** a mod off a full rare. With just 1 suffix, there is little room for meta-crafts (e.g. "Prefixes Cannot Be Changed" takes the only suffix).
- **Influence Exalts and plain Exalts** need an open slot too, so Annul first. **[known]**
- **Split beasts** are the only way to get a magic Focused Amulet with mods (even 1 prefix + 1 suffix). 3.27 fixed a bug that let other ways do this. **[wiki 3.29]**

## 4. The mods worth doubling

All numbers from Craft of Exile at item level 86 (`python3 -m poecraft mods "Focused Amulet"`). Prefix pool total weight **88,600**, suffix pool **125,250**. **[poedb]**

| Mod | Side | Weight | Normal | On Focused |
|---|---|---|---|---|
| +1 to Level of all Skill Gems ("Exalter's") | Prefix | **50** | +1 | **+2** |
| +1 to Level of all Fire / Cold / Lightning / Chaos / Physical Skill Gems | Prefix | **200 each** | +1 | **+2** |
| % increased Spell Damage | Prefix | 5,000 | 23–26% | 46–52% |
| +# to maximum Life | Prefix | 9,000 | 115–129 | 230–258 |
| +#% to Damage over Time Multiplier | Suffix | 1,500 | 24–26% | 48–52% |
| +#% Global Crit Multiplier | Suffix | 6,000 | 35–38% | 70–76% |
| +#% to all Elemental Resistances | Suffix | 6,000 | 17–18% | 34–36% |
| #% increased Attributes [Shaper] | Suffix | 800 (Shaper pool) | 6–9% | 12–18% |
| #% increased Str / Dex / Int [Warlord / Redeemer / Crusader] | Suffix | 1,000 (in its pool) | 9–12% | 18–24% |
| #% increased Mana Reservation Efficiency [Shaper / Redeemer] | Prefix | 800 / 1,000 | 6–10% | 12–20% |

The headline target: **+1 all Skill Gems + +1 (element) Skill Gems = +4 to that element's gems**, using both prefixes, with the suffix free for a resistance, DoT multi or crit multi. The wiki confirms "+4 to a specific gem type" is possible. **[wiki 3.29]**

## 5. How hard are the gem mods?

A Chaos Orb always gives 2 prefixes drawn by weight without replacement. Odds from `poecraft odds "Focused Amulet" --method chaos` (the engine reads this base's 2+1 limits since 2026-12-16); the both-mods row is worked by hand.

| Target (prefixes only) | Chance per Chaos | Chaos per hit (avg) |
|---|---|---|
| One specific element's +1 gems | 0.48% | ~210 ≈ 0.85 Div |
| +1 all Skill Gems | 0.12% | ~840 ≈ 3.4 Div |
| Any one of the 6 gem mods | 2.4% | ~41 |
| **+1 all + one specific element** (the +4 item) | ~0.00026% | ~390,000. Not possible by spam |

So the +4 item has to be **assembled**, not rolled. Routes, none of them tested here:

- **Exalt into an open prefix.** Roll a rare with the hard mod (+1 all), Annul until the other prefix goes, then Exalt. With the suffix full, the Exalt can only add a prefix: the element mod is **200 / 88,550 = 0.226%** (engine, exact), about 440 Exalts on average, and each miss needs an Annul that may hit the wrong mod. Not practical. Annul luck isn't modelled.
- **Recombinator.** Two Focused Amulets, each holding one of the two gem prefixes. A pool of 2 prefixes keeps both only **4%** of the time in 3.30. A pool of 4 keeps 2 about 60% of the time, but then the right 2 of 4 have to be picked. See [recombinators.md](recombinators.md). How the 2-prefix cap interacts with a "keep 3" roll is **[unverified]**.
- **Fossils / Harvest tags** that raise gem-level weights on jewellery: not checked. **[unverified]**
- **Awakener's Orb** doesn't help with the gem mods: none of them are influenced mods on amulets (checked all six influence pools in CoE data). It helps for influenced suffix + prefix pairs, e.g. Shaper % Attributes with a Redeemer reservation-efficiency prefix. **[poedb]**

**Buy-vs-craft**: given those odds, check trade for a finished +3/+4 Focused Amulet before starting. An +2 single-element one is in Chaos-spam reach (~210c average for the mod, plus whatever suffix you accept).

## 6. Getting the base

- **Any drop**, since 3.30: in the core drop pool, but only as a **Magic or Rare** item of **Tier 5** item tier or higher, and rarely. **[3.30]**
- **Heist**: Curio Displays in the final reward room of any Grand Heist. Now much rarer than before 3.30. **[3.30]**
- **Divination cards**: 4× **Auspicious Ambitions** → random double-influenced ilvl 100 Experimented base; 5× **One Last Score** → random ilvl 86 Experimented jewellery; **The Void** → random card set. All random, not a reliable source. **[wiki 3.29]**
- **Price**: poe.ninja's base-type cache isn't in this project, so no price yet. Check trade (filter ilvl 84+ for the top tiers).

## 7. Patch history **[wiki 3.29]**

- **3.23.0**: added (Heist Experimented bases).
- **3.27.0**: fixed Simplex Amulets and similar Heist bases being Magic with mods.
- **3.30.0**: added to the core drop pool (tier-gated, Magic/Rare only); much lower chance from the old sources. **[3.30]**

## 8. Not known yet / follow-ups

- What the "Exalter's" +1 all Skill Gems mod's spawn conditions are (it shows weight 50 at ilvl 86 in CoE data).
- Exact Exalt odds once the open-slot pool is filtered by mod groups.
- A trade price for the base and for finished +3/+4 items.

## Sources

- [PoE Wiki: Focused Amulet](https://www.poewiki.net/wiki/Focused_Amulet) (oldid 1742806; read from a copy saved by the user on 2026-12-16). Its magic-item and Awakener's Orb facts cite GGG's "Path of Exile 2 and Path of Exile: Affliction Recently Asked Questions" (2023-12-05) and a [Reddit comment](https://www.reddit.com/r/pathofexile/comments/188xatq/comment/kbnq7xv/)
- Craft of Exile mod data, cached in `.cache/craftofexile/data.json`
- poe.ninja Covens currency, cached in `.cache/poeninja/Covens/Currency.json`
