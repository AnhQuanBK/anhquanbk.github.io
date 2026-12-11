"""Read osu! stable's osu!.db and scores.db (read-only) and summarise 7K accuracy by SR band.

Usage:
  python osudb.py "F:/osu!/osu!.db" "F:/osu!/scores.db" [--since 2026-12-01] [--json out.json]
                   [--collections "F:/osu!/collection.db" [--list NAME_PART]]

Prints the best NoMod 7K pass per chart, grouped by 0.5-star band (median acc, share >=96% / >=93%).
Only completed plays are stored in scores.db, except fails whose replay was exported from the fail screen.
Those have fewer judged notes than the chart and are left out here. Scores whose player name is
blank, ' ' or OWN_NAMES are counted as the player's own.
"""
import struct, sys, json, datetime

class R:
    def __init__(self, data):
        self.d = data; self.p = 0
    def take(self, n):
        b = self.d[self.p:self.p+n]; self.p += n; return b
    def u8(self):  return self.take(1)[0]
    def b(self):   return self.u8() != 0
    def i16(self): return struct.unpack('<h', self.take(2))[0]
    def u16(self): return struct.unpack('<H', self.take(2))[0]
    def i32(self): return struct.unpack('<i', self.take(4))[0]
    def i64(self): return struct.unpack('<q', self.take(8))[0]
    def f32(self): return struct.unpack('<f', self.take(4))[0]
    def f64(self): return struct.unpack('<d', self.take(8))[0]
    def uleb(self):
        res = 0; shift = 0
        while True:
            x = self.u8(); res |= (x & 0x7f) << shift
            if not x & 0x80: return res
            shift += 7
    def s(self):
        t = self.u8()
        if t == 0: return ''
        if t != 0x0b: raise ValueError(f'bad string tag {t} at {self.p-1}')
        n = self.uleb(); return self.take(n).decode('utf-8', 'replace')

def ticks_to_iso(t):
    """.NET ticks -> ISO time in this PC's local time zone. osu! stores the ticks in UTC (a replay saved at
    20:22 in UTC+7 reads 13:22 as raw ticks), but the log, the skills and --since/--until use local time."""
    if t <= 0: return None
    try:
        utc = datetime.datetime(1, 1, 1) + datetime.timedelta(microseconds=t // 10)
    except Exception:
        return None
    try:
        utc = utc.replace(tzinfo=datetime.timezone.utc).astimezone().replace(tzinfo=None)
    except (OSError, OverflowError, ValueError):
        pass   # dates Windows can't convert (before 1970): keep them in UTC
    return utc.isoformat(timespec='seconds')

def parse_osudb(path):
    r = R(open(path, 'rb').read())
    ver = r.i32(); r.i32(); r.b(); r.i64(); r.s()
    n = r.i32()
    maps = []
    for _ in range(n):
        if ver < 20191106: r.i32()
        m = {}
        m['artist'] = r.s(); r.s(); m['title'] = r.s(); r.s()
        m['creator'] = r.s(); m['diff'] = r.s(); r.s(); m['md5'] = r.s(); m['file'] = r.s()
        m['status'] = r.u8(); m['n_circles'] = r.u16(); m['n_sliders'] = r.u16(); r.u16()
        r.i64()
        if ver < 20140609:
            m['ar'], m['cs'], m['hp'], m['od'] = r.u8(), r.u8(), r.u8(), r.u8()
        else:
            m['ar'], m['cs'], m['hp'], m['od'] = r.f32(), r.f32(), r.f32(), r.f32()
        r.f64()
        sr = []
        if ver >= 20140609:
            for mode in range(4):
                cnt = r.i32(); d = {}
                for _ in range(cnt):
                    r.u8(); mods = r.i32(); tag = r.u8()
                    v = r.f32() if tag == 0x0c else r.f64()
                    d[mods] = v
                sr.append(d)
        m['sr_mania'] = {str(k): round(v, 3) for k, v in (sr[3] if sr else {}).items()}
        m['drain_s'] = r.i32(); m['total_ms'] = r.i32(); r.i32()
        tp = r.i32()
        bpms = []
        for _ in range(tp):
            mspb = r.f64(); r.f64(); unin = r.b()
            if unin and mspb > 0: bpms.append(60000 / mspb)
        m['bpm_max'] = round(max(bpms), 1) if bpms else None
        m['bpm_min'] = round(min(bpms), 1) if bpms else None
        r.i32(); m['beatmap_id'] = r.i32(); m['set_id'] = r.i32()
        g = [r.u8() for _ in range(4)]; m['grade_mania'] = g[3]
        r.i16(); r.f32(); m['mode'] = r.u8()
        m['source'] = r.s(); m['tags'] = r.s(); r.i16(); r.s()
        m['unplayed'] = r.b(); m['last_played'] = ticks_to_iso(r.i64())
        r.b(); m['folder'] = r.s(); r.i64()
        for _ in range(5): r.b()
        if ver < 20140609: r.i16()
        r.i32(); m['mania_scroll'] = r.u8()
        maps.append(m)
    return ver, maps

def parse_scores(path):
    r = R(open(path, 'rb').read())
    ver = r.i32(); n = r.i32(); out = []
    for _ in range(n):
        md5 = r.s(); k = r.i32()
        for _ in range(k):
            s = {}
            s['mode'] = r.u8(); s['ver'] = r.i32(); s['md5'] = r.s(); s['player'] = r.s(); r.s()
            s['n300'], s['n100'], s['n50'], s['geki'], s['katu'], s['miss'] = [r.u16() for _ in range(6)]
            s['score'] = r.i32(); s['combo'] = r.u16(); s['fc'] = r.b(); s['mods'] = r.i32()
            r.s(); s['time'] = ticks_to_iso(r.i64()); r.i32(); s['online_id'] = r.i64()
            if s['mods'] & 8388608: r.f64()
            out.append(s)
    return ver, out

def parse_collections(path):
    """collection.db: version, then (name, [beatmap md5, ...]) per collection, in in-game order."""
    r = R(open(path, 'rb').read())
    ver = r.i32(); out = []
    for _ in range(r.i32()):
        name = r.s(); out.append((name, [r.s() for _ in range(r.i32())]))
    return ver, out

OWN_NAMES = {'', ' ', 'BetaVN'}

def judged(s):
    return s['n300']+s['geki']+s['katu']+s['n100']+s['n50']+s['miss']

def acc(s):
    tot = s['n300']+s['geki']+s['katu']+s['n100']+s['n50']+s['miss']
    return 100*(300*(s['n300']+s['geki'])+200*s['katu']+100*s['n100']+50*s['n50'])/(300*tot) if tot else None

def best_passes(maps, scores, since=None):
    """{md5: best NoMod 7K pass acc} over the player's own completed plays."""
    by_md5 = {m['md5']: m for m in maps}
    best = {}
    for s in scores:
        m = by_md5.get(s['md5'])
        if s['mode'] != 3 or s['player'] not in OWN_NAMES or m is None: continue
        if not (m['mode'] == 3 and int(m['cs']) == 7): continue
        if s['mods'] & (2 | 16 | 64 | 256): continue   # rate/difficulty mods change SR
        if since and (s['time'] or '') < since: continue
        if judged(s) < m['n_circles'] + m['n_sliders']: continue   # exported fail, not a pass
        a = acc(s)
        if a is not None and (s['md5'] not in best or a > best[s['md5']]):
            best[s['md5']] = a
    return best

def summary(maps, scores, since=None):
    import statistics
    by_md5 = {m['md5']: m for m in maps}
    best = {h: (a, by_md5[h]['sr_mania'].get('0', 0)) for h, a in best_passes(maps, scores, since).items()}
    bands = {}
    for a, sr in best.values(): bands.setdefault(int(sr*2)/2, []).append(a)
    print(f"{len(best)} charts (best NoMod 7K pass each){' since '+since if since else ''}")
    for b in sorted(bands):
        v = bands[b]
        print(f"  {b:.1f}-{b+.5:.1f}*  n={len(v):4d}  median {statistics.median(v):5.2f}%  "
              f">=96%: {sum(x>=96 for x in v)/len(v):4.0%}  >=93%: {sum(x>=93 for x in v)/len(v):4.0%}")

def collections_summary(colls, maps, scores, list_part=None):
    """Per collection: chart count, SR range, played/>=96%; with list_part, every chart of matching collections."""
    import statistics
    by_md5 = {m['md5']: m for m in maps}
    best = best_passes(maps, scores)
    for name, hs in colls:
        ms = [by_md5[h] for h in hs if h in by_md5]
        k7 = [m for m in ms if m['mode'] == 3 and int(m['cs']) == 7]
        srs = [m['sr_mania'].get('0', 0) for m in k7]
        played = [best[h] for h in hs if h in best]
        line = f"{name.strip()!r}: {len(hs)} charts, {len(k7)} 7K"
        if len(ms) < len(hs): line += f", {len(hs)-len(ms)} missing from osu!.db"
        if srs: line += (f", SR {min(srs):.2f}-{max(srs):.2f} (median {statistics.median(srs):.2f}), "
                         f"played {len(played)}, >=96% {sum(a >= 96 for a in played)}")
        print(line)
        if list_part and list_part.lower() in name.lower():
            for m in sorted(ms, key=lambda m: m['sr_mania'].get('0', 0)):
                tot = m['n_circles'] + m['n_sliders']; b = best.get(m['md5'])
                print(f"   {m['sr_mania'].get('0', 0):5.2f}* {int(m['cs'])}K LN{100*m['n_sliders']/max(tot, 1):3.0f}% "
                      f"{('%.2f%%' % b) if b else '-':>7} | {m['artist']} - {m['title']} [{m['diff']}]")

if __name__ == '__main__':
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument('osudb'); ap.add_argument('scoresdb')
    ap.add_argument('--since'); ap.add_argument('--json')
    ap.add_argument('--collections', help='path to collection.db'); ap.add_argument('--list', help='list charts of collections whose name contains this')
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding='utf-8')
    ov, maps = parse_osudb(a.osudb)
    sv, scores = parse_scores(a.scoresdb)
    if a.json:
        json.dump({'osudb_ver': ov, 'scores_ver': sv, 'maps': maps, 'scores': scores},
                  open(a.json, 'w', encoding='utf-8'), ensure_ascii=False)
    if a.collections:
        collections_summary(parse_collections(a.collections)[1], maps, scores, a.list)
    else:
        summary(maps, scores, a.since)
