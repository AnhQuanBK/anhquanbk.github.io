"""Check charts before suggesting them, or list candidates for a practice slot, from the collection CSVs (read-only).

Usage (from the project root):
  python -I -X utf8 .claude/tools/pickcharts.py check "elina inferno" "wholeheartedly"
  python -I -X utf8 .claude/tools/pickcharts.py find --axis chordstream --esr 6.0 6.4 [--fresh] [--top 15]
  python -I -X utf8 .claude/tools/pickcharts.py find --axis speed --esr 6.2 6.4 --lv sl7 sl8 sl9

Reads research/research_notes/{stratosphere,orbital-space,sea-of-stars}-charts.csv (made by collscan.py),
jack-packs-charts.csv (the "7k Jack Maps" osu! packs, made by packscan.py) and the session log (log/week-*.md).
No osu! folder needed. Other charts (osu! maps, dan packs) are not in the CSVs: run chartinfo.py on them instead.

check  Every word of each query must appear in the chart's title (case-insensitive). For each match it prints
       type and tech flag, eSR by the plan's rule and as tech, rhythm (rhy, snapH), density, section shares,
       chordjack share, LN, BPM changes, plays from the CSV, and the log rows (log/week-*.md) that name it.
       WARN lines name what would make the chart wrong for a slot.
find   Candidates for one axis in an eSR range, sorted by eSR. Leaves out by default: tech-flagged charts
       (unless --axis tech or --tech), BPM changes > 10%, LN > --max-ln %, osu-trainer rate copies.
         chordstream  type CS     speed  type S     jack  type JK     tech  tech flag set
       A tech-flagged chart is placed by its eSR as tech (SR + 0.7) whenever that is higher than the plan's
       eSR, because the plan's two-skill rule (take the smaller offset) put Elina [INFERNO] at 6.30 and it
       played like a 7.0 (87.32% on 2026-12-13).
       Jack-pack charts with jacks ("+jacks", below) are left out of chordstream and speed, whatever their type:
       use --axis jack or any, or check. For pack charts the output adds the main jack gap (ms) and note balance.

Type gets "+jacks" (and check a WARN) when >= 10% of the time is jack bars or >= 5% of notes are chordjack.
The CSVs' plays / best columns are as of their last collscan.py run; the log rows are current.
"""
import sys, os, re, csv, argparse, unicodedata, glob
sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)  # .claude
COLLS = [('Stratosphere', 'stratosphere'), ('Orbital Space', 'orbital-space'), ('Sea of Stars', 'sea-of-stars'),
         ('Jack packs', 'jack-packs')]
LOG_GLOB = os.path.join(ROOT, 'log', 'week-*.md')  # one file per plan week; log/sessions.md is the hub
TECH_OFF = 0.7
NUM = ['sr', 'plays', 'best', 'best_now', 'len', 'bpm', 'bpmvar', 'nps', 'chord', 'hand', 'jack', 'cj', 'rhy', 'snapH',
       'ln', 'locmax', 'f16', 'f19', 'CS', 'CJ', 'J', 'S', 'light', 'tech', 'esr', 'gap', 'ngap', 'left', 'right', 'maxkey']
RATE_COPY = re.compile(r'\d\.\d+x\b')
TYPE = {'CS': 'chordstream', 'S': 'stream', 'JK': 'jack', 'light': 'light'}


def norm(s):
    s = unicodedata.normalize('NFKC', s).lower()
    return re.sub(r'[^\w]+', '', s)


def load():
    out, seen = [], set()
    for coll, stem in COLLS:
        p = os.path.join(ROOT, 'research', 'research_notes', f'{stem}-charts.csv')
        if not os.path.isfile(p):
            print(f'(missing {p})', file=sys.stderr); continue
        for r in csv.DictReader(open(p, encoding='utf-8')):
            if r['path'] in seen: continue
            seen.add(r['path'])
            for k in NUM: r[k] = float(r[k]) if r.get(k) not in ('', None) else None
            r['coll'] = coll
            r['JK'] = (r['CJ'] or 0) + (r['J'] or 0)
            # table charts end in "[[BMS] [sl_0]]"; in the packs the [[...] part holds the song name, so keep it
            t = r['title'] if coll == 'Jack packs' else re.sub(r'\s*\[\[.*$', '', r['title'])
            r['name'] = t.replace('|', '/').strip()
            r['rate_copy'] = bool(RATE_COPY.search(r['title']))
            r['esr_tech'] = round(r['sr'] + TECH_OFF, 2) if r['tech'] else None
            r['esr_hi'] = max(r['esr'], r['esr_tech'] or 0)
            out.append(r)
    return out


def split_name(name):
    """'Artist - Title [Diff]' -> (title, diff), both normalised; diff may be ''."""
    m = re.match(r'^(.*?)\s*\[([^\[\]]*)\]\s*$', name)
    body, diff = (m.group(1), m.group(2)) if m else (name, '')
    title = body.split(' - ', 1)[1] if ' - ' in body else body
    return norm(title), norm(diff)


def log_rows():
    """Table rows of the week logs (log/week-*.md) with the date of the Day heading above them."""
    rows = []
    for path in sorted(glob.glob(LOG_GLOB)):
        date = '?'
        for line in open(path, encoding='utf-8'):
            h = re.match(r'^#{2,3}\s+Day\s+\d+\s+\S+\s+(\d{4}-\d{2}-\d{2})', line)
            if h: date = h.group(1); continue
            if line.startswith('|') and not line.startswith('|---'):
                cells = [c.strip() for c in line.strip().strip('|').split('|')]
                if len(cells) >= 5: rows.append((date, cells))
    return rows


def logged(r, rows):
    t, d = split_name(r['name'])
    if not t: return []
    hits = []
    for date, cells in rows:
        cell = norm(cells[1]) if len(cells) > 1 else ''
        if t in cell and (not d or d in cell): hits.append((date, cells))
    return hits


def f(x, d=2): return '' if x is None else f'{x:.{d}f}'


def ty(r): return TYPE.get(r['type'], r['type']) + (' +tech' if r['tech'] else '')


def jacky(r): return r['JK'] >= 10 or (r['cj'] or 0) >= 5


def warnings(r):
    w = []
    if r['tech']:
        w.append(f"tech-flagged (rhy {r['rhy']:.0f}, snapH {f(r['snapH'])}): plan eSR {f(r['esr'])}, "
                 f"as tech {f(r['esr_tech'])}. Only for a tech slot, at {f(r['esr_hi'])}.")
    if r['bpmvar']: w.append('BPM changes by more than 10%: the plan skips these converts.')
    if (r['ln'] or 0) > 5: w.append(f"LN {r['ln']:.0f}% of notes: rice comes first.")
    if jacky(r):
        w.append(f"chordjack/jack: {r['JK']:.0f}% of time in jack bars, cj {f(r['cj'], 1)}% of notes.")
    if r['type'] == 'light': w.append('no section type dominates (mostly light bars).')
    if r['rate_copy']: w.append('osu-trainer rate copy: its SR is at that rate.')
    return w


def cmd_check(A, charts):
    rows = log_rows()
    for q in A.query:
        words = [norm(w) for w in q.split() if norm(w)]
        hits = [r for r in charts if all(w in norm(r['title']) for w in words)]
        print(f'== "{q}": {len(hits)} match' + ('es' if len(hits) != 1 else ''))
        if not hits:
            print('   Not in the collection or jack-pack CSVs. Run chartinfo.py on the osu! folder for its profile.\n')
            continue
        for r in sorted(hits, key=lambda r: r['sr']):
            print(f"-- {r['name']}  ({r['lv']}, {r['coll']})")
            print(f"   type {ty(r)} | SR {f(r['sr'])} | eSR {f(r['esr'])}"
                  + (f" (as tech {f(r['esr_tech'])})" if r['tech'] else '')
                  + f" | rhy {r['rhy']:.0f}, snapH {f(r['snapH'])}")
            print(f"   BPM {r['bpm']:.0f}{'*' if r['bpmvar'] else ''}, {r['len']:.0f} s | nps {r['nps']:.1f}, "
                  f"peak {r['locmax']:.1f}, notes at >=16 / >=19 nps {r['f16']:.0f} / {r['f19']:.0f}% | "
                  f"chord {r['chord']:.2f}, hand {r['hand']:.1f}")
            print(f"   time share CS / S / JK / light {r['CS']:.0f} / {r['S']:.0f} / {r['JK']:.0f} / {r['light']:.0f}% | "
                  f"cj {f(r['cj'], 1)}% | LN {f(r['ln'], 1)}%")
            if r['gap']:
                print(f"   main jack gap {r['gap']:.0f} ms ({r['ngap']:.0f} notes) | notes left / right "
                      f"{r['left']:.1f} / {r['right']:.1f}%, busiest key {r['maxkey']:.1f}%")
            pl = 'never played' if not r['plays'] else (
                f"{r['plays']:.0f} plays, best NM {f(r['best']) or 'none'}"
                + (f", since return {f(r['best_now'])}" if r['best_now'] else '') + f", last {r['last'] or '?'}")
            print(f'   CSV: {pl}')
            for date, cells in logged(r, rows):
                acc = cells[4] if len(cells) > 4 else '?'
                print(f"   LOG {date}: {cells[1]} | acc {acc} | miss {cells[7] if len(cells) > 7 else '?'}")
            for w in warnings(r): print(f'   WARN {w}')
            print()


def cmd_find(A, charts):
    lo, hi = A.esr
    rows = log_rows()
    out = []
    for r in charts:
        if r['rate_copy'] or r['bpmvar'] or (r['ln'] or 0) > A.max_ln: continue
        if A.lv and r['lv'] not in A.lv: continue
        if A.axis == 'tech':
            if not r['tech']: continue
        else:
            if r['tech'] and not A.tech: continue
            if A.axis in ('chordstream', 'speed') and r['coll'] == 'Jack packs' and jacky(r): continue
            if A.axis != 'any' and r['type'] != {'chordstream': 'CS', 'speed': 'S', 'jack': 'JK'}[A.axis]: continue
        if not (lo <= r['esr_hi'] <= hi): continue
        if A.fresh and r['plays']: continue
        if A.max_peak and r['locmax'] > A.max_peak: continue
        if A.max_cj is not None and (r['cj'] or 0) > A.max_cj: continue
        lg = logged(r, rows)
        if A.fresh and lg: continue
        out.append((r, lg))
    out.sort(key=lambda x: (x[0]['esr_hi'], x[0]['sr']))
    print(f"{len(out)} charts, axis {A.axis}, eSR {lo}-{hi}"
          + (', never played' if A.fresh else '') + ('' if A.axis == 'tech' or A.tech else ', no tech flag')
          + f", LN <= {A.max_ln}%, no BPM changes, no rate copies. eSR = placement eSR (as tech when flagged).\n")
    print('| lv | SR | eSR | Type | rhy | nps | Peak | >=19 % | CS / S / JK % | cj % | hand | Best / now | Log | Chart |')
    print('|---|---|---|---|---|---|---|---|---|---|---|---|---|---|')
    for r, lg in out[:A.top]:
        best = '' if not r['plays'] else (f(r['best']) or 'no NM') + (f" / {f(r['best_now'])}" if r['best_now'] else '')
        lgs = '; '.join(f"{d}: {c[4]}" for d, c in lg[-2:])
        print(f"| {r['lv']} | {f(r['sr'])} | {f(r['esr_hi'])} | {ty(r)}{' +jacks' if jacky(r) else ''} | {r['rhy']:.0f} | {r['nps']:.1f} | {r['locmax']:.1f} | "
              f"{r['f19']:.0f} | {r['CS']:.0f} / {r['S']:.0f} / {r['JK']:.0f} | {f(r['cj'], 1)} | {r['hand']:.1f} | {best} | {lgs} | {r['name']}"
              + (f" ({r['gap']:.0f} ms, L/R {r['left']:.0f}/{r['right']:.0f})" if r['gap'] else '') + ' |')
    if len(out) > A.top: print(f'\n({len(out) - A.top} more; raise --top)')


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    sp = ap.add_subparsers(dest='cmd', required=True)
    c = sp.add_parser('check'); c.add_argument('query', nargs='+')
    q = sp.add_parser('find')
    q.add_argument('--axis', choices=['chordstream', 'speed', 'jack', 'tech', 'any'], required=True)
    q.add_argument('--esr', type=float, nargs=2, metavar=('LO', 'HI'), required=True)
    q.add_argument('--fresh', action='store_true', help='never played (CSV) and not in the log')
    q.add_argument('--tech', action='store_true', help='keep tech-flagged charts on a non-tech axis')
    q.add_argument('--lv', nargs='+', help='table levels to keep, e.g. sl9 sl10 st0')
    q.add_argument('--max-peak', type=float, help='highest +-1 s peak density, notes/s')
    q.add_argument('--max-cj', type=float, help='highest chordjack share, %% of notes')
    q.add_argument('--max-ln', type=float, default=5.0)
    q.add_argument('--top', type=int, default=15)
    A = ap.parse_args()
    charts = load()
    (cmd_check if A.cmd == 'check' else cmd_find)(A, charts)


if __name__ == '__main__':
    main()
