"""Command line: python3 -m poecraft <command> ...  (see README.md)."""

from __future__ import annotations

import argparse
import json
import math
import sys

from . import data as datamod
from .engine import (
    ESSENCE_LEVELS,
    METHODS,
    CraftError,
    Setup,
    build_pool,
    cost_items,
    fmt_values,
    limit_note,
    parse_keep,
    parse_target,
    price_per_try,
    run,
)


def _split(values: list[str] | None) -> list[str]:
    out = []
    for v in values or []:
        out += [x.strip() for x in v.split(",") if x.strip()]
    return out


def _fmt_chaos(game, chaos: float | None) -> str:
    if chaos is None or math.isinf(chaos):
        return "?"
    div = game.price("Divine Orb")
    if div and chaos >= div:
        return f"{chaos / div:,.2f} div ({chaos:,.0f}c)"
    return f"{chaos:,.1f}c"


def _fmt_values(values: str) -> str:
    return fmt_values(values)


# --------------------------------------------------------------------------- commands


def cmd_fetch(args):
    if not args.prices_only:
        paths = datamod.fetch(force=True, only=("data", "prices"))
        for name, path in paths.items():
            print(f"Craft of Exile {name}: {path} ({path.stat().st_size / 1e6:.1f} MB)")
        crafts = datamod.fetch_bench(force=True)
        print(f"poedb crafting bench: {len(crafts)} options")
    game = datamod.Game.load(args.league, force_prices=True)
    print(f"Prices: {len(game.prices)} items ({game.price_note})")


def cmd_bench(args):
    game = datamod.Game.load(args.league)
    q = args.query.lower()
    crafts = [c for c in datamod.fetch_bench() if q in c.text.lower()]
    if args.cls:
        crafts = [c for c in crafts if any(args.cls.lower() == k.lower() for k in c.classes)]
    if not crafts:
        print("No bench craft found.")
        return
    for c in crafts[:80]:
        cost = ", ".join(f"{n}x {name}" for n, name in c.cost)
        chaos = sum(n * (game.price(name) or math.nan) for n, name in c.cost)
        chaos_s = "" if math.isnan(chaos) else f"  = {_fmt_chaos(game, chaos)}"
        print(f"{c.text:55} {cost}{chaos_s}   [{c.unlock}]")
    print(f"\nItem classes and recipe locations: poedb Crafting Bench. Prices: {game.price_note}.")


def cmd_items(args):
    game = datamod.Game.load()
    found = game.find_items(args.query)
    if not found:
        print("No match.")
        return
    for it in sorted(found, key=lambda i: (i.base_name, i.drop_level))[:60]:
        imp = "; ".join(it.implicits)
        print(f"{it.name:32} {it.group} / {it.base_name:16} drop lvl {it.drop_level:<3} {imp}")


def cmd_price(args):
    game = datamod.Game.load(args.league)
    q = args.query.lower()
    rows = sorted((n, p) for n, p in game.prices.items() if q in n.lower())
    print(f"Prices in Chaos Orbs: {game.price_note}")
    for n, p in rows:
        src = "" if game.price_from.get(n) == "poe.ninja" else "   (Craft of Exile snapshot)"
        print(f"{n:45} {p:>10,.2f}c{src}")
    if not rows:
        print("No price found.")


def cmd_mods(args):
    game = datamod.Game.load()
    item = game.item(args.item)
    fossils = [game.fossil(f) for f in _split(args.fossil)]
    pool = build_pool(game, item, args.ilvl, tuple(_split(args.influence)), fossils)
    for note in pool.notes:
        print("Note:", note)
    print(f"{item.name} ({item.base_name}), item level {args.ilvl}"
          + (f", influence: {', '.join(_split(args.influence))}" if args.influence else "")
          + (f", fossils: {', '.join(f.name for f in fossils)}" if fossils else ""))
    for rarity in ("rare", "magic"):
        note = limit_note(item, rarity)
        if note:
            print("Note:", note)
    for side in ("prefix", "suffix"):
        if args.side and args.side != side:
            continue
        entries = [e for e in pool.entries if e.mod.affix == side]
        side_total = sum(e.total for e in entries)
        print(f"\n{side.upper()}ES  (total weight {side_total:,.0f})")
        print(f"  {'%side':>6} {'weight':>8}  {'tiers':>5}  {'best here':<26} mod")
        for e in sorted(entries, key=lambda e: -e.total):
            best = min(e.tiers, key=lambda t: t.number)
            t1 = min(e.mod.tiers, key=lambda t: t.number)
            best_s = f"T{best.number} {_fmt_values(best.values)}"
            if best.number != 1:
                best_s += f" (T1 at {t1.ilvl})"
            src = "" if e.mod.source == "Base" else f" [{e.mod.source}]"
            print(f"  {100 * e.total / side_total:5.1f}% {e.total:8,.0f}  {len(e.tiers):>5}  {best_s:<26} {e.mod.text}{src}")


def cmd_odds(args):
    game = datamod.Game.load(args.league)
    item = game.item(args.item)
    setup = Setup(
        game=game,
        item=item,
        ilvl=args.ilvl,
        influences=tuple(_split(args.influence)),
        fossils=[game.fossil(f) for f in _split(args.fossil)],
        essence=game.essence(args.essence) if args.essence else None,
        essence_level=args.essence_level,
        tag=game.tag_id(args.tag) if args.tag else None,
        no_attack=args.no_attack,
        no_caster=args.no_caster,
        open_prefix=args.open_prefix,
        open_suffix=args.open_suffix,
    )
    setup.keep = [parse_keep(game, item, s, args.ilvl) for s in args.keep or []]
    setup.targets = [parse_target(game, item, s, setup.influences) for s in args.want or []]
    result = run(setup, args.method, trials=args.trials, seed=args.seed)

    print(f"{item.name}, item level {args.ilvl}, method: {args.method}"
          + (f" ({', '.join(f.name for f in setup.fossils)})" if setup.fossils else "")
          + (f", influence: {', '.join(setup.influences)}" if setup.influences else ""))
    if result.fixed:
        print("Stays on the item:")
        for r in result.fixed:
            print("   ", r.describe())
    print("Want all of:")
    for t in setup.targets:
        print("   ", t.spec.replace("|", "  or  "))
    if setup.open_prefix or setup.open_suffix:
        print(f"    and at least {setup.open_prefix} open prefix / {setup.open_suffix} open suffix")
    for note in result.notes:
        print("Note:", note)

    if result.exact:
        print(f"\nChance per try: {100 * result.p:.3f}% (exact)")
    else:
        lo = max(0.0, result.p - 2 * result.std_err)
        hi = min(1.0, result.p + 2 * result.std_err)
        print(f"\nChance per try: {100 * result.p:.3f}%  (simulated {result.trials:,} tries, "
              f"95% range {100 * lo:.3f}-{100 * hi:.3f}%)")
        if result.hits < 30:
            print("Warning: few hits; raise --trials for a steadier number.")
    if result.p <= 0:
        print("This target can't be hit with this method.")
        return
    print(f"Tries: average {result.mean_tries:,.1f}; 50% done by {result.tries_for(0.5):,}; "
          f"90% done by {result.tries_for(0.9):,}")

    overrides = {}
    for pv in args.price or []:
        name, _, val = pv.rpartition("=")
        overrides[name.strip().lower()] = float(val)
    items = [] if args.cost is not None else cost_items(setup, args.method)
    if args.cost is not None:
        per_try, missing = args.cost, []
    else:
        per_try, missing = price_per_try(game, items, overrides)
    if per_try is None:
        what = ", ".join(missing) if missing else "this method"
        print(f"Cost: no price for {what}. Pass --price 'NAME=CHAOS' or --cost CHAOS_PER_TRY.")
        return
    paid = ", ".join(f"{q}x {n}" for n, q in items) if items else "--cost"
    print(f"Cost per try: {_fmt_chaos(game, per_try)} ({paid})   "
          f"Average total: {_fmt_chaos(game, per_try * result.mean_tries)}   "
          f"90% budget: {_fmt_chaos(game, per_try * result.tries_for(0.9))}")
    stale = [n for n, _ in items if n.lower() not in overrides and game.price_from.get(n) != "poe.ninja"]
    print(f"Prices: {game.price_note}"
          + (f"; from the older Craft of Exile snapshot: {', '.join(stale)}" if stale else ""))


# --------------------------------------------------------------------------- parser


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="poecraft", description="PoE 1 crafting odds (Craft of Exile data).")
    sub = p.add_subparsers(dest="command", required=True)

    f = sub.add_parser("fetch", help="Download fresh mod data (Craft of Exile), bench (poedb) and prices (poe.ninja)")
    f.add_argument("--prices-only", action="store_true")
    f.add_argument("--league")
    f.set_defaults(func=cmd_fetch)

    b = sub.add_parser("bench", help="Crafting bench options and their cost")
    b.add_argument("query", help="Part of the craft text, e.g. 'Cold Resistance' or 'cannot be changed'")
    b.add_argument("--class", dest="cls", help="Item class: Belt, Ring, Amulet, Helmet, Body Armour, One Hand Melee, ...")
    b.add_argument("--league")
    b.set_defaults(func=cmd_bench)

    i = sub.add_parser("items", help="Find base items by name")
    i.add_argument("query")
    i.set_defaults(func=cmd_items)

    pr = sub.add_parser("price", help="Look up prices (Chaos) by name")
    pr.add_argument("query")
    pr.add_argument("--league")
    pr.set_defaults(func=cmd_price)

    m = sub.add_parser("mods", help="List the mods that can roll on a base, with weights")
    m.add_argument("item")
    m.add_argument("--ilvl", type=int, default=86)
    m.add_argument("--influence", action="append", help="Shaper, Elder, Crusader, Hunter, Redeemer, Warlord")
    m.add_argument("--fossil", action="append", help="Fossil names, comma separated")
    m.add_argument("--side", choices=("prefix", "suffix"))
    m.set_defaults(func=cmd_mods)

    o = sub.add_parser("odds", help="Chance and cost of hitting target mods")
    o.add_argument("item")
    o.add_argument("--method", required=True, choices=METHODS)
    o.add_argument("--want", action="append", required=True,
                   help="Target mod text, optionally @T<n> for tier n or better. 'A|B' = either. "
                        "Repeat for several (all needed).")
    o.add_argument("--open-prefix", type=int, default=0, help="Also need this many empty prefix slots")
    o.add_argument("--open-suffix", type=int, default=0, help="Also need this many empty suffix slots")
    o.add_argument("--keep", action="append",
                   help="Mod that stays (fractured, or locked by a meta-craft). Same format; @T<n> = exact tier.")
    o.add_argument("--ilvl", type=int, default=86)
    o.add_argument("--influence", action="append")
    o.add_argument("--fossil", action="append")
    o.add_argument("--essence", help="Essence name, e.g. Greed")
    o.add_argument("--essence-level", default="deafening", choices=ESSENCE_LEVELS)
    o.add_argument("--tag", help="Harvest reforge tag, e.g. Life, Fire, Caster, Speed")
    o.add_argument("--no-attack", action="store_true", help="Item has 'Cannot roll Attack Modifiers'")
    o.add_argument("--no-caster", action="store_true", help="Item has 'Cannot roll Caster Modifiers'")
    o.add_argument("--trials", type=int, default=100000)
    o.add_argument("--seed", type=int)
    o.add_argument("--price", action="append", help="Override or add a price: 'NAME=CHAOS'")
    o.add_argument("--cost", type=float, help="Chaos cost per try (overrides prices)")
    o.add_argument("--league", help="Price league, e.g. 'Hardcore Covens'")
    o.set_defaults(func=cmd_odds)
    return p


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    try:
        args.func(args)
    except (CraftError, LookupError) as e:
        print(f"Error: {e}", file=sys.stderr)
        return 2
    return 0
