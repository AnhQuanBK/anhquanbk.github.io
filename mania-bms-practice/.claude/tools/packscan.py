"""Scan osu! map packs by folder name into a CSV for pickcharts.py (read-only on the osu! folder).

Usage (from the project root):
  python -I -X utf8 .claude/tools/packscan.py "F:/osu!" "7k Jack Maps" .claude/research/research_notes/jack-packs-charts.csv

Takes every 7K mania chart in the Songs folders whose name contains the text. Same columns as collscan.py, plus:
- gap / ngap: main jack gap in ms (the most common gap between two rows sharing a column, +-3 ms) and how many
  repeated notes have it.
- left / right / maxkey: % of notes on S D F, on . ; ' and on the busiest single key.
- srcalc: 1 when the SR was calculated here because osu!.db doesn't list the map yet (osu! still open since the
  import). Checked against osu!.db on 88 pack charts (2026-12-31): mean error 0.002*, worst 0.07*. Rerun after
  closing osu! to get osu!'s own SR.
lv is the pack's own level label (reg6, Gamma, ...). Charts under 100 notes (placeholders) are left out.
"""
import sys, os, re, csv, math, hashlib
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import collscan as CS, sections as SC
from osudb import parse_osudb, parse_scores, OWN_NAMES


def mania_sr(path, rate=1.0):
    """osu!mania star rating from the .osu file (strain-decay algorithm, 400 ms sections)."""
    sec = None; o = []; K = 7
    for l in open(path, encoding='utf-8-sig', errors='replace'):
        l = l.strip()
        if l.startswith('['): sec = l; continue
        if sec == '[Difficulty]' and l.startswith('CircleSize'): K = int(float(l.split(':')[1]))
        if sec == '[HitObjects]' and l:
            p = l.split(','); t = int(float(p[2])); c = min(K - 1, int(float(p[0])) * K // 512)
            e = int(p[5].split(':')[0]) if int(p[3]) & 128 else t
            o.append((t / rate, c, e / rate))
    o.sort(key=lambda x: x[0])
    st = [0] * K; en = [0] * K; ind = [0] * K; I = 0; O = 1; peaks = []; cur = 0; end = None
    for (pt, _, _), (t, c, e) in zip(o, o[1:]):
        if end is None: end = math.ceil(t / 400) * 400
        while t > end:
            peaks.append(cur)
            cur = I * .125 ** ((end - pt) / 1000) + O * .3 ** ((end - pt) / 1000); end += 400
        overlap = False; close = abs(e - t); hold = 1; add = 0
        for i in range(K):
            overlap |= en[i] > t + 1 and e > en[i] + 1
            if en[i] > e + 1: hold = 1.25
            close = min(close, abs(e - en[i]))
        if overlap: add = 1 / (1 + math.exp(.27 * (30 - close)))
        ind[c] = ind[c] * .125 ** ((t - st[c]) / 1000) + 2 * hold
        I = max(I, ind[c]) if t - pt <= 1 else ind[c]
        O = O * .3 ** ((t - pt) / 1000) + (1 + add) * hold
        st[c] = t; en[c] = e; cur = max(cur, I + O)
    peaks.append(cur)
    return .018 * sum(p * .9 ** i for i, p in enumerate(sorted((p for p in peaks if p > 0), reverse=True)))


def header(raw):
    kv = {}
    for l in raw.decode('utf-8-sig', 'replace').splitlines():
        if l.startswith('[HitObjects'): break
        k, _, v = l.partition(':'); kv.setdefault(k.strip(), v.strip())
    return kv


def scan(job):
    path, m, ps = job
    _, _, objs = SC.load(path, 1.0)
    n = len(objs)
    if n < 100: return None
    calc = 0
    if not (m.get('sr_mania') or {}).get('0'):
        m['sr_mania'] = {k: round(mania_sr(path, r), 3) for k, r in (('0', 1), ('256', .75), ('64', 1.5))}
        m.update(n_circles=n, n_sliders=0); calc = 1
    r = CS.chart_row(m, path, ps)
    if not r: return None
    rows = {}
    for t, c, _ in objs: rows.setdefault(t, set()).add(c)
    ts = sorted(rows); g = Counter()
    for a, b in zip(ts, ts[1:]):
        if rows[a] & rows[b]: g[round(b - a)] += len(rows[a] & rows[b])
    near = lambda x: sum(v for k, v in g.items() if abs(k - x) <= 3)
    gap = max(g, key=near) if g else ''
    key = Counter(o[1] for o in objs); pct = lambda cs: round(100 * sum(key[c] for c in cs) / n, 1)
    lv = re.search(r'//\s*(\S+)\s*$', m['diff'])
    if lv: r['lv'] = lv.group(1)
    r.update(gap=gap, ngap=near(gap) if g else 0, left=pct((0, 1, 2)), right=pct((4, 5, 6)),
             maxkey=round(100 * max(key.values()) / n, 1), srcalc=calc)
    return r


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    D, text, out = sys.argv[1].rstrip('/\\') + '/', sys.argv[2].lower(), sys.argv[3]
    by = {m['md5']: m for m in parse_osudb(D + 'osu!.db')[1]}
    own = {}
    for s in parse_scores(D + 'scores.db')[1]:
        if s['mode'] == 3 and s['player'] in OWN_NAMES: own.setdefault(s['md5'], []).append(s)
    jobs = []; folders = [f for f in os.listdir(D + 'Songs') if text in f.lower()]
    for fo in folders:
        for f in os.listdir(D + 'Songs/' + fo):
            if not f.lower().endswith('.osu'): continue
            path = D + 'Songs/' + fo + '/' + f
            raw = open(path, 'rb').read(); md5 = hashlib.md5(raw).hexdigest(); kv = header(raw)
            if kv.get('Mode') != '3' or float(kv.get('CircleSize', 0)) != 7: continue
            m = by.get(md5) or dict(artist=kv['Artist'], title=kv['Title'], diff=kv['Version'])
            jobs.append((path, m, own.get(md5, [])))
    with ProcessPoolExecutor(min(4, os.cpu_count() or 1)) as ex:
        res = list(ex.map(scan, jobs, chunksize=8))
    rows = sorted((r for r in res if r), key=lambda r: r['sr'])
    if not rows: sys.exit('no charts found')
    with open(out, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    print(f"{len(folders)} folders, {len(jobs)} 7K charts, {len(rows)} written, {len(jobs) - len(rows)} placeholders left out, "
          f"SR calculated for {sum(r['srcalc'] for r in rows)}")


if __name__ == '__main__':
    main()
