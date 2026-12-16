# Craft plan: Focused Amulet with T1 Life, +1 to all Skill Gems and T1 Global Crit Multiplier

| | |
|---|---|
| Written for | PoE 1 patch 3.30 (Covens of Umbra), 2026-12-16 |
| Prices | poe.ninja, Covens, 2026-12-16 (1 Divine = 249.1 Chaos) |
| Play mode | Trade (prices from poe.ninja, buy-vs-craft check) |
| Status | Draft. Single-step odds from poecraft; multi-step totals are hand estimates. Not crafted in game. |

## Goal

The base doubles every explicit mod (100% increased Explicit Modifier magnitudes), so the finished item reads about **+230–258 Life, +2 to all Skill Gems, +70–76% Global Crit Multiplier**.

| Side | Mod | Minimum | Tier | Must have? |
|---|---|---|---|---|
| Prefix | +# to maximum Life | 115 (shows 230) | T1 (115–129) | Must |
| Prefix | +1 to Level of all Skill Gems | 1 (shows +2) | only tier, weight **50** | Must |
| Suffix | +#% to Global Critical Strike Multiplier | 35 (shows 70) | T1 (35–38) | Must |

A rare Focused Amulet holds **exactly 2 prefixes + 1 suffix**, so the goal fills every slot. That one fact shapes the whole plan: there is **no spare slot for a bench craft or a lock** once the item is finished, and every lock craft takes the slot you're trying to fill.

**Buy instead?** Check trade first: Focused Amulet, `+1 to Level of all Skill Gems`, `maximum Life ≥ 230`, `Global Critical Strike Multiplier ≥ 70`. Also check near-misses (T2 Life, or a different suffix) — those are far cheaper. Every crafting route below averages **hundreds of Divine**. If a finished one is listed under ~150 Div, buy it.

## Why it is this hard

| Blocked tool | Why |
|---|---|
| Fracturing Orb | Needs 4+ mods; this base has at most 3 |
| Alteration / Regal / Imprint / magic-item bench | A magic Focused Amulet can't hold mods |
| Awakener's Orb | None of the three mods is an influenced mod on amulets |
| "Prefixes Cannot Be Changed" while rolling the suffix | The lock *is* a suffix craft: it uses the only suffix slot |
| Eldritch currency | Not usable on amulets |
| Chaos spam for everything | All three at once is effectively 0%; just the two prefixes is 0.002% (~50,000c) |

The weight-50 gem mod is the bottleneck: **0.115% per Alchemy + Scour** (~700c average).

## Base

| | |
|---|---|
| Base item | Focused Amulet (Experimented base, drop level 80) |
| Item level | **86+** (T1 Life and T1 crit multi need ilvl 86 in CoE data) |
| Influence / fractured | None |
| Where to get it | Rare drops (since 3.30, tier-gated, rare), Heist Curio Displays, *One Last Score* / *Auspicious Ambitions* cards |
| Price | Not in our poe.ninja cache; check trade. You need **many** bases for every route |

## Summary (hand estimates)

| Route | Average | Notes |
|---|---|---|
| 1. Buy | trade price | Almost certainly cheapest |
| 2. Recombine two halves | ~150–400 Div | Only route that delivers all three without a ruinous last step |
| 3. Lock + Harvest for the prefixes only | ~145 Div for Life + gem + **random** suffix | The crit suffix still has no safe finish; use only if you accept a different suffix |

## Route 2: build two halves, then recombine

### Step 2.1: Item A, the gem half

- **Do**: Orb of Alchemy, then Orb of Scouring, repeat, on an ilvl 86 Focused Amulet.
- **Stop when**: `+1 to Level of all Skill Gems` appears. Keep whatever else rolled; don't strip it (see 2.3 for why the extra prefix helps).
- **Chance per try**: 0.115% → average 870 tries; 90% done by 2,002.
- **Cost per try**: 0.8c → average ~700c (2.8 Div), 90% budget 1,615c (6.5 Div).
- **Command**: `python3 -m poecraft odds "Focused Amulet" --ilvl 86 --method alch --want "+# to Level of all Skill Gems"`
- **Bonus**: if the other prefix is T1 Life (~2% of gem hits), you've skipped Route 2's hardest part; go to "If A already has Life + gem" below.
- **Traps**: Chaos costs a little more per hit (0.118%, ~850c). Faceted Fossil raises the gem weight 10× (1.04%) but costs 221c per try (~85 Div average) — worse.

### Step 2.2: Item B, the Life + crit half

- **Do**: Alchemy + Scour on a second ilvl 86 Focused Amulet.
- **Stop when**: T1 Life (115–129) **and** T1 crit multi (35–38).
- **Chance per try**: 0.021% → average 4,706; 90% by 10,835.
- **Cost**: average ~3,800c (15 Div), 90% budget 35 Div. Check trade for a Focused Amulet with these two mods first; it may be cheaper.
- **Command**: `python3 -m poecraft odds "Focused Amulet" --ilvl 86 --method alch --want "+# to maximum Life@T1" --want "+#% to Global Critical Strike Multiplier@T1"`

### Step 2.3: Recombine A + B

- **Do**: Recombinator, A and B, both ilvl 86 (the result keeps the chosen base's ilvl).
- **Prefix pool**: {gem, A's other prefix, Life, B's other prefix} = 4. From the 3.30 tables (pool 4: keep 2 = 60%, keep 3 = 30%): keep exactly gem + Life ≈ 60% × 1/6 = **10%**. If a "keep 3" result is trimmed to the base's 2-prefix cap at random, add about 5% → **~15%**. How the cap applies is **[unverified]**.
- **Suffix pool**: {A's suffix, crit T1} = 2 → keeps one ~81% of the time, half of those crit → **~42%**.
- **Success per recombine**: **~4–6%** → 16–25 recombines.
- **Cost per recombine**: A (~2.8 Div) + B (~15 Div) + gold + Thaumaturgic Dust (unknown) ≈ **18 Div**, so **~300–450 Div without recycling**.
- **Recycling cuts this a lot**: about half of failed results still hold the gem mod (a new Item A for free), and some hold Life + crit (a new Item B). Re-feed them. Realistic total: **~150–250 Div [estimate]**.
- **If it fails**: sort the result — gem mod → reuse as A; T1 Life + T1 crit → reuse as B; else vendor.
- **Traps**:
  - Don't strip A or B down to one prefix each: a 2-prefix pool keeps both only **4%** in 3.30.
  - Padding with matching bench crafts (old "pool of 4" trick, ~40%) can't be used here: the base has no free prefix slot, and the 3.30.0e fix may have made those crafts exclusive anyway.
  - Confirm both items are ilvl 86+ before recombining.

### If A already has Life + gem (lucky 2.1)

The item is {gem, T1 Life, random suffix}. Don't try to fix the suffix directly (see Risks). Use it as A against a cheap crit donor **C = {any prefix, open, T1 crit}**: prefix pool 3 → gem + Life kept ~43% × 1/3 ≈ **14%**, suffix ~42% → ~6% per try, and C is cheap (Alchemy until T1 crit multi ~1%, then Annul the second prefix). Each failure costs this rare item, so only do it if the item isn't worth more sold as-is.

## Route 3: lock the gem, Harvest for Life (prefixes only)

Use this when you'll accept any suffix (or plan to sell/recombine the result).

### Step 3.1: Gem base, stripped to the gem mod alone

- **Do**: Step 2.1, then **Orb of Annulment** twice to remove the other prefix and the suffix.
- **Chance**: the gem survives both Annuls **1/3** of the time (2/3 × 1/2). Average ~3 gem bases ≈ **2,150c (8.6 Div)** per clean {gem, open, open} item.

### Step 3.2: Lock + Harvest Reforge Life

- **Do**:
  1. Bench **"1 Prefix Modifiers cannot be changed"** (1 Divine, Sanctuary recipe). With one prefix on the item it locks the gem for sure. It takes the open **suffix** slot.
  2. Horticrafting: **Reforge a Rare item, including a Life modifier** (75 Wild Lifeforce, ~4c). Harvest reforges respect the lock.
- **Stop when**: the new prefix is T1 Life.
- **Chance per try**: 4.73% (T1 Life *and* T1 crit multi together: only 0.027%).
- **Command**: `python3 -m poecraft odds "Focused Amulet" --ilvl 86 --method harvest --tag Life --keep "+# to Level of all Skill Gems" --want "+# to maximum Life@T1"`
- **If it fails**: the lock is gone and the item is {gem, junk, junk}. Go back to the two Annuls in 3.1 (gem survives 1/3).
- **Per clean gem base**: success ≈ 0.0473 / (0.0473 + 0.953 × 2/3) ≈ **6.9%** → ~14.5 clean bases × 8.6 Div + ~21 locks ≈ **~145 Div [estimate]**.
- **Traps**:
  - Never bench the 1-prefix lock with **two** prefixes on the item: it locks one **at random**.
  - Don't use Exalt + Annul instead: with the lock in place an Annul can remove the lock craft itself, so the gem survives each miss only ~75% of the time → ~4.4% per clean base, worse.
  - Wolf / Lynx Alpha don't help: Wolf removes the only suffix (your lock), Lynx removes a random prefix (50% the gem).

## Risks

- **The suffix has no safe finish.** With both prefixes done, any fix (Exalt 0.8%, or "2 Prefix lock" + Harvest Reforge Critical 8.25%) is one-shot: a miss needs an Annul that hits a prefix 2 times in 3. That's why Route 2 gets the crit suffix through the Recombinator.
- **Recombinator numbers are community tests** (~300 recombines per row) and may be off by several points. The 2-prefix cap with a "keep 3" roll is untested.
- **Annul vs. crafted locks**: partial locks protect against Annulment ([poe1-crafting.md](../research/poe1-crafting.md)); whether the Annul can hit the lock craft itself is assumed yes **[unverified]**.
- **Stop-loss**: if you've spent ~100 Div and don't have a {gem + T1 Life} item yet, stop and buy.

## What is not modelled

- Recombinator gold / Thaumaturgic Dust cost, and recycling of failed results (both lower the Route 2 total).
- Focused Amulet base price (not in our cache) — you need dozens of bases.
- The lock craft itself (`--keep` stands in for it) and Annulment luck.
- How an Item A / B could be bought on trade instead of crafted.

## How existing ones were probably made

Most Focused Amulets like this predate 3.30's Recombinator nerf: in 3.23–3.29 two single-mod items combined into a 2-mod result ~33% of the time (now 4%), and padding to a pool of 4 gave ~40%. Before 3.27, a bug also let Focused / Simplex Amulets be Magic with mods, which allowed Alteration spam and Regals. Neither shortcut exists in 3.30.

## Sources

- Mod weights and tiers: Craft of Exile data via poecraft ([focused-amulet.md](../research/focused-amulet.md)).
- Bench lock costs: `python3 -m poecraft bench "Cannot Be Changed" --class Amulet`.
- Recombinator odds and 3.30 changes: [recombinators.md](../research/recombinators.md).
- Wolf / Lynx Alpha: [beastcrafting.md](../research/beastcrafting.md).
- Prices: poe.ninja, Covens, 2026-12-16.
