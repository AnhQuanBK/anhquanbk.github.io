"""Everything the session log needs from one practice session, read from the local replays (read-only).

Usage:
  python -I -X utf8 sessionreport.py "F:/osu!" --since 2026-12-12T09:00 [--until 2026-12-12T12:00]
                                     [--pool-all] [--json out.json]

Reads every own 7K replay in Data/r/ whose header time is in [since, until). The replays, not scores.db,
are the source: osu! writes scores.db late (sometimes only on exit), but saves a replay for every pass
and for each fail exported from the fail screen. scores.db is read only for earlier results (peaks).

Per play (chronological):
- the log-table fields: map, table level (from the [sl_N] / [st_N] tag in BMS convert names), SR at the
  rate played (osu!.db), rate / mods, acc and MAX:300 and misses (replay header), UR / mean hit error;
- timing: mean by third (thirds of the judged hits, as in hiterr.py), mean per column, left fingers
  (S D F) / Space / right fingers (J K L), early / late outside the 300 window, acc if the mean bias
  were removed ("centred"), failed-at for exported fails;
- history of the same .osu: best pass before RETURN (the "peak", with its replay's UR and mean when the
  replay exists), and every earlier pass since RETURN.
All timing is in real time: for HT/DT the replay's map-time error is divided by the rate, and the hit
windows are scaled into map time (as in sections.py). Random/Mirror replays get no timing (their columns no
longer match the .osu file).

Pooled over the session's NoMod-rate plays (--pool-all adds HT/DT plays, with densities in real time):
- mean hit error by local density (notes/s in a +-1 s window around the note) x third of the map;
- left fingers / Space / right fingers by density;
- Space at >= 12 notes/s by what else is in its row: alone, with left fingers only, right only, both.
The 16 notes/s "speed wall" and the late left thumb were found with these cuts (log, 2026-12-10).

Reuses the readers in osudb.py and hiterr.py.
"""
import sys, os, glob, bisect, statistics, argparse, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from osudb import parse_osudb, parse_scores, OWN_NAMES, acc as score_acc, judged as score_judged
import hiterr as H

RETURN = '2026-12-09'   # first session after the 2025-07 to 2026-12 break (same as collscan.py)
KEYS = 7
LEFT, SPACE, RIGHT = (0, 1, 2), 3, (4, 5, 6)
BUCKETS = [(0, 12), (12, 16), (16, 20), (20, 24), (24, 999)]
BUCKET_NAMES = ['<12', '12-16', '16-20', '20-24', '24+']
MOD_NAMES = [(1, 'NF'), (2, 'EZ'), (8, 'HD'), (16, 'HR'), (32, 'SD'), (64, 'DT'), (256, 'HT'), (512, 'NC'),
             (1024, 'FL'), (16384, 'PF'), (1048576, 'FI'), (2097152, 'RD'), (1073741824, 'MR')]
RANDOM_MIRROR = 2097152 | 1073741824


def rate_of(mods):
    return 0.75 if mods & 256 else 1.5 if mods & (64 | 512) else 1.0


def mod_str(mods):
    names = [n for b, n in MOD_NAMES if mods & b and not (n == 'DT' and mods & 512)]
    return ' '.join(names) or 'NM'


def sr_at(m, mods):
    key = '256' if mods & 256 else '64' if mods & (64 | 512) else '0'
    return m['sr_mania'].get(key)


def table_level(diff):
    t = re.search(r'\[(sl|st|sr)_(\d+)\]', diff)
    return f'{t.group(1)}{t.group(2)}' if t else None


def header_acc(h):
    tot = h['n300'] + h['geki'] + h['katu'] + h['n100'] + h['n50'] + h['miss']
    return 100 * (300 * (h['n300'] + h['geki']) + 200 * h['katu'] + 100 * h['n100'] + 50 * h['n50']) / (300 * tot) if tot else None


def local_density(notes, rate):
    """Real-time notes/s in a +-1 s window (map time) around each note, as a dict {(time, col): nps}."""
    ts = [n[0] for n in notes]
    out = {}
    for t, c in notes:
        k = bisect.bisect_right(ts, t + 1000) - bisect.bisect_left(ts, t - 1000)
        out[(t, c)] = k / 2 * rate
    return out


def bucket(nps):
    for i, (lo, hi) in enumerate(BUCKETS):
        if lo <= nps < hi: return i
    return len(BUCKETS) - 1


def mean(v):
    return statistics.mean(v) if v else None


def analyse(frames, notes, od, mods, n_judged=None):
    """Timing of one replay against its chart. Returns (summary dict, per-hit list) or (None, [])."""
    rate = rate_of(mods)
    w = {k: v * rate for k, v in H.windows(od).items()}   # windows in map time
    hits = H.hit_errors(frames, notes, KEYS, w)            # [(note_time, col, err_map_ms)], sorted by note time
    if len(hits) < 10: return None, []
    dens = local_density(notes, rate)
    rows = {}
    for t, c in notes: rows.setdefault(t, set()).add(c)
    third = len(hits) // 3
    per_hit = []
    for i, (t, c, e) in enumerate(hits):
        row = rows[t]
        per_hit.append(dict(col=c, err=e / rate, nps=dens[(t, c)], third=min(2, i // third) if third else 0,
                            left_in_row=any(x in row for x in LEFT), right_in_row=any(x in row for x in RIGHT)))
    e = [x['err'] for x in per_hit]
    m = statistics.mean(e)
    p300 = H.windows(od)['p']                               # real-time 300 window
    def grp(cols): return mean([x['err'] for x in per_hit if x['col'] in cols])
    s = dict(mean=m, ur=10 * statistics.pstdev(e),
             early=sum(x < -p300 for x in e), late=sum(x > p300 for x in e),
             acc_replay=H.judge_acc([x[2] for x in hits], n_judged or len(notes), w),
             acc_centred=H.judge_acc([x[2] for x in hits], n_judged or len(notes), w, m * rate),
             thirds=[mean([x['err'] for x in per_hit if x['third'] == k]) for k in range(3)],
             cols=[grp((c,)) for c in range(KEYS)],
             left=grp(LEFT), space=grp((SPACE,)), right=grp(RIGHT))
    return s, per_hit


def pooled(all_hits):
    """Density x third means, hand groups by density, and Space by row context at >= 12 notes/s."""
    grid = [[[] for _ in range(3)] for _ in BUCKETS]
    hands = [{'L': [], 'Space': [], 'R': []} for _ in BUCKETS]
    space_ctx = {'alone': [], 'with left only': [], 'with right only': [], 'with both hands': []}
    for x in all_hits:
        b = bucket(x['nps'])
        grid[b][x['third']].append(x['err'])
        g = 'L' if x['col'] in LEFT else 'R' if x['col'] in RIGHT else 'Space'
        hands[b][g].append(x['err'])
        if x['col'] == SPACE and x['nps'] >= 12:
            k = ('with both hands' if x['left_in_row'] and x['right_in_row'] else 'with left only' if x['left_in_row']
                 else 'with right only' if x['right_in_row'] else 'alone')
            space_ctx[k].append(x['err'])
    return grid, hands, space_ctx


def fmt(x, d=1, sign=True):
    return '—' if x is None else (f'{x:+.{d}f}' if sign else f'{x:.{d}f}')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('osu_dir'); ap.add_argument('--since', required=True); ap.add_argument('--until')
    ap.add_argument('--pool-all', action='store_true', help='pool HT/DT plays too (densities in real time)')
    ap.add_argument('--json')
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding='utf-8')
    d = a.osu_dir
    _, maps = parse_osudb(os.path.join(d, 'osu!.db'))
    _, scores = parse_scores(os.path.join(d, 'scores.db'))
    by = {m['md5']: m for m in maps}

    reps = []
    for osr in glob.glob(os.path.join(d, 'Data', 'r', '*.osr')):
        try: h, frames = H.read_osr(osr)
        except Exception as ex: print(f'(unreadable replay {os.path.basename(osr)}: {ex})'); continue
        t = h['time'] or ''
        if t < a.since or (a.until and t >= a.until): continue
        if h['mode'] != 3 or h['player'] not in OWN_NAMES: continue
        m = by.get(h['md5'])
        if not m or int(m['cs']) != KEYS: continue
        reps.append((t, osr, h, frames, m))
    reps.sort(key=lambda r: r[0])
    if not reps:
        print(f'No own 7K replays in Data/r between {a.since} and {a.until or "now"}.'); return

    own = [s for s in scores if s['mode'] == 3 and s['player'] in OWN_NAMES]
    replay_of = {}   # (md5, time) -> replay path, for the peak's UR / mean
    for osr in glob.glob(os.path.join(d, 'Data', 'r', '*.osr')):
        md5, _, _ = os.path.basename(osr).partition('-'); replay_of.setdefault(md5, []).append(osr)

    plays, pool = [], []
    count_today = {}
    for t, osr, h, frames, m in reps:
        mods = h['mods']; rate = rate_of(mods)
        osu_path = os.path.join(d, 'Songs', m['folder'], m['file'])
        n_notes = m['n_circles'] + m['n_sliders']
        judged_n = h['n300'] + h['geki'] + h['katu'] + h['n100'] + h['n50'] + h['miss']
        p = dict(time=t, map=f"{m['artist']} - {m['title']} [{m['diff']}]", md5=m['md5'], osu=osu_path,
                 level=table_level(m['diff']), sr=sr_at(m, mods), sr_nm=m['sr_mania'].get('0'), rate=rate,
                 mods=mod_str(mods), acc=header_acc(h), max300=f"{h['geki']}:{h['n300']}", miss=h['miss'],
                 combo=h['combo'], notes=n_notes, judged=judged_n, failed=judged_n < n_notes,
                 length_s=m['total_ms'] / 1000 / rate, bpm=m['bpm_max'] and m['bpm_max'] * rate)
        count_today[m['md5']] = count_today.get(m['md5'], 0) + 1
        p['play_no_today'] = count_today[m['md5']]
        # history of the same .osu
        hist = [s for s in own if s['md5'] == m['md5'] and (s['time'] or '') < t and not s['mods'] & (2 | 16 | 64 | 256 | 512)
                and score_judged(s) >= n_notes]
        pre = [s for s in hist if (s['time'] or '') < RETURN]
        post = [s for s in hist if (s['time'] or '') >= RETURN]
        p['plays_before'] = len(hist)
        if pre:
            b = max(pre, key=score_acc)
            p['peak'] = dict(acc=score_acc(b), date=(b['time'] or '')[:10])
            for o in replay_of.get(m['md5'], []):
                try:
                    hb, fb = H.read_osr(o)
                    if hb['time'] == b['time'] and os.path.exists(osu_path):
                        od, notes = H.read_osu(osu_path, KEYS); sb, _ = analyse(fb, notes, od, hb['mods'])
                        if sb: p['peak'].update(ur=sb['ur'], mean=sb['mean'])
                        break
                except Exception: pass
        p['since_return'] = [dict(acc=score_acc(s), date=(s['time'] or '')[:16]) for s in sorted(post, key=lambda s: s['time'] or '')]
        # timing
        if mods & RANDOM_MIRROR:
            p['timing'] = 'Random/Mirror: no timing'
        elif not os.path.exists(osu_path):
            p['timing'] = '.osu file missing'
        else:
            od, notes = H.read_osu(osu_path, KEYS)
            s, per_hit = analyse(frames, notes, od, mods, judged_n)
            p['timing'] = s or 'too few hits'
            if s and (rate == 1.0 or a.pool_all): pool.extend(per_hit)
        plays.append(p)

    # ---------- print ----------
    print(f"{len(plays)} plays, replay times {plays[0]['time'][11:16]}–{plays[-1]['time'][11:16]} "
          f"(first play started ≈ {plays[0]['length_s'] / 60:.1f} min before its replay time)")
    print('\nLog rows (Day column left as ?; SR is at the rate played; timing in real time):')
    print('| Day | Map | SR | Rate / mods | Acc | MAX:300 | UR / mean | Miss | Note |')
    print('|---|---|---|---|---|---|---|---|---|')
    for p in plays:
        tm = p['timing']
        ur = f"{tm['ur']:.0f} / {fmt(tm['mean'])} ms" if isinstance(tm, dict) else '—'
        lvl = f" (`{p['level']}`)" if p['level'] else ''
        sr = fmt(p['sr'], 2, False) + ('' if p['rate'] == 1.0 else f" at {p['mods']} ({fmt(p['sr_nm'], 2, False)} NM)")
        bits = []
        if p['failed']: bits.append(f"**Failed** at {p['judged']}/{p['notes']} notes")
        if 'peak' in p:
            pk = p['peak']; bits.append(f"Peak {pk['acc']:.2f}%" + (f", UR {pk['ur']:.0f}, {fmt(pk['mean'])} ms" if 'ur' in pk else '')
                                        + f" ({pk['date'][:7]})")
        elif p['plays_before'] == 0: bits.append('First pass on record')
        if p['since_return']: bits.append('Since return: ' + ', '.join(f"{x['acc']:.2f}" for x in p['since_return'][-3:]))
        if isinstance(tm, dict): bits.append('Thirds ' + ' / '.join(fmt(x) for x in tm['thirds']))
        print(f"| ? | {p['map']}{lvl} | {sr} | {p['rate']}{'' if p['mods'] == 'NM' else ' ' + p['mods']} | "
              f"{p['acc']:.2f} | {p['max300']} | {ur} | {p['miss']} | {'. '.join(bits)} |")

    print('\nPer play detail:')
    for p in plays:
        tm = p['timing']
        print(f"\n{p['time']}  {p['map']}  play {p['play_no_today']} of this chart in the window")
        print(f"  SR {fmt(p['sr'], 2, False)}  {p['mods']}  rate {p['rate']}  length {p['length_s']:.0f} s  "
              f"max BPM {fmt(p['bpm'], 0, False)}  notes {p['notes']}  combo {p['combo']}  earlier passes {p['plays_before']}")
        print(f"  osu: {p['osu']}")
        if not isinstance(tm, dict): print(f'  timing: {tm}'); continue
        print(f"  acc {p['acc']:.2f}  (re-judged {tm['acc_replay']:.2f}, if centred {tm['acc_centred']:.2f})  "
              f"mean {fmt(tm['mean'])}  UR {tm['ur']:.0f}  early/late {tm['early']}/{tm['late']}")
        print(f"  thirds {' / '.join(fmt(x) for x in tm['thirds'])}   L {fmt(tm['left'])}  Space {fmt(tm['space'])}  R {fmt(tm['right'])}"
              f"   columns {' '.join(fmt(x) for x in tm['cols'])}")

    if pool:
        grid, hands, ctx = pooled(pool)
        n_pool = sum(1 for p in plays if isinstance(p['timing'], dict) and (p['rate'] == 1.0 or a.pool_all))
        print(f"\nPooled timing, {n_pool} plays{'' if a.pool_all else ' at 1.0x'} (mean hit error ms [hits]):")
        print('| Notes/s | 1st third | 2nd third | Last third | L fingers | Space | R fingers |')
        print('|---|---|---|---|---|---|---|')
        for i, name in enumerate(BUCKET_NAMES):
            if not any(grid[i]): continue
            cells = [f"{fmt(mean(v))} [{len(v)}]" if v else '—' for v in grid[i]]
            hcells = [f"{fmt(mean(hands[i][g]))} [{len(hands[i][g])}]" if hands[i][g] else '—' for g in ('L', 'Space', 'R')]
            print(f"| {name} | " + ' | '.join(cells + hcells) + ' |')
        print('\nSpace at >= 12 notes/s, by what else is in its row:')
        for k, v in ctx.items():
            print(f"  {k:16} {fmt(mean(v))} ms  [{len(v)}]")

    if a.json:
        js = None
        if pool:
            grid, hands, ctx = pooled(pool)
            js = dict(buckets=BUCKET_NAMES, thirds=[[mean(v) for v in row] for row in grid],
                      hands=[{g: mean(v) for g, v in hb.items()} for hb in hands], space={k: mean(v) for k, v in ctx.items()})
        json.dump(dict(plays=plays, pooled=js),
                  open(a.json, 'w', encoding='utf-8'), ensure_ascii=False, indent=1, default=str)


if __name__ == '__main__':
    main()
