# Reflecting Mist (PoE 1, patch 3.30 Covens of Umbra)

Researched 2026-12-16. Main source: the [PoE Wiki page](https://www.poewiki.net/wiki/Reflecting_Mist), saved by hand because the wiki blocks automated fetches. That page was last edited 2026-08-11, during 3.29. Also [poedb](https://poedb.tw/us/Reflecting_Mist) and poe.ninja Covens prices. The 3.30 notes read for [poe1-crafting.md](poe1-crafting.md) don't mention Reflecting Mist. Confidence marks follow [README.md](README.md).

Prices are poe.ninja Covens softcore on 2026-12-16, **1 Divine ≈ 249 Chaos**.

## 1. What it does

- **Use**: right-click the Mist, then left-click a **rare ring or amulet**. **[wiki 3.29]**
- **Result**: the item becomes **two mirrored copies, and you get both**. **[wiki 3.29]**
  - All **explicit** modifiers get **one shared multiplier**, rolled between **1.3x and 1.6x** in 0.01 steps. Implicits are not scaled. **[wiki 3.29]**
  - Each modifier is **positive on one copy and negative on the other**. **[wiki 3.29]**
  - Both copies are **Mirrored**, so neither can be changed again. Finish the item first. **[known]**
  - Quality and enchantments carry over to both copies. **[wiki 3.29]**
- **The split is almost always even.** For a 6-modifier item the chances are about: **[wiki 3.29]** (community data from 3.29)

  | Positive / negative on one copy | Chance |
  |---|---|
  | 6 / 0 | <0.5% |
  | 5 / 1 | ~2.5% |
  | 4 / 2 | ~4.5% |
  | 3 / 3 | ~92.5% |

  Plan on **two copies with 3 positive and 3 negative modifiers each**. A clean copy is a very rare jackpot, not the goal.
- **Hinekora's Lock** works with it. It previews one of the two copies before you commit. **[wiki 3.29]**

### What it can and can't be used on **[wiki 3.29]**

| Allowed | Not allowed |
|---|---|
| Rare rings and amulets | Magic, normal or unique items |
| **Fractured** items | Influenced, Synthesised, Veiled, Corrupted or Mirrored items |
| Special bases (Simplex Amulet, Helical Ring, etc.) | Items with sockets (Unset Ring, Unset Amulet) |

### Stacking with other magnitude boosts **[wiki 3.29]**

- First, each modifier's base value is multiplied by the Mist multiplier and rounded down. This is the value Alt shows.
- Then the item's "increased modifier magnitudes" effects apply on top. Catalyst quality and the implicits on Experimented bases add together for this step.
- Example: **Simplex Amulet** has 100% increased explicit modifier magnitudes, which is about **2.6x–3.2x** overall. **Helical Ring** has 50% increased **suffix** magnitudes. That makes these bases the strongest targets, and they are in the 3.30 drop pool.

## 2. Modifiers with no plain negative

Most modifiers just get a minus sign. Some can't, and turn into a **mirror version** that only Reflecting Mist makes. **[wiki 3.29]** The wiki has a full list under "List of inverted modifiers".

- Added damage becomes added damage to **hits (or attacks) against you**.
- Regeneration and recovery become **life/mana/ES loss**. Life loss can't be turned into ES loss by Zealot's Oath or Pious Path.
- Leech becomes **enemies leeching from you**.
- "Shock nearby enemies when you Focus" becomes "**Shock yourself** when you Focus".
- Recoup just goes negative. It counts as loss over 4 seconds by default.
- Negative global max ES only reduces other global max ES. It never removes base ES from armour or ES from life conversion.

These modifiers **don't change** on either copy: Aspect skill grants, meta-mod crafts ("Can have up to 3 Crafted Modifiers"), and a few crafted or legacy ring and amulet mods.

## 3. Strategy

You get two items with about 3 positive and 3 negative modifiers each, scaled 1.3–1.6x (or much more on Simplex or Helical). It pays off when the **negative halves are harmless or useful** for your build:

- **Harmless negatives**: e.g. -1 to Minimum Frenzy Charges does nothing if you have no other source of minimum charges.
- **Useful negatives**, from the wiki's list:
  - Negative Lightning Resistance, to reach -200% for Doryani's Prototype.
  - Reduced max ES, to refill ES faster for Everlasting Sacrifice.
  - Reduced max mana together with mana regen, against percentage mana loss such as tincture Mana Burn.
  - Increased Effect of Curses on you, for self-cursing with Temporal Chains.
  - Reduced Projectile Speed (Rolling Magma, Spectral Helix) or reduced Area of Effect (Rain of Arrows, Toxic Rain), up to 99%.
  - Shocking yourself on Focus, with Lethe Shade.
  - Small life or ES loss, to stay "while Leeching".
  - Increased mana cost, for mana-stacking or Kitava's Thirst builds.

How to use this when crafting:

- **Roll the item with the split in mind.** Give it 2–3 modifiers you need positive, plus modifiers that are harmless or useful when negative. Prefer modifiers that matter only one way round.
- **Crafted and fractured modifiers count.** A fractured modifier gets reflected too. Meta-mod crafts don't change at all.
- **Sell the other copy.** You get both, and the inverted copy can be valuable to the builds listed above.
- **Use a Hinekora's Lock** on an expensive base to preview one copy first. The beastcraft version only works on magic items, so a real Lock is needed here (~219 Div; see [beastcrafting.md](beastcrafting.md)).
- **It's a gamble, not a fix.** With a 92.5% chance of 3/3, it's only worth it if a 3/3 split is already an upgrade.

## 4. Getting it

- From the **Reflecting Mist encounter** in its Atlas anomaly. **[wiki 3.29]**
- **8× The Lake** divination cards → 1 Reflecting Mist. **[wiki 3.29]**
- Drop level 40, stack size 10. **[poedb]**
- The map encounter (Reflecting Mist object) makes mirrored jewellery with a **higher** average multiplier than the currency. poedb's example gives 1.5x–2.4x, depending on difficulty. **[poedb]**
- **Fading Reflecting Mist** is a separate item with the same text and drop level 1. How it differs is **[unverified]**. The wiki has its own page for it, which wasn't read.

## 5. Patch history **[wiki 3.29]**

- **3.25.0**: added. (The reflecting encounter itself dates back to the Kalandra league.)
- **3.29.0**: average multiplier of the **currency** lowered. Before, it was 1.5x–2.1x in 0.025 steps; now 1.3x–1.6x. The map encounter was not changed.
- **3.30**: no change found in the notes. **[unchanged]**

## 6. Price

| Source | Price | Note |
|---|---|---|
| poe.ninja Covens, 2026-12-16 | **2763c ≈ 11.1 Div** | Up ~22% over the week. Use this one |
| poedb market table | ~11.2 Div | Snapshot on the page |
| Craft of Exile price cache | 212.8c | Stale: it values Divine at 104.9c |

## 7. Not known yet

- Exact 3/3 odds for items with fewer than 6 modifiers. The wiki only gives 6.
- How Fading Reflecting Mist differs.
- Whether 3.30 changed anything not in the patch notes. The wiki page is from 3.29.

## Sources

- [PoE Wiki: Reflecting Mist](https://www.poewiki.net/wiki/Reflecting_Mist) (page edited 2026-08-11; read from a copy saved by the user on 2026-12-16). Its odds and multiplier data come from a [3.29 Reddit data thread](https://www.reddit.com/r/pathofexile/comments/1v5p1bw/329_reflecting_mist_data/)
- [poedb: Reflecting Mist](https://poedb.tw/us/Reflecting_Mist), [poedb: Fading Reflecting Mist](https://poedb.tw/us/Fading_Reflecting_Mist) (read 2026-12-16)
- poe.ninja Covens currency, cached in `.cache/poeninja/Covens/Currency.json`
