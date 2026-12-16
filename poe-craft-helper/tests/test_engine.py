"""Checks for the odds engine.

Run:  python3 -m unittest discover -s tests -v

Needs the Craft of Exile cache (python3 -m poecraft fetch). Some expected numbers
are patch data (3.30 Stygian Vise weights, cross-checked against poedb); if a
future patch changes belt mods, update them.
"""

import math
import random
import unittest
from functools import lru_cache

from poecraft.data import CACHE_DIR, Game
from poecraft.engine import (
    MAGIC_COUNTS,
    RARE_COUNTS,
    affix_limits,
    limit_note,
    Setup,
    build_pool,
    candidates,
    essence_mod,
    parse_keep,
    parse_target,
    pick,
    run,
)

HAVE_DATA = (CACHE_DIR / "data.json").exists()


def exact_reroll(pool, target, limits, counts):
    """Exact chance that a fresh reroll hits one target (independent of the simulator).

    Walks every pick sequence: at each step a mod is chosen by total weight among
    mods that still fit; the target is hit when its mod is picked at a good tier.
    """
    entries = pool.entries
    (ids, max_tier), = target.options  # single-option targets only
    hit_w = []
    for e in entries:
        hit_w.append(sum(w for t, w in zip(e.tiers, e.weights) if e.mod.id in ids
                         and (max_tier is None or t.number <= max_tier)))

    @lru_cache(maxsize=None)
    def g(chosen: frozenset, remaining: int) -> float:
        if remaining == 0:
            return 0.0
        p = sum(1 for i in chosen if entries[i].prefix)
        s = len(chosen) - p
        groups = set()
        for i in chosen:
            groups |= entries[i].mod.groups
        cands = [
            i for i, e in enumerate(entries)
            if i not in chosen
            and not (e.prefix and p >= limits[0])
            and not (not e.prefix and s >= limits[1])
            and not (e.mod.groups & groups)
        ]
        total = sum(entries[i].total for i in cands)
        if total <= 0:
            return 0.0
        prob = 0.0
        for i in cands:
            w = entries[i].total
            h = hit_w[i]
            prob += h / total + (w - h) / total * g(chosen | {i}, remaining - 1)
        return prob

    wsum = sum(w for _, w in counts)
    return sum(w / wsum * g(frozenset(), n) for n, w in counts)


@unittest.skipUnless(HAVE_DATA, "run `python3 -m poecraft fetch` first")
class EngineTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.game = Game.load(live_prices=False)
        cls.vise = cls.game.item("Stygian Vise")

    def test_belt_weights_match_poedb(self):
        # poedb Belts page (3.30.0F): base prefix total 51550, base suffix total 67000.
        pool = build_pool(self.game, self.vise, 86)
        pre = sum(e.total for e in pool.entries if e.prefix)
        suf = sum(e.total for e in pool.entries if not e.prefix)
        self.assertEqual(pre, 51550)
        self.assertEqual(suf, 67000)
        life = [e for e in pool.entries if e.mod.text == "+# to maximum Life"][0]
        best = min(life.tiers, key=lambda t: t.number)
        self.assertEqual((best.number, best.ilvl, best.values), (1, 64, "[[130,144]]"))

    def test_item_level_limits_tiers(self):
        # Belt life: T1 needs item level 64, T2 needs 54.
        for ilvl, best in ((64, 1), (60, 2), (53, 3)):
            pool = build_pool(self.game, self.vise, ilvl)
            life = [e for e in pool.entries if e.mod.text == "+# to maximum Life"][0]
            self.assertEqual(min(t.number for t in life.tiers), best, ilvl)

    def test_target_text_matching(self):
        t = parse_target(self.game, self.vise, "maximum Life")
        mods = {m.text for m in self.game.mods_for_base(self.vise.base_id) if m.id in t.mod_ids}
        self.assertEqual(mods, {"+# to maximum Life"})
        t = parse_target(self.game, self.vise, "Cold Resistance")
        mods = {m.text for m in self.game.mods_for_base(self.vise.base_id) if m.id in t.mod_ids}
        self.assertEqual(mods, {"+#% to Cold Resistance"})

    def test_exalt_is_exact_ratio(self):
        setup = Setup(self.game, self.vise, 86)
        setup.keep = [parse_keep(self.game, self.vise, "maximum Life@T1", 86),
                      parse_keep(self.game, self.vise, "Fire Resistance", 86)]
        setup.targets = [parse_target(self.game, self.vise, "Cold Resistance@T2")]
        res = run(setup, "exalt")
        # 2 cold res tiers x 1000 / (prefixes 51550-10000 + suffixes 67000-8000)
        self.assertAlmostEqual(res.p, 2000 / (41550 + 59000), places=12)

    def test_alteration_matches_hand_calculation(self):
        setup = Setup(self.game, self.vise, 86, targets=[parse_target(self.game, self.vise, "maximum Life@T1")])
        res = run(setup, "alt", trials=200_000, seed=11)
        total = 51550 + 67000
        one = 1000 / total
        two = 1000 / total + (67000 / total) * (1000 / 51550)
        expected = (one + two) / 2
        self.assertLess(abs(res.p - expected), 4 * res.std_err)

    def test_chaos_simulation_matches_exact_walk(self):
        target = parse_target(self.game, self.vise, "maximum Life@T2")
        setup = Setup(self.game, self.vise, 86, targets=[target])
        res = run(setup, "chaos", trials=200_000, seed=5)
        pool = build_pool(self.game, self.vise, 86)
        expected = exact_reroll(pool, target, (3, 3), RARE_COUNTS)
        self.assertLess(abs(res.p - expected), 4 * res.std_err, (res.p, expected))

    def test_fossil_simulation_matches_exact_walk(self):
        pristine = self.game.fossil("Pristine")
        target = parse_target(self.game, self.vise, "maximum Life@T1")
        setup = Setup(self.game, self.vise, 86, targets=[target], fossils=[pristine])
        res = run(setup, "fossil", trials=200_000, seed=9)
        pool = build_pool(self.game, self.vise, 86, fossils=[pristine])
        expected = exact_reroll(pool, target, (3, 3), RARE_COUNTS)
        self.assertLess(abs(res.p - expected), 4 * res.std_err, (res.p, expected))

    def test_pristine_multiplies_life_and_blocks_defences(self):
        base = {e.mod.text: e.total for e in build_pool(self.game, self.vise, 86).entries}
        fos = {e.mod.text: e.total for e in build_pool(self.game, self.vise, 86, fossils=[self.game.fossil("Pristine")]).entries}
        self.assertEqual(fos["+# to maximum Life"], 10 * base["+# to maximum Life"])
        self.assertNotIn("+# to Armour", fos)
        self.assertNotIn("+# to maximum Energy Shield", fos)
        self.assertEqual(fos["+# to Strength"], base["+# to Strength"])

    def test_fossil_positive_multipliers_add_up(self):
        # Craft of Exile default: two x10 fossils on one tag give x20, not x100.
        two = build_pool(self.game, self.vise, 86, fossils=[self.game.fossil("Pristine")] * 2)
        base = {e.mod.text: e.total for e in build_pool(self.game, self.vise, 86).entries}
        life = [e for e in two.entries if e.mod.text == "+# to maximum Life"][0]
        self.assertEqual(life.total, 20 * base["+# to maximum Life"])

    def test_essence_levels(self):
        anger = self.game.essence("Anger")
        self.assertEqual(essence_mod(self.game, self.vise, anger, "deafening").tier.values, "[[46,48]]")
        self.assertEqual(essence_mod(self.game, self.vise, anger, "shrieking").tier.values, "[[42,45]]")

    def test_harvest_forces_tag(self):
        setup = Setup(self.game, self.vise, 86, tag=self.game.tag_id("Life"),
                      targets=[parse_target(self.game, self.vise, "maximum Life")])
        res = run(setup, "harvest", trials=5000, seed=3)
        # Life-tagged mods on a belt: flat life, life regen, flask life recovery.
        # The first mod is one of them, so the chance is well above plain chaos.
        chaos = run(setup, "chaos", trials=5000, seed=3)
        self.assertGreater(res.p, chaos.p)

    def test_either_target_and_open_slots(self):
        life = parse_target(self.game, self.vise, "maximum Life@T1")
        either = parse_target(self.game, self.vise, "Cold Resistance@T2|Lightning Resistance@T2")
        cold = parse_target(self.game, self.vise, "Cold Resistance@T2")
        keep = [parse_keep(self.game, self.vise, "maximum Life@T1", 86),
                parse_keep(self.game, self.vise, "Fire Resistance", 86)]
        # Exalt: either cold or lightning T1/T2 = 4000 of the 100550 weight that can be added.
        res = run(Setup(self.game, self.vise, 86, keep=list(keep), targets=[either]), "exalt")
        self.assertAlmostEqual(res.p, 4000 / 100550, places=12)
        # An open suffix after the exalt means the added mod must be a prefix: impossible for a resistance.
        res = run(Setup(self.game, self.vise, 86, keep=list(keep), targets=[cold], open_suffix=2), "exalt")
        self.assertEqual(res.p, 0.0)
        # "Either" is at least as likely as one of them, on the same rolls.
        a = run(Setup(self.game, self.vise, 86, targets=[life, either]), "chaos", trials=50_000, seed=4)
        b = run(Setup(self.game, self.vise, 86, targets=[life, cold]), "chaos", trials=50_000, seed=4)
        self.assertGreaterEqual(a.hits, b.hits)

    def test_fossil_reroll_matches_exact(self):
        # Pristine + Scorched, life T3+: exact 27.330%. Craft of Exile's calculator shows
        # 26.485% here because its formulas keep the prefix/suffix share fixed
        # (see research/calculator-check.md); the exact walk and the simulator agree.
        fossils = [self.game.fossil("Pristine"), self.game.fossil("Scorched")]
        pool = build_pool(self.game, self.vise, 86, (), fossils)
        target = parse_target(self.game, self.vise, "maximum Life@T3")
        exact = exact_reroll(pool, target, affix_limits(self.vise, "rare"), RARE_COUNTS)
        self.assertAlmostEqual(exact, 0.27330, places=4)
        res = run(Setup(self.game, self.vise, 86, targets=[target], fossils=fossils), "fossil",
                  trials=100_000, seed=8)
        self.assertLess(abs(res.p - exact), 4 * res.std_err)

    def test_n_of_counts_different_mods(self):
        two = parse_target(self.game, self.vise, "2 of Fire Resistance|Cold Resistance|Lightning Resistance")
        fire = parse_keep(self.game, self.vise, "Fire Resistance", 86)
        cold = parse_keep(self.game, self.vise, "Cold Resistance", 86)
        life = parse_keep(self.game, self.vise, "maximum Life", 86)
        self.assertFalse(two.met([fire, life]))
        self.assertTrue(two.met([fire, cold]))
        # Exalt onto fire + life: any cold or lightning tier completes "2 of".
        res = run(Setup(self.game, self.vise, 86, keep=[fire, life], targets=[two]), "exalt")
        self.assertAlmostEqual(res.p, 16000 / (41550 + 59000), places=12)

    def test_sampler_respects_limits_and_groups(self):
        pool = build_pool(self.game, self.vise, 86)
        rng = random.Random(1)
        for _ in range(2000):
            mods = []
            for _ in range(6):
                r = pick(candidates(pool, mods, (3, 3)), rng)
                if r is None:
                    break
                mods.append(r)
            pre = sum(1 for r in mods if r.prefix)
            self.assertLessEqual(pre, 3)
            self.assertLessEqual(len(mods) - pre, 3)
            groups = [g for r in mods for g in r.mod.groups]
            self.assertEqual(len(groups), len(set(groups)))

    def test_experimented_base_limits(self):
        # "+/-N Prefix/Suffix Modifier(s) allowed" implicits shift the 1+1 / 3+3 limits.
        expected = {
            "Focused Amulet": ((2, 1), (0, 0)),
            "Simplex Amulet": ((1, 2), (0, 0)),
            "Helical Ring": ((1, 4), (0, 2)),
            "Composite Ring": ((6, 0), (4, 0)),
            "Stygian Vise": ((3, 3), (1, 1)),
        }
        for name, (rare, magic) in expected.items():
            item = self.game.item(name)
            self.assertEqual(affix_limits(item, "rare"), rare, name)
            self.assertEqual(affix_limits(item, "magic"), magic, name)
        self.assertIsNone(limit_note(self.vise, "rare"))

    def test_focused_amulet_rerolls(self):
        focused = self.game.item("Focused Amulet")
        fire = parse_target(self.game, focused, "Level of all Fire Skill Gems")
        # Rare reroll: always exactly 2 prefixes + 1 suffix, checked against the exact walk.
        pool = build_pool(self.game, focused, 86)
        exact = exact_reroll(pool, fire, (2, 1), RARE_COUNTS)
        res = run(Setup(self.game, focused, 86, targets=[fire]), "chaos", trials=200_000, seed=2)
        self.assertLess(abs(res.p - exact), 4 * res.std_err, (res.p, exact))
        # Every reroll fills all 3 slots: the prefix side is always full.
        res = run(Setup(self.game, focused, 86, targets=[fire], open_prefix=1), "chaos", trials=5000, seed=2)
        self.assertEqual(res.p, 0.0)
        # Magic Focused Amulets can't have mods.
        self.assertEqual(run(Setup(self.game, focused, 86, targets=[fire]), "alt", trials=2000, seed=2).p, 0.0)
        self.assertEqual(run(Setup(self.game, focused, 86, targets=[fire]), "aug").p, 0.0)
        # Exalt with the suffix full and one prefix open: only prefixes can be added.
        keep = [parse_keep(self.game, focused, "Level of all Skill Gems", 86),
                parse_keep(self.game, focused, "Fire Resistance", 86)]
        res = run(Setup(self.game, focused, 86, keep=keep, targets=[fire]), "exalt")
        pre = sum(e.total for e in pool.entries if e.prefix)
        self.assertAlmostEqual(res.p, 200 / (pre - 50), places=12)
        self.assertIn("2 prefixes + 1 suffix", res.notes[0])

    def test_counts_tables(self):
        self.assertEqual(sum(w for _, w in RARE_COUNTS), 12)
        self.assertTrue(math.isclose(dict(RARE_COUNTS)[4] / 12, 2 / 3))
        self.assertEqual(dict(MAGIC_COUNTS), {1: 1, 2: 1})


if __name__ == "__main__":
    unittest.main()
