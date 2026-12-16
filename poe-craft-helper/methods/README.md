# Craft method library (PoE 1, 3.30)

Reusable methods. Each card says when to use it, the steps, the usual odds, the traps, what 3.30 changed, and how to model it in the calculator. To plan a real item, copy [../plans/TEMPLATE.md](../plans/TEMPLATE.md) and pick methods from here. For what fits each item type, see [by-item-type.md](by-item-type.md).

Confidence marks follow [../research/README.md](../research/README.md): **[3.30]** = in the official 3.30 notes, **[unchanged]** = not touched by 3.30, **[unverified]** = not confirmed for 3.30.

Example odds use 3.30 data and poe.ninja Covens prices from 2026-12-15 (1 Divine ≈ 254 Chaos). Rerun the command shown before trusting a number.

## How to choose

1. **Write the target** as must-have and nice-to-have mods, with minimum tiers. Loosening one tier often cuts the cost 3–5 times (the belt plan: all-T2 ~19 Div, T3 ~2 Div).
2. **Look for a guarantee.** If an Essence gives one of the target mods, start there. One fewer random mod usually beats everything else.
3. **Price each candidate method** with `python3 -m poecraft odds`. Use `--open-prefix/--open-suffix` when a later step needs an empty slot.
4. **Finish with certain steps.** Bench crafts, and slams where every side is blocked except the one you want.
5. **Compare with trade.** If the average craft cost is above the market price, buy.

## Method cards

### 1. Alteration → Augmentation → Regal [unchanged]

- **When**: you need 1–2 specific mods. Common for jewels, flasks, cluster jewels and the first steps on armour. Best when the target mods have high weight.
- **Steps**:
  1. Alteration until the magic item has the key mod. Use Augmentation if the other slot is empty.
  2. Optional: Imprint it with a beast so a failed Regal can be undone, or use the Hinekora's Lock beastcraft to see the Regal's result first ([beastcrafting](../research/beastcrafting.md)).
  3. Regal to make it rare (adds 1 mod), then bench craft or Exalt.
- **Usual odds**:
  - Vaal Regalia, T1 % Energy Shield: 1.28% per Alteration (avg ~78).
  - The same at T2 or better: 2.53% (avg ~40).
  - Then Regal into any T2+ elemental resistance: 5.4%.
  - Vaal Axe, T1 % physical: only 0.039% per Alteration. T1's weight is 25, against 1,000 for most top tiers.
- **Model**: `--method alt`, `--method aug --keep ...`, `--method regal --keep ...`.
- **Traps**:
  - Check each tier's weight with `poecraft mods`. Some T1s are 40 times rarer than the tier below.
  - A Regal can ruin a good magic item. Imprint first if the base was expensive. The Imprint beast (Craicic Croaker) costs ~400c (1.6 Div), so it only pays on items worth well over that.
- **3.30**: Alterations are also bench currency. Imprints need any red beast; yellow beasts are gone.

### 2. Essence spam [unchanged]

- **When**: an Essence guarantees one of your must-have mods. Especially jewellery and armour, where Essences give life and resistances.
- **Steps**: use the Essence repeatedly. Whispering to Wailing only upgrade a normal item. Screaming, Shrieking and Deafening also reforge a rare (poedb), so no Scouring is needed.
- **Usual odds**: depends on how many other mods are needed. Belt example: Shrieking Hatred for life T3+ plus a second resistance with a free suffix: 0.38% per try, ~2.3 Div ([plan](../plans/stygian-vise-life-res.md)).
- **Model**: `--method essence --essence Hatred --essence-level shrieking`.
- **Traps**:
  - The highest tier isn't always worth it. Deafening Anger costs ~10c and Shrieking Anger ~3c, and both beat a T3 target.
  - Check what the Essence gives on that item class. Greed gives Flask Life Recovery on belts, not life.
- **3.30**: Weeping and Wailing no longer spawn in red maps. New Essence of Trickery.

### 3. Fossil spam [unchanged]

- **When**: the target mods share tags a fossil boosts (×10), and the fossil also blocks a big junk group.
- **Steps**: put 1–4 fossils in a matching Resonator and reroll a rare.
- **Usual odds**: Pristine + Scorched for T3+ life on a belt: 27.3% per try, 17c per try. Combinations can backfire. Pristine alone hurts resistance targets on belts, because it also boosts Life Regeneration, a suffix.
- **Model**: `--method fossil --fossil Pristine --fossil Scorched`. Sanctified, Glyphic and Hollow are not modelled.
- **Traps**:
  - Fossils and Essences **ignore** bench meta-crafts (locks).
  - Craft of Exile's calculator is a few percent off for most fossil combinations; use poecraft ([check](../research/calculator-check.md)).

### 4. Harvest reforge by tag [unchanged; lifeforce sources 3.30]

- **When**: a tag that covers your target is rare in the pool (e.g. Cold, Speed, Critical). The reforge forces at least one mod with that tag.
- **Steps**: Horticrafting Station → reforge [tag]. Costs: Fire 50 Wild, Cold 50 Vivid, Lightning 50 Primal, Life 75 Wild, Defences 75 Primal, Chaos 100 Vivid, Speed 150 Vivid, Critical 150 Primal.
- **Usual odds**: belt, Cold reforge for life T3+ and 2 of 3 resistances T3+ with a free suffix: 0.149%, ~5 Div. Too slow there, because the Essence gives a resistance for free.
- **Model**: `--method harvest --tag Cold`.
- **Traps**: Harvest reforges **respect** "cannot be changed" locks, so they combine with method 7.
- **3.30**: the Grove is gone. Sacred Flora spawn in maps, and the station unlocks after your first one. Resistance swap now costs 300 of two colours.

### 5. Chaos / Alchemy + Scouring spam [unchanged; Alchemy more common in 3.30]

- **When**: no Essence, fossil or tag focuses the target. Also as a baseline price to compare with.
- **Steps**: Chaos Orb on a rare; or Alchemy on a normal item, then Scouring, and repeat.
- **Usual odds**: same chance per try for both (both roll 4–6 mods). Alchemy + Scouring is cheaper per try this league (0.8c against 1c).
- **Model**: `--method chaos` / `--method alch`.
- **Traps**: rarely the cheapest for 3+ specific mods; see the belt comparison.

### 6. Block and Exalt [unchanged; meta-craft change 3.30]

- **When**: the item has the right number of good mods and one open slot to fill.
- **Steps**:
  1. Fill every slot you don't want the Exalt to use. Bench craft cheap mods there.
  2. Optionally add "Cannot roll Attack Modifiers" / "Cannot roll Caster Modifiers" (1 Divine each) to remove those tags.
  3. Exalt, then remove the blocking crafts (1 Scouring).
- **Usual odds**: exact in poecraft.
  - Ring with 3 prefixes full: 2.9% for any T1 elemental resistance.
  - Belt with only lightning resistance open: 3.9% for T2+.
  - Belt with suffixes full: 28.9% for Energy Shield, Mana or Armour T4+.
- **Model**: `--method exalt --keep ... --want ...`; `--no-attack` / `--no-caster` for the meta-crafts.
- **Traps**:
  - Only one crafted mod without the multimod meta-craft (2 Div for up to 3 crafted mods).
  - A crafted mod also blocks its own **mod group**. That helps (it removes a junk group from the pool), but never bench craft into the group you want the Exalt to hit.
- **3.30**: Cannot roll Attack/Caster **no longer protect against Annulment**. They only block what is added.

### 7. Lock one side, reroll the other [3.30 partial locks]

- **When**: 1–3 mods on one side are good and the other side is bad.
- **Steps**:
  1. Bench lock:
     - "1 Prefix/Suffix Modifier cannot be changed": 1 Divine.
     - "2 ... cannot be changed": 2 Divine.
     - Whole side: 4 Divine + 1 Sacred (weapons), + 4 Blessed (armour, quivers), + 8 Exalted (jewellery).
  2. Reroll with something that **respects** locks: Harvest reforge, Scouring (then rebuild), Annulment, Veiled Chaos.
- **Usual odds**: only partly modelled. Treat the locked mods as `--keep` and reroll with `--method harvest`. The lock craft itself isn't modelled; it takes the craft slot.
- **Traps**:
  - Fossils, Essences and Chaos Orbs **ignore** locks.
  - The meta-craft takes the bench craft slot.
  - [unverified] Which mods a partial lock protects (chosen or random) isn't in the notes; check in game before paying.
- **3.30**: meta-craft recipes now come only from Nightmare Maps. Partial locks are new and cheaper than whole-side locks.

### 8. Annul with protection [3.30]

- **When**: one bad mod among good ones, and no open slot.
- **Steps**:
  1. Lock the good mods (method 7) so the Annulment can only hit the bad one.
  2. Annul (~8c on poe.ninja).
  3. Remove the lock (Scouring removes crafted mods).
- **Usual odds**: 1 ÷ (number of unprotected mods). With no protection, every good mod is at risk.
- **Model**: not modelled; simple enough to do by hand.
- **Traps**: Cannot roll Attack/Caster **no longer** protect from Annulment (3.30).

### 9. Two influences: Conqueror Exalts + Awakener's Orb [unchanged; Fated influence 3.30]

- **When**: endgame jewellery, helmets, gloves and boots that need two influenced mods (e.g. +1 gem levels, curse on hit).
- **Steps**:
  1. Make two items, each with **exactly one** influenced mod, the one you want. Influence Exalts (Shaper's, Elder's or Conqueror's) on non-influenced rares add an influence and an influenced mod; the Craicic Maw beastcraft (~3c) adds more once the item has the influence.
  2. Use the Awakener's Orb (~2.8 Div): it destroys one item and keeps one influenced mod from each item on the other. All other mods are rerolled. The two kept mods must be in different mod groups.
- **Usual odds**: influenced pools are small. An influence Exalt rolls **only** influenced mods, so `--method exalt --influence X` (which mixes in normal mods) under-states the chance: divide the mod's weight by the total of the `[X]` lines from `mods <base> --influence X`. The Awakener step isn't modelled.
- **Prices**: influence Exalts 14–63c each (2026-12-16).
- **Full notes**: [research/influence-orbs.md](../research/influence-orbs.md), including the Orb of Dominance for Elevated mods.
- **3.30**: Fated influenced items now guarantee an influenced mod.

### 10. Eldritch implicits [unchanged]

- **When**: armour pieces (helmet, gloves, boots, body armour) that need specific Searing Exarch / Eater of Worlds implicits.
- **Steps**:
  1. Embers and Ichors (Lesser → Exceptional) reroll the implicits.
  2. Eldritch Chaos, Exalt and Annulment affect only one side of explicit mods. Which side depends on which implicit is dominant (higher tier).
- **Model**: not modelled.
- **Traps**: changing the dominant implicit changes which side the Eldritch orbs touch. Plan the order.

### 11. Recombinators [3.30 rules]

- **When**: you have two items, each with half the mods you want.
- **3.30 rules**:
  - The result keeps the chosen base's item level.
  - With 1–3 mods on a side, the result tends to have fewer mods.
  - Some bench mods count as Exclusive (0e).
  - Not usable on corrupted items.
  - Mods the result base can't roll no longer count toward the pool (NNN padding is dead).
- **Odds (3.30, player-measured)**: 1+1 now keeps both only 4% of the time (was ~33%). Pools of 4+ are unchanged: a pool of 4 keeps 3 mods 30% of the time.
- **Plan**: pad each side to a pool of 4 with the same non-exclusive craft on both items. Check that this still works after 3.30.0e on cheap items first.
- **Model**: not modelled. Odds tables and strategies: [research/recombinators.md](../research/recombinators.md).

### 12. Fractured bases [3.30 supply change]

- **When**: a T1 mod that is rare or expensive to roll (e.g. T1 % physical, weight 25) can be bought fractured. Every reroll then only needs the other mods.
- **Model**: `--keep "<mod>@T1"` with any reroll method.
- **3.30**:
  - Fewer fractured items drop from league content.
  - Tier 5 items can drop as fractured magic items.
  - Fracturing Orb ~2,400c (9.4 Div); also a Fate reward.

### 13. Finishing [3.30 corruption]

- **Order**:
  1. Divine Orb for better values.
  2. Bench craft.
  3. Hinekora's Lock to preview a risky last orb.
  4. Vaal Orb.
- **3.30**:
  - The Altar of Corruption and Lapidary Lens can corrupt an item a second time (Twice Corrupted).
  - The Lens can destroy the item; outcome odds aren't published.
  - Only for items you can afford to lose.

### 14. Gwennen's "Take a Chance" [3.30]

- **When**: a cheap rare with empty sockets that you'd accept losing.
- **Steps**: pay 1 Astragali, pick one of 3 pairs, and one craft of the pair applies (coin flip). Pick pairs where both outcomes are acceptable.
- **Model**: not modelled; costs and offer rates are unknown.

### 15. Beastcrafts [3.30]

- **When**: a cheap, fixed change the currency can't do. Full list and prices: [beastcrafting.md](../research/beastcrafting.md).
- **Useful ones**:
  - Imprint a magic item (~400c) or put a Hinekora's Lock on it (~480c) before a risky Regal.
  - Add a prefix and remove a random suffix (Farric Wolf Alpha, ~3c), or the reverse (Farric Lynx Alpha, ~2c). Rare items only.
  - Add an influenced mod to an item that already has the influence (Craicic Maw + partner, ~3c).
  - Max links (~82c, cheaper than the bench 6-link). Flask suffixes (any red beast).
- **Traps**:
  - The removed mod is random among that side's mods.
  - How these crafts treat fractured, crafted and meta-locked mods isn't confirmed; test on a cheap item.
  - Currency recipes cost more in beasts than the currency is worth.
- **3.30**: yellow beasts are gone; recipes need only the named red beasts. Bestiary needs Threads to spawn in maps.
- **Model**: not modelled. Wolf / Lynx Alpha add a mod like a one-side Exalt, so `--method exalt` with `--keep` filling the other side (3 mods) gives the odds of the added mod.

## Not modelled yet

- Jewels, abyss jewels and cluster jewels (different affix rules)
- Meta-craft locks as a reroll filter
- Eldritch currency
- Recombinators
- Awakener's Orb
- Beastcrafts
- Gwennen
- Corruption outcomes

For these, the cards give the steps and traps; odds come from Craft of Exile or by hand.
