"""Pattern scan of every chart in one osu! collection, to pick practice charts (read-only).

Usage:
  python -I collscan.py "F:/osu!" "Stratosphere" out.csv

One CSV row per chart: SR (NoMod), table level, own plays / best NoMod pass / last play, length, main BPM,
bpmvar (uninherited BPM changes >10%), danpattern.py metrics (nps, rows/s, chord, single%, pk4, s30,
hand, jack%, cj%, rhy, snapH, ln%), and:
- locmax: densest +-1 s window around any note, in notes/s. f16 / f19: % of notes whose +-1 s window is
  >=16 / >=19 notes/s; f1619 = f16 - f19. (16 notes/s is where the player's hits went late, 2026-12-10.)
- CS / CJ / J / S / light: % of chart time in bars labelled chordstream / chordjack / jack / stream /
  light by sections.py (light = below 0.75 x the chart's s30, so it is relative to the chart).
- thumb_pm: rows per minute where Space (col 4) is hit without any left-finger note, at >=12 notes/s
  (the late-thumb case found 2026-12-10).
- sr_ht / sr_dt: SR with HT (0.75x) / DT (1.5x) from osu!.db. SR at a rate r <= 1 is close to linear between
  them: SR(r) = sr + (r - 1) / 0.25 * (sr - sr_ht). Checked against 324 rate-edited copies (0.6-0.95x) in the
  library on 2026-12-11: mean error 0.014*. loc_p90: 90th percentile of the per-note +-1 s density; at rate r,
  every density column scales by r (locmax * r, loc_p90 * r).
- best = best NoMod pass ever; best_now = best NoMod pass since RETURN (after the break).
- type: the largest of CS / S / JK (= CJ + J) by time share ('light' if none). tech = 1 when rhy >= 38
  or snapH >= 2.3. esr = SR + the plan's offset (S +0.3, tech +0.7, JK +0.4, CS 0; with tech, the
  smaller of the two applies; with rhy >= 60 the chart counts as tech, +0.7).
"""
import sys, os, re, csv, bisect
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import danpattern as dp, sections as SC
from osudb import parse_osudb, parse_scores, parse_collections, OWN_NAMES, acc, judged
RETURN = '2026-12-09'   # first session after the 2025-07 to 2026-12 break
# Plan v1.3 eSR offsets (speed +0.8 -> +0.3, Week 1 review 2026-12-14); a chart that mixes two skills takes the smaller one
OFFSET = {'S': 0.3, 'tech': 0.7, 'JK': 0.4, 'CS': 0.0}


def chart_row(m, path, ps):
    """One CSV row for the chart m (an osu!.db entry) at path; ps = the player's own scores on it. None if unparsable."""
    met = dp.metrics(path)
    if not met: return None
    keys, tps, objs = SC.load(path, 1.0)
    objs = [o for o in objs]
    ts = [o[0] for o in objs]
    # local density, ±1 s window, per note
    loc = [(bisect.bisect_right(ts, t+1000) - bisect.bisect_left(ts, t-1000)) / 2 for t in ts]
    n = len(ts)
    f16 = sum(x >= 16 for x in loc) / n; f19 = sum(x >= 19 for x in loc) / n
    f1619 = f16 - f19
    # bar labels
    bars, s30 = SC.label_bars(objs, SC.bar_starts(tps, ts[-1]), 0.75, 25)
    lab = {}
    for b in bars: lab[b['lab']] = lab.get(b['lab'], 0) + (b['t1'] - b['t0'])
    tot = sum(lab.values()) or 1
    share = {k: lab.get(k, 0) / tot for k in ['CS', 'CJ', 'J', 'S', 'light']}
    # thumb: rows with Space (col 3) and no left-finger note, at local >= 12 nps
    rowsd = {}
    for t, c, _ in objs: rowsd.setdefault(t, set()).add(c)
    thumb = 0
    for t, cs in rowsd.items():
        if 3 in cs and not cs & {0, 1, 2}:
            i = bisect.bisect_left(ts, t); 
            if loc[i] >= 12: thumb += 1
    mins = met['len_s'] / 60 or 1
    red = [(t, b) for t, b, u in tps if u and b > 0]
    bpms = sorted({round(60000 / b) for t, b in red if 20 < 60000 / b < 1000})
    bpm_var = (max(bpms) / min(bpms) > 1.1) if bpms else False
    nm = [s for s in ps if not s['mods'] & (2|16|64|256) and judged(s) >= m['n_circles'] + m['n_sliders']]
    best = max((acc(s) for s in nm), default=None)
    now = max((acc(s) for s in nm if (s['time'] or '') >= RETURN), default=None)
    last = max((s['time'] or '' for s in ps), default='')
    lv = re.search(r'\b(sl|st|dy)_?(\d+)', m['diff'])
    act = {'CS': share['CS'], 'S': share['S'], 'JK': share['CJ'] + share['J']}
    typ = max(act, key=act.get) if max(act.values()) > 0 else 'light'
    tech = met['rhy'] >= 38 or (met.get('snapH') or 0) >= 2.3
    offs = [OFFSET.get(typ, 0.0)] + ([OFFSET['tech']] if tech else [])
    off = min(offs) if typ != 'light' else (OFFSET['tech'] if tech else 0)
    if met['rhy'] >= 60: off = OFFSET['tech']   # rhythm changes on most rows: tech is the main skill
    lsort = sorted(loc)
    return dict(sr=m['sr_mania'].get('0', 0), sr_ht=m['sr_mania'].get('256', ''), sr_dt=m['sr_mania'].get('64', ''), lv=lv.group(1)+lv.group(2) if lv else '?',
        title=f"{m['artist']} - {m['title']} [{m['diff']}]", plays=len(ps), best=round(best, 2) if best else '', best_now=round(now, 2) if now else '',
        last=last[:10], len=met['len_s'], bpm=met['bpm'] or '', bpmvar=int(bpm_var),
        nps=met['nps'], rows=met['rows/s'], chord=met['chord'], single=met['single%'], pk4=met['pk4'],
        s30=met['s30'], hand=met['hand'], jack=met['jack%'], cj=met['cj%'], rhy=met['rhy'], snapH=met.get('snapH'),
        ln=met['ln%'], locmax=max(loc), loc_p90=lsort[int(0.9 * (len(lsort) - 1))], f16=round(100*f16), f1619=round(100*f1619), f19=round(100*f19),
        CS=round(100*share['CS']), CJ=round(100*share['CJ']), J=round(100*share['J']), S=round(100*share['S']),
        light=round(100*share['light']), thumb_pm=round(thumb/mins, 1),
        type=typ, tech=int(tech), esr=round(m['sr_mania'].get('0', 0) + off, 2), path=path)


def main():
    global D
    D = sys.argv[1].rstrip('/\\') + '/'
    _, maps = parse_osudb(D+'osu!.db'); by = {m['md5']: m for m in maps}
    _, scores = parse_scores(D+'scores.db')
    _, colls = parse_collections(D+'collection.db')
    hs = [h for n, h in colls if sys.argv[2].lower() in n.lower()][0]
    plays = {}
    for s in scores:
        if s['mode'] != 3 or s['player'] not in OWN_NAMES: continue
        plays.setdefault(s['md5'], []).append(s)
    rows_out = []
    for h in hs:
        m = by.get(h)
        if not m: continue
        path = os.path.join(D, 'Songs', m['folder'], m['file'])
        if not os.path.exists(path): print('missing', path); continue
        r = chart_row(m, path, plays.get(h, []))
        if r: rows_out.append(r)
    with open(sys.argv[3], 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(rows_out[0])); w.writeheader(); w.writerows(rows_out)
    print(len(rows_out), 'charts')


if __name__ == '__main__':
    main()
