"""TEST: swap Logan's lines in a copied scene for Azure Dragon HD takes (one voice for all eight lines: VOICE below).
Copied from ../scene5_v4voice/scripts/v4voice.py; only the source of the takes differs.

usage: hdvoice.py <scene_hdvoice dir> gen               request the takes listed in scripts/hd_lines.json that do not exist yet (hd_tts.mjs)
       hdvoice.py <scene_hdvoice dir> prep              takes -> audio/<id>.wav + lines2.json (dur, words, mouth timing), level-matched to the Azure line
       hdvoice.py <scene_hdvoice dir> stt [id ...]      Azure speech-to-text of the prepared lines -> audio/hd_stt.json (run prep again afterwards: it takes word times from it)
       hdvoice.py <scene_hdvoice dir> ab <tmp dir>      ab_logan_lines.mp3: each line as the current Azure take, the ElevenLabs v4 take, the HD take

hd_lines.json: {id: {"text": text sent ([style] markers, |ms| pauses), "lang", "take": take name in audio/hd_takes (default <id>),
  "tokens": [[label, match], ...], "maxgap": s}}
  tokens give the word list times.py / subs.py look up.  Word times come from the synthesizer's word-boundary events, then from speech-to-text of the
  prepared take when there is one; mouth flaps from the loudness envelope (HD voices return no visemes): viseme 1 = loud (open pattern), 6 = soft
  (alternating), 0 = silence, the ids render.py's flap() already understands."""
import sys, os, re, json, subprocess, wave
import numpy as np
SCN = os.path.abspath(sys.argv[1]) + '/'; CMD = sys.argv[2]
AU = SCN + 'audio/'; TK = AU + 'hd_takes/'; AZ = AU + 'azure/'; V4 = AU + 'v4/'
CFG = json.load(open(SCN + 'scripts/hd_lines.json')); VOICE = 'en-US-Brian:DragonHDLatestNeural'
SR = 48000; LEAD = 0.04; TAIL = 0.12; DEF_GAP = 0.45

def load(p):
    return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).copy()
def envl(x):
    hop = int(0.01 * SR); return np.sqrt(np.convolve(x.astype(np.float64) ** 2, np.ones(hop) / hop, 'same'))[::hop]
def active_rms(x):
    r = envl(x); a = r > r.max() * 10 ** (-30 / 20); return float(np.sqrt(np.mean(r[a] ** 2)))
def spoken_chars(words):
    """character timings from word-boundary events ([start, dur, text]); a [style] marker glued to a word is dropped."""
    out = []
    for a, d, w in words:
        w = re.sub(r'\[[^\]]*\]', '', w).strip()
        for i, c in enumerate(w): out.append((c, a + d * i / len(w), a + d * (i + 1) / len(w)))
    return out

if CMD == 'gen':
    jobs = [dict(name=c.get('take', lid), voice=VOICE, segs=[dict(text=c['text'], **({} if c.get('nolang') else {'lang': c.get('lang', 'zh-CN')}))], **({'params': c['params']} if c.get('params') else {})) for lid, c in CFG.items()]
    jf = TK + 'jobs_final.json'; json.dump(jobs, open(jf, 'w'), ensure_ascii=False, indent=1)
    subprocess.run(['node', SCN + 'scripts/hd_tts.mjs', TK, jf], check=True)

elif CMD == 'prep':
    T = json.load(open(TK + 'takes.json')); J = json.load(open(AU + 'lines2.orig.json')); rep = {}
    STT = json.load(open(AU + 'hd_stt.json')) if os.path.exists(AU + 'hd_stt.json') else {}
    for lid, c in CFG.items():
        take = c.get('take', lid); x = load(TK + take + '.wav'); ch = spoken_chars(T[take]['words']); s = ''.join(k[0] for k in ch)
        words = []; pos = 0
        for label, match in c['tokens']:
            i = s.index(match, pos); words.append([ch[i][1], ch[i + len(match) - 1][2], label]); pos = i + len(match)
        r = envl(x); thr = max(r.max() * 10 ** (-38 / 20), 1e-4); sil = r < thr
        runs = []; i = 0
        while i < len(sil):
            if sil[i]:
                j = i
                while j < len(sil) and sil[j]: j += 1
                runs.append((i, j)); i = j
            else: i += 1
        mg = c.get('maxgap', DEF_GAP); cuts = []
        for a, b in runs:
            t0, t1 = a * 0.01, b * 0.01
            keep = LEAD if a == 0 else TAIL if b >= len(sil) else mg
            if t1 - t0 > keep + 0.03:
                if a == 0: cuts.append((0.0, t1 - keep))
                elif b >= len(sil): cuts.append((t0 + keep, len(x) / SR))
                else: m = (t0 + t1) / 2; h = (t1 - t0 - keep) / 2; cuts.append((m - h, m + h))
        def remap(t):
            sh = 0.0
            for c0, c1 in cuts:
                if t >= c1: sh += c1 - c0
                elif t > c0: sh += t - c0
            return t - sh
        segs = []; prev = 0.0
        for c0, c1 in cuts: segs.append((prev, c0)); prev = c1
        segs.append((prev, len(x) / SR))
        fx = int(0.008 * SR); y = np.zeros(0, np.float32)
        for s0, s1 in segs:
            p = x[int(s0 * SR):int(s1 * SR)].copy()
            if len(p) < 2 * fx: continue
            p[:fx] *= np.linspace(0, 1, fx); p[-fx:] *= np.linspace(1, 0, fx); y = np.concatenate([y, p])
        az = load(AZ + lid + '.wav'); g = active_rms(az) / active_rms(y)
        if np.abs(y).max() * g > 0.97: g = 0.97 / np.abs(y).max()
        y = (y * g).astype(np.float32)
        with wave.open(AU + lid + '.wav', 'wb') as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y, -1, 1) * 32767).astype('<i2').tobytes())
        # mouth timing from loudness; words from the API timings, clamped into the trimmed clip
        r2 = envl(y); pk = np.percentile(r2[r2 > r2.max() * 10 ** (-30 / 20)], 90); lv = 20 * np.log10(np.maximum(r2, 1e-9) / pk)
        cls = np.where(lv > -14, 1, np.where(lv > -27, 6, 0))
        for i in range(1, len(cls) - 1):                      # drop 1-frame blips
            if cls[i - 1] == cls[i + 1] != cls[i]: cls[i] = cls[i - 1]
        vis = [[0.0, 0]]
        for i, v in enumerate(cls):
            if v != vis[-1][1]: vis.append([round(i * 0.01, 3), int(v)])
        on = np.where(cls > 0)[0]; sp0, sp1 = on[0] * 0.01, (on[-1] + 1) * 0.01
        D = len(y) / SR
        W = [[round(min(max(remap(a), 0.0), D), 3), round(max(remap(b) - remap(a), 0.05), 3), lab] for a, b, lab in words]
        W[0][0] = round(min(W[0][0], sp0), 3) if len(W) == 1 else W[0][0]
        src = 'api'; st = STT.get(lid + ':' + c.get('lang', 'zh-CN'))
        if st and st.get('take') == take and st.get('words'):   # Azure speech-to-text word timings of this prepared take are closer than the API's character timings
            norm = lambda q: q.lower().replace("'", '').replace('’', '')
            sc = []
            for a, dd, wd in st['words']:
                wd = norm(wd)
                for i, k in enumerate(wd): sc.append((k, a + dd * i / len(wd), a + dd * (i + 1) / len(wd)))
            ss = ''.join(k[0] for k in sc); pos = 0; hit = 0
            for w, (label, match) in zip(W, c['tokens']):
                i = ss.find(norm(match), pos)
                if i < 0: continue
                j = i + len(norm(match)) - 1; w[0] = round(min(max(sc[i][1], 0.0), D), 3); w[1] = round(max(sc[j][2] - sc[i][1], 0.05), 3); pos = j + 1; hit += 1
            src = f'stt {hit}/{len(W)}'
            for a, b in zip(W, W[1:]):
                if b[0] < a[0]: b[0] = a[0]
        for i, v in c.get('at', {}).items(): W[int(i)][0], W[int(i)][1] = v      # hand-set [start, dur] for a word the transcript lost
        W[-1][1] = round(max(sp1 - W[-1][0], 0.05), 3)       # speech_end() = where the sound really stops (captions and flaps end on it)
        d = dict(J[lid]); old = d['dur']
        d.update(file=lid + '.wav', voice=T[take]['voice'], sent=c['text'], take=take,
                 dur=round(D, 3), words=W, visemes=vis); d.pop('ssml', None)
        J[lid] = d
        rep[lid] = dict(take=take, word_times=src, old_dur=old, new_dur=d['dur'], raw_dur=round(len(x) / SR, 2), gain_db=round(float(20 * np.log10(g)), 1), cuts=[(round(a, 2), round(b - a, 2)) for a, b in cuts],
                        speech=(round(float(sp0), 2), round(float(sp1), 2)), words=[(w[2], w[0], w[1]) for w in W])
        print(lid, json.dumps(rep[lid], ensure_ascii=False))
    json.dump(J, open(AU + 'lines2.json', 'w'), ensure_ascii=False)
    json.dump(rep, open(AU + 'hd_prep_report.json', 'w'), ensure_ascii=False, indent=1)

elif CMD == 'ab':
    tmp = sys.argv[3]; os.makedirs(tmp, exist_ok=True)
    def sil(d): return np.zeros(int(d * SR), np.float32)
    t = np.arange(int(0.35 * SR)) / SR; tone = (np.sin(2 * np.pi * 196 * t) * 0.06 * np.minimum(t / 0.05, 1) * np.minimum((0.35 - t) / 0.15, 1)).astype(np.float32)
    out = [sil(0.3)]; cues = []; pos = 0.3
    for lid in CFG:
        out += [tone, sil(0.5)]; pos += 0.85
        for which, p in (('azure', AZ + lid + '.wav'), ('v4', V4 + lid + '.wav'), ('hd', AU + lid + '.wav')):
            x = load(p); cues.append([lid, which, round(pos, 1)]); out += [x, sil(0.7)]; pos += len(x) / SR + 0.7
    y = np.concatenate(out)
    with wave.open(tmp + '/ab.wav', 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y, -1, 1) * 32767).astype('<i2').tobytes())
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', tmp + '/ab.wav', '-c:a', 'libmp3lame', '-b:a', '160k', SCN + 'ab_logan_lines.mp3'], check=True)
    json.dump(cues, open(AU + 'ab_cues.json', 'w')); print(round(pos, 1), cues)

elif CMD == 'stt':   # transcribe the prepared lines (Azure, spaced calls) and stamp which take each transcript belongs to
    ids = sys.argv[3:] or list(CFG)
    P = AU + 'hd_stt.json'; R = json.load(open(P)) if os.path.exists(P) else {}
    for lid in ids: R.pop(lid + ':' + CFG[lid].get('lang', 'zh-CN'), None)
    json.dump(R, open(P, 'w'), ensure_ascii=False, indent=1)
    subprocess.run(['node', SCN + 'scripts/stt_hd.mjs', AU] + [lid + ':' + CFG[lid].get('lang', 'zh-CN') for lid in ids], check=True)
    R = json.load(open(P))
    for lid in ids:
        k = lid + ':' + CFG[lid].get('lang', 'zh-CN')
        if k in R: R[k]['take'] = CFG[lid].get('take', lid)
    json.dump(R, open(P, 'w'), ensure_ascii=False, indent=1)
