"""Pattern metrics for the 7K Regular Dan songs, per skill category and tier (read-only).

Usage:
  python danpattern.py "F:/osu!" [--json out.json]
  python danpattern.py "F:/osu!" --maps "F:/osu!/Songs/<pack folder>" [more folders or .osu files]
    (same metrics for any 7K maps, to find practice maps that look like a dan anchor)

Reads the four "7K Regular Dan {Jack, Tech, Speed, Stream/Stamina} Practice" packs (one song per
dan tier per category; they are the course songs cut out as single maps), parses each .osu, and
prints metrics that separate the skills: density, speed, jack, tech and stamina. SR (NoMod) comes
from osu!.db and the player's best NoMod accuracy from scores.db.

Metric notes
- row = all notes that start at the same ms. rows/s counts rhythm events whatever the chord size.
- pk4 = most notes in any 4 s window / 4 (burst density). s30/s60 = same over 30 s / 60 s (sustain).
- finger = most notes on one column in any 2 s window / 2 (the busiest finger's rate, notes/s).
- hand = most rows touching one hand in any 2 s window / 2 (left = cols 1-3, right = cols 5-7,
  the centre column counts for neither; this is hand-motion speed).
- jack% = notes whose column was also hit in the previous row. jackms = median gap of those jacks.
  run = longest chain of consecutive rows sharing a column.
- cj% = rows of 2+ notes where 2+ notes are jacks (chordjack rows).
- gap10 = 10th-percentile gap between rows (ms): how short the shortest common gaps are.
- rhy = share of consecutive row gaps whose ratio differs from 1 by >15% (rhythm changes).
- snapH = entropy (bits) of row gaps measured in beats (1/48 grid): snap variety.
- shapeH = entropy (bits) of row shapes (which columns are hit): pattern variety.
"""
import sys, os, glob, re, math, json, argparse, statistics
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from osudb import parse_osudb, parse_scores, OWN_NAMES, judged, acc

PACKS = {'Jack': '1877617', 'Tech': '1877625', 'Speed': '1877636', 'Stream': '1877727'}
TIERS = ['0th', '1st', '2nd', '3rd', '4th', '5th', '6th', '7th', '8th', '9th', '10th',
         'Gamma', 'Azimuth', 'Zenith', 'Stellium']

def parse_osu(path):
    sec = None; tps = []; objs = []; keys = 7; od = hp = None
    for line in open(path, encoding='utf-8-sig', errors='replace'):
        line = line.strip()
        if line.startswith('['): sec = line; continue
        if not line or line.startswith('//'): continue
        if sec == '[Difficulty]':
            k, _, v = line.partition(':')
            if k == 'CircleSize': keys = int(float(v))
            if k == 'OverallDifficulty': od = float(v)
            if k == 'HPDrainRate': hp = float(v)
        elif sec == '[TimingPoints]':
            p = line.split(',')
            if len(p) >= 2:
                unin = len(p) < 7 or p[6] == '1'
                tps.append((float(p[0]), float(p[1]), unin))
        elif sec == '[HitObjects]':
            p = line.split(',')
            x, t, typ = int(float(p[0])), int(float(p[2])), int(p[3])
            col = min(keys - 1, x * keys // 512)
            objs.append((t, col, bool(typ & 128)))
    return keys, od, hp, tps, sorted(objs)

def main_bpm(tps, end):
    red = [(t, b) for t, b, u in tps if u and b > 0]
    if not red: return None, []
    dur = Counter()
    for i, (t, b) in enumerate(red):
        nxt = red[i+1][0] if i + 1 < len(red) else end
        dur[round(60000 / b, 1)] += max(0, nxt - t)
    return dur.most_common(1)[0][0], red

def beat_at(red, t):
    b = red[0][1]
    for tt, bb in red:
        if tt <= t: b = bb
        else: break
    return b

def window_max(times, w):
    best = 0; j = 0
    for i in range(len(times)):
        while times[i] - times[j] >= w: j += 1
        best = max(best, i - j + 1)
    return best

def entropy(c):
    n = sum(c.values())
    return -sum(v/n * math.log2(v/n) for v in c.values()) if n else 0

def metrics(path):
    keys, od, hp, tps, objs = parse_osu(path)
    if keys != 7 or not objs: return None
    rows = {}
    for t, c, ln in objs: rows.setdefault(t, set()).add(c)
    rt = sorted(rows)
    start, end = rt[0], rt[-1]
    length = (end - start) / 1000
    bpm, red = main_bpm(tps, end)
    n = len(objs); times = [t for t, _, _ in objs]
    m = {'notes': n, 'len_s': round(length), 'bpm': bpm, 'od': od, 'hp': hp,
         'ln%': round(100 * sum(ln for _, _, ln in objs) / n, 1),
         'nps': round(n / length, 2), 'rows/s': round(len(rt) / length, 2),
         'chord': round(n / len(rt), 2),
         'single%': round(100 * sum(len(rows[t]) == 1 for t in rt) / len(rt)),
         'pk4': round(window_max(times, 4000) / 4, 1),
         's30': round(window_max(times, 30000) / 30, 1),
         's60': round(window_max(times, 60000) / 60, 1) if length >= 60 else None}
    m['finger'] = round(max(window_max([t for t, c, _ in objs if c == k], 2000) for k in range(7)) / 2, 1)
    m['hand'] = round(max(window_max([t for t in rt if rows[t] & side], 2000)
                          for side in ({0, 1, 2}, {4, 5, 6})) / 2, 1)
    jacks = 0; jgaps = []; cj = 0; run = {c: 0 for c in range(7)}; maxrun = 0
    for i in range(1, len(rt)):
        prev, cur = rows[rt[i-1]], rows[rt[i]]
        shared = prev & cur
        jacks += len(shared)
        jgaps += [rt[i] - rt[i-1]] * len(shared)
        if len(cur) >= 2 and len(shared) >= 2: cj += 1
        for c in range(7):
            run[c] = run[c] + 1 if c in cur and c in prev else (1 if c in cur else 0)
            maxrun = max(maxrun, run[c])
    m['jack%'] = round(100 * jacks / n, 1)
    m['jackms'] = round(statistics.median(jgaps)) if jgaps else None
    m['run'] = maxrun
    m['cj%'] = round(100 * cj / len(rt), 1)
    gaps = [rt[i] - rt[i-1] for i in range(1, len(rt))]
    gs = sorted(g for g in gaps if g > 0)
    m['gap10'] = gs[len(gs) // 10] if gs else None
    ch = sum(1 for a, b in zip(gaps, gaps[1:]) if a > 0 and b > 0 and abs(b / a - 1) > 0.15)
    m['rhy'] = round(100 * ch / max(1, len(gaps) - 1))
    if red:
        snaps = Counter(round(g / beat_at(red, rt[i]) * 48) for i, g in enumerate(gaps, 1) if g < 2000)
        m['snapH'] = round(entropy(snaps), 2)
    m['shapeH'] = round(entropy(Counter(frozenset(rows[t]) for t in rt)), 2)
    return m

def tier_of(diff):
    mm = re.search(r'~\s*([^~]+?)\s*~', diff)
    return mm.group(1) if mm else None

def run(osu_dir, out_json=None):
    ov, maps = parse_osudb(os.path.join(osu_dir, 'osu!.db'))
    _, scores = parse_scores(os.path.join(osu_dir, 'scores.db'))
    by_file = {(m['folder'], m['file']): m for m in maps}
    best = {}
    for s in scores:
        if s['mode'] != 3 or s['player'] not in OWN_NAMES or s['mods'] & (2 | 16 | 64 | 256): continue
        a = acc(s)
        if a is not None and a > best.get(s['md5'], 0): best[s['md5']] = a
    res = []
    for cat, sid in PACKS.items():
        folder = glob.glob(os.path.join(osu_dir, 'Songs', sid + ' *'))[0]
        for f in sorted(glob.glob(os.path.join(glob.escape(folder), '*.osu'))):
            name = os.path.basename(f)
            diff = name.rsplit('[', 1)[0] if False else name[name.index('[') + 1:-5]
            t = tier_of(diff)
            if not t or ' 0.8' in diff or name.startswith('ftvwxri_'): continue   # skip rate edits / dupes
            c = 'Stamina' if 'Stamina Practice' in name else cat
            m = metrics(f)
            if not m: continue
            db = by_file.get((os.path.basename(folder), name), {})
            m.update(cat=c, tier=t, song=re.sub(r'^~[^~]+~\s*', '', diff)[:48],
                     sr=db.get('sr_mania', {}).get('0'), best=round(best[db['md5']], 2) if db.get('md5') in best else None)
            res.append(m)
    res.sort(key=lambda m: (['Jack', 'Speed', 'Tech', 'Stream', 'Stamina'].index(m['cat']), TIERS.index(m['tier'])))
    cols = ['sr', 'bpm', 'len_s', 'nps', 'rows/s', 'chord', 'single%', 'pk4', 's30', 's60', 'finger', 'hand',
            'jack%', 'jackms', 'run', 'cj%', 'gap10', 'rhy', 'snapH', 'shapeH', 'ln%', 'best']
    print(f"{'cat':8}{'tier':9}" + ''.join(f'{c:>8}' for c in cols) + '  song')
    for m in res:
        print(f"{m['cat']:8}{m['tier']:9}" + ''.join(f"{'' if m.get(c) is None else m[c]:>8}" for c in cols) + '  ' + m['song'])
    if out_json: json.dump(res, open(out_json, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

COLS = ['sr', 'bpm', 'len_s', 'nps', 'rows/s', 'chord', 'single%', 'pk4', 's30', 's60', 'finger', 'hand',
        'jack%', 'jackms', 'run', 'cj%', 'gap10', 'rhy', 'snapH', 'shapeH', 'ln%', 'best']

def run_maps(osu_dir, paths):
    """Same metrics for any 7K .osu files or folders (e.g. a pack in Songs/), to compare with the anchors."""
    ov, maps = parse_osudb(os.path.join(osu_dir, 'osu!.db'))
    by_file = {(m['folder'], m['file']): m for m in maps}
    files = []
    for p in paths:
        # escape the given path: BMS convert folders have [ ] in their names, which glob reads as wildcards
        files += sorted(glob.glob(os.path.join(glob.escape(p), '*.osu'))) if os.path.isdir(p) else (
            [p] if os.path.isfile(p) else glob.glob(p))
    print(''.join(f'{c:>8}' for c in COLS[:-1]) + '  map')
    for f in files:
        m = metrics(f)
        if not m: continue
        db = by_file.get((os.path.basename(os.path.dirname(f)), os.path.basename(f)), {})
        m['sr'] = db.get('sr_mania', {}).get('0')
        name = os.path.basename(f)
        print(''.join(f"{'' if m.get(c) is None else m[c]:>8}" for c in COLS[:-1]) + '  ' + name[name.find('[') if '[' in name else 0:][:60])

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('osu_dir'); ap.add_argument('--json')
    ap.add_argument('--maps', nargs='+', help='.osu files or folders to measure instead of the dan packs')
    a = ap.parse_args()
    if a.maps: run_maps(a.osu_dir, a.maps)
    else: run(a.osu_dir, a.json)
