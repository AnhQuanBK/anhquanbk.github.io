# Methods by item type (PoE 1, 3.30)

Which cards from [README.md](README.md) usually fit each item type, and what to check first. Numbers are examples from the calculator with 3.30 data and Covens prices (2026-12-15).

| Item type | Usual start | Usual finish | Calculator support |
|---|---|---|---|
| Weapons | Fractured base or Essence; fossils for elemental/physical | Multimod bench, Block and Exalt | Yes |
| Jewellery (rings, amulets, belts) | Essence spam | Bench craft, Block and Exalt; Conqueror Exalt + Awakener for endgame | Yes |
| Armour | Alt → Regal or Essence; Eldritch implicits on top | Bench craft, Block and Exalt | Yes, except Eldritch |
| Jewels / abyss jewels | Alt → Aug → Regal → Exalt | Bench craft | No |
| Flasks | Alteration / Augmentation | Bench, beastcraft ([recipes](../research/beastcrafting.md)), enchant | Alt and Aug only |
| Cluster jewels | Alteration for notables | Regal / Exalt | No |

## Weapons

- **What matters**: % physical or added damage, attack speed, crit; or + gem levels and spell damage for casters.
- **Check first**: tier weights. T1 % physical has weight **25**; most top tiers are 1,000. On a Vaal Axe that makes Alteration → T1 % physical 0.039% per try (~2,560 Alterations). A fractured T1 base (card 12) or a tag reroll is usually cheaper.
- **Usual route**:
  1. Fractured or Essence base.
  2. Fossils or a Harvest reforge with the damage tag.
  3. Multimod bench (2 Div) or Block and Exalt (cards 3, 4, 6, 12).
- **Locks**: weapon whole-side locks cost 4 Div + 1 Sacred (3.30).
- **Model**: `python3 -m poecraft odds "Vaal Axe" --method fossil --fossil Jagged --want "increased Physical Damage@T2" ...`

## Jewellery: rings, amulets, belts

- **What matters**: life, resistances, attributes; influenced mods at the high end.
- **Check first**: is there an Essence for one must-have mod? Belts: Hatred, Anger and Wrath give a resistance; Greed gives **Flask Life Recovery**, not life.
- **Usual route**:
  1. Essence spam to life + resistances, leaving a slot free.
  2. Bench craft the last resistance.
  3. Block and Exalt for extras.
  4. Endgame: Conqueror Exalts + Awakener's Orb (cards 2, 6, 9).
- **Worked example**: [Stygian Vise, life + triple resistance](../plans/stygian-vise-life-res.md), ~2 Div on average.
- **Locks**: jewellery whole-side locks are the most expensive (4 Div + 8 Exalted). Partial locks (1–2 Div) are better here.

## Armour: helmets, gloves, boots, body armour, shields

- **What matters**: life or Energy Shield, resistances, movement speed (boots), suppression; Eldritch implicits.
- **Usual route**:
  1. Alt → Regal for % ES or hybrid defence bases; Essence for life bases.
  2. Bench craft.
  3. Eldritch implicits last, because Eldritch orbs act on one side only (cards 1, 2, 6, 10).
- **Examples**:
  - Vaal Regalia, Alteration → T1 % Energy Shield: 1.28% per try (~78 Alterations, ~7c).
  - Then Regal into a T2+ resistance: 5.4%.
- **Locks**: armour whole-side locks cost 4 Div + 4 Blessed (3.30).

## Jewels and abyss jewels

- **Rules**: 2 prefixes + 2 suffixes, up to 4 mods. Magic jewels are common in builds.
- **Usual route**:
  1. Alteration for two key mods.
  2. Regal.
  3. Exalt or bench for the fourth (card 1).
- **Calculator**: not supported yet (different affix rules). Use Craft of Exile, and keep its limits in mind ([check](../research/calculator-check.md)).

## Flasks

- **Rules**: magic only (1 prefix + 1 suffix). Chaos, Essences, fossils and Exalts don't apply; the calculator refuses them.
- **Usual route**: Alteration / Augmentation for the prefix + suffix pair.
- **3.30**: flask-mod beastcrafts take any red beast; lures do nothing. "Remove Crafted Mods" now works on flasks (0f).
- **Model**: `python3 -m poecraft odds "Divine Life Flask" --method alt --want ...` (use `poecraft mods` for exact mod names).

## Cluster jewels

- **Rules**: notables are prefixes or suffixes. Which notables can roll depends on the enchant and item level. Large clusters can hold up to 3 notables.
- **Usual route**:
  1. Alteration for one or two notables.
  2. Regal.
  3. Exalt.
- **Calculator**: not supported yet.
