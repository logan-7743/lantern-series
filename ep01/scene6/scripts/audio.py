# Ep01 scene 6 (aftermath, pharmacy, van + Rex cliffhanger, end card) sound design: TTS dialogue + procedurally synthesised ambience / foley / anime SFX / stings (numpy + scipy only, no samples).
# Helper palette copied from ep-alpaca/anime-ep/scripts/audio.py.  usage: audio.py OUT.wav
import sys, os, subprocess, wave, math, json
import numpy as np
from scipy.signal import lfilter
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa

SR = 48000
N = int(T_END * SR) + SR
rng = np.random.default_rng(11)
tt = np.arange(N) / SR
FL = np.zeros(N, np.float32); FR = np.zeros(N, np.float32)       # FX stem (stereo)
voice = np.zeros(N, np.float32)                                  # dialogue stem (mono, centre)

def load(p):
    return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).copy()
def add(x, t0, g=1.0, pan=0.0):
    k = int(t0 * SR)
    if k < 0: x = x[-k:]; k = 0
    n = min(len(x), N - k)
    if n <= 0: return
    FL[k:k + n] += x[:n] * g * math.sqrt(0.5 * (1 - pan)) * 1.414
    FR[k:k + n] += x[:n] * g * math.sqrt(0.5 * (1 + pan)) * 1.414
def vadd(x, t0, g=1.0):
    k = int(t0 * SR); n = min(len(x), N - k); voice[k:k + n] += x[:n] * g
def onepole(x, fc):
    a = math.exp(-2 * math.pi * fc / SR)
    return lfilter([1 - a], [1, -a], x).astype(np.float32)
def hp(x, fc): return (x - onepole(x, fc)).astype(np.float32)
def bp(x, lo, hi): return hp(onepole(x, hi), lo)
def env(n, a, d):
    t = np.arange(n) / SR
    return (np.minimum(t / max(a, 1e-4), 1) * np.exp(-np.maximum(t - a, 0) / d)).astype(np.float32)
def noise(n): return rng.normal(0, 1, n).astype(np.float32)
def ramp_(a, b, x): return np.clip((x - a) / (b - a), 0, 1)
def tq(d): n = int(d * SR); return n, np.arange(n) / SR
# ---------------------------------------------------------------- SFX palette (from the test + v2)
def whoosh(t0, d=0.35, g=0.12, lo=500, hi=6000, pan=0.0, up=True):
    n, t = tq(d); e = np.sin(np.pi * np.clip(t / d, 0, 1)) ** (2 if up else 1)
    add(bp(noise(n), lo, hi) * e * g, t0, 1, pan)
def chime(t0, g=0.05, notes=(1568.0, 1975.5, 2349.3, 2637.0, 3136.0), step=0.055, pan=0.0):
    for i, f in enumerate(notes):
        n, t = tq(1.6)
        y = sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t * (3.5 + 1.5 * r)) for r, a in ((1, 1), (2.76, .3), (5.4, .12)))
        add((y * np.minimum(t / 0.002, 1)).astype(np.float32) * g, t0 + i * step, 1, pan + (i - 2) * 0.15)
def twinkle(t0, g=0.03, n_=6):
    for i in range(n_): chime(t0 + i * 0.13 + rng.uniform(0, .04), g * rng.uniform(.5, 1), notes=(rng.choice([2637.0, 3136.0, 3520.0, 3951.0]),), pan=rng.uniform(-.6, .6))
def blip(t0, f0=900, f1=1500, d=0.09, g=0.08, pan=0.0):
    n, t = tq(d); f = f0 + (f1 - f0) * t / d
    add((np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.003, d / 3)).astype(np.float32) * g, t0, 1, pan)
def boom(t0, g=0.6, f0=62):
    n, t = tq(1.4)
    y = np.sin(2 * np.pi * (f0 * t - 14 * t * t)) * np.exp(-t * 3.2) * 0.9 + onepole(noise(n), 900) * np.exp(-t * 9) * 0.5
    y += hp(noise(n) * (rng.uniform(0, 1, n) < 0.03), 2500) * np.exp(-t * 14) * 0.6
    add(np.tanh(y * 1.6).astype(np.float32) * g, t0, 1, 0)
def hit(t0, g=0.35, f0=110):
    n, t = tq(0.9)
    tone = sum(np.sin(2 * np.pi * f0 * k * t) / k for k in (1, 2, 3, 4)) * np.exp(-t * 4.5)
    y = tone * 0.7 + bp(noise(n), 800, 5000) * np.exp(-t * 30) * 0.5
    add(np.tanh(y * 1.4).astype(np.float32) * g, t0, 1, 0)
def gloom(t0, g=0.32):
    n, t = tq(3.0); y = np.zeros(n, np.float32)
    for f in (55.0, 65.4, 82.4, 110.0):
        y += (np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * f * 1.004 * t + 1) + 0.25 * np.sin(2 * np.pi * 2 * f * t)) * np.exp(-t * 0.9)
    add(onepole(y.astype(np.float32), 700) * np.minimum(t / 0.01, 1) * g / 4, t0, 1, 0)
def pop(t0, g=0.12, pan=0.2):
    n, t = tq(0.12)
    add((np.sin(2 * np.pi * (700 * t - 1500 * t * t)) * np.exp(-t * 40) + hp(noise(n), 3000) * np.exp(-t * 80) * 0.4).astype(np.float32) * g, t0, 1, pan)
def sniff(t0, g=1.0, dur=0.14, pan=0.0):
    n = int(dur * SR); e = (np.linspace(0, 1, n) ** 2) * np.exp(-np.maximum(np.linspace(-1, 1, n), 0) * 4)
    add(bp(noise(n), 1500, 6000) * e * 0.12 * g, t0, 1, pan)
def boing(t0, g=0.07, pan=0.0, f0=260):
    n, t = tq(0.4); f = f0 + 300 * np.exp(-t * 9) * (1 + 0.3 * np.sin(2 * np.pi * 16 * t))
    add((np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 7)).astype(np.float32) * g, t0, 1, pan)
def plip(t0, f0=1800, g=0.06, pan=0.3):
    n, t = tq(0.09); add((np.sin(2 * np.pi * (f0 * t + 2500 * t * t)) * np.exp(-t * 55)).astype(np.float32) * g, t0, 1, pan)
def mallet(f, g=0.05):
    n, t = tq(1.2)
    return ((np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * 4 * f * t) * np.exp(-t * 9)) * np.exp(-t * 3.2) * np.minimum(t / 0.004, 1)).astype(np.float32) * g
def pluck(f, dur=0.9, g=0.2):
    n = int(dur * SR); p = int(SR / f)
    buf = rng.uniform(-1, 1, p).astype(np.float32); out = np.zeros(n, np.float32)
    for i in range(n):
        out[i] = buf[i % p]; buf[i % p] = 0.5 * (buf[i % p] + buf[(i + 1) % p]) * 0.996
    return onepole(out, 3000) * g
def bell(t0, f, g=0.05, pan=0.0, dcy=2.5):
    n, t = tq(2.5)
    y = sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t * dcy * r ** 0.5) for r, a in ((1, 1), (2.76, 0.4), (5.4, 0.2), (8.9, 0.1)))
    add(y.astype(np.float32) * g, t0, 1, pan)
def clink(t0, g=0.035, pan=None):
    n, t = tq(0.5); f = rng.uniform(2300, 3300)
    y = sum(a * np.sin(2 * np.pi * f * r * t + rng.uniform(0, 6)) * np.exp(-t * dcy) for r, a, dcy in ((1, 1, 18), (2.71, .5, 26), (5.1, .25, 40)))
    add(y.astype(np.float32) * g, t0, 1, rng.uniform(-0.6, 0.6) if pan is None else pan)
def crunch(t0, g=1.0, pan=-0.2):
    n, t = tq(0.09); add(hp(noise(n) * (rng.uniform(0, 1, n) < 0.25), 1500) * np.exp(-t * 40) * 0.06 * g, t0, 1, pan)
def munch(t0, t1, g=1.0, rate=2.6, pan=-0.2):
    for c in np.arange(t0, t1, 1 / rate): crunch(c, g, pan); crunch(c + 0.11, g * 0.6, pan)
def buzz(t0, g=0.05, d=0.28):     # "wrong answer" buzzer-ish (square-ish low tone)
    n, t = tq(d); y = np.tanh(np.sin(2 * np.pi * 150 * t) * 4) * env(n, 0.005, d * 0.6)
    add(onepole(y.astype(np.float32), 2500) * g, t0, 1, 0)
def puff(t0, g=0.08, pan=0.0):    # steam puff "pshh"
    n, t = tq(0.35); add(bp(noise(n), 2000, 9000) * env(n, 0.01, 0.1) * g, t0, 1, pan)
def tok(t0, g=0.12, f0=420, pan=0.0):     # cup set down on wood
    n, t = tq(0.18)
    y = np.sin(2 * np.pi * f0 * t) * np.exp(-t * 45) * 0.6 + bp(noise(n), 800, 4000) * np.exp(-t * 90) * 0.5
    add(y.astype(np.float32) * g, t0, 1, pan)
def motif(t0, notes, step=0.17, g=0.035, pan=0.0):
    for i, f in enumerate(notes): add(mallet(f, g), t0 + i * step, 1, pan + 0.15 * (i - len(notes) / 2))

# ================================================================ scene 3 cue sheet
def seg(x, a, b, f=0.015):
    y = x[int(a * SR):int(b * SR)].copy(); k = int(f * SR); y[:k] *= np.linspace(0, 1, k); y[-k:] *= np.linspace(1, 0, k); return y
def seedcrack(t0, g=1.0, pan=-0.2):   # sunflower seed: sharp crack + tiny shell rattle
    n, t = tq(0.06); add((hp(noise(n), 2500) * np.exp(-t * 120) * 0.6 + np.sin(2 * np.pi * 1900 * t) * np.exp(-t * 90) * 0.3).astype(np.float32) * 0.12 * g, t0, 1, pan)
    n, t = tq(0.05); add(hp(noise(n), 4000) * np.exp(-t * 80) * 0.03 * g, t0 + 0.05, 1, pan)
def thud(t0, g=1.0, pan=0.0):         # heavy bag
    n, t = tq(0.5)
    y = np.sin(2 * np.pi * (70 * t - 30 * t * t)) * np.exp(-t * 9) * 0.8 + onepole(noise(n), 500) * np.exp(-t * 25) * 0.5
    add(np.tanh(y * 1.5).astype(np.float32) * 0.22 * g, t0, 1, pan)
    n, t = tq(0.3); add((np.sin(2 * np.pi * 900 * t) * np.exp(-t * 18) * 0.02 + hp(noise(n), 3000) * np.exp(-t * 30) * 0.01).astype(np.float32) * g, t0 + 0.12, 1, pan + 0.2)   # chain jingle
def click(t0, g=0.08, pan=0.0):
    n, t = tq(0.04); add((hp(noise(n), 2000) * np.exp(-t * 200) * 0.5 + np.sin(2 * np.pi * 3000 * t) * np.exp(-t * 150) * 0.4).astype(np.float32) * g, t0, 1, pan)
def cricket(t0, d=1.0, g=0.012):
    n, t = tq(d); y = np.sin(2 * np.pi * 4300 * t) * (np.sin(2 * np.pi * 28 * t) > 0.2) * (np.sin(2 * np.pi * 2.2 * t) > -0.2)
    add(y.astype(np.float32) * g, t0, 1, 0.4)
def gasp_room(t0, g=0.05):            # room gasp: a few breathy inhales layered
    for k in range(5):
        n, t = tq(0.45); f0 = rng.uniform(800, 1600)
        add(bp(noise(n), f0, f0 * 3) * np.sin(np.pi * t / 0.45) ** 2 * g * rng.uniform(0.6, 1.0), t0 + rng.uniform(0, 0.08), 1, rng.uniform(-0.6, 0.6))

def phone_eq(x):
    y = bp(x, 320, 3400); return (np.tanh(y * 2.2) / 2.2 * 1.25).astype(np.float32)
def crowd(t0, d, g=0.06, swell=0.4):          # arena crowd roar: many band-limited noise voices, slow swell + decay
    n, t = tq(d)
    e = np.minimum(t / swell, 1) * np.exp(-np.maximum(t - d * 0.5, 0) * 1.5)
    y = bp(noise(n), 300, 2500) * 0.7 + bp(noise(n), 120, 600) * 0.5
    y *= (1 + 0.25 * np.sin(2 * np.pi * 0.9 * t + rng.uniform(0, 6)))
    add((y * e * g).astype(np.float32), t0, 1, 0)
def slap(t0, g=0.3):                          # big open-palm back slap
    n, t = tq(0.25)
    y = bp(noise(n), 600, 7000) * np.exp(-t * 55) * 0.9 + np.sin(2 * np.pi * (140 * t - 90 * t * t)) * np.exp(-t * 18) * 0.6
    add(np.tanh(y * 2).astype(np.float32) * g, t0, 1, 0)
def step(t0, g=0.05, pan=0.0, f0=180):
    n, t = tq(0.12); add((onepole(noise(n), 900) * np.exp(-t * 40) + np.sin(2 * np.pi * f0 * t) * np.exp(-t * 35) * 0.4).astype(np.float32) * g, t0, 1, pan)
def ding_dong(t0, g=0.06):
    bell(t0, 659.3, g, 0.3, 1.8); bell(t0 + 0.42, 523.3, g, 0.3, 1.8)
def ice_rattle(t0, g=0.05, d=0.5, pan=0.0):
    for k in range(int(d * 22)): clink(t0 + k / 22 + rng.uniform(0, 0.02), g * rng.uniform(0.3, 1.0), pan)
def door_chime(t0, g=0.03): motif(t0, (1318.5, 1046.5), 0.22, g, 0.3)
def heartbeat(t0, n_=3, g=0.12):
    for i in range(n_):
        for dt, gg in ((0, 1.0), (0.22, 0.7)):
            n, t = tq(0.3); add((np.sin(2 * np.pi * (52 * t)) * np.exp(-t * 16)).astype(np.float32) * g * gg, t0 + i * 0.95 + dt, 1, 0)

# ---- dialogue
def load_deep(p, k=0.94):
    return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-af', f'asetrate={int(SR * k)},aresample={SR},atempo={1 / k:.5f}',
                                         '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).copy()
def belly_laugh(d=HA_D, f_hi=165.0, f_lo=112.0, nb=5):
    """Synthesised hearty male 'HA-ha-ha-ha-ha': glottal pulse train through vowel /a/ formants, each burst led by an
    aspirated 'h', pitch and level falling burst to burst.  Replaces TTS reading 哈哈哈哈 as text."""
    out = np.zeros(int(d * SR) + SR // 4, np.float32)
    step = d / nb
    for i in range(nb):
        u = i / max(nb - 1, 1)
        vd = step * (0.72 if i < nb - 1 else 1.1); n, t = tq(vd)
        f0 = (f_hi - (f_hi - f_lo) * u) * (1 + 0.06 * np.exp(-t * 18)) * (1 - 0.08 * t / vd)
        ph = np.cumsum(f0 / SR); ph = ph - np.floor(ph)
        src = (1.0 - 2 * ph) * (1 + 0.15 * rng.normal(0, 1, n))           # sawtooth-ish glottal source + jitter
        x = np.zeros(n, np.float32)
        for fc, bw, g in ((760, 110, 1.0), (1220, 140, 0.55), (2600, 220, 0.22), (3400, 300, 0.1)):
            r = math.exp(-math.pi * bw / SR); th = 2 * math.pi * fc / SR
            x += lfilter([1 - r], [1, -2 * r * math.cos(th), r * r], src).astype(np.float32) * g
        h = bp(noise(n), 500, 4000) * np.exp(-t / 0.055) * 3.2              # the 'h' breath onset
        e = np.clip((t - 0.025) / 0.03, 0, 1) * np.exp(-np.maximum(t - 0.05, 0) / (0.09 + 0.06 * (i == nb - 1)))
        b = (x * e * 0.9 + h * np.minimum(t / 0.008, 1)) * (1.0 - 0.45 * u)
        k = int(i * step * SR); out[k:k + n] += b.astype(np.float32)
    out = onepole(out, 5200)
    return out / (np.abs(out).max() + 1e-9) * 0.42
vadd(belly_laugh(), HA0, 1.0)
for lid in L:
    if lid == '099b': vadd(load_deep(AU + lid + '.wav'), L[lid], 1.1); continue
    vadd(load(AU + lid + '.wav'), L[lid], 1.0)
# the gym is a big room with a crowd: a light early reflection on the aftermath lines
rv = np.zeros_like(voice); k1 = int(LIMP0 * SR)
for d, g in ((0.05, 0.07), (0.1, 0.04)):
    k = int(d * SR); rv[k:k1] += voice[:k1 - k] * g
voice = voice + onepole(rv, 3500)

# ---- ambience beds
def win(a, b, f=0.08): return ramp_(a - f, a + f, tt) * (1 - ramp_(b - f, b + f, tt))
gym = (bp(noise(N), 200, 1800) * 0.03 + onepole(noise(N), 100) * 0.02) * win(0, LIMP0)
dusk = (onepole(noise(N), 120) * 0.025 + bp(noise(N), 2000, 5000) * 0.002) * win(LIMP0, PHARM0)
shop = (onepole(noise(N), 160) * 0.015 + np.sin(2 * np.pi * 120 * tt) * 0.002) * win(PHARM0, VAN0)
van = (onepole(noise(N), 200) * 0.02 + np.sin(2 * np.pi * 60 * tt) * 0.004) * win(VAN0, REX0)
sky = (onepole(noise(N), 70) * 0.04 + np.sin(2 * np.pi * 41 * tt) * 0.005) * win(REX0, APT0)
apt = (onepole(noise(N), 90) * 0.012 + np.sin(2 * np.pi * 50 * tt) * 0.0015) * win(APT0, BLACK0)
add((gym + dusk + shop + van + sky + apt).astype(np.float32), 0, 1, 0)
# ---- aftermath
CUP_T = 0.45                                   # cup lands (render.py S_gfloor: CUP_FALL 0.12 + 0.33)
crowd(0.0, 4.0, 0.09, 0.05)
crowd(L['091a'] + wt('091a', '我我爱你'), 2.0, 0.035, 0.1)           # crowd "ooooh"
slap(SLAP0 + 0.08, 0.4); whoosh(SLAP0 - 0.05, 0.18, 0.05, 800, 6000); step(SLAP0 + 0.35, 0.08); step(SLAP0 + 0.6, 0.07)
pop(HAND0 + 0.3, 0.07, 0); chime(HAND0 + 0.35, 0.03, notes=(1568.0, 2093.0, 2637.0))           # 合同 card
n, t = tq(0.6); add((bp(noise(n), 2000, 6000) * (0.5 + 0.5 * np.sin(2 * np.pi * 12 * t)) * 0.03).astype(np.float32), L['091'] + wt('091', '签') + 0.1, 1, 0.2)   # pen
boing(BLUSH0 + 0.1, 0.05, 0, 240); twinkle(BLUSH0 + 0.3, 0.015, 3)
pop(SIYU0 + 0.35, 0.07, 0); chime(SIYU0 + 0.4, 0.02, notes=(2093.0, 2637.0))
for i, c in enumerate(np.arange(LIMP0 + 0.1, LIMPC0 + 0.6, 0.55)): step(c, 0.06 if i % 2 == 0 else 0.03, 0.1)   # limp: heavy-light
for k in range(16): blip(PHONE0 + 0.3 + k * 0.12, 1500 + 40 * k, 1500 + 40 * k, 0.03, 0.012, 0.2)   # views counter ticking
chime(PHONE0 + 2.3, 0.025); twinkle(SMILE0 + 0.4, 0.015, 3)
# ---- pharmacy
door_chime(PHARM0 + 0.05); step(PHARM0 + 0.4, 0.05); step(PHARM0 + 0.9, 0.03)
buzz(L['100'] + wt('100', '病') + 0.15, 0.04)
step(L['100'] + wt('100', '很多') + 0.2, 0.06, -0.3)                      # the pharmacist steps back
pop(AYI0 + 0.3, 0.07, 0); chime(AYI0 + 0.35, 0.025, notes=(1568.0, 2093.0))
ice_rattle(ICE0 + 0.2, 0.03, 0.6, 0.2); blip(ICE0 + 0.5, 900, 1500, 0.09, 0.05); chime(ICE0 + 0.6, 0.02, notes=(2637.0, 3136.0))
# ---- van (night)
for i, (dt, f) in enumerate([(0.05, 196.0), (0.3, 233.1), (0.55, 196.0), (0.8, 293.7)]): add(pluck(f, 0.7, 0.06), VAN0 + dt, 1, 0.2 * (-1) ** i)
for c in np.arange(FILE0 + 0.1, FILE0 + 1.2, 0.11): click(c, 0.03, 0.3)                       # typing the file
n, t = tq(0.6); add((bp(noise(n), 2500, 7000) * (0.5 + 0.5 * np.sin(2 * np.pi * 14 * t)) * 0.03).astype(np.float32), FILE2_0 + 0.1, 1, 0.2)   # 80 -> 82 scribble
pop(FILE2_0 + 0.15, 0.05, 0.2)
for c in np.arange(PANG2_0 + 0.3, REX0 - 0.3, 0.9): click(c, 0.02, -0.3)
# ---- skybox: drone, freeze, reveal
n, t = tq(APT0 - REX0 + 0.2)
add(onepole((np.sin(2 * np.pi * 49 * t) + 0.6 * np.sin(2 * np.pi * 73.4 * t) + 0.3 * np.sin(2 * np.pi * 51.9 * t)).astype(np.float32), 300) * np.minimum(t / 0.3, 1) * 0.05, REX0, 1, 0)
boom(REX0, 0.1, 55)
crowd(REX0 + 0.1, 1.6, 0.02, 0.2)                                         # the viral clip's crowd, through the screens
add(phone_eq(bp(noise(int(1.6 * SR)), 300, 2500) * 0.04), REX0 + 0.1, 1, 0)
click(REX0 + 1.75, 0.12, 0); blip(REX0 + 1.8, 400, 300, 0.12, 0.05)        # freeze frame
hit(REXF0 - 0.05, 0.25, 70); gloom(REXF0, 0.18)
pop(REXF0 + 0.35, 0.06, 0)
# ---- 2 a.m. apartment
for c in np.arange(APT0 + 0.1, BELL - 0.1, 0.13): click(c, 0.015, 0.2)
ding_dong(BELL, 0.07)
step(MAT0 - 0.6, 0.05, 0.3); n, t = tq(0.4); add(onepole(noise(n), 600) * np.exp(-t * 8) * 0.05, MAT0 - 0.25, 1, 0.3)   # door opens
heartbeat(MAT0 + 0.3, 3, 0.1)
n, t = tq(BLACK0 - DOOR0); add((onepole(noise(n), 200) * np.minimum(t / 1.5, 1) * 0.03).astype(np.float32), DOOR0, 1, -0.4)   # hallway wind
hit(BLACK0, 0.35, 60)
chime(TITLE0 + 0.2, 0.03, notes=(784.0, 988.0, 1175.0, 1568.0), step=0.12)
motif(ENDC0 + 0.1, (1046.5, 1318.5, 1568.0, 2093.0), 0.2, 0.035)
for i in range(7): pop(ENDC0 + 0.25 + 0.18 * i, 0.03, -0.3 + 0.1 * i)

# ---------------------------------------------------------------- mix: limit FX vs speech, normalise to ~-16 LUFS
def rms_win(x, w=0.4):
    k = int(w * SR); c = np.cumsum(np.concatenate([[0], x.astype(np.float64) ** 2]))
    return np.sqrt(np.maximum((c[k:] - c[:-k]) / k, 1e-12))
v_peak = np.abs(voice).max(); vr = rms_win(voice); v_rms = np.percentile(vr[vr > 1e-3], 95)
fx = np.stack([FL, FR], 1)
f_rms = rms_win(fx.mean(1)).max()
lim = v_rms * 10 ** (6 / 20)
if f_rms > lim: fx *= lim / f_rms
ceil = v_peak * 10 ** (6 / 20)
fx = np.tanh(fx / ceil) * ceil
mix = fx + voice[:, None]
mix *= np.clip(np.minimum(tt / 0.05, (T_END - tt) / 0.8), 0, 1)[:, None]
mix = mix[:int(T_END * SR)]
mix = mix / np.abs(mix).max() * 0.5
tmp = S6 + 'audio/premix.wav'
with wave.open(tmp, 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
st = subprocess.run(['ffmpeg', '-hide_banner', '-i', tmp, '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
js = json.loads(st[st.rindex('{'):st.rindex('}') + 1])
af = (f"loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}:"
      f"measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true")
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', tmp, '-af', af, '-ar', str(SR), sys.argv[1]], check=True)
os.remove(tmp)
print('audio', sys.argv[1], round(T_END, 2), 's; FX/speech 400ms-RMS ratio dB:', round(20 * math.log10(rms_win(fx.mean(1)).max() / v_rms), 1))

