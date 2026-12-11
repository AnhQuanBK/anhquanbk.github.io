"""Make rate-edited (and OD/HP-edited) copies of osu!mania charts for osu! stable (what osu-trainer does, in batch).

Usage:
  python -I -X utf8 rategen.py "F:/osu!" "xvoto zoi" --rates 0.85,0.9,0.95        (words matched in "artist - title [diff]")
  python -I -X utf8 rategen.py "F:/osu!" "xvoto zoi" --pick 2 --rates 0.9
  python -I -X utf8 rategen.py "F:/osu!" --osu "<.osu path>" --rates 0.9
  python -I -X utf8 rategen.py "F:/osu!" --collection "C Speed" --rates 0.9,0.95
  python -I -X utf8 rategen.py "F:/osu!" "xvoto zoi" --rates 1.0 --od 9 --hp 9      (OD/HP edit only, no new audio)
  options: --dry-run (list only), --pitch (pitch follows the rate, nightcore-style; default keeps the pitch, like
           osu-trainer and DT), --od N / --hp N (0-10; default: keep the chart's), --format same|mp3|ogg, --force
           (rebuild files that exist), --add-to NAME (add the new copies to a collection; osu! must be closed),
           --ffmpeg PATH

Each copy is a new .osu in the chart's own Songs folder, plus a new audio file there:
- every time in the chart is divided by the rate: notes and hold-note ends (rounded to whole ms), timing points (and the
  beat length of red lines), breaks, storyboard samples, video offset, PreviewTime, editor bookmarks;
- the diff name gets " 0.9x (180bpm)" (osu-trainer's style, so chartinfo.py finds copies by "0.9x"), plus " OD9" /
  " HP9" when --od / --hp change them; BeatmapID is set to 0 so osu! doesn't treat the copy as the online map;
  keys are kept, and OD and HP too unless --od / --hp is given;
- rate 1.0 (only with --od or --hp) changes OD/HP alone: times and audio stay as they are;
- audio: ffmpeg atempo (pitch kept) or asetrate (--pitch). One audio file per source audio and rate, shared by all diffs.
Files that already exist are left alone (their scores in scores.db are keyed by the file's md5), unless --force.
The output is deterministic: rebuilding the same chart at the same rate gives the same .osu, so the same md5.

Rates: 0.5-2.0, in any step. Copies made by this tool or osu-trainer (" 0.9x", " OD9", " HP9" in the diff name)
are skipped in --collection mode. OD and HP don't change SR.
SR at the rate (needs osu!.db) is estimated as in collscan.py: linear between HT and NoMod for r <= 1, and between
NoMod and DT for r > 1 (the r > 1 line is not checked against real copies). After making copies, press F5 in song
select (or restart osu!) so osu! reads them; it then computes their real SR.
"""
import sys, os, re, argparse, hashlib, shutil, subprocess, datetime, struct
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

RATE_TAG = re.compile(r'\b\d\.\d+x\b|\b(OD|HP)\d')   # " 0.9x" / " OD9" in a diff name: an edited copy
BAD = re.compile(r'[\\/:*?"<>|]')               # characters Windows doesn't allow in file names


def fmt_rate(r):
    return f'{r:.3f}'.rstrip('0').rstrip('.')


def fnum(x, like):
    """x in the same style as the source field: an int if the source was an int, else a trimmed float."""
    if '.' not in like and 'e' not in like.lower():
        return str(int(round(x)))
    s = f'{x:.10f}'.rstrip('0').rstrip('.')
    return s if s not in ('', '-0') else '0'


def split_lines(text):
    """Lines with their own line endings, so CRLF files stay CRLF."""
    return text.splitlines(keepends=True)


def body_end(line):
    b = line.rstrip('\r\n'); return b, line[len(b):]


def read_chart(path):
    raw = open(path, 'rb').read()
    bom = raw.startswith(b'\xef\xbb\xbf')
    return raw.decode('utf-8-sig', 'replace'), bom


def chart_info(text):
    """Mode, keys, OD, version, audio file, main BPM (longest-held red line) and the end time, from .osu text."""
    sec = None; info = dict(mode=0, keys=None, od=None, hp=None, version='', audio='', reds=[], end=0, storyboard=0)
    for line in text.splitlines():
        s = line.strip()
        if s.startswith('['): sec = s; continue
        if not s or s.startswith('//'): continue
        k, _, v = s.partition(':'); k = k.strip(); v = v.strip()
        if sec == '[General]':
            if k == 'Mode': info['mode'] = int(v)
            if k == 'AudioFilename': info['audio'] = v
        elif sec == '[Metadata]' and k == 'Version': info['version'] = v
        elif sec == '[Difficulty]':
            if k == 'CircleSize': info['keys'] = int(float(v))
            if k == 'OverallDifficulty': info['od'] = float(v)
            if k == 'HPDrainRate': info['hp'] = float(v)
        elif sec == '[TimingPoints]':
            p = s.split(',')
            if len(p) >= 2 and (len(p) < 7 or p[6].strip() == '1') and float(p[1]) > 0:
                info['reds'].append((float(p[0]), float(p[1])))
        elif sec == '[HitObjects]':
            p = s.split(',')
            if len(p) >= 4: info['end'] = max(info['end'], int(float(p[2])))
        elif sec == '[Events]' and line[:1] in (' ', '_'): info['storyboard'] += 1
    dur = {}
    reds = info['reds']
    for i, (t, b) in enumerate(reds):
        nxt = reds[i + 1][0] if i + 1 < len(reds) else info['end']
        bpm = round(60000 / b)
        dur[bpm] = dur.get(bpm, 0) + max(0, nxt - t)
    info['bpm'] = max(dur, key=dur.get) if dur else None
    return info


def retime(text, rate, version, audio, od, hp=None):
    """The .osu text with every time divided by rate, and the new diff name, audio file and (optionally) OD and HP.
    At rate 1.0 no time is touched."""
    out = []; sec = None; move = rate != 1
    T = lambda f: fnum(float(f) / rate, f.strip())
    for line in split_lines(text):
        b, end = body_end(line); s = b.strip()
        if s.startswith('['):
            sec = s; out.append(line); continue
        if not s or s.startswith('//'):
            out.append(line); continue
        k, sep, v = b.partition(':'); key = k.strip()
        if sec == '[General]' and sep:
            if key == 'AudioFilename' and audio is not None: b = f'{k}: {audio}'
            elif key == 'PreviewTime' and move and int(float(v)) >= 0: b = f'{k}: {int(round(float(v) / rate))}'
        elif sec == '[Editor]' and move and key == 'Bookmarks' and v.strip():
            b = f'{k}: ' + ','.join(str(int(round(float(x) / rate))) for x in v.split(',') if x.strip())
        elif sec == '[Metadata]' and sep:
            if key == 'Version': b = f'Version:{version}'
            elif key == 'BeatmapID': b = 'BeatmapID:0'
            elif key == 'Tags': b = 'Tags:' + (v.strip() + ' rategen').strip()
        elif sec == '[Difficulty]' and key == 'OverallDifficulty' and od is not None:
            b = f'OverallDifficulty:{fnum(od, "0.0")}'
        elif sec == '[Difficulty]' and key == 'HPDrainRate' and hp is not None:
            b = f'HPDrainRate:{fnum(hp, "0.0")}'
        elif sec == '[Events]' and move and b[:1] not in (' ', '_'):
            p = b.split(',')
            if p[0] in ('2', 'Break') and len(p) >= 3:          # break: start, end
                p[1], p[2] = T(p[1]), T(p[2])
            elif p[0] in ('1', 'Video', '5', 'Sample') and len(p) >= 2:   # video offset / storyboard sample time
                p[1] = T(p[1])
            b = ','.join(p)
        elif sec == '[TimingPoints]' and move:
            p = b.split(',')
            if len(p) >= 2:
                red = (len(p) < 7 or p[6].strip() == '1') and float(p[1]) > 0
                p[0] = T(p[0])
                if red: p[1] = fnum(float(p[1]) / rate, '0.0')   # green lines (negative) are speed multipliers
                b = ','.join(p)
        elif sec == '[HitObjects]' and move:
            p = b.split(',')
            if len(p) >= 5:
                t0 = int(round(float(p[2]) / rate)); p[2] = str(t0)
                typ = int(p[3])
                if typ & 128 and len(p) >= 6:                     # mania hold: endTime:hitSample
                    e, colon, rest = p[5].partition(':')
                    p[5] = str(max(t0 + 1, int(round(float(e) / rate)))) + colon + rest
                elif typ & 8 and len(p) >= 6:                     # spinner end (not used in mania)
                    p[5] = str(max(t0 + 1, int(round(float(p[5]) / rate))))
                b = ','.join(p)
        out.append(b + end)
    return ''.join(out)


def out_osu_name(src_file, old_version, version, folder):
    """Source file name with its [diff] part replaced by the new diff name, kept under Windows' 260-character path limit."""
    stem = src_file[:-4] if src_file.lower().endswith('.osu') else src_file
    tail = f'[{BAD.sub("_", old_version)}]'
    base = stem[:-len(tail)] if old_version and stem.endswith(tail) else stem + ' '
    new = BAD.sub('_', f'[{version}].osu')
    room = 255 - len(os.path.join(folder, '')) - len(new)
    if len(base) > room: base = base[:max(10, room - 1)].rstrip() + ' '
    return base + new


def audio_name(src_audio, rate, pitch, fmt):
    stem, ext = os.path.splitext(src_audio)
    ext = {'same': ext.lower() if ext.lower() in ('.mp3', '.ogg', '.wav') else '.mp3',
           'mp3': '.mp3', 'ogg': '.ogg'}[fmt]
    return BAD.sub('_', f'{stem} {rate:.3f}x{" pitch" if pitch else ""}{ext}')


def make_audio(ffmpeg, src, dst, rate, pitch):
    ext = os.path.splitext(dst)[1].lower()
    codec = {'.mp3': ['-c:a', 'libmp3lame', '-q:a', '2'], '.ogg': ['-c:a', 'libvorbis', '-q:a', '6'],
             '.wav': ['-c:a', 'pcm_s16le']}[ext]
    if pitch:
        sr = probe_rate(ffmpeg, src)
        filt = f'asetrate={sr * rate:.0f},aresample={sr}'
    else:
        filt = f'atempo={rate}'
    tmp = dst + '.part' + ext
    cmd = [ffmpeg, '-hide_banner', '-loglevel', 'error', '-y', '-i', src, '-map', '0:a:0', '-vn',
           '-filter:a', filt, *codec, tmp]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0 or not os.path.exists(tmp):
        if os.path.exists(tmp): os.remove(tmp)
        raise RuntimeError(f'ffmpeg failed: {res.stderr.strip()[-400:]}')
    os.replace(tmp, dst)


def probe_rate(ffmpeg, src):
    probe = os.path.join(os.path.dirname(ffmpeg), 'ffprobe' + os.path.splitext(ffmpeg)[1])
    if os.path.exists(probe) or shutil.which('ffprobe'):
        res = subprocess.run([probe if os.path.exists(probe) else 'ffprobe', '-v', 'error', '-select_streams', 'a:0',
                              '-show_entries', 'stream=sample_rate', '-of', 'csv=p=0', src], capture_output=True, text=True)
        if res.stdout.strip().isdigit(): return int(res.stdout.strip())
    res = subprocess.run([ffmpeg, '-hide_banner', '-i', src], capture_output=True, text=True)
    m = re.search(r'Audio:.*?(\d+) Hz', res.stderr)
    if not m: raise RuntimeError('could not read the sample rate')
    return int(m.group(1))


def est_sr(m, r):
    """SR at rate r from osu!.db's NoMod / HT / DT values (collscan.py's line); None without them."""
    if not m: return None
    sr = m['sr_mania'].get('0'); ht = m['sr_mania'].get('256'); dt = m['sr_mania'].get('64')
    if sr is None: return None
    if r <= 1 and ht is not None: return sr + (r - 1) / 0.25 * (sr - ht)
    if r > 1 and dt is not None: return sr + (r - 1) / 0.5 * (dt - sr)
    return None


def osu_running():
    if os.name != 'nt': return False
    res = subprocess.run(['tasklist', '/FI', 'IMAGENAME eq osu!.exe'], capture_output=True, text=True)
    return 'osu!.exe' in res.stdout


def add_to_collection(path, name, md5s):
    """Append md5s to the collection called name (created if missing), after a timestamped backup.
    Returns (backup path or None, number of md5s that were not in it yet)."""
    from osudb import parse_collections
    ver, colls = parse_collections(path) if os.path.exists(path) else (20150203, [])
    if os.path.exists(path):
        bak = f'{path}.bak-{datetime.datetime.now():%Y%m%d-%H%M%S}'
        if not os.path.exists(bak): shutil.copy2(path, bak)
    else:
        bak = None
    new = list(dict.fromkeys(md5s))
    for i, (n, hs) in enumerate(colls):
        if n == name:
            new = [h for h in new if h not in hs]; colls[i] = (n, hs + new); break
    else:
        colls.append((name, new))

    def s(x):
        b = x.encode('utf-8'); n = len(b); out = bytearray(b'\x0b')
        while True:
            c = n & 0x7f; n >>= 7
            out.append(c | (0x80 if n else 0))
            if not n: break
        return bytes(out) + b
    data = struct.pack('<ii', ver, len(colls))
    for n, hs in colls:
        data += s(n) + struct.pack('<i', len(hs)) + b''.join(s(h) for h in hs)
    tmp = path + '.part'; open(tmp, 'wb').write(data); os.replace(tmp, path)
    return bak, len(new)


def pick_charts(a, ap):
    """(osu!.db entry or None, .osu path) for every chart to rate."""
    d = a.osu_dir
    if a.osu:
        p = a.osu if os.path.isabs(a.osu) else os.path.join(d, a.osu)
        if not os.path.isfile(p): ap.error(f'.osu not found: {p}')
        m = None
        db = os.path.join(d, 'osu!.db')
        if os.path.isfile(db):
            from osudb import parse_osudb
            h = hashlib.md5(open(p, 'rb').read()).hexdigest()
            m = next((x for x in parse_osudb(db)[1] if x['md5'] == h), None)
        return [(m, p)]
    from osudb import parse_osudb, parse_collections
    _, maps = parse_osudb(os.path.join(d, 'osu!.db'))
    k7 = [m for m in maps if m['mode'] == 3 and int(m['cs']) == 7]
    name = lambda m: f"{m['artist']} - {m['title']} [{m['diff']}]"
    if a.collection:
        _, colls = parse_collections(os.path.join(d, 'collection.db'))
        hit = [(n, hs) for n, hs in colls if a.collection.lower() in n.lower()]
        if not hit: ap.error(f'no collection matches "{a.collection}": ' + ', '.join(n for n, _ in colls))
        if len(hit) > 1 and not any(n == a.collection for n, _ in hit):
            ap.error('several collections match: ' + ', '.join(n for n, _ in hit))
        hs = next((h for n, h in hit if n == a.collection), hit[0][1])
        by = {m['md5']: m for m in k7}
        out = []
        for h in hs:
            m = by.get(h)
            if not m: continue
            if RATE_TAG.search(m['diff']): print(f'  skip (already a rate copy): {name(m)}'); continue
            out.append((m, os.path.join(d, 'Songs', m['folder'], m['file'])))
        return out
    words = (a.query or '').lower().split()
    if not words: ap.error('give a query, --osu or --collection')
    hits = sorted((m for m in k7 if all(w in name(m).lower() for w in words)),
                  key=lambda m: (name(m).lower(), m['sr_mania'].get('0', 0)))
    if not hits: print('No 7K chart matches. Try fewer or shorter words.'); return []
    if len(hits) > 1 and not a.pick:
        print(f'{len(hits)} matches; rerun with --pick N:')
        for i, m in enumerate(hits[:60], 1):
            print(f"  {i:3d}. {m['sr_mania'].get('0', 0):5.2f}*  {name(m)}")
        if len(hits) > 60: print(f'  ... {len(hits) - 60} more; narrow the query')
        return []
    m = hits[(a.pick or 1) - 1]
    return [(m, os.path.join(d, 'Songs', m['folder'], m['file']))]


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('osu_dir'); ap.add_argument('query', nargs='?', default='')
    ap.add_argument('--osu'); ap.add_argument('--collection'); ap.add_argument('--pick', type=int)
    ap.add_argument('--rates', required=True, help='comma list, e.g. 0.85,0.9,0.95')
    ap.add_argument('--pitch', action='store_true'); ap.add_argument('--od', type=float); ap.add_argument('--hp', type=float)
    ap.add_argument('--format', choices=['same', 'mp3', 'ogg'], default='same')
    ap.add_argument('--force', action='store_true'); ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--add-to'); ap.add_argument('--ffmpeg')
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding='utf-8')
    try:
        rates = sorted({round(float(x), 3) for x in a.rates.split(',') if x.strip()})
    except ValueError:
        ap.error('--rates takes numbers, e.g. 0.85,0.9')
    if not rates or any(not 0.5 <= r <= 2.0 for r in rates):
        ap.error('each rate must be within 0.5-2.0')
    if 1.0 in rates and a.od is None and a.hp is None:
        ap.error('rate 1.0 only makes sense with --od or --hp')
    for k in ('od', 'hp'):
        if getattr(a, k) is not None and not 0 <= getattr(a, k) <= 10: ap.error(f'--{k} is 0-10')
    ffmpeg = a.ffmpeg or shutil.which('ffmpeg')
    if not a.dry_run and not ffmpeg and rates != [1.0]:
        ap.error('ffmpeg not found on PATH; install it or pass --ffmpeg PATH')
    if a.add_to and not a.dry_run and osu_running():
        ap.error('osu! is running: close it before --add-to (it overwrites collection.db on exit)')

    charts = pick_charts(a, ap)
    made, n_new, n_skip, n_err = [], 0, 0, 0
    for m, path in charts:
        if not os.path.isfile(path): print(f'missing .osu: {path}'); n_err += 1; continue
        text, bom = read_chart(path)
        info = chart_info(text)
        title = os.path.basename(path)
        if info['mode'] != 3: print(f'skip (not mania): {title}'); n_skip += 1; continue
        folder = os.path.dirname(path)
        src_audio = os.path.join(folder, info['audio']) if info['audio'] else None
        has_audio = bool(src_audio and os.path.isfile(src_audio))
        od = a.od if a.od is not None and a.od != info['od'] else None     # only what actually changes
        hp = a.hp if a.hp is not None and a.hp != info['hp'] else None
        print(f"\n{title}\n  {info['keys']}K  OD {info['od']}  HP {info['hp']}  BPM {info['bpm']}  audio: "
              f"{info['audio'] if has_audio else (info['audio'] or '(none)') + ' (NOT FOUND: the copies will have no music)'}"
              + (f"  storyboard commands: {info['storyboard']} (not retimed)" if info['storyboard'] else ''))
        if info['keys'] != 7: print(f"  note: {info['keys']}K chart")
        for r in rates:
            if r == 1.0 and od is None and hp is None:
                print(f"  1.0x  OD {info['od']} / HP {info['hp']} already: nothing to change"); n_skip += 1; continue
            parts = [info['version']]
            if r != 1.0: parts += [f'{fmt_rate(r)}x'] + ([f"({round(info['bpm'] * r)}bpm)"] if info['bpm'] else [])
            if od is not None: parts.append(f'OD{fmt_rate(od)}')
            if hp is not None: parts.append(f'HP{fmt_rate(hp)}')
            version = ' '.join(parts)
            osu_out = os.path.join(folder, out_osu_name(os.path.basename(path), info['version'], version, folder))
            au = audio_name(info['audio'], r, a.pitch, a.format) if has_audio and r != 1.0 else None
            au_path = os.path.join(folder, au) if au else None
            sr = est_sr(m, r)
            tag = f"  {fmt_rate(r):>5}x  {'SR ~' + format(sr, '.2f') if sr is not None else 'SR ?':9}  [{version}]"
            if os.path.exists(osu_out) and not a.force:
                print(f'{tag}  exists, left as is'); n_skip += 1
                made.append(hashlib.md5(open(osu_out, 'rb').read()).hexdigest()); continue
            if a.dry_run:
                audio_note = '' if not au else (' + audio (exists)' if os.path.exists(au_path) and not a.force else ' + new audio')
                print(f'{tag}  would write{audio_note}'); continue
            try:
                if au and (a.force or not os.path.exists(au_path)):
                    make_audio(ffmpeg, src_audio, au_path, r, a.pitch); audio_note = 'audio made'
                else:
                    audio_note = 'audio reused' if au else ('same audio' if r == 1.0 and has_audio else 'no audio')
                new = retime(text, r, version, au, od, hp)
                data = (b'\xef\xbb\xbf' if bom else b'') + new.encode('utf-8')
                open(osu_out, 'wb').write(data)
                made.append(hashlib.md5(data).hexdigest()); n_new += 1
                print(f'{tag}  written, {audio_note}')
            except Exception as e:
                print(f'{tag}  FAILED: {e}'); n_err += 1
    if a.dry_run:
        print('\nDry run: nothing written.'); return
    print(f"\n{n_new} new, {n_skip} skipped, {n_err} failed.")
    if made and a.add_to:
        bak, n_add = add_to_collection(os.path.join(a.osu_dir, 'collection.db'), a.add_to, made)
        print(f'Collection "{a.add_to}": {n_add} added, {len(made) - n_add} already in it'
              + (f' (backup: {bak})' if bak else '') + '.')
    if n_new:
        print('In osu!: press F5 in song select (or restart) to load the copies.')


if __name__ == '__main__':
    main()
