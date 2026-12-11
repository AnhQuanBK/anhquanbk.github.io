"""Write the generated tables of a collection analysis doc from a collscan.py CSV (in place).

Usage:
  python -I colldoc.py ../research/research_notes/stratosphere-charts.csv ../research/08-stratosphere-charts.md
  python -I colldoc.py <csv> <doc> --rates [--C 4.1]   (harder collections: rate columns and rate-based lists)

The doc keeps its prose. Only the blocks between <!-- BEGIN:X --> and <!-- END:X --> markers are
rewritten, for X in STATS (by level), POST (post-break plays), ROLES (practice-role lists) and FULL
(every chart by level). After a refresh, re-check the numbers quoted in the prose by hand.
Native mode (no --rates): role lists for the current C (~4.0-4.2) bands; edit the filters in sect(...) when C moves.
--rates mode: needs the sr_ht / loc_p90 columns (collscan.py from 2026-12-11). SR at rate r <= 1 is taken as linear
between HT (0.75x) and NoMod, which matched 324 rate-edited copies in the library within 0.014* on average.
Tables gain HT SR, p90 density and the rate that puts the chart's eSR at C; the lists are built around --C.
"""
import sys, csv, re, math, argparse, statistics as st, collections as C
sys.stdout.reconfigure(encoding='utf-8')
ap = argparse.ArgumentParser(); ap.add_argument('csv'); ap.add_argument('doc')
ap.add_argument('--rates', action='store_true'); ap.add_argument('--C', type=float, default=4.1)
A = ap.parse_args(); RATES = A.rates; CC = A.C
R = list(csv.DictReader(open(A.csv, encoding='utf-8')))
NUM = ['sr_ht', 'loc_p90'] * RATES + ['sr','plays','best','best_now','len','bpm','bpmvar','nps','rows','chord','single','pk4','s30','hand','jack','cj','rhy','snapH','ln','locmax','f16','f1619','f19','CS','CJ','J','S','light','thumb_pm','tech','esr']
for r in R:
    for k in NUM: r[k] = float(r[k]) if r[k] not in ('', None) else None
    r['JK'] = r['CJ'] + r['J']
    r['name'] = re.sub(r'\s*\[\[BMS\].*$', '', r['title']).replace('|', '/').strip()
    r['fresh'] = r['plays'] == 0
def med(v): v = [x for x in v if x is not None]; return st.median(v) if v else None
def f(x, d=2): return '' if x is None else f'{x:.{d}f}'
def ty(r): return {'CS': 'chordstream', 'S': 'stream', 'JK': 'jack', 'light': 'light'}[r['type']] + (' +tech' if r['tech'] else '')
def row(r):
    acc = '' if not r['plays'] else (f"{f(r['best'])}" if r['best'] else 'no NM pass') + (f" / **{f(r['best_now'])}**" if r['best_now'] else '')
    return (f"| {f(r['sr'])} | {f(r['esr'])} | {ty(r)} | {f(r['bpm'], 0)}{'*' if r['bpmvar'] else ''} | {r['len']:.0f} | {r['nps']:.1f} | {r['chord']:.2f} | "
            f"{r['locmax']:.1f} | {r['f16']:.0f} / {r['f19']:.0f} | {r['CS']:.0f} / {r['S']:.0f} / {r['JK']:.0f} | {r['thumb_pm']:.0f} | {acc} | {r['name']} |")
HEAD = ("| SR | eSR | Type | BPM | Len s | nps | Chord | Peak | ≥16 / ≥19 % | CS / S / JK % | Thumb/min | Best / now | Chart |\n"
        "|---|---|---|---|---|---|---|---|---|---|---|---|---|")
def table(rs): return HEAD + '\n' + '\n'.join(row(r) for r in rs)
def sr_at(r, k): return r['sr'] + (k - 1) / 0.25 * (r['sr'] - r['sr_ht'])
def esr_at(r, k): return sr_at(r, k) + r['esr'] - r['sr']
def rate_for(r, target):
    """Fastest 0.05 rate step (<= 1.0) whose eSR is at or below target; None if even 0.6x is above it."""
    if r['esr'] <= target: return 1.0
    slope = (r['sr'] - r['sr_ht']) / 0.25
    k = math.floor((1 + (target - r['esr']) / slope) * 20 + 1e-9) / 20 if slope > 0 else 0
    return k if k >= 0.6 else None
def fr(k): return '' if k is None else ('1.0x' if k >= 1 else f'{k:.2f}x')
if RATES:
    def wall(r): return math.floor(19.5 / r['locmax'] * 20) / 20
    def row(r):
        acc = '' if not r['plays'] else (f"{f(r['best'])}" if r['best'] else 'no NM pass') + (f" / **{f(r['best_now'])}**" if r['best_now'] else '')
        k = rate_for(r, CC)
        return (f"| {f(r['sr'])} | {f(r['sr_ht'])} | {f(r['esr'])} | {esr_at(r, 0.9):.2f} / {esr_at(r, 0.85):.2f} / {esr_at(r, 0.75):.2f} | {fr(k) or '<0.6x'} | {fr(min(1.0, wall(r)))} | "
                f"{ty(r)} | {f(r['bpm'], 0)}{'*' if r['bpmvar'] else ''} | {r['len']:.0f} | {r['nps']:.1f} | {r['chord']:.2f} | "
                f"{r['locmax']:.1f} / {r['loc_p90']:.1f} | {r['f16']:.0f} / {r['f19']:.0f} | {r['CS']:.0f} / {r['S']:.0f} / {r['JK']:.0f} | {r['thumb_pm']:.0f} | {acc} | {r['name']} |")
    HEAD = ("| SR | HT SR | eSR | eSR at 0.9 / 0.85 / 0.75x | Rate → C | Wall rate | Type | BPM | Len s | nps | Chord | Peak / p90 | ≥16 / ≥19 % | CS / S / JK % | Thumb/min | Best / now | Chart |\n"
            "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
L = []; w = L.append
lvls = sorted({r['lv'] for r in R}, key=lambda x: ({'sl': 0, 'st': 1, 'dy': 2}.get(x[:2], 3), int(x[2:]) if x[2:].isdigit() else 99))
w("| Level | Charts | Never played | Median SR | Median eSR | Type mix (CS / stream / jack) | Tech flag | Median peak | Notes ≥16 nps | Played, median best NoMod |")
w("|---|---|---|---|---|---|---|---|---|---|")
for lv in lvls:
    g = [r for r in R if r['lv'] == lv]; tc = C.Counter(r['type'] for r in g); pl = [r['best'] for r in g if r['best']]
    w(f"| {lv} | {len(g)} | {sum(r['fresh'] for r in g)} | {med(r['sr'] for r in g):.2f} | {med(r['esr'] for r in g):.2f} | {tc['CS']} / {tc['S']} / {tc['JK']} | {sum(r['tech']==1 for r in g)} | {med(r['locmax'] for r in g):.1f} | {med(r['f16'] for r in g):.0f}% | {len(pl)}, {med(pl):.2f}% |")
g = R; tc = C.Counter(r['type'] for r in g); pl = [r['best'] for r in g if r['best']]
w(f"| **All** | {len(g)} | {sum(r['fresh'] for r in g)} | {med(r['sr'] for r in g):.2f} | {med(r['esr'] for r in g):.2f} | {tc['CS']} / {tc['S']} / {tc['JK']} | {sum(r['tech']==1 for r in g)} | {med(r['locmax'] for r in g):.1f} | {med(r['f16'] for r in g):.0f}% | {len(pl)}, {med(pl):.2f}% |")
STATS = '\n'.join(L); L.clear()
pb = sorted([r for r in R if r['best_now']], key=lambda r: r['sr'])
w(table(pb) if pb else 'No NoMod pass since the return yet.'); POST = '\n'.join(L); L.clear()
pool = [r for r in R if r['fresh'] and not r['bpmvar']]
def sect(title, note, rs, k=12):
    w(f"### {title}\n\n{note}\n\n" + table(rs[:k]) + (f"\n\n{len(rs) - k} more match; filter the CSV." if len(rs) > k else '') + '\n')
if not RATES:
  sect("Warm-up: dense parts never past ~17 nps", "All charts (played or not) whose peak is ≤17 nps. The familiar ones are the safest warm-ups.",
     sorted([r for r in R if r['locmax'] <= 17 and not r['bpmvar']], key=lambda r: r['sr']), 20)
  sect("Consolidation: never played, eSR 3.7–4.2", "Sorted by type, then eSR. Pick one per axis on Days 4–5.",
     sorted([r for r in pool if 3.7 <= r['esr'] <= 4.2], key=lambda r: (r['type'], r['tech'], r['esr'])), 40)
  sect("Speed wall drill: never played, stream-led, 16–19 nps sections, peak ≤19.5", "Sorted by the share of notes in 16–19 nps windows. These train the point where hits went late on 2026-12-10 without going far past it.",
     sorted([r for r in pool if r['type'] == 'S' and r['f1619'] >= 20 and r['locmax'] <= 19.5], key=lambda r: -r['f1619']), 15)
  sect("Thumb drill: never played, single Space notes per minute (at ≥12 nps), SR ≤4.3", "Space hit with no left-finger note in the same row: the late-thumb case.",
     sorted([r for r in pool if r['sr'] <= 4.3], key=lambda r: -r['thumb_pm']), 12)
  sect("Jack: all charts with ≥10% of their time in jack/chordjack bars", "Stratosphere has few jack charts. Use the Jack practice packs or the 7k Jack Maps sets for jack days.",
     sorted([r for r in R if r['JK'] >= 10], key=lambda r: r['sr']), 40)
  sect("Tech: never played, tech flag, eSR ≤4.6", "Sorted by eSR.",
     sorted([r for r in pool if r['tech'] and r['esr'] <= 4.6], key=lambda r: r['esr']), 15)
  sect("Gate candidates: never played, stream or chordstream, SR 4.0–4.5, ≤30% of notes at ≥19 nps", "For the re-entry gate (≥97% on an unfamiliar 4.0–4.5★ stream convert). Sorted by SR.",
     sorted([r for r in pool if 4.0 <= r['sr'] <= 4.5 and r['type'] in ('S', 'CS') and r['f19'] <= 30], key=lambda r: r['sr']), 20)
  nxt = [r for r in pool if 4.4 <= r['esr'] <= 4.8 and r['f19'] <= 40]
  sect("Next step up: never played, eSR 4.4–4.8, ≤40% of notes at ≥19 nps", "For when C rises past ~4.4. The 8 lowest-eSR charts of each type.",
     sorted([r for t in ('CS', 'S', 'JK') for r in sorted([r for r in nxt if r['type'] == t], key=lambda r: r['esr'])[:8]], key=lambda r: (r['type'], r['esr'])), 24)
else:
  ok = [r for r in R if not r['bpmvar']]
  def bytype(rs, n, key): return sorted([r for t in ('CS', 'S', 'JK') for r in sorted([r for r in rs if r['type'] == t], key=key)[:n]], key=lambda r: (r['type'], key(r)))
  sect(f"Consolidation at HT (0.75x, built into osu!): never played, eSR at 0.75x {CC - 0.3:.1f}–{CC:.1f}", "No rate tool needed. Sorted by type, then eSR at 0.75x.",
       sorted([r for r in pool if CC - 0.3 <= esr_at(r, 0.75) <= CC], key=lambda r: (r['type'], esr_at(r, 0.75))), 30)
  sect(f"Push at 1.0x: never played, eSR {CC + 0.8:.1f}–{CC + 1.2:.1f}", "The plan's push band (C+0.8 to C+1.2) without a rate. The 8 lowest-eSR charts of each type.",
       bytype([r for r in pool if CC + 0.8 <= r['esr'] <= CC + 1.2], 8, lambda r: r['esr']), 24)
  sect("Jack: jack-led, or ≥20% of the time in jack/chordjack bars", "Played charts included. Sorted by eSR, lowest first. Read the rate off the eSR-at-rate column for the band you need.",
       sorted([r for r in ok if r['type'] == 'JK' or r['JK'] >= 20], key=lambda r: r['esr']), 40)
  sect("Speed: never played, stream-led", "Sorted by peak, lowest first. At the wall rate the densest moment drops to ≤19.5 notes/s, so the chart becomes a drill on the 16–19 wall (check that its p90 × rate is still ≥ ~15).",
       sorted([r for r in pool if r['type'] == 'S'], key=lambda r: r['locmax']), 30)
  sect("Chordstream: never played, lowest eSR", "The first chordstream charts to reach at 0.85–0.9x as C rises. Sorted by eSR.",
       sorted([r for r in pool if r['type'] == 'CS'], key=lambda r: r['esr']), 25)
  sect("Tech: never played, tech flag, lowest eSR", "Sorted by eSR.",
       sorted([r for r in pool if r['tech']], key=lambda r: r['esr']), 20)
ROLES = '\n'.join(L); L.clear()
for lv in lvls:
    g = sorted([r for r in R if r['lv'] == lv], key=lambda r: r['sr'])
    w(f"### {lv} ({len(g)} charts)\n\n" + table(g) + '\n')
FULL = '\n'.join(L)
doc = open(A.doc, encoding='utf-8').read()
for k, v in dict(STATS=STATS, POST=POST, ROLES=ROLES, FULL=FULL).items():
    doc, n = re.subn(rf'(<!-- BEGIN:{k} -->\n).*?(<!-- END:{k} -->)', lambda m: m.group(1) + v + '\n' + m.group(2), doc, flags=re.S)
    if n != 1: sys.exit(f'marker {k} found {n} times')
open(A.doc, 'w', encoding='utf-8').write(doc)
print('tables written')
