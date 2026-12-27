# Line 016x (the scene 2 yawn). TTS read "Hhhaaaaaaaahh... mmh." out loud as words, and the round-4b voiced synth
# still sounded bad to the user, so the CUT now uses only a soft, low exhale (mode 'cut'); the user picks a real yawn
# later from an options reel (mode 'options').
#   yawn.py cut                  -> audio/016x.mp3 (soft breath, ~-14 dB under speech) + lines.json['016x']
#   yawn.py options TTSDIR OUT   -> OUT (5 numbered attempts; N beeps before attempt N); TTSDIR holds tts_a4.mp3, tts_a2.mp3
#                                   from scripts/yawn_tts.mjs (Azure IPA-phoneme yawns that whisper hears as "Ah"/"Oh", not words)
# Synth model: glottal pulse train (Rosenberg) + breath noise -> time-varying formant resonators.
import json, subprocess, sys
import numpy as np

E = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/'
SR = 48000

def reson(x, fc, bw):                  # time-varying 2-pole resonator, unity gain at fc
    r = np.exp(-np.pi * bw / SR); c = 2 * r * np.cos(2 * np.pi * fc / SR); g = (1 - r) * np.sqrt(1 + r * r - 2 * r * np.cos(4 * np.pi * fc / SR))
    y = np.zeros_like(x); y1 = y2 = 0.0
    for i in range(len(x)):
        v = g[i] * x[i] + c[i] * y1 - r[i] * r[i] * y2; y[i] = v; y2 = y1; y1 = v
    return y

def synth(mode, seed=16):
    """mode: 'voiced' (round-4b haaa->ahh->mm), 'whisper' (unvoiced breathy yawn), 'stretch' (squeaky rising stretch, then sigh),
    'cut' (soft exhale only, for the episode cut)."""
    rng = np.random.default_rng(seed)
    T_VOW, T_MM = {'voiced': (1.45, 0.32), 'whisper': (1.5, 0.25), 'stretch': (1.7, 0.3), 'cut': (1.1, 0.0)}[mode]
    T = T_VOW + T_MM; N = int(T * SR); t = np.arange(N) / SR
    env = lambda p: np.interp(t, np.array(p, float)[:, 0], np.array(p, float)[:, 1])
    if mode == 'stretch':
        f0 = env([(0, 140), (0.15, 210), (0.55, 330), (0.75, 300), (1.25, 150), (T_VOW, 112), (T, 98)])
    else:
        f0 = env([(0, 150), (0.22, 205), (0.45, 190), (1.1, 125), (T_VOW, 108), (T, 96)])
    f0 *= 1 + 0.012 * np.sin(2 * np.pi * 5.2 * t)
    ph = np.cumsum(f0 / SR) % 1.0
    glot = np.where(ph < 0.45, 0.5 - 0.5 * np.cos(np.pi * ph / 0.45), np.clip(np.cos(np.pi * (ph - 0.45) / 0.36), 0, None))
    glot = np.diff(glot, prepend=0); glot /= np.abs(glot).max()
    noise = np.convolve(rng.standard_normal(N), [0.5, 0.5], 'same')
    if mode == 'voiced':
        voice = env([(0, 0), (0.12, 0.55), (0.3, 1.0), (1.0, 0.85), (T_VOW, 0.5), (T_VOW + 0.06, 0.45), (T, 0.3)]); bn = 0.4
        breath = env([(0, 0.95), (0.18, 0.55), (0.9, 0.45), (T_VOW, 0.6), (T_VOW + 0.05, 0.15), (T, 0.1)])
    elif mode == 'stretch':
        voice = env([(0, 0), (0.1, 0.4), (0.5, 0.9), (0.8, 1.0), (1.3, 0.7), (T_VOW, 0.4), (T, 0.25)]); bn = 0.35
        breath = env([(0, 1.0), (0.2, 0.5), (0.8, 0.3), (T_VOW, 0.7), (T, 0.1)])
    else:   # whisper / cut: no voicing at all
        voice = 0 * t; bn = 1.0
        breath = env([(0, 0.6), (0.15, 1.0), (0.8, 0.9), (T_VOW, 0.5), (T, 0.2)]) if mode == 'whisper' else env([(0, 0.3), (0.2, 1.0), (0.7, 0.6), (T, 0.0)])
    src = voice * glot + breath * noise * bn
    if mode == 'cut':      # a soft, airy exhale: open "haa" formants, wide bandwidths
        F = [env([(0, 750), (T, 600)]), env([(0, 1250), (T, 1050)]), 2500 + 0 * t, 3500 + 0 * t]
        BW = [300 + 0 * t, 350 + 0 * t, 450 + 0 * t, 500 + 0 * t]; GAIN = [1.0, 0.8, 0.5, 0.3]
    else:
        F = [env([(0, 800), (0.3, 780), (1.0, 690), (T_VOW, 560), (T_VOW + 0.07, 280), (T, 260)]),
             env([(0, 1350), (0.3, 1220), (1.0, 1100), (T_VOW, 980), (T_VOW + 0.07, 1050), (T, 1000)]),
             env([(0, 2600), (1.0, 2500), (T_VOW, 2450), (T_VOW + 0.07, 2300), (T, 2300)]), env([(0, 3500), (T, 3400)])]
        BW = [env([(0, 160), (0.3, 110), (T_VOW, 100), (T_VOW + 0.07, 80), (T, 80)]), 130 + 0 * t,
              env([(0, 220), (T_VOW, 200), (T_VOW + 0.07, 400), (T, 400)]), 300 + 0 * t]
        GAIN = [1.0, 0.9, 0.6, 0.3]
        if mode == 'whisper': BW = [b * 1.8 for b in BW]
    out = sum(gn * reson(src, f, b) for f, b, gn in zip(F, BW, GAIN))
    if T_MM > 0:   # the mouth closes into "mm": low-pass (nasal murmur), cross-faded in
        k = np.exp(-2 * np.pi * 600 / SR); lp = np.zeros_like(out); s = 0.0
        for i in range(N): s = (1 - k) * out[i] + k * s; lp[i] = s
        xf = np.clip((t - T_VOW) / 0.07, 0, 1); out = out * (1 - xf) + lp * xf * 2.2
    amp = env([(0, 0), (0.08, 0.5), (0.35, 1.0), (1.0, 0.8), (T_VOW, 0.55), (T_VOW + 0.06 if T_MM else T_VOW, 0.4 if T_MM else 0.0), (T, 0)]) if mode != 'cut' \
        else env([(0, 0), (0.15, 0.8), (0.4, 1.0), (T, 0)])
    return np.r_[np.zeros(int(0.04 * SR)), out * amp, np.zeros(int(0.12 * SR))].astype(np.float32)

def load(p): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).copy()
def act_rms(x):
    h = int(0.02 * SR); r = np.sqrt(np.convolve(x ** 2, np.ones(h) / h, 'same')); return np.sqrt(np.mean(x[r > r.max() * 0.1] ** 2))
REF = act_rms(load(E + 'audio/016y2.mp3'))       # Logan's next line: loudness reference
def level(x, db): return np.clip(x * REF / act_rms(x) * 10 ** (db / 20), -0.98, 0.98).astype(np.float32)
def write(x, path, codec=None):
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-'] + (['-c:a', 'libmp3lame', '-b:a', '192k'] if path.endswith('.mp3') else []) + [path],
                   input=x.astype(np.float32).tobytes(), check=True)

if __name__ == '__main__':
    if sys.argv[1] == 'cut':
        x = level(synth('cut'), -14.0)
        write(x, E + 'audio/016x.mp3'); dur = len(x) / SR
        J = json.load(open(E + 'audio/lines.json'))
        J['016x'] = {'file': '016x.mp3', 'speaker': '安守仁', 'voice': 'synth (scripts/yawn.py cut)', 'text': '(soft exhale)', 'ssml': 'synth:yawn.py:cut',
                     'dur': round(dur, 3), 'visemes': [[0, 0]], 'words': [[0.04, 1.1, '(exhale)']]}
        json.dump(J, open(E + 'audio/lines.json', 'w'), ensure_ascii=False, indent=1)
        print('016x soft exhale', round(dur, 2), 's')
    elif sys.argv[1] == 'options':
        tts, out = sys.argv[2], sys.argv[3]
        def beeps(n):
            b = []
            for i in range(n):
                tt = np.arange(int(0.09 * SR)) / SR; b += [0.25 * np.sin(2 * np.pi * 1000 * tt) * np.minimum(1, np.minimum(tt, 0.09 - tt) / 0.01), np.zeros(int(0.12 * SR))]
            return np.concatenate(b + [np.zeros(int(0.45 * SR))]).astype(np.float32)
        # 5 = TTS "aaa-oh" with the synth's breath onset and tail laid under it (hybrid)
        a2 = load(tts + '/tts_a2.mp3'); br = synth('whisper', seed=3)
        hy = np.zeros(max(len(a2) + int(0.25 * SR), len(br)), np.float32); hy[:len(br)] += level(br, -9) ; hy[int(0.25 * SR):int(0.25 * SR) + len(a2)] += level(a2, 0)
        opts = [level(synth('voiced'), -1), level(synth('whisper'), -4), level(synth('stretch'), -1), level(load(tts + '/tts_a4.mp3'), 0), level(hy, 0)]
        reel = np.concatenate(sum([[beeps(i + 1), o, np.zeros(int(0.9 * SR), np.float32)] for i, o in enumerate(opts)], [])).astype(np.float32)
        write(np.clip(reel, -0.98, 0.98), out)
        for i, o in enumerate(opts): write(o, out.replace('.mp3', f'_{i + 1}.wav'))
        print('reel', round(len(reel) / SR, 1), 's ->', out)
