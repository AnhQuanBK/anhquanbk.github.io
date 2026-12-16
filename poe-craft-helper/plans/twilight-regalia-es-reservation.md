# Craft plan: Twilight Regalia with double Energy Shield and Mana Reservation Efficiency

| | |
|---|---|
| Written for | PoE 1 patch 3.30 (Covens of Umbra), 2026-12-16 |
| Prices | poe.ninja, Covens, 2026-12-16 (1 Divine = 249.1 Chaos) |
| Play mode | Trade |
| Status | Draft. Numbers checked; not yet crafted in game. |

## Goal

| Side | Mod | Minimum | Tier | Must have? |
|---|---|---|---|---|
| Prefix | #% increased Energy Shield | 92 | T2 (92–100) or T1 (101–110, ilvl 86) | Must |
| Prefix | + to maximum Energy Shield | 75 | T2 (77–90), T1 (91–100), or T3 (62–76) rolled 75–76 | Must |
| Suffix | #% increased Mana Reservation Efficiency of Skills | 10 | Deafening Essence of Loathing (9–10) | Must |
| Other slots | anything | — | — | Doesn't matter |

**Where the suffix comes from.** Mana Reservation Efficiency **can't roll naturally** on body armour, and there's no bench craft for it. On body armour it comes only from **Essence of Loathing**: Wailing 3–4, Screaming 5–6, Shrieking 7–8, **Deafening 9–10**. So 10% means a Deafening Essence, and only half of them roll 10. Craft of Exile also lists a 10–15% "Haunted" version. That came from Necropolis corpse crafting, which isn't in our 3.30 notes, so this plan doesn't count on it.

That one fact decides the whole plan: the Essence rerolls every mod that isn't fractured, and it ignores bench locks. So the ES prefixes must either already be **fractured** on the base, or be **added after** the Essence, without touching the suffix.

**Buy instead?** Search trade for a Twilight Regalia with all three mods (pseudo: % increased ES ≥ 92, + max ES ≥ 75, Mana Reservation Efficiency ≥ 10). Buy it if it costs less than about **9 Divine** (route B's average) or less than route A's total (fractured base + ~2 Divine).

## Base

| | |
|---|---|
| Base item | Twilight Regalia (drop level 84) |
| Item level | **86** for T1 % ES (101–110). At 84–85, T2 (92–100) is the best % ES tier, which still meets 92 but rolls less often. Flat ES T1 needs ilvl 75. |
| Influence / fractured | Route A: fractured % ES ≥ 92 **or** fractured flat ES ≥ 75. Route B: none (needs no Eater/Shaper/Elder/Conqueror influence, so Eldritch currency works). |
| Where to get it | Trade |
| Price | Route A: check trade for the fractured base. Route B: a few Chaos. |

## Summary

| Route | Average | Budget for 90% |
|---|---|---|
| **A. Fractured ES base + Deafening Loathing** | **~1.9 Div** (~465c) + base | ~4.2 Div (~1,050c) + base |
| B. Deafening Loathing → Eldritch Exalt (+ Eldritch Annul) | ~9.0 Div (~2,250c) | ~20.7 Div (~5,160c) |
| B, if 9% reservation is OK | ~5.9 Div | ~13.6 Div |
| Rejected: Deafening Loathing spam for all 3 mods | ~27 Div (13.5 if 9% is OK) | ~62 Div |

**Pick A** if a fractured ES Twilight Regalia costs less than about **7 Divine**. Otherwise use B.

## Route A: fractured base

### Step A1: buy the base

- A Twilight Regalia with **fractured** "#% increased Energy Shield" ≥ 92, **or** fractured "+# to maximum Energy Shield" ≥ 75. Either works; odds are almost the same.
- Ilvl 86 only matters if the % ES mod is the one you still need to roll (T1 101–110).

### Step A2: Deafening Essence of Loathing until the other ES prefix hits and the suffix rolls 10%

- **Do**: use Deafening Essence of Loathing on the item. The fractured mod stays; everything else is rerolled.
- **Stop when**: Mana Reservation Efficiency is **10%** and the missing ES mod is there:
  - fractured % ES → flat ES ≥ 75 (T2 77+ or T1; T3 only if it rolled 75–76)
  - fractured flat ES → % ES ≥ 92 (T2 or T1)
- **Chance per try**: 4.28% (fractured % ES) / 4.66% (fractured flat ES) for the ES mod, × ½ for the 10% roll → **~2.1–2.3%** → average **~45 Essences**; 90% done by ~105.
- **Cost per try**: 9.94c → average ~465c (~1.9 Div), 90% ~1,050c (~4.2 Div).
- **Commands**:
  - `python3 -m poecraft odds "Twilight Regalia" --ilvl 86 --method essence --essence Loathing --essence-level deafening --keep "increased Energy Shield@T2" --want "maximum Energy Shield@T2"`
  - `python3 -m poecraft odds "Twilight Regalia" --ilvl 86 --method essence --essence Loathing --essence-level deafening --keep "maximum Energy Shield@T2" --want "increased Energy Shield@T2"`
- **If it fails**: use the next Essence. Deafening Essences reforge a rare directly; no Scouring needed.
- **Traps**:
  - A 9% roll is a miss. Don't use a Divine Orb to fix 9 → 10: it rerolls the ES values too.
  - Read the flat ES number, not just the tier: T3 rolls 62–76, and only 75 and 76 count.

## Route B: no fractured base

### Step B1: give the base a Searing Exarch implicit (once)

- **Do**: use one **Lesser Eldritch Ember** (0.16c) on the Twilight Regalia. Don't add an Ichor.
- **Why**: with only an Exarch implicit, the Exarch side is dominant, so Eldritch Exalted Orbs and Eldritch Annulments touch **prefixes only**. That protects the Essence suffix. Essences reroll explicit mods only, so the implicit stays through step B2.
- **Check**: before buying many Eldritch orbs, try one Eldritch Exalted Orb on the item after step B2. The game refuses it if no side is dominant.

### Step B2: Deafening Essence of Loathing until 10% and one ES prefix, with room for the other

- **Do**: Deafening Essence of Loathing on the item.
- **Stop when** all are true:
  - Mana Reservation Efficiency is **10%**;
  - **one** of: % ES ≥ 92, or flat ES ≥ 75;
  - the **other** ES mod is not on the item at all (not even a low tier: it would block the slot's mod group);
  - at most 2 prefixes (one free prefix slot or more).
  - Jackpot: if both ES mods hit, you're done.
- **Expected**: ~156 Essences over the whole craft (including restarts after step B3).
- **Traps**: "% increased ES + Stun Recovery" and "+ES + Life/Mana" hybrids don't count and don't block anything. A low-tier flat ES **does** block flat ES.

### Step B3: Eldritch Exalted Orb until the missing ES prefix hits

- **Do**: Eldritch Exalted Orb (4.96c). It adds one **prefix**.
- **Chance per try**: **~4.0%** for the missing mod (flat ES 77+ / 75–76, or % ES 92+).
- **If prefixes fill up** with junk (3 prefixes, missing mod not there): **Eldritch Orb of Annulment** (42.42c) removes one random prefix. If it removes your ES mod, go back to step B2. If it removes junk, exalt again. In the simulation this is cheaper than restarting (9.0 vs 11.1 Div average).
- **Expected over the whole craft**: ~17 Eldritch Exalts, ~15 Eldritch Annulments.
- **Traps**: don't add an Eater of Worlds implicit (Ichor) before you're done. If the Eater side becomes dominant, Eldritch orbs hit **suffixes** and can remove the Loathing mod.

### Route B numbers

Simulated with the poecraft engine (Craft of Exile weights, 20,000 full crafts, Covens prices 2026-12-16): script in `/private/tmp/claude-501/s/953229692242/scratchpad/sim_regalia.py` (scratch, not committed).

| Policy | Average | Median | 90% |
|---|---|---|---|
| Restore with Eldritch Annul, need 10% | 9.0 Div | 6.3 Div | 20.7 Div |
| Restart with Essences, need 10% | 11.1 Div | 7.7 Div | 25.7 Div |
| Eldritch Annul, 9% OK | 5.9 Div | 4.1 Div | 13.6 Div |

## Why not other routes

- **Deafening Loathing spam for all three mods**: 0.295% per try for both ES mods, ×½ for 10% → ~680 Essences, ~27 Div.
  `python3 -m poecraft odds "Twilight Regalia" --ilvl 86 --method essence --essence Loathing --essence-level deafening --want "increased Energy Shield@T2" --want "maximum Energy Shield@T2"`
- **Bench lock on the suffix + Harvest reforge**: the lock is a crafted mod on the side that gets rerolled, so each reforge removes it. It would cost 1 Divine **per try**.
- **Eldritch Chaos Orb** (prefix-only reroll): 34c per try for odds similar to the Essence spam. Far too expensive.
- **Bench crafts for ES**: best are 56–74% ES and +56–69 ES, below the targets.
- **Fracturing Orb yourself**: 2,272c (~9 Div) and it picks a random mod. Buy a fractured base instead.

## Risks

- **Bad luck in route B**: 1 craft in 10 costs more than ~20 Div. Stop-loss: past ~10 Div spent, compare with buying the finished item.
- **Eldritch dominance** is an assumption (single Exarch implicit = dominant). Test with one Eldritch Exalt before stocking up.
- **Prices**: Deafening Essence of Loathing (9.94c) is most of route A's cost. Buy in bulk on the Currency Exchange.

## What is not modelled

- Route B's Eldritch steps aren't in `poecraft odds`; the scratch script uses the engine's pick logic for them.
- Flat ES T3's 75–76 share assumes integer rolls are equally likely.
- The value of the fractured base (route A) isn't priced: check trade.
- Eldritch implicits and the base's other mods are ignored (they don't change these odds).

## Sources

- Mod weights and Essence tiers: Craft of Exile data via poecraft.
- Bench crafts and lock costs: poedb Crafting Bench (`python3 -m poecraft bench "Energy Shield" --class "Body Armour"`).
- Prices: poe.ninja, Covens, 2026-12-16.
