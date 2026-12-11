"""Find a chart in the osu! library by name and print its full profile and play history (read-only).

Usage:
  python -I -X utf8 chartinfo.py "F:/osu!" "xvoto zoi"            (words matched in "artist - title [diff]")
  python -I -X utf8 chartinfo.py "F:/osu!" "xvoto" --pick 2        (choose one of several matches)
  python -I -X utf8 chartinfo.py "F:/osu!" --md5 <beatmap md5>
  add --json out.json for the raw numbers

Matching is case-insensitive; every word of the query must appear. Only 7K mania charts are listed.
With several matches it lists them (numbered, with SR and play count) and stops, unless --pick is given.

For the chosen chart it prints:
- the same profile as one row of collscan.py (so the numbers match the collection docs 08-10): SR at NoMod / HT / DT,
  table level, length, main BPM and BPM changes, density (nps, rows/s, pk4, s30, peak and p90 of the +-1 s local
  density, share of notes at >= 16 and >= 19 notes/s), chord, single%, hand, jack%, cj%, rhy, snapH, LN%,
  time share of chordstream / chordjack / jack / stream / light bars, single Space notes per minute at >= 12 notes/s,
  type, tech flag and eSR (SR + the plan's skill offset);
- SR and peak density at 0.75-0.95x (SR linear between HT and NoMod, as in colldoc.py);
- every own play of this .osu: date, mods, acc, misses, and whether it was before or after RETURN;
- the .osu path, to pass to sections.py.
Rate-edited copies (osu-trainer) are separate .osu files with their own plays; search for them by name.
"""
import sys, os, argparse, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from osudb import parse_osudb, parse_scores, OWN_NAMES, acc, judged
import collscan as CS

MODS = [(1, 'NF'), (2, 'EZ'), (16, 'HR'), (64, 'DT'), (256, 'HT'), (512, 'NC'), (2097152, 'RD'), (1073741824, 'MR')]


def name(m): return f"{m['artist']} - {m['title']} [{m['diff']}]"


def mods_str(x): return ' '.join(n for b, n in MODS if x & b) or 'NM'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('osu_dir'); ap.add_argument('query', nargs='?', default='')
    ap.add_argument('--md5'); ap.add_argument('--pick', type=int); ap.add_argument('--json')
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding='utf-8')
    d = a.osu_dir
    _, maps = parse_osudb(os.path.join(d, 'osu!.db'))
    k7 = [m for m in maps if m['mode'] == 3 and int(m['cs']) == 7]
    if a.md5:
        hits = [m for m in k7 if m['md5'] == a.md5]
    else:
        words = a.query.lower().split()
        if not words: ap.error('give a query or --md5')
        hits = [m for m in k7 if all(w in name(m).lower() for w in words)]
    hits.sort(key=lambda m: (name(m).lower(), m['sr_mania'].get('0', 0)))
    _, scores = parse_scores(os.path.join(d, 'scores.db'))
    own = {}
    for s in scores:
        if s['mode'] == 3 and s['player'] in OWN_NAMES: own.setdefault(s['md5'], []).append(s)
    if not hits:
        print('No 7K chart matches. Try fewer or shorter words.'); return
    if len(hits) > 1 and not a.pick:
        print(f'{len(hits)} matches; rerun with --pick N:')
        for i, m in enumerate(hits[:60], 1):
            print(f"  {i:3d}. {m['sr_mania'].get('0', 0):5.2f}*  plays {len(own.get(m['md5'], [])):3d}  {name(m)}")
        if len(hits) > 60: print(f'  ... {len(hits) - 60} more; narrow the query')
        return
    m = hits[(a.pick or 1) - 1]
    path = os.path.join(d, 'Songs', m['folder'], m['file'])
    if not os.path.exists(path):
        print(f'.osu file missing: {path}'); return
    ps = own.get(m['md5'], [])
    r = CS.chart_row(m, path, ps)
    if not r:
        print('Could not parse the chart.'); return

    print(name(m))
    print(f"  md5 {m['md5']}\n  osu {path}\n")
    print(f"SR {r['sr']:.2f}  HT {r['sr_ht'] or '—'}  DT {r['sr_dt'] or '—'}  level {r['lv']}  "
          f"type {r['type']}{' +tech' if r['tech'] else ''}  eSR {r['esr']:.2f}")
    print(f"length {r['len']:.0f} s  BPM {r['bpm']}{' (changes >10%)' if r['bpmvar'] else ''}  LN {r['ln']}%")
    print(f"density  nps {r['nps']}  rows/s {r['rows']}  pk4 {r['pk4']}  s30 {r['s30']}  "
          f"local peak {r['locmax']:.1f}  p90 {r['loc_p90']:.1f}  notes at >=16 / >=19 nps: {r['f16']}% / {r['f19']}%")
    print(f"shape    chord {r['chord']}  single {r['single']}%  hand {r['hand']}  jack {r['jack']}%  cj {r['cj']}%  "
          f"rhy {r['rhy']}  snapH {r['snapH']}")
    print(f"time in  chordstream {r['CS']}%  chordjack {r['CJ']}%  jack {r['J']}%  stream {r['S']}%  light {r['light']}%   "
          f"single Space/min at >=12 nps {r['thumb_pm']}")
    if r['sr_ht'] != '':
        print('\nat rate  ' + '  '.join(
            f"{k:.2f}x SR {r['sr'] + (k - 1) / 0.25 * (r['sr'] - r['sr_ht']):.2f} peak {r['locmax'] * k:.1f}"
            for k in (0.95, 0.9, 0.85, 0.8, 0.75)))
    n_notes = m['n_circles'] + m['n_sliders']
    print(f"\nOwn plays of this .osu: {len(ps)}  (best NoMod pass {r['best'] or '—'}, since {CS.RETURN}: {r['best_now'] or '—'})")
    for s in sorted(ps, key=lambda s: s['time'] or ''):
        tag = 'fail (exported)' if judged(s) < n_notes else ''
        print(f"  {(s['time'] or '?')[:16]}  {'post' if (s['time'] or '') >= CS.RETURN else 'pre '}  "
              f"{mods_str(s['mods']):6} {acc(s):6.2f}%  miss {s['miss']:3d}  {tag}")
    if a.json:
        json.dump(dict(chart=name(m), md5=m['md5'], profile=r,
                       plays=[dict(time=s['time'], mods=mods_str(s['mods']), acc=acc(s), miss=s['miss']) for s in ps]),
                  open(a.json, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
