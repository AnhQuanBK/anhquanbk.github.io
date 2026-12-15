# Craft plan: <item name and goal>

<!--
Copy this file to plans/<short-name>.md and fill every field.
Every chance and cost comes from `python3 -m poecraft ...`; paste the command next to the number,
so anyone can rerun it after prices or the patch change.
Keep "Written for" honest: a plan is only valid for that patch.
-->

| | |
|---|---|
| Written for | PoE 1 patch 3.30 (Covens of Umbra), <date> |
| Prices | poe.ninja, <league>, <date and time> (1 Divine = <n> Chaos) |
| Play mode | Trade (the project default: prices from poe.ninja, buy-vs-craft check) |
| Status | Draft / Tested in game / Outdated |

## Goal

What the finished item looks like. Mark each line as **must have** or **nice to have**.

| Side | Mod | Minimum | Tier | Must have? |
|---|---|---|---|---|
| Prefix | | | | |
| Suffix | | | | |

**Buy instead?** Price of a finished item like this on trade: <n> Divine. Average cost to craft it: <n> Divine. If buying is cheaper, buy it.

## Base

| | |
|---|---|
| Base item | |
| Item level | Lowest that allows every target tier: <n>. Recommended: <n> (why) |
| Influence / fractured | |
| Where to get it | |
| Price | |

## Summary

| | Average | Budget for 90% |
|---|---|---|
| Total cost | | |
| Total tries (most clicks) | | |

## Steps

Repeat this block for each step.

### Step N: <method> until <stop condition>

- **Do**: the exact action (orb, essence, bench option and its recipe location).
- **Stop when**: the exact condition. Check it after every try.
- **Chance per try**: n% → average n tries; 90% done by n tries.
- **Cost per try**: n Chaos → average n, 90% budget n.
- **Command**: `python3 -m poecraft odds "<base>" --method ... --want ...`
- **If it fails**: what the item looks like after a miss and what to do next (keep going, or go back to a step).
- **Traps**: things that waste currency or break the item.

## Risks

- What can go wrong that the numbers don't show (bad luck, price changes, a mechanic not modelled).
- Stop-loss: the point where you should stop and buy instead.

## What is not modelled

List anything the calculator skips for this plan (e.g. bench meta-crafts, Eldritch implicits, Recombinators), so the reader knows which numbers are estimates.

## Sources

- Mod weights: Craft of Exile data (via poecraft), cross-checked with poedb.
- Bench costs: poedb Crafting Bench (`python3 -m poecraft bench ...`).
- Prices: poe.ninja.
