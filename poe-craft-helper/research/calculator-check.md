# Calculator check against Craft of Exile

Checked on 2026-12-15, patch 3.30 (Covens), on a **Stygian Vise, item level 86**, using the Craft of Exile (CoE) calculator at craftofexile.com.

## Results

| Case | CoE | poecraft | Exact | Verdict |
|---|---|---|---|---|
| Weight totals: prefixes / suffixes | 51,550 / 67,000 | 51,550 / 67,000 | — | Same |
| Chaos → life T1 (130–144) | 3.829% | 3.829% (1M tries, 3.790–3.867%) | — | Same |
| Chaos → life T3+ and cold res T3+ | 1.155% | 1.163% (1M tries, 1.141–1.184%) | — | Same |
| Chaos → life T3+, cold T3+ and fire T3+ | 0.087% | 0.090% (2M tries, 0.086–0.094%) | — | Same |
| Chaos → life T3+ and (cold **or** fire) T3+ | 2.311% | 2.233% (1M tries, 2.203–2.262%) | 2.223% from CoE's own numbers | **CoE is too high** |
| Pristine + Scorched fossils → life T3+ | 26.485% | 27.323% (400k tries) | 27.330% | **CoE is too low** |
| Weight table under Pristine + Scorched | 148,550 / 212,000 | 148,550 / 212,000 | — | Same |

"Exact" means every possible roll order was worked through: the `exact_reroll` check in [tests/test_engine.py](../tests/test_engine.py), which shares no code with the simulator. For the "or" case, the exact number comes from inclusion–exclusion on CoE's own results: 2 × 1.155% − 0.087% = 2.223%.

## Why they differ

- **"Either" targets.** In CoE, mods in the same requirement group ("G1") are alternatives. CoE adds their chances: 2.311% ≈ 2 × 1.155%. It never subtracts the items that roll both, so it overcounts. poecraft's `A|B` target counts each item once.
- **Fossils with a dominant mod.** CoE doesn't simulate rolls. Its calculator uses fixed formulas (`affNumProbs` in `packages/package.js`) that treat the prefix share of the pool (x) as constant. In the game, a mod's group leaves the pool once it rolls. That matters little for plain Chaos, but here Pristine makes life 67% of all prefix weight. Once life rolls, the real prefix share drops sharply. poecraft picks mods one at a time, as the game does, so it gets 27.33%.

## What this means

- For plain Chaos, Alchemy and Essence rerolls, the two tools agree within simulation noise. CoE is fine for a quick look.
- When one mod dominates the weights (most fossil combinations), or the target is "one of several mods", use poecraft's number. CoE can be off by a few percent of the chance.
- These checks need the setup URL. CoE puts it in the page address: `req={"<mod id>":{"l":<tier item level>,"g":<group>}}`. Mod IDs are the same in both tools (life 1775, fire res 1628, cold res 684, lightning res 1966 on belts).
