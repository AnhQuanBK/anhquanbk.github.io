"""Load game data and prices into simple Python objects.

Sources (all cached under .cache/, which git ignores; see CREDITS.md):
* Craft of Exile: mod data (weights, tiers, groups, tags, fossils, essences).
  Downloaded once; refresh with `python3 -m poecraft fetch` after a patch.
* poe.ninja: live league prices (currency, fossils, resonators, essences).
  Refreshed automatically when older than PRICE_MAX_AGE_HOURS.
* poedb: crafting bench options and costs.
Craft of Exile's own price snapshot is only a fallback: it can lag far behind.
"""

from __future__ import annotations

import html
import json
import math
import re
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path

BASE_URL = "https://www.craftofexile.com/json/data/"
FILES = {
    "data": "main/poec_data.json",
    "prices": "prices/poec_prices.json",
}
CACHE_DIR = Path(__file__).resolve().parent.parent / ".cache" / "craftofexile"
NINJA_DIR = CACHE_DIR.parent / "poeninja"
POEDB_DIR = CACHE_DIR.parent / "poedb"
USER_AGENT = "poe-craft-helper/0.1 (personal, non-commercial)"

NINJA_URL = "https://poe.ninja/poe1/api/economy/exchange/current/overview?league={league}&type={type}"
NINJA_TYPES = ("Currency", "Fossil", "Resonator", "Essence")
PRICE_MAX_AGE_HOURS = 12
POEDB_BENCH_URL = "https://poedb.tw/us/Crafting_Bench"

INFLUENCES = ("Shaper", "Elder", "Crusader", "Hunter", "Redeemer", "Warlord")


# --------------------------------------------------------------------------- download


def fetch(force: bool = False, only: tuple[str, ...] | None = None) -> dict[str, Path]:
    """Download the data files into the cache if missing (or always, with force)."""
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    paths = {}
    for name, rel in FILES.items():
        dest = CACHE_DIR / f"{name}.json"
        if (force and (only is None or name in only)) or not dest.exists():
            body = _download(BASE_URL + rel)
            tmp = dest.with_suffix(".tmp")
            tmp.write_bytes(body)
            tmp.replace(dest)
        paths[name] = dest
    return paths


def _download(url: str) -> bytes:
    """Download with urllib; fall back to the system curl when Python has no CA certificates
    (common with python.org builds on macOS that never ran 'Install Certificates.command')."""
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            return resp.read()
    except urllib.error.URLError as err:
        if "CERTIFICATE_VERIFY_FAILED" not in str(err) or not shutil.which("curl"):
            raise
    done = subprocess.run(
        ["curl", "-fsSL", "--max-time", "120", "-A", USER_AGENT, url],
        capture_output=True,
        check=True,
    )
    return done.stdout


def cache_age_hours(name: str) -> float | None:
    path = CACHE_DIR / f"{name}.json"
    if not path.exists():
        return None
    return (time.time() - path.stat().st_mtime) / 3600


def _age_hours(path: Path) -> float:
    return (time.time() - path.stat().st_mtime) / 3600 if path.exists() else math.inf


def _write(dest: Path, body: bytes):
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_suffix(".tmp")
    tmp.write_bytes(body)
    tmp.replace(dest)


# --------------------------------------------------------------------------- poe.ninja prices


def fetch_ninja(league: str, force: bool = False) -> tuple[dict[str, float], float]:
    """Chaos prices for one league from poe.ninja. Returns (prices, age of the oldest file in hours)."""
    prices: dict[str, float] = {}
    ages = []
    for kind in NINJA_TYPES:
        dest = NINJA_DIR / league.replace(" ", "_") / f"{kind}.json"
        if force or _age_hours(dest) > PRICE_MAX_AGE_HOURS:
            url = NINJA_URL.format(league=urllib.parse.quote(league), type=kind)
            _write(dest, _download(url))
        ages.append(_age_hours(dest))
        prices.update(parse_ninja(json.loads(dest.read_text(encoding="utf-8"))))
    return prices, max(ages)


def parse_ninja(obj: dict) -> dict[str, float]:
    if obj.get("core", {}).get("primary", "chaos") != "chaos":
        return {}
    names = {i["id"]: i["name"] for i in obj.get("items", [])}
    out = {}
    for line in obj.get("lines", []):
        name = names.get(line.get("id"))
        value = line.get("primaryValue")
        if name and isinstance(value, (int, float)):
            out[name] = float(value)
    return out


# --------------------------------------------------------------------------- poedb bench


@dataclass(frozen=True)
class BenchCraft:
    text: str
    cost: tuple[tuple[int, str], ...]  # ((2, "Divine Orb"), ...)
    classes: tuple[str, ...]  # "Belt", "Ring", "One Hand Melee", ...
    unlock: str  # where the recipe is found


def fetch_bench(force: bool = False) -> list[BenchCraft]:
    dest = POEDB_DIR / "Crafting_Bench.html"
    if force or not dest.exists():
        _write(dest, _download(POEDB_BENCH_URL))
    return parse_bench(dest.read_text(encoding="utf-8"))


def parse_bench(page: str) -> list[BenchCraft]:
    page = re.sub(r"<script.*?</script>|<style.*?</style>", "", page, flags=re.S)
    page = re.sub(r"</tr>", "\n", page)
    page = re.sub(r"</t[dh]>", "|", page)
    page = html.unescape(re.sub(r"<[^>]+>", "", page))
    crafts = []
    seen = set()
    for raw in page.split("\n"):
        cells = [re.sub(r"\s+", " ", c).strip() for c in raw.split("|")]
        if len(cells) < 4:
            continue
        text, cost_s, classes_s, unlock = cells[:4]
        cost = tuple((int(q), name.strip()) for q, name in re.findall(r"(\d+)x\s*([A-Z][A-Za-z' ]+?)(?=\s*\d+x|$)", cost_s))
        if not text or not cost:
            continue
        key = (text, cost, classes_s)
        if key in seen:
            continue
        seen.add(key)
        text = text.replace("—", "-")
        crafts.append(BenchCraft(text, cost, tuple(c.strip() for c in classes_s.split("·") if c.strip()), unlock))
    return crafts


def parse_js_assignment(text: str):
    """Craft of Exile files are `poecd={...}`; strip the assignment and parse JSON."""
    body = text[text.index("=") + 1 :].strip()
    if body.endswith(";"):
        body = body[:-1]
    return json.loads(body)


def _ids(value) -> frozenset[int]:
    """Parse '|1|18|' into {1, 18}."""
    if not value:
        return frozenset()
    return frozenset(int(x) for x in str(value).strip("|").split("|") if x)


# --------------------------------------------------------------------------- model


@dataclass(frozen=True)
class Tier:
    number: int  # 1 = best tier for this mod on this base
    ilvl: int
    weight: int
    values: str  # e.g. "[[130,144]]"


@dataclass(eq=False)
class Mod:
    id: int
    text: str
    affix: str  # prefix / suffix / corrupted / ...
    source: str  # Base, Crafted, Essence, Delve, Shaper, ... (Craft of Exile "mgroup")
    groups: frozenset[str]
    tags: frozenset[int]  # Craft of Exile mtype ids
    fossil_id: int | None
    meta: str | None
    unique_base: int | None  # "ubt": only on this base item id
    exkey: str | None
    tiers: list[Tier] = field(default_factory=list)

    def tiers_at(self, ilvl: int) -> list[Tier]:
        return [t for t in self.tiers if t.ilvl <= ilvl and t.weight > 0]

    def __repr__(self) -> str:
        return f"Mod({self.id}, {self.source} {self.affix}: {self.text!r})"


@dataclass(frozen=True)
class BaseItem:
    id: int
    name: str
    base_id: int  # Craft of Exile base group, e.g. 3 = Belt
    base_name: str
    drop_level: int
    implicits: tuple[str, ...]
    exmods: str | None
    is_jewellery: bool
    group: str  # Craft of Exile base group, e.g. "Jewellery", "Jewels", "Body Armours"


@dataclass(frozen=True)
class Fossil:
    id: int
    name: str
    weights: dict  # game tag (or "a+b" hybrid) -> weight percent; 0 blocks
    block: frozenset[int]  # Craft of Exile mtype ids blocked


@dataclass(frozen=True)
class Essence:
    id: int
    name: str  # "Greed", "Misery", ...
    mod_by_base: dict  # base_id -> mod id
    corrupt: bool


# --------------------------------------------------------------------------- game data


class Game:
    """All Craft of Exile data for PoE 1, plus one league's prices."""

    def __init__(self, data: dict, prices: dict | None = None, league: str | None = None):
        self.raw = data
        self.mtype_names = {int(m["id_mtype"]): m["name_mtype"] for m in data["mtypes"]["seq"]}
        self.mtype_tag = {int(m["id_mtype"]): m.get("poedb_id") for m in data["mtypes"]["seq"]}
        self.mgroup_names = {int(g["id_mgroup"]): g["name_mgroup"] for g in data["mgroups"]["seq"]}
        self.base_names = {int(b["id_base"]): b["name_base"] for b in data["bases"]["seq"]}
        self.base_is_jewellery = {int(b["id_base"]): b.get("is_jewellery") == "1" for b in data["bases"]["seq"]}
        bgroup_names = {int(g["id_bgroup"]): g["name_bgroup"] for g in data["bgroups"]["seq"]}
        self.base_group = {int(b["id_base"]): bgroup_names.get(int(b["id_bgroup"]), "?") for b in data["bases"]["seq"]}
        self._mods_raw = {int(m["id_modifier"]): m for m in data["modifiers"]["seq"]}
        self._mods_cache: dict[int, list[Mod]] = {}

        self.items = [
            BaseItem(
                id=int(b["id_bitem"]),
                name=b["name_bitem"],
                base_id=int(b["id_base"]),
                base_name=self.base_names.get(int(b["id_base"]), "?"),
                drop_level=int(b.get("drop_level") or 0),
                implicits=tuple(x for x in json.loads(b["implicits"]) if isinstance(x, str)) if b.get("implicits") else (),
                exmods=b.get("exmods"),
                is_jewellery=self.base_is_jewellery.get(int(b["id_base"]), False),
                group=self.base_group.get(int(b["id_base"]), "?"),
            )
            for b in data["bitems"]["seq"]
            if b.get("is_legacy") != "1"
        ]

        self.fossils = {}
        for f in data["fossils"]["seq"]:
            weights = json.loads(f["mod_data"]) if f.get("mod_data") else {}
            if isinstance(weights, list):  # some fossils have no tag effects: []
                weights = {}
            self.fossils[f["name_fossil"].lower()] = Fossil(
                id=int(f["id_fossil"]),
                name=f["name_fossil"],
                weights={k: int(v) for k, v in weights.items()},
                block=_ids(f.get("block_list")),
            )

        self.essences = {}
        for e in data["essences"]["seq"]:
            tiers = json.loads(e["tiers"]) if e.get("tiers") else {}
            self.essences[e["name_essence"].lower()] = Essence(
                id=int(e["id_essence"]),
                name=e["name_essence"],
                mod_by_base={int(k): int(v) for k, v in tiers.items()},
                corrupt=e.get("corrupt") == "1",
            )

        self.league = None
        self.ninja_league = None
        self.prices: dict[str, float] = {}
        self.price_from: dict[str, str] = {}  # name -> "poe.ninja" / "Craft of Exile"
        self.price_note = "no prices"
        if prices:
            self._load_prices(prices, league)

    # ---- loading

    @classmethod
    def load(cls, league: str | None = None, live_prices: bool = True, force_prices: bool = False) -> "Game":
        paths = fetch()
        data = parse_js_assignment(paths["data"].read_text(encoding="utf-8"))
        prices = parse_js_assignment(paths["prices"].read_text(encoding="utf-8"))
        game = cls(data, prices, league)
        if live_prices and game.ninja_league:
            try:
                ninja, age = fetch_ninja(game.ninja_league, force=force_prices)
            except Exception as err:  # network trouble: keep the snapshot, say so
                print(f"Warning: poe.ninja prices unavailable ({err}); using Craft of Exile's snapshot.", file=sys.stderr)
            else:
                for name, value in ninja.items():
                    game.prices[name] = value
                    game.price_from[name] = "poe.ninja"
                game.price_note = f"poe.ninja, {game.league}, {age:.1f} h old"
        return game

    def _load_prices(self, prices: dict, league: str | None):
        leagues = prices.get("index", [])
        chosen = None
        if league:
            for entry in leagues:
                if league.lower() in (entry.get("name", "").lower(), entry.get("ninja", "").lower()):
                    chosen = entry
            if chosen is None:
                names = ", ".join(e.get("name", "?") for e in leagues)
                raise LookupError(f"League {league!r} not in price data. Available: {names}")
        elif leagues:
            chosen = leagues[0]
        if chosen is None:
            return
        self.league = chosen.get("name")
        self.ninja_league = urllib.parse.unquote(chosen.get("ninja") or chosen.get("name") or "")
        block = prices.get("data", {}).get(chosen.get("ninja")) or prices.get("data", {}).get(chosen.get("name")) or {}
        suffix = {"fossils": " Fossil", "resonators": " Resonator"}
        for cat_name, category in block.items():
            if isinstance(category, dict):
                for name, value in category.items():
                    if isinstance(value, (int, float)):
                        self.prices[name + suffix.get(cat_name, "")] = float(value)
                        self.price_from[name + suffix.get(cat_name, "")] = "Craft of Exile"
        self.price_note = f"Craft of Exile snapshot, {self.league} (may be out of date)"

    # ---- lookups

    def find_items(self, query: str) -> list[BaseItem]:
        q = query.lower().strip()
        exact = [i for i in self.items if i.name.lower() == q]
        if exact:
            return exact
        return [i for i in self.items if q in i.name.lower()]

    def item(self, query: str) -> BaseItem:
        found = self.find_items(query)
        if len(found) == 1:
            return found[0]
        if not found:
            raise LookupError(f"No base item matches {query!r}.")
        names = ", ".join(sorted({i.name for i in found})[:15])
        raise LookupError(f"{query!r} matches several items: {names}. Use the full name.")

    def mods_for_base(self, base_id: int) -> list[Mod]:
        if base_id in self._mods_cache:
            return self._mods_cache[base_id]
        result = []
        for mid in self.raw["basemods"].get(str(base_id), []):
            raw = self._mods_raw.get(int(mid))
            if raw is None:
                continue
            tiers_raw = self.raw["tiers"].get(str(raw["id_modifier"]), {}).get(str(base_id)) or []
            tiers_sorted = sorted(tiers_raw, key=lambda t: int(t["ilvl"]))
            n = len(tiers_sorted)
            tiers = [
                Tier(number=n - i, ilvl=int(t["ilvl"]), weight=int(t["weighting"]), values=t.get("nvalues") or "")
                for i, t in enumerate(tiers_sorted)
            ]
            groups = json.loads(raw["modgroups"]) if raw.get("modgroups") else [raw.get("modgroup")]
            result.append(
                Mod(
                    id=int(raw["id_modifier"]),
                    text=raw["name_modifier"],
                    affix=raw["affix"],
                    source=self.mgroup_names.get(int(raw["id_mgroup"]), "?"),
                    groups=frozenset(g for g in groups if g),
                    tags=_ids(raw.get("mtypes")),
                    fossil_id=int(raw["id_fossil"]) if raw.get("id_fossil") else None,
                    meta=raw.get("meta"),
                    unique_base=int(raw["ubt"]) if raw.get("ubt") else None,
                    exkey=raw.get("exkey"),
                    tiers=tiers,
                )
            )
        self._mods_cache[base_id] = result
        return result

    def mod_by_id(self, base_id: int, mod_id: int) -> Mod:
        for m in self.mods_for_base(base_id):
            if m.id == mod_id:
                return m
        raise LookupError(f"Mod {mod_id} cannot appear on base {self.base_names.get(base_id, base_id)}.")

    def fossil(self, name: str) -> Fossil:
        key = name.lower().strip().removesuffix(" fossil")
        if key not in self.fossils:
            raise LookupError(f"Unknown fossil {name!r}. Known: {', '.join(f.name for f in self.fossils.values())}")
        return self.fossils[key]

    def essence(self, name: str) -> Essence:
        key = name.lower().strip()
        for prefix in ("deafening ", "shrieking ", "screaming ", "wailing ", "weeping ", "muttering ", "whispering "):
            key = key.removeprefix(prefix)
        key = key.removeprefix("essence of ")
        if key not in self.essences:
            raise LookupError(f"Unknown essence {name!r}. Known: {', '.join(e.name for e in self.essences.values())}")
        return self.essences[key]

    def tag_id(self, name: str) -> int:
        q = name.lower().strip()
        for tid, tname in self.mtype_names.items():
            if tname.lower() == q or (self.mtype_tag.get(tid) or "").lower() == q:
                return tid
        raise LookupError(f"Unknown tag {name!r}. Known: {', '.join(sorted(self.mtype_names.values()))}")

    def price(self, name: str) -> float | None:
        return self.prices.get(name)
