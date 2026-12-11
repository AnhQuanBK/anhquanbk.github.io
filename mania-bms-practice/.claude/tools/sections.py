"""Split one 7K chart into sections by pattern type, compare each type with the dan songs, and score
your saved replays per section type (read-only).

Usage:
  python -X utf8 sections.py "F:/osu!" "<path to .osu>" [--rate 0.75] [--bars] [--light 0.75] [--jack 25]

Why: a chart's overall metrics (SR, s30) blend different section types. A map with chordstream and
chordjack sections can be "10th dan" overall while one type plays like Gamma and the other like 9th
for you. This finds the sections, measures each type against the matching dan slot over a window of
the same length, and shows which type your replays actually lose accuracy on.

Steps
1. Bars: 4 beats from each uninherited timing point (4/4 assumed). Per bar: notes, rows, chord
   (notes per row), jack% (notes that repeat a column from the previous row), cj% (chordjack rows).
2. Label each bar (thresholds are options):
     light  bar notes/s < LIGHT x the chart's s30 (breaks, intros, thin fills)
     CJ     chordjack:   jack% >= JACK and chord >= 2.5
     J      jack (thin): jack% >= JACK and chord <  2.5
     CS     chordstream: jack% <  JACK and chord >= 2.0
     S      stream:      jack% <  JACK and chord <  2.0
   A single bar whose two neighbours share a different label takes their label (one-bar blips).
   Consecutive bars with one label form a section.
3. Per section: duration, notes/s, rows/s, chord, chord-size mix, jack%, median jack gap (ms), cj%,
   busiest finger and hand over 2 s (as in danpattern.py).
4. Dan ladder per type: for the type's longest section (at least 8 s), every dan song of the matching
   slot (CS -> Stream/Stamina pack, CJ/J -> Jack pack, S -> Speed pack) is measured over its densest
   window of the same length, and the section is placed on that ladder by notes/s. Your best NoMod
   accuracy on each dan song is shown, so a section score can be read against it.
5. Replays: each saved replay of this .osu (Data/r/<md5>-*.osr, Random/Mirror skipped) is re-judged
   with hiterr.py and scored per section type (light = everything not in a typed section).
   HT/DT replays are judged with the windows scaled by the rate (the game judges in real time), and
   their UR is in map time. The replay acc is close to, not equal to, the scores.db acc (within ~0.6).

--rate scales the chart (0.75 = HT) before measuring. It does not change which replays are read.
"""
import sys, os, glob, re, argparse, statistics
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import danpattern as dp
import hiterr as H
from osudb import parse_osudb, parse_scores, OWN_NAMES, acc

PACK_FOR = {'CS': ['Stream'], 'CJ': ['Jack'], 'J': ['Jack'], 'S': ['Speed']}
NAMES = {'CS': 'chordstream', 'CJ': 'chordjack', 'J': 'jack', 'S': 'stream', 'light': 'light'}
LADDER = ['5th', '6th', '7th', '8th', '9th', '10th', 'Gamma', 'Azimuth', 'Zenith', 'Stellium']

def load(path, rate):
    keys, od, hp, tps, objs = dp.parse_osu(path)
    tps = [(t / rate, b / rate, u) for t, b, u in tps]
    # keep scaled note times as floats: int() truncation moved notes on a bar line into the bar before
    # (at 0.9x, 50 of XVOTO's 71 bars changed note counts)
    objs = sorted((t / rate, c, l) for t, c, l in objs)
    return keys, tps, objs

BAR_EPS = 2   # ms: a bar starts this much before its line, so a note written 0-1 ms ahead of a float red line counts in it

def bar_starts(tps, end):
    red = [(t, b) for t, b, u in tps if u and b > 0]
    starts = []
    for i, (t, b) in enumerate(red):
        # BMS converts put a red line on every bar; float drift could add a ~0 ms bar just before the next
        # one, so stop 1 ms short of a following red line (not of the chart end: keep a bar on the last note)
        nxt = red[i + 1][0] - 1 if i + 1 < len(red) else end + 1
        x = t
        while x < nxt: starts.append(x - BAR_EPS); x += 4 * b
    return starts

def stats(objs):
    rows = {}
    for t, c, _ in objs: rows.setdefault(t, set()).add(c)
    rt = sorted(rows); n = sum(len(rows[t]) for t in rt)
    if len(rt) < 2: return None
    L = (rt[-1] - rt[0]) / 1000 or 1
    jacks = 0; jg = []; cj = 0
    for i in range(1, len(rt)):
        sh = rows[rt[i]] & rows[rt[i - 1]]; jacks += len(sh); jg += [rt[i] - rt[i - 1]] * len(sh)
        cj += len(rows[rt[i]]) >= 2 and len(sh) >= 2
    sizes = Counter(len(rows[t]) for t in rt)
    return dict(sec=L, nps=n / L, rows=len(rt) / L, chord=n / len(rt),
                sizes={k: round(100 * v / len(rt)) for k, v in sorted(sizes.items())},
                jack=100 * jacks / n, jackms=statistics.median(jg) if jg else None, cj=100 * cj / len(rt),
                finger=max(dp.window_max([t for t in rt if c in rows[t]], 2000) for c in range(7)) / 2,
                hand=max(dp.window_max([t for t in rt if rows[t] & s], 2000) for s in ({0, 1, 2}, {4, 5, 6})) / 2)

def densest(objs, w):
    ts = [o[0] for o in objs]; best = (0, 0); j = 0
    for i in range(len(ts)):
        while ts[i] - ts[j] > w: j += 1
        if i - j > best[0]: best = (i - j, ts[j])
    return [o for o in objs if best[1] <= o[0] <= best[1] + w]

def label_bars(objs, starts, light, jack_thr):
    s30 = dp.window_max([o[0] for o in objs], 30000) / 30
    out = []
    for i, b0 in enumerate(starts):
        b1 = starts[i + 1] if i + 1 < len(starts) else b0 + (b0 - starts[i - 1] if i else 1200)
        sub = [o for o in objs if b0 <= o[0] < b1]
        rows = {}
        for t, c, _ in sub: rows.setdefault(t, set()).add(c)
        n = len(sub); nps = n / ((b1 - b0) / 1000)
        # jacks against the row before this bar, too
        prev = set(); jacks = 0; cj = 0
        before = [o for o in objs if o[0] < b0]
        if before:
            pt = before[-1][0]; prev = {c for t, c, _ in before[-8:] if t == pt}
        for t in sorted(rows):
            sh = rows[t] & prev; jacks += len(sh); cj += len(rows[t]) >= 2 and len(sh) >= 2; prev = rows[t]
        chord = n / len(rows) if rows else 0
        jp = 100 * jacks / n if n else 0
        if nps < light * s30: lab = 'light'
        elif jp >= jack_thr: lab = 'CJ' if chord >= 2.5 else 'J'
        else: lab = 'CS' if chord >= 2.0 else 'S'
        out.append(dict(i=i, t0=b0, t1=b1, n=n, nps=nps, rows=len(rows), chord=chord, jack=jp,
                        cj=100 * cj / len(rows) if rows else 0, lab=lab))
    for i in range(1, len(out) - 1):
        if out[i - 1]['lab'] == out[i + 1]['lab'] != out[i]['lab']: out[i]['lab2'] = out[i - 1]['lab']
    for b in out: b['lab'] = b.pop('lab2', b['lab'])
    return out, s30

def sections(bars):
    secs = []
    for b in bars:
        if secs and secs[-1]['lab'] == b['lab']: secs[-1]['t1'] = b['t1']; secs[-1]['bars'] += 1
        else: secs.append(dict(lab=b['lab'], t0=b['t0'], t1=b['t1'], bars=1))
    return secs

def dan_songs(osu_dir, packs, best):
    out = []
    for cat, sid in dp.PACKS.items():
        if cat not in packs: continue
        folder = glob.glob(os.path.join(osu_dir, 'Songs', sid + ' *'))[0]
        for f in sorted(glob.glob(os.path.join(glob.escape(folder), '*.osu'))):
            name = os.path.basename(f); diff = name[name.index('[') + 1:-5]; t = dp.tier_of(diff)
            if not t or t not in LADDER or ' 0.8' in diff or name.startswith('ftvwxri_'): continue
            _, _, _, _, o = dp.parse_osu(f)
            out.append(dict(tier=t, cat='Stamina' if 'Stamina Practice' in name else cat,
                            song=re.sub(r'^~[^~]+~\s*', '', diff)[:30], objs=o, best=best.get(norm(f))))
    return sorted(out, key=lambda d: LADDER.index(d['tier']))

def norm(p): return os.path.normcase(os.path.normpath(p))

def fmt(s):
    jm = f"{s['jackms']:.0f}" if s['jackms'] else '-'
    return (f"{s['sec']:5.1f}s {s['nps']:5.1f} {s['rows']:5.1f} {s['chord']:5.2f} {s['jack']:4.0f} {jm:>4} "
            f"{s['cj']:4.0f} {s['finger']:4.1f} {s['hand']:4.1f}  " + ' '.join(f"{k}:{v}" for k, v in s['sizes'].items()))

HDR = f"{'len':>6} {'nps':>5} {'rows':>5} {'chord':>5} {'jk%':>4} {'jkms':>4} {'cj%':>4} {'fing':>4} {'hand':>4}  chord sizes (% of rows)"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('osu_dir'); ap.add_argument('osu_file')
    ap.add_argument('--rate', type=float, default=1.0)
    ap.add_argument('--light', type=float, default=0.75, help='light if bar notes/s < this x chart s30')
    ap.add_argument('--jack', type=float, default=25, help='jack%% threshold for J/CJ bars')
    ap.add_argument('--bars', action='store_true', help='print the per-bar table')
    a = ap.parse_args()

    keys, tps, objs = load(a.osu_file, a.rate)
    if keys != 7: sys.exit(f'{keys}K chart: only 7K is supported')
    bars, s30 = label_bars(objs, bar_starts(tps, objs[-1][0]), a.light, a.jack)
    secs = sections(bars)
    print(f"{os.path.basename(a.osu_file)}  rate {a.rate}  chart s30 {s30:.1f}  light < {a.light * s30:.1f} notes/s")
    if a.bars:
        for b in bars:
            print(f"  bar {b['i']:3d} {b['t0'] / 1000:6.1f}s {b['lab']:5} n{b['n']:3d} rows{b['rows']:3d} "
                  f"chord {b['chord']:.2f} jack% {b['jack']:3.0f} cj% {b['cj']:3.0f}")

    print('\nSections (light ones hidden)\n  type          time        ' + HDR)
    typed = {}
    for s in secs:
        if s['lab'] == 'light': continue
        st = stats([o for o in objs if s['t0'] <= o[0] < s['t1']])
        if not st: continue
        s['st'] = st; typed.setdefault(s['lab'], []).append(s)
        print(f"  {NAMES[s['lab']]:12} {s['t0'] / 1000:5.1f}-{s['t1'] / 1000:5.1f}s {fmt(st)}")

    # dan ladder per type
    od_, maps = parse_osudb(os.path.join(a.osu_dir, 'osu!.db'))
    _, scores = parse_scores(os.path.join(a.osu_dir, 'scores.db'))
    bestmd5 = {}
    for sc in scores:
        if sc['mode'] != 3 or sc['player'] not in OWN_NAMES or sc['mods'] & (2 | 16 | 64 | 256): continue
        x = acc(sc)
        if x is not None and x > bestmd5.get(sc['md5'], 0): bestmd5[sc['md5']] = x
    best = {norm(os.path.join(a.osu_dir, 'Songs', m['folder'], m['file'])): bestmd5.get(m['md5']) for m in maps}
    for lab, ss in typed.items():
        ref = max(ss, key=lambda s: s['st']['sec'])
        w = max(8000, min(30000, (ref['t1'] - ref['t0'])))
        songs = dan_songs(a.osu_dir, PACK_FOR[lab], best)
        print(f"\nDan ladder for {NAMES[lab]}: densest {w / 1000:.0f} s of each {'/'.join(PACK_FOR[lab])} dan song"
              f" vs the longest {NAMES[lab]} section\n  {'tier':8} {'song':30} " + HDR + "  your best")
        placed = False; mine = ref['st']
        for d in songs:
            st = stats(densest(d['objs'], w))
            if not placed and st['nps'] > mine['nps']:
                print(f"  {'>> this':8} {NAMES[lab] + ' section':30} {fmt(mine)}"); placed = True
            b = f"{d['best']:.2f}" if d['best'] else ''
            print(f"  {d['tier']:8} {d['song']:30} {fmt(st)}  {b}")
        if not placed: print(f"  {'>> this':8} {NAMES[lab] + ' section':30} {fmt(mine)}")

    # replays per section type
    m = next((m for m in maps if norm(os.path.join(a.osu_dir, 'Songs', m['folder'], m['file'])) == norm(a.osu_file)), None)
    if not m: print('\n(chart not in osu!.db: no replays)'); return
    od, notes = H.read_osu(a.osu_file, 7); w0 = H.windows(od)
    spans = [(s['lab'], s['t0'] * a.rate, s['t1'] * a.rate) for s in secs]   # back to map time
    def typ(t):
        for lab, t0, t1 in spans:
            if t0 <= t < t1: return lab
        return 'light'
    groups = Counter(typ(n[0]) for n in notes)
    osrs = sorted(glob.glob(os.path.join(a.osu_dir, 'Data', 'r', m['md5'] + '-*.osr')))
    print(f"\nReplays of this .osu: {len(osrs)}  (acc per section type; notes: "
          + ', '.join(f"{NAMES[k]} {v}" for k, v in groups.items()) + ')')
    for osr in osrs:
        h, frames = H.read_osr(osr)
        if h['mods'] & (2097152 | 1073741824): print(f"  {h['time']}  Random/Mirror, skipped"); continue
        r = 0.75 if h['mods'] & 256 else 1.5 if h['mods'] & (64 | 512) else 1.0   # HT / DT, NC
        w = {k: v * r for k, v in w0.items()}   # the game judges in real time: windows in map time scale with rate
        hits = {(t, c): e for t, c, e in H.hit_errors(frames, notes, 7, w)}
        parts = []
        for lab in groups:
            sel = [n for n in notes if typ(n[0]) == lab]; es = [hits[n] for n in sel if n in hits]
            if not es: continue
            parts.append(f"{NAMES[lab]} {H.judge_acc(es, len(sel), w):5.2f}% miss {len(sel) - len(es):3d} "
                         f"UR {10 * statistics.pstdev(es):3.0f}")
        all_e = list(hits.values())
        print(f"  {h['time'][:10]} mods {h['mods']:<4} all {H.judge_acc(all_e, len(notes), w):5.2f}% | " + ' | '.join(parts))

if __name__ == '__main__':
    main()
