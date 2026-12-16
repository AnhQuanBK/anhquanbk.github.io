"""Mod pools and crafting odds for PoE 1.

The rules follow Craft of Exile's model:

* A rare reroll (Chaos, Alchemy, Essence, Fossil, Harvest reforge) gives 4, 5 or 6
  mods with chances 2/3, 1/4, 1/12 (Craft of Exile `affNumProbs`).
* A magic reroll (Alteration, Transmutation) gives 1 or 2 mods, half the time each.
* Bases with "+/-N Prefix/Suffix Modifier(s) allowed" implicits (Heist Experimented
  bases: Focused/Simplex Amulet, Helical/Composite/... Rings) shift the rarity's
  normal limits (1+1 magic, 3+3 rare), never below 0. Picking stops once no slot
  is left, so a Focused Amulet (2+1) always gets exactly 3 mods from a rare reroll
  and a magic one gets none, as the PoE Wiki describes.
* Mods are picked one at a time, weighted, from every mod that still fits:
  the prefix/suffix limit isn't reached and no chosen mod shares a mod group.
  A picked mod's tier is then chosen by tier weight.
* Fossils: positive multipliers on the same tag add up (Craft of Exile's default
  "additive" mode); multipliers below 1 multiply; weight 0 or a blocked tag removes
  the mod. Fossil-only (Delve) mods join the pool for the fossil that grants them.

Rerolls are estimated by simulation; single-mod adds (Exalt, Augment, Regal) are exact.
"""

from __future__ import annotations

import json
import math
import random
import re
from dataclasses import dataclass, field

from .data import INFLUENCES, BaseItem, Essence, Fossil, Game, Mod, Tier

RARE_COUNTS = ((4, 8), (5, 3), (6, 1))
MAGIC_COUNTS = ((1, 1), (2, 1))
ESSENCE_LEVELS = ("deafening", "shrieking", "screaming", "wailing", "weeping", "muttering", "whispering")
RESONATORS = {
    1: "Primitive Chaotic Resonator",
    2: "Potent Chaotic Resonator",
    3: "Powerful Chaotic Resonator",
    4: "Prime Chaotic Resonator",
}
ATTACK_TAG = 3  # Craft of Exile mtype ids
CASTER_TAG = 13
UNSUPPORTED_FOSSILS = {"sanctified", "glyphic", "hollow"}

REROLL_METHODS = ("chaos", "alch", "essence", "fossil", "harvest", "alt")
ADD_METHODS = ("exalt", "aug", "regal")
METHODS = REROLL_METHODS + ADD_METHODS

# Harvest "Reforge a Rare item with random modifiers, including a <tag> modifier".
# Costs from poedb's Horticrafting page (3.30); the Rancour rows are read from poedb's
# row order and are less certain. Keys are Craft of Exile tag names.
HARVEST_REFORGE = {
    "Fire": ("Wild Crystallised Lifeforce", 50),
    "Cold": ("Vivid Crystallised Lifeforce", 50),
    "Lightning": ("Primal Crystallised Lifeforce", 50),
    "Physical": ("Vivid Crystallised Lifeforce", 50),
    "Life": ("Wild Crystallised Lifeforce", 75),
    "Defences": ("Primal Crystallised Lifeforce", 75),
    "Chaos": ("Vivid Crystallised Lifeforce", 100),
    "Attack": ("Wild Crystallised Lifeforce", 75),
    "Caster": ("Primal Crystallised Lifeforce", 75),
    "Speed": ("Vivid Crystallised Lifeforce", 150),
    "Critical": ("Primal Crystallised Lifeforce", 150),
    "Minion": ("Crystallised Rancour", 3),
    "Elemental": ("Crystallised Rancour", 1),
    "Attribute": ("Crystallised Rancour", 2),
    "Mana": ("Crystallised Rancour", 2),
    "Drop": ("Crystallised Rancour", 1),
}

METHOD_COST = {
    "chaos": [("Chaos Orb", 1)],
    "alch": [("Orb of Alchemy", 1), ("Orb of Scouring", 1)],
    "alt": [("Orb of Alteration", 1)],
    "exalt": [("Exalted Orb", 1)],
    "aug": [("Orb of Augmentation", 1)],
    "regal": [("Regal Orb", 1)],
}


class CraftError(ValueError):
    """A setup that can't be crafted as asked (bad spec, impossible combination)."""


# --------------------------------------------------------------------------- rolled mods


@dataclass(frozen=True)
class Rolled:
    mod: Mod
    tier: Tier

    @property
    def prefix(self) -> bool:
        return self.mod.affix == "prefix"

    def describe(self) -> str:
        return f"{self.mod.text}  T{self.tier.number} ({fmt_values(self.tier.values)}) [{self.mod.source} {self.mod.affix}]"


def fmt_values(values: str) -> str:
    """'[[130,144]]' -> '130-144'; '[[1,2],[3,4]]' -> '1-2 / 3-4'; '[5]' -> '5'."""
    try:
        parts = json.loads(values)
    except (ValueError, TypeError):
        return values or ""
    out = []
    for part in parts if isinstance(parts, list) else [parts]:
        if isinstance(part, list) and len(part) == 2 and part[0] != part[1]:
            out.append(f"{part[0]}-{part[1]}")
        elif isinstance(part, list) and part:
            out.append(str(part[0]))
        else:
            out.append(str(part))
    return " / ".join(out)


def side_counts(mods: list[Rolled]) -> tuple[int, int]:
    p = sum(1 for r in mods if r.prefix)
    return p, len(mods) - p


def used_groups(mods: list[Rolled]) -> set[str]:
    groups: set[str] = set()
    for r in mods:
        groups |= r.mod.groups
    return groups


ALLOWED_RE = re.compile(r"^([+-]\d+) (Prefix|Suffix) Modifiers? allowed$")


def allowed_shift(item: BaseItem) -> tuple[int, int]:
    """(prefix, suffix) change to the affix limits from the base's implicits."""
    shift = {"Prefix": 0, "Suffix": 0}
    for imp in item.implicits:
        m = ALLOWED_RE.match(imp.strip())
        if m:
            shift[m[2]] += int(m[1])
    return shift["Prefix"], shift["Suffix"]


def affix_limits(item: BaseItem, rarity: str) -> tuple[int, int]:
    if item.group in ("Jewels", "Cluster Jewels"):
        raise CraftError("Jewels follow different affix rules (2+2, 3-4 mods) and aren't supported yet.")
    base = 1 if rarity == "magic" else 3
    dp, ds = allowed_shift(item)
    return max(0, base + dp), max(0, base + ds)


def limit_note(item: BaseItem, rarity: str) -> str | None:
    """A note when this base doesn't use the normal limits, else None."""
    if allowed_shift(item) == (0, 0):
        return None
    p, s = affix_limits(item, rarity)
    plural = lambda n, word: f"{n} {word}" + ("" if n == 1 else "es")  # noqa: E731
    note = f"{item.name}: a {rarity} item holds at most {plural(p, 'prefix')} + {plural(s, 'suffix')}"
    if rarity == "rare" and p + s < 6:
        note += f"; a rare reroll gives at most {p + s} mods"
    if p + s == 0:
        note += "; it can't have any mods"
    return note + "."


# --------------------------------------------------------------------------- pool


@dataclass
class Entry:
    mod: Mod
    prefix: bool
    tiers: list[Tier]
    weights: list[float]
    total: float


@dataclass
class Pool:
    entries: list[Entry]
    notes: list[str] = field(default_factory=list)

    @property
    def total(self) -> float:
        return sum(e.total for e in self.entries)


def fossil_multiplier(game: Game, fossils: list[Fossil]):
    """Return f(mod) -> weight multiplier for this fossil combination."""
    if not fossils:
        return lambda mod: 1.0
    calc: dict[str, list] = {}  # ident -> [pos, neg, blocked]
    blocked_ids: set[int] = set()
    no_tagless = False
    for f in fossils:
        if f.name.lower() == "opulent":
            no_tagless = True
        blocked_ids |= f.block
        for ident, weight in f.weights.items():
            c = calc.setdefault(ident, [0.0, 1.0, False])
            mult = weight / 100
            if weight == 0:
                c[2] = True
            elif mult > 1:
                c[0] += mult
            else:
                c[1] *= mult
    tag_of = game.mtype_tag
    id_of = {v: k for k, v in tag_of.items() if v}
    hybrids = []
    singles = {}
    for ident, (pos, neg, blocked) in calc.items():
        if "+" in ident:
            ids = frozenset(id_of[p] for p in ident.split("+") if p in id_of)
            hybrids.append((ids, pos, neg, blocked))
        else:
            singles[ident] = (pos, neg, blocked)

    def mult(mod: Mod) -> float:
        if mod.tags & blocked_ids:
            return 0.0
        if no_tagless and not mod.tags:
            return 0.0
        pos = None
        neg = 1.0
        bypass: set[int] = set()
        for ids, hpos, hneg, hblocked in hybrids:
            if ids and ids <= mod.tags:
                bypass |= ids
                if hblocked:
                    return 0.0
                if hpos:
                    pos = hpos if pos is None else pos + hpos
                neg *= hneg
        for tid in mod.tags - bypass:
            ident = tag_of.get(tid)
            if ident in singles:
                spos, sneg, sblocked = singles[ident]
                if sblocked:
                    return 0.0
                if spos:
                    pos = spos if pos is None else pos + spos
                neg *= sneg
        return (pos if pos is not None else 1.0) * neg

    return mult


def build_pool(
    game: Game,
    item: BaseItem,
    ilvl: int,
    influences: tuple[str, ...] = (),
    fossils: list[Fossil] | None = None,
    no_attack: bool = False,
    no_caster: bool = False,
) -> Pool:
    fossils = fossils or []
    notes = []
    for inf in influences:
        if inf not in INFLUENCES:
            raise CraftError(f"Unknown influence {inf!r}. Use one of: {', '.join(INFLUENCES)}.")
    for f in fossils:
        if f.name.lower() in UNSUPPORTED_FOSSILS:
            notes.append(f"{f.name} Fossil's special effect isn't modelled; treated as having no effect.")
    sources = {"Base", *influences}
    fossil_ids = {f.id for f in fossils}
    mult = fossil_multiplier(game, fossils)
    entries = []
    for mod in game.mods_for_base(item.base_id):
        if mod.affix not in ("prefix", "suffix"):
            continue
        if mod.source == "Delve":
            if mod.fossil_id not in fossil_ids:
                continue
        elif mod.source not in sources:
            continue
        if mod.unique_base and mod.unique_base != item.id:
            continue
        if item.exmods and mod.exkey and item.exmods == mod.exkey:
            continue
        if no_attack and ATTACK_TAG in mod.tags:
            continue
        if no_caster and CASTER_TAG in mod.tags:
            continue
        tiers = mod.tiers_at(ilvl)
        if not tiers:
            continue
        m = mult(mod)
        if m <= 0:
            continue
        weights = [t.weight * m for t in tiers]
        entries.append(Entry(mod=mod, prefix=mod.affix == "prefix", tiers=tiers, weights=weights, total=sum(weights)))
    return Pool(entries=entries, notes=notes)


def candidates(pool: Pool, current: list[Rolled], limits: tuple[int, int], only=None) -> list[Entry]:
    p, s = side_counts(current)
    groups = used_groups(current)
    out = []
    for e in pool.entries:
        if e.prefix and p >= limits[0]:
            continue
        if not e.prefix and s >= limits[1]:
            continue
        if e.mod.groups & groups:
            continue
        if only is not None and not only(e.mod):
            continue
        out.append(e)
    return out


def pick(cands: list[Entry], rng: random.Random) -> Rolled | None:
    total = sum(e.total for e in cands)
    if total <= 0:
        return None
    r = rng.random() * total
    chosen = cands[-1]
    for e in cands:
        r -= e.total
        if r < 0:
            chosen = e
            break
    r = rng.random() * chosen.total
    for t, w in zip(chosen.tiers, chosen.weights):
        r -= w
        if r < 0:
            return Rolled(chosen.mod, t)
    return Rolled(chosen.mod, chosen.tiers[-1])


def sample_count(counts, rng: random.Random) -> int:
    total = sum(w for _, w in counts)
    r = rng.random() * total
    for n, w in counts:
        r -= w
        if r < 0:
            return n
    return counts[-1][0]


# --------------------------------------------------------------------------- specs


SPEC_RE = re.compile(r"^(?:(?P<source>[A-Za-z]+):)?(?P<text>.+?)(?:@T(?P<tier>\d+))?$")


def _norm(s: str) -> str:
    return re.sub(r"\s+", " ", s.replace("#", "").replace("+", "").lower()).strip()


def find_mods(
    game: Game,
    item: BaseItem,
    query: str,
    source: str | None = None,
    sources: set[str] | None = None,
) -> list[Mod]:
    """Mods on this base whose text matches the query as whole words (one distinct text only).

    `source` (from a 'crafted:' style prefix) picks one source; otherwise `sources`
    limits the search (e.g. to mods that can roll), when given.
    """
    mods = [m for m in game.mods_for_base(item.base_id) if m.affix in ("prefix", "suffix")]
    if source:
        mods = [m for m in mods if m.source.lower() == source.lower()]
    elif sources:
        mods = [m for m in mods if m.source in sources]
    if query.lower().startswith("id:"):
        mid = int(query[3:])
        return [m for m in mods if m.id == mid]
    q = _norm(query)
    pattern = re.compile(r"(?<![a-z0-9])" + re.escape(q) + r"(?![a-z0-9])")
    hits = [m for m in mods if pattern.search(_norm(m.text))]
    texts = sorted({m.text for m in hits})
    if len(texts) > 1:
        exact = [m for m in hits if _norm(m.text) == q]
        if exact:
            return exact
        # Prefer the normal mod over fossil-only / influence ones, then a single-stat
        # mod over hybrids ("+# to maximum Life" over "...Energy Shield, +# to maximum Life").
        for keep in (
            lambda m: m.source == "Base",
            lambda m: m.source == "Base" and "," not in m.text,
            lambda m: "," not in m.text,
        ):
            chosen = {m.text for m in hits if keep(m)}
            if len(chosen) == 1:
                return [m for m in hits if m.text in chosen]
        listing = "\n  ".join(texts[:20])
        raise CraftError(f"{query!r} matches several mods on {item.name}; be more specific:\n  {listing}")
    return hits


@dataclass
class Target:
    """One wanted mod, or alternatives ("A|B": either counts), or "N of A|B|C"
    (at least N different rolled mods, each matching one of the options).

    Each target is checked on its own, so one rolled mod can satisfy two targets
    that share it; write targets that don't overlap.
    """

    spec: str
    options: tuple[tuple[frozenset[int], int | None], ...]  # (mod ids, best allowed tier number)
    need: int = 1

    @property
    def mod_ids(self) -> frozenset[int]:
        return frozenset().union(*(ids for ids, _ in self.options))

    @property
    def max_tier(self) -> int | None:
        return self.options[0][1] if len(self.options) == 1 else None

    def met(self, mods: list[Rolled]) -> bool:
        count = 0
        for r in mods:
            for ids, max_tier in self.options:
                if r.mod.id in ids and (max_tier is None or r.tier.number <= max_tier):
                    count += 1
                    if count >= self.need:
                        return True
                    break
        return False


NEED_RE = re.compile(r"^\s*(\d+)\s+of\s+(.+)$", re.I)


def parse_target(game: Game, item: BaseItem, spec: str, influences: tuple[str, ...] = ()) -> Target:
    rollable = {"Base", "Essence", "Delve", *influences}
    need = 1
    body = spec
    m_need = NEED_RE.match(spec)
    if m_need:
        need, body = int(m_need[1]), m_need[2]
    options = []
    for part in body.split("|"):
        m = SPEC_RE.match(part.strip())
        if not m:
            raise CraftError(f"Can't read target {part!r}.")
        mods = find_mods(game, item, m["text"].strip(), m["source"], rollable)
        if not mods:
            raise CraftError(f"No mod matching {part.strip()!r} can roll on {item.name}.")
        options.append((frozenset(x.id for x in mods), int(m["tier"]) if m["tier"] else None))
    if need > len(options):
        raise CraftError(f"{spec!r} asks for {need} mods but lists only {len(options)} options.")
    return Target(spec=spec, options=tuple(options), need=need)


def parse_keep(game: Game, item: BaseItem, spec: str, ilvl: int) -> Rolled:
    """A mod already on the item that the method won't remove (fractured or locked)."""
    m = SPEC_RE.match(spec.strip())
    if not m:
        raise CraftError(f"Can't read mod {spec!r}.")
    try:
        mods = find_mods(game, item, m["text"].strip(), m["source"])
    except CraftError:
        if m["source"]:
            raise
        # Ambiguous across all sources: try the normal (Base) mods only.
        mods = find_mods(game, item, m["text"].strip(), "Base")
    if not mods:
        raise CraftError(f"No mod matching {spec!r} can be on {item.name}.")
    if len(mods) > 1:
        base = [x for x in mods if x.source == "Base"]
        if len(base) == 1:
            mods = base
        else:
            srcs = ", ".join(sorted({x.source for x in mods}))
            raise CraftError(f"{spec!r} exists from several sources ({srcs}); prefix it, e.g. 'crafted:{m['text']}'.")
    mod = mods[0]
    tiers = [t for t in mod.tiers if t.ilvl <= ilvl] or mod.tiers
    if not tiers:
        raise CraftError(f"{mod.text} has no tiers on {item.name}.")
    if m["tier"]:
        want = int(m["tier"])
        match = [t for t in mod.tiers if t.number == want]
        if not match:
            raise CraftError(f"{mod.text} has no T{want} on {item.name} (tiers 1-{len(mod.tiers)}).")
        tier = match[0]
    else:
        tier = min(tiers, key=lambda t: t.number)
    return Rolled(mod, tier)


def essence_mod(game: Game, item: BaseItem, essence: Essence, level: str) -> Rolled:
    mod_id = essence.mod_by_base.get(item.base_id)
    if mod_id is None:
        raise CraftError(f"Essence of {essence.name} can't be used on {item.base_name}.")
    mod = game.mod_by_id(item.base_id, mod_id)
    tiers = sorted(mod.tiers, key=lambda t: t.number)  # best first
    if essence.corrupt or len(tiers) == 1:
        return Rolled(mod, tiers[0])
    level = level.lower()
    if level not in ESSENCE_LEVELS:
        raise CraftError(f"Essence level must be one of: {', '.join(ESSENCE_LEVELS)}.")
    idx = ESSENCE_LEVELS.index(level)
    if idx >= len(tiers):
        raise CraftError(f"Essence of {essence.name} doesn't come as {level.title()}.")
    return Rolled(mod, tiers[idx])


def essence_item_name(essence: Essence, level: str) -> str:
    if essence.corrupt:
        return f"Essence of {essence.name}"
    return f"{level.title()} Essence of {essence.name}"


# --------------------------------------------------------------------------- odds


@dataclass
class Setup:
    game: Game
    item: BaseItem
    ilvl: int = 86
    influences: tuple[str, ...] = ()
    keep: list[Rolled] = field(default_factory=list)
    targets: list[Target] = field(default_factory=list)
    fossils: list[Fossil] = field(default_factory=list)
    essence: Essence | None = None
    essence_level: str = "deafening"
    tag: int | None = None  # Harvest reforge tag (Craft of Exile mtype id)
    no_attack: bool = False
    no_caster: bool = False
    open_prefix: int = 0  # success also needs this many empty prefix slots (e.g. for a bench craft)
    open_suffix: int = 0

    def success(self, mods: list[Rolled], limits: tuple[int, int]) -> bool:
        if not all(t.met(mods) for t in self.targets):
            return False
        if self.open_prefix or self.open_suffix:
            p, s = side_counts(mods)
            if limits[0] - p < self.open_prefix or limits[1] - s < self.open_suffix:
                return False
        return True


@dataclass
class Result:
    method: str
    p: float
    exact: bool
    trials: int = 0
    hits: int = 0
    notes: list[str] = field(default_factory=list)
    fixed: list[Rolled] = field(default_factory=list)

    @property
    def std_err(self) -> float:
        if self.exact or self.trials == 0:
            return 0.0
        return math.sqrt(max(self.p * (1 - self.p), 1e-12) / self.trials)

    def tries_for(self, chance: float) -> float:
        """Tries needed to succeed with this probability (geometric distribution)."""
        if self.p <= 0:
            return math.inf
        if self.p >= 1:
            return 1
        return math.ceil(math.log(1 - chance) / math.log(1 - self.p))

    @property
    def mean_tries(self) -> float:
        return math.inf if self.p <= 0 else 1 / self.p


def _check_fixed(fixed: list[Rolled], limits: tuple[int, int]):
    p, s = side_counts(fixed)
    if p > limits[0] or s > limits[1]:
        raise CraftError(f"Too many kept mods: {p} prefixes / {s} suffixes (limit {limits[0]}/{limits[1]}).")
    seen: set[str] = set()
    for r in fixed:
        if r.mod.groups & seen:
            raise CraftError(f"Two kept mods share a mod group ({r.mod.text}).")
        seen |= r.mod.groups


def run(setup: Setup, method: str, trials: int = 100000, seed: int | None = None) -> Result:
    if method not in METHODS:
        raise CraftError(f"Unknown method {method!r}. Use one of: {', '.join(METHODS)}.")
    if not setup.targets:
        raise CraftError("Give at least one target mod.")
    if (setup.no_attack or setup.no_caster) and method not in ADD_METHODS:
        raise CraftError("Cannot roll Attack/Caster meta-crafts only affect adding a mod (exalt, aug, regal).")
    if method == "fossil" and not setup.fossils:
        raise CraftError("Fossil method needs at least one fossil.")
    if method == "fossil" and len(setup.fossils) > 4:
        raise CraftError("A resonator holds at most 4 fossils.")
    if method == "essence" and setup.essence is None:
        raise CraftError("Essence method needs an essence.")
    if method == "harvest" and setup.tag is None:
        raise CraftError("Harvest reforge needs a tag (e.g. Life, Fire, Caster).")
    if setup.item.group == "Flasks" and method not in ("alt", "aug"):
        raise CraftError("Flasks can only be magic: use alt or aug (and a bench craft or beast for the rest).")

    if method in ADD_METHODS:
        res = _exact_add(setup, method)
    else:
        res = _simulate_reroll(setup, method, trials, seed)
    note = limit_note(setup.item, "magic" if method in ("alt", "aug") else "rare")
    if note:
        res.notes.insert(0, note)
    return res


def _exact_add(setup: Setup, method: str) -> Result:
    rarity = "magic" if method == "aug" else "rare"
    limits = affix_limits(setup.item, rarity)
    fixed = list(setup.keep)
    _check_fixed(fixed, limits)
    if method == "aug" and len(fixed) >= 2:
        raise CraftError("A magic item with 2 mods can't be augmented.")
    if method == "regal" and len(fixed) > 2:
        raise CraftError("Regal is used on a magic item (at most 2 mods).")
    pool = build_pool(
        setup.game, setup.item, setup.ilvl, setup.influences, no_attack=setup.no_attack, no_caster=setup.no_caster
    )
    cands = candidates(pool, fixed, limits)
    total = sum(e.total for e in cands)
    notes = list(pool.notes)
    if total <= 0:
        return Result(method, 0.0, exact=True, notes=notes + ["No mod can be added (item full)."], fixed=fixed)
    good = 0.0
    for e in cands:
        for t, w in zip(e.tiers, e.weights):
            mods = fixed + [Rolled(e.mod, t)]
            if setup.success(mods, limits):
                good += w
    return Result(method, good / total, exact=True, notes=notes, fixed=fixed)


def _simulate_reroll(setup: Setup, method: str, trials: int, seed: int | None) -> Result:
    rng = random.Random(seed)
    rarity = "magic" if method == "alt" else "rare"
    limits = affix_limits(setup.item, rarity)
    counts = MAGIC_COUNTS if rarity == "magic" else RARE_COUNTS
    fixed = list(setup.keep)
    notes = []
    if method == "essence":
        ess = essence_mod(setup.game, setup.item, setup.essence, setup.essence_level)
        fixed.append(ess)
        notes.append(f"Essence gives: {ess.describe()}")
    _check_fixed(fixed, limits)
    if method == "alch" and fixed:
        notes.append("Alchemy needs a normal item; kept mods are assumed to be fractured.")
    pool = build_pool(
        setup.game,
        setup.item,
        setup.ilvl,
        setup.influences,
        fossils=setup.fossils if method == "fossil" else None,
    )
    notes += pool.notes
    only = None
    if method == "harvest":
        tag = setup.tag
        only = lambda mod: tag in mod.tags  # noqa: E731
        if not candidates(pool, fixed, limits, only):
            raise CraftError("No mod with that tag can roll on this item.")
        notes.append("Harvest reforge: the first new mod is forced to have the tag.")
    hits = 0
    for _ in range(trials):
        n = sample_count(counts, rng)
        mods = list(fixed)
        for k in range(max(0, n - len(fixed))):
            r = pick(candidates(pool, mods, limits, only if k == 0 else None), rng)
            if r is None:
                break
            mods.append(r)
        if setup.success(mods, limits):
            hits += 1
    return Result(method, hits / trials, exact=False, trials=trials, hits=hits, notes=notes, fixed=fixed)


# --------------------------------------------------------------------------- cost


def cost_items(setup: Setup, method: str) -> list[tuple[str, int]]:
    if method in METHOD_COST:
        return list(METHOD_COST[method])
    if method == "essence":
        return [(essence_item_name(setup.essence, setup.essence_level), 1)]
    if method == "fossil":
        return [(f"{f.name} Fossil", 1) for f in setup.fossils] + [(RESONATORS[len(setup.fossils)], 1)]
    if method == "harvest":
        tag_name = setup.game.mtype_names.get(setup.tag, "")
        if tag_name in HARVEST_REFORGE:
            return [HARVEST_REFORGE[tag_name]]
    return []


def price_per_try(game: Game, items: list[tuple[str, int]], overrides: dict[str, float]) -> tuple[float | None, list[str]]:
    total = 0.0
    missing = []
    for name, qty in items:
        price = overrides.get(name.lower())
        if price is None:
            price = game.price(name)
        if price is None:
            missing.append(name)
        else:
            total += price * qty
    if missing or not items:
        return None, missing
    return total, missing
