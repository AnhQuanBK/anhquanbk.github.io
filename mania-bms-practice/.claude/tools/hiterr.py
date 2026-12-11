"""Hit-error analysis from osu! stable's local replays (read-only).

Usage:
  python hiterr.py "F:/osu!" --since 2026-12-09

For every own 7K NoMod-family score saved since the date, it finds the replay in Data/r/ (named
<beatmap md5>-<ticks>.osr) and prints the mean hit error, UR and early/late counts. It also prints
every older replay of the same chart, so today's timing can be compared with the peak.

Hit error = key-down time minus note time, in ms (positive = late). It is computed from the replay
frames, which already include the universal offset, so it matches the in-game hit error meter.
Only note heads are judged (LN releases are ignored). A failed play is saved only when its replay is
exported from the fail screen; it has fewer judged notes than the chart, is scored over the notes it reached,
and is marked "failed at".
Random/Mirror replays are skipped, because their columns no longer match the .osu file. Windows are the osu! stable mania ones:
300g 16 ms, 300 64-3*OD, 200 97-3*OD, 100 127-3*OD, 50 151-3*OD, miss 188-3*OD.
`acc if centred` re-judges the same presses with the mean bias removed: the accuracy lost to a
constant early/late shift, as opposed to spread (UR) and misses.
"""
import sys, os, glob, lzma, statistics, argparse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from osudb import R, ticks_to_iso, parse_osudb, parse_scores, OWN_NAMES

def read_osr(path):
    r = R(open(path, 'rb').read())
    h = {}
    h['mode'] = r.u8(); h['ver'] = r.i32(); h['md5'] = r.s(); h['player'] = r.s(); r.s()
    h['n300'], h['n100'], h['n50'], h['geki'], h['katu'], h['miss'] = [r.u16() for _ in range(6)]
    h['score'] = r.i32(); h['combo'] = r.u16(); r.b(); h['mods'] = r.i32(); r.s()
    h['time'] = ticks_to_iso(r.i64())
    n = r.i32(); raw = lzma.decompress(r.take(n)).decode()
    t = 0; frames = []
    for f in raw.split(','):
        if not f: continue
        w, x, _, _ = f.split('|')
        if int(w) == -12345: continue
        t += int(w); frames.append((t, int(float(x))))
    return h, frames

def read_osu(path, keys):
    notes = []; od = None; sec = None
    for line in open(path, encoding='utf-8', errors='replace'):
        line = line.strip()
        if line.startswith('['): sec = line; continue
        if sec == '[Difficulty]' and line.startswith('OverallDifficulty'): od = float(line.split(':')[1])
        if sec == '[HitObjects]' and line:
            p = line.split(',')
            notes.append((int(p[2]), min(keys - 1, int(int(p[0]) * keys / 512))))
    return od, sorted(notes)

def windows(od):
    return dict(g=16, p=64 - 3*od, gr=97 - 3*od, ok=127 - 3*od, meh=151 - 3*od, miss=188 - 3*od)

def hit_errors(frames, notes, keys, w):
    presses = [[] for _ in range(keys)]; prev = 0
    for t, x in frames:
        for c in range(keys):
            if x & (1 << c) and not prev & (1 << c): presses[c].append(t)
        prev = x
    out = []
    for c in range(keys):
        cn = [n[0] for n in notes if n[1] == c]; i = 0
        for pt in presses[c]:
            while i < len(cn) and pt - cn[i] > w['meh']: i += 1
            if i < len(cn) and abs(pt - cn[i]) <= w['miss']:
                if abs(pt - cn[i]) <= w['meh']: out.append((cn[i], c, pt - cn[i]))
                i += 1
    return sorted(out)

def judge_acc(errs, n_notes, w, shift=0.0):
    pts = 0
    for e in errs:
        a = abs(e - shift)
        pts += 300 if a <= w['p'] else 200 if a <= w['gr'] else 100 if a <= w['ok'] else 50 if a <= w['meh'] else 0
    return 100 * pts / (300 * n_notes)

def report(osr, osu_path, keys):
    h, frames = read_osr(osr)
    if h['mods'] & (2097152 | 1073741824): return 'rd'   # Random / Mirror move the columns
    od, notes = read_osu(osu_path, keys)
    judged = h['n300'] + h['geki'] + h['katu'] + h['n100'] + h['n50'] + h['miss']
    w = windows(od)
    hits = hit_errors(frames, notes, keys, w)
    e = [x[2] for x in hits]
    if len(e) < 10: return None
    third = len(hits) // 3
    col = [[x[2] for x in hits if x[1] == c] for c in range(keys)]
    mean = statistics.mean(e)
    return dict(time=h['time'], mods=h['mods'], miss=h['miss'], n=len(notes), judged=judged,
                mean=mean, median=statistics.median(e), ur=10 * statistics.pstdev(e),
                early=sum(x < -w['p'] for x in e), late=sum(x > w['p'] for x in e),
                acc=judge_acc(e, judged, w), acc_centred=judge_acc(e, judged, w, mean),
                mean_thirds=[statistics.mean([x[2] for x in hits[k*third:(k+1)*third]]) for k in range(3)],
                col_mean=[statistics.mean(c) if c else float('nan') for c in col])

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('osu_dir'); ap.add_argument('--since', required=True)
    a = ap.parse_args()
    _, maps = parse_osudb(os.path.join(a.osu_dir, 'osu!.db'))
    _, scores = parse_scores(os.path.join(a.osu_dir, 'scores.db'))
    by = {m['md5']: m for m in maps}
    charts = []
    for s in sorted(scores, key=lambda s: s['time'] or ''):
        m = by.get(s['md5'])
        if (s['time'] or '') < a.since or s['mode'] != 3 or s['player'] not in OWN_NAMES or not m: continue
        if s['md5'] not in charts: charts.append(s['md5'])
    for md5 in charts:
        m = by[md5]; keys = int(m['cs'])
        osu_path = os.path.join(a.osu_dir, 'Songs', m['folder'], m['file'])
        print(f"\n{m['artist']} - {m['title']} [{m['diff']}]  {keys}K  SR {m['sr_mania'].get('0', 0):.2f}")
        print(f"  {'date':19}  {'acc':>6}  {'centred':>7}  {'mean':>5}  {'UR':>4}  {'early/late':>10}  miss  mean by third     mean by column")
        for osr in glob.glob(os.path.join(a.osu_dir, 'Data', 'r', md5 + '-*.osr')):
            r = report(osr, osu_path, keys)
            if not r: continue
            if r == 'rd': print(f"  {read_osr(osr)[0]['time']}  (Random/Mirror, skipped)"); continue
            print(f"  {r['time']}  {r['acc']:6.2f}  {r['acc_centred']:7.2f}  {r['mean']:+5.1f}  {r['ur']:4.0f}  "
                  f"{r['early']:4d}/{r['late']:<5d}  {r['miss']:4d}  "
                  f"{' '.join(f'{x:+5.1f}' for x in r['mean_thirds'])}  {' '.join(f'{x:+5.1f}' for x in r['col_mean'])}"
                  + (f"  failed at {r['judged']}/{r['n']} notes" if r['judged'] < r['n'] else ''))

if __name__ == '__main__':
    main()
