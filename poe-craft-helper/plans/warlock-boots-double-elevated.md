# Craft plan: Warlock Boots with Elevated Tailwind, Elevated Cooldown Recovery and T1–2 Intelligence

| | |
|---|---|
| Written for | PoE 1 patch 3.30 (Covens of Umbra), 2026-12-16 |
| Prices | poe.ninja, Covens, 2026-12-16 (1 Divine = 249.1 Chaos) |
| Play mode | Trade |
| Goal of this plan | **Speed**, not lowest cost: buy every piece that can be bought, and spend currency to skip slow steps |
| Status | Draft. Numbers checked; not yet crafted in game. |

## Goal

| Side | Mod | Minimum | Tier | Must have? |
|---|---|---|---|---|
| Suffix | You have Tailwind if you have dealt a Critical Strike Recently, (10–25)% increased Effect of Tailwind on you | Elevated | Hunter, Elevated | Must |
| Suffix | (16–20)% increased Cooldown Recovery Rate | Elevated | Shaper or Crusader, Elevated | Must |
| Suffix | +# to Intelligence | 43 | T2 (43–50) or T1 (51–55, ilvl 82+) | Must |
| Prefixes | anything (movement speed, life, ES) | — | — | Nice to have; finish last |

All three must-have mods are **suffixes**, so the suffix side ends up full. That one fact shapes the whole plan.

**Buy instead?** Search trade first (filters below). A finished pair, if listed, is the fastest route by far.

## How the mods work (checked against the data)

| Mod | Influence | Weight | Tiers | Note |
|---|---|---|---|---|
| Tailwind on crit | Hunter only | 100 (very rare) | 1 | Any roll is T1, so one Orb of Dominance success makes it Elevated |
| Cooldown Recovery 10–15% | Shaper | 500 | 1 | Any roll is T1: **prefer Shaper** |
| Cooldown Recovery 6–10 / 11–15% | Crusader | 500 / 500 | 2 | Needs T1 (11–15) before elevating |
| +# to Intelligence | normal mod | 1,000 per tier | 9 | T2 43–50 (ilvl 74), T1 51–55 (ilvl 82) |

- The two Elevated mods come from **different influences**, so they can only meet through an **Awakener's Orb**. The Awakener keeps one influenced mod from each item and rerolls everything else, so the Intelligence **must be added after** the Awakener.
- The Awakener's **donor** can be **any boots base** (same item class), which makes the Tailwind piece much easier to buy. The **receiver** keeps its base, so it must be a Warlock Boots of ilvl 82+.
- ★ **[3.30] Partial locks are random when the side has more mods than the lock covers.** "2 Suffix Modifiers cannot be changed" on an item with **exactly 2 suffixes** protects both. With 3 suffixes it protects 2 at random, and no indicator shows which. (expcarry metacrafting guide, citing GGG's Covens FAQ; also in [influence-orbs.md](../research/influence-orbs.md).) The lock is itself a **prefix**.
- So once the item has the two Elevated suffixes plus **one unwanted suffix**, there is **no safe way to remove the unwanted one**: every tool (Annulment, Farric Wolf Alpha, partial lock + Scour/reforge, Orb of Dominance) keeps both Elevated mods only about 1 time in 3. The plan is built to avoid that state, and to sell out of it if it happens.

## Summary

| Route | Speed | Currency (average) |
|---|---|---|
| **0. Buy finished** | Minutes | Trade price |
| **1. Buy double-Elevated boots with an open suffix, finish the Intelligence** | 1 session | ~5.3 Div per try, 19.8% per try (plus resale loss on misses) |
| **2. Buy single-Elevated pieces → Awakener → finish** | 1–2 sessions | ~2.8 Div + pieces + route 1's finish |
| 3. Elevate the pieces yourself | Slowest | +~8.6 Div per Elevated mod (2 Orbs of Dominance on average) + bases |

## Route 0: trade searches (do these first)

1. **Finished item**: Warlock Boots, Hunter influence + (Shaper or Crusader) influence, stat filters: "You have Tailwind if you have dealt a Critical Strike Recently", "#% increased Effect of Tailwind on you", "#% increased Cooldown Recovery Rate" ≥ 16, "+# to Intelligence" ≥ 43.
2. **Route 1 input**: same, but without Intelligence, and check by hand that the item has **only 2 suffixes** (open suffix) and **at least one open prefix**.
3. **Route 2 inputs**:
   - Donor: **any** boots, Hunter influence, Elevated Tailwind, and **no other Hunter mod**.
   - Receiver: **Warlock Boots, ilvl 82+**, Shaper or Crusader influence, Elevated Cooldown Recovery (16–20%), and **no other influenced mod**.
   - Hover each item and count its influenced mods. With two or more, the Awakener keeps one at random.

## Route 2: Awakener's Orb

### Step 2.1: Awakener's Orb (once)

- **Do**: right-click the Awakener's Orb (703c, 2.82 Div), click the **donor** (Tailwind boots, destroyed), then the **receiver** (Warlock Boots with Elevated Cooldown Recovery, kept).
- **Result**: Warlock Boots with both influences, both Elevated mods (different mod groups: TailwindOnCriticalStrike and CooldownRecovery, so neither is thrown away), and new random mods.
- **Then read the suffixes** and pick the branch:

| After the Awakener | What to do |
|---|---|
| A. 3rd suffix is Intelligence ≥ 43 | Done with suffixes. Go to "Prefixes". |
| B1. Only 2 suffixes, **at least 1 open prefix** | Step 2.2 |
| B2. Only 2 suffixes, **3 prefixes** | One Orb of Annulment: 60% it removes a prefix (go to B1), **40% it removes an Elevated mod**. Fast but risky; selling and buying a B1 item is safer. |
| C. 3rd suffix is something else | No safe fix (see above). **Sell it** (it is still a double-Elevated pair) and buy a B1 item, or gamble at ~1 in 3. |

How often each branch happens isn't known: the Awakener's mod count isn't published.

### Step 2.2: lock the two Elevated suffixes, then one Attribute reforge

- **Do**:
  1. Bench: **"2 Suffix Modifiers cannot be changed"** (2 Divine, Citadel recipe). The item has exactly 2 suffixes, so both Elevated mods are protected. It takes a prefix slot.
  2. Horticrafting: **Reforge a Rare item, including an Attribute modifier** (2 Crystallised Rancour, 408c each, ~3.28 Div).
- **Why it works**: the reforge keeps the locked suffixes and rerolls everything else. The forced Attribute mod can only go into the one open suffix slot, so the third suffix is always an attribute mod.
- **Stop when**: the third suffix is **+# to Intelligence ≥ 43**.
- **Chance**: **19.8%** for T1–2 (10.1% for T1). Same for Hunter + Shaper and Hunter + Crusader.
- **Cost per try**: ~5.3 Div (lock + reforge).
- **Command**: `python3 -m poecraft odds "Warlock Boots" --ilvl 86 --influence Hunter,Shaper --method harvest --tag Attribute --keep "Tailwind" --keep "Shaper:Cooldown Recovery Rate" --want "Intelligence@T2"`
- **If it fails**: the item is now in branch C (third suffix is Str, Dex or low Int). Sell it and buy the next B1 item. **Each try costs one item's resale loss** on top of the 5.3 Div, which is why the finished item on trade is usually the better deal.
- **Traps**:
  - Never lock with 3 suffixes on the item: the lock then protects 2 of them at random.
  - The reforge also rerolls all prefixes (and removes the lock). That's fine: prefixes come last.
  - The Rancour cost of the Attribute reforge comes from poedb's row order and is less certain. Check it at the Horticrafting Station before buying Rancour.
  - Don't use an Exalted Orb instead: only 3.1% for T1–2 Intelligence (`--method exalt`), and a miss is branch C.

## Route 3: make the Elevated pieces yourself

Use this only when route 2's pieces aren't on trade.

### Step 3.1: Elevated Cooldown Recovery (receiver)

- **Buy**: Warlock Boots, ilvl 82+, Shaper influence, with **Shaper Cooldown Recovery (10–15%)** and **exactly one other Shaper mod** as fodder (e.g. Unaffected by Burning Ground or Chilled Ground). Shaper's version has one tier, so any roll is ready to elevate.
- **Do**: Orb of Dominance (1,070c, 4.30 Div).
- **Chance**: 50%. It upgrades one of the two influenced mods and removes the other.
  - Success: Elevated Cooldown Recovery, fodder gone: exactly one influenced mod, ready to be the receiver.
  - Fail: Cooldown Recovery removed. Buy the next base.
- **Average**: 2 Orbs (~8.6 Div) + 2 bases. 90% done by 4 Orbs.

### Step 3.2: Elevated Tailwind (donor)

- **Buy**: **any** boots with Hunter influence, Tailwind on crit, and **exactly one other Hunter mod**. Tailwind has weight 100, so buying it beats rolling it.
- **Do**: Orb of Dominance, 50%, as in step 3.1.
- **Average**: 2 Orbs (~8.6 Div) + 2 bases.

Then do route 2.

## Prefixes (optional, last)

Once all three suffixes are right, nothing on the suffix side needs to change again:
1. Bench **"Suffix Modifiers cannot be changed"** (4 Div + 4 Blessed; a prefix, needs an open prefix), which now protects all three suffixes.
2. Harvest reforge **Speed** (movement speed) or **Life**/**Defences**; the suffixes stay.
3. Bench-craft the last open prefix.

## Risks

- **Branch C after the Awakener** loses the craft. It can't be avoided, only sold out of.
- **Each failed Intelligence reforge** also ends in branch C. Expect ~5 tries (90% by 11), each with a resale loss. Stop-loss: past ~25 Div spent on the finish, buy the finished item.
- **Orb of Dominance misses** (route 3) cost the base and its mod each time.
- **Partial-lock behaviour** comes from one guide citing GGG's FAQ. Test "2 Suffix Modifiers cannot be changed" + reforge on a cheap rare boots with exactly 2 suffixes first.

## What is not modelled

- How many random mods the Awakener adds, so the chances of branches A, B1, B2 and C.
- Trade prices of the Elevated pieces and the finished item (check live).
- Resale value of a branch-C item.
- The engine treats the locked suffixes as `--keep`; the lock craft itself isn't modelled.

## Sources

- Mod weights, tiers and Elevated values: Craft of Exile data via poecraft.
- Bench lock costs: poedb Crafting Bench (`python3 -m poecraft bench "Cannot Be Changed" --class Boots`).
- Prices: poe.ninja, Covens, 2026-12-16.
- Partial locks: [expcarry: PoE 1 advanced metacrafting guide](https://expcarry.com/poe-1-advanced-metacrafting-guide); [poedb 3.30.0 notes](https://poedb.tw/us/Version_3.30.0).
- Elevated boots workflow (lock suffixes, then Harvest reforge the open suffix): [Maxroll: Cooldown Reduction / Onslaught / Elusive influenced boots](https://maxroll.gg/poe/crafting/cooldown-reduction-onslaught-elusive-influenced-boots) (3.24).
- Awakener's Orb and Orb of Dominance rules: [influence-orbs.md](../research/influence-orbs.md).
