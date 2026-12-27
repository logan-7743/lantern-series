# Ep01 scene 3 (spy van + Iron Fist HQ pitch) sound design: TTS dialogue + procedurally synthesised ambience / foley / anime SFX / stings (numpy + scipy only, no samples).
# Helper palette copied from ep-alpaca/anime-ep/scripts/audio.py.  usage: audio.py OUT.wav
import sys, os, subprocess, wave, math, json
import numpy as np
from scipy.signal import lfilter
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
WRITE_D = 0.7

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
# ---- dialogue (tightened TTS from prep_audio.py)
for lid in J:
    x = load(AU + lid + '.wav')
    vadd(x, L[lid], 1.0)
# van interior is boxy; HQ is a big room: a light early reflection on HQ lines only
rv = np.zeros_like(voice); k0 = int(HQ0 * SR)
for d, g in ((0.045, 0.06), (0.09, 0.035)):
    k = int(d * SR); rv[k0 + k:] += voice[k0:-k] * g
voice = voice + onepole(rv, 3500)
# Zhou on the phone: band-limit his line in the split screens? (he's in his own office: keep full band)

# ---- ambience: night street -> van hum -> office hush -> HQ room tone
city = onepole(noise(N), 120) * 0.03 * (1 - ramp_(VINT0 - 0.1, VINT0 + 0.1, tt))
vanhum = (onepole(noise(N), 200) * 0.02 + np.sin(2 * np.pi * 60 * tt) * 0.004 + bp(noise(N), 3000, 6000) * 0.0015) * ramp_(VINT0 - 0.1, VINT0 + 0.1, tt) * (1 - ramp_(HQ0 - 0.1, HQ0 + 0.1, tt))
room = (onepole(noise(N), 180) * 0.022 + bp(noise(N), 200, 900) * 0.002) * ramp_(HQ0 - 0.2, HQ0 + 0.2, tt)
add((city + vanhum + room).astype(np.float32) * np.clip(tt / 0.3, 0, 1), 0, 1, 0)
# spy-cutaway sting: pizzicato sneak motif
for i, (dt, f) in enumerate([(0.05, 196.0), (0.3, 233.1), (0.55, 196.0), (0.8, 293.7), (1.25, 277.2), (1.5, 196.0)]): add(pluck(f, 0.7, 0.06), dt, 1, 0.2 * (-1) ** i)
whoosh(0.0, 0.4, 0.04, 300, 3000)
for i, ts in enumerate((0.55, 0.95, 1.3)): seedcrack(ts - 0.15, 0.8, 0.5); tok(ts + 0.45, 0.02, 2600, 0.3)   # shells flicked out, ticking on the kerb
seedcrack(VINT0 + 0.3, 1.2, -0.3); tok(VINT0 + 0.72, 0.03, 2800, -0.4)
munch(VINT0 + 0.4, PANG0 - 0.1, 0.5, 1.6, -0.3)
for c in np.arange(SHOU0 + 0.1, SHOU0 + 0.9, 0.11): click(c, 0.035, 0.3)          # typing
for c in np.arange(PANG0 + 0.2, ZPH0 - 0.2, 0.9): seedcrack(c, 0.7, -0.3)
whoosh(ZPH0 - 0.05, 0.25, 0.06, 600, 6000); pop(ZPH0 + 0.2, 0.05, -0.4)
hit(L['031'] + wt('031', '去'), 0.06, 130.8)
whoosh(SPLIT0 - 0.05, 0.2, 0.06, 900, 7000)
boing(LOOK + 0.05, 0.03, 0, 300); pop(L['031a'] + 0.15, 0.05, 0.2)
n, t = tq(WRITE_D); add((bp(noise(n), 2500, 7000) * (0.5 + 0.5 * np.sin(2 * np.pi * 14 * t)) * 0.03).astype(np.float32), WRITE0, 1, 0.2)   # pen scratch
n, t = tq(0.35); add((bp(noise(n), 2000, 6000) * np.sin(np.pi * t / 0.35) * 0.025).astype(np.float32), WRITE0 + WRITE_D + 0.15, 1, 0.2)  # circle
chime(SPLIT2_0 + 0.25, 0.02, notes=(2093.0, 2637.0)); pop(SPLIT2_0 + 0.3, 0.05, -0.4)
n, t = tq(1.2); add(onepole((np.sin(2 * np.pi * 55 * t) + np.sin(2 * np.pi * 82.4 * t)).astype(np.float32), 400) * np.sin(np.pi * t / 1.2) * 0.03, SPLIT2_0 + 0.6, 1, 0.3)   # Zhou's despair
# ---- act 2
whoosh(HQ0 - 0.15, 0.35, 0.06, 300, 4000)
for b in (HQ0 + 0.35, HQ0 + 0.85, HQ0 + 1.25, HQ0 + 1.9): thud(b, 1.0, -0.3)
for i, (dt, f) in enumerate([(0.1, 110.0), (0.6, 130.8), (1.1, 110.0), (1.6, 146.8)]): add(mallet(f, 0.05), HQ0 + dt, 1, 0)
n, t = tq(0.25); add(bp(noise(n), 1500, 6000) * np.sin(np.pi * t / 0.25) * 0.02, L['033'] - 0.05, 1, -0.2)   # wrap snap
sniff(L['033'] - 0.15, 0.5)
chime(SLIDE0 + 0.05, 0.02, notes=(1568.0,)); boing(SLIDE0 + 0.5, 0.04, 0.2, 220)
for c in (TWITCH0 + 0.0, TWITCH0 + 0.12, TWITCH0 + 0.25, TWITCH0 + 0.37): blip(c, 2600, 2400, 0.03, 0.02, -0.3)
whoosh(CHIBI0, 0.2, 0.06, 800, 6000, 0.5); boing(CHIBI0 + 0.1, 0.06, 0.5, 180); pop(CHIBI0 + 0.05, 0.07, 0.5)
click(SLIDE1_0 - 0.02, 0.1, -0.3); chime(SLIDE1_0 + 0.05, 0.025, notes=(1568.0, 2093.0, 2637.0))
# beat 38: dead silence; a cricket, the guard's coffee lowers, a gulp
cricket(GUARD0 + 0.1, 1.0); tok(GUARD0 + 0.55, 0.05, 900, 0.4)
n, t = tq(0.15); add((np.sin(2 * np.pi * np.cumsum(300 - 150 * t / 0.15) / SR) * np.exp(-t * 20) * 0.08).astype(np.float32), LECU0 - 0.2, 1, 0.4)   # gulp
n, t = tq(1.0); add(onepole(np.sin(2 * np.pi * 49 * t).astype(np.float32), 300) * np.sin(np.pi * t / 1.0) * 0.04, LECU0, 1, 0)
for c in np.arange(SHADY0 + 0.3, BOSS0, 0.5): sniff(c, 0.3, 0.06, 0.4)      # finger rub
bell(SHADY0 + 0.4, 2637.0, 0.015, 0.4, 5)
# crime-boss fantasy: noir sax-ish low pad + vinyl crackle
n, t = tq(shot_end('boss') - BOSS0)
pad = sum(np.sin(2 * np.pi * f * t) * a for f, a in ((73.4, 0.5), (110.0, 0.35), (138.6, 0.25), (164.8, 0.2)))
add(onepole(pad.astype(np.float32), 900) * np.minimum(t / 0.1, 1) * 0.03, BOSS0, 1, 0)
add(hp(noise(n) * (rng.uniform(0, 1, n) < 0.004), 2000) * 0.05, BOSS0, 1, 0.2)
boom(BOSS0, 0.12, 60)
pop(SIYU41_0 + 0.3, 0.06, -0.4); chime(SIYU41_0 + 0.35, 0.015, notes=(2637.0,))
twinkle(L['041a'] + wt('041a', '蛋糕') - 0.1, 0.012, 4)
# cake fantasy: music-box "happy" twinkle
for i, f in enumerate((1046.5, 1174.7, 1318.5, 1568.0, 1318.5)): add(mallet(f, 0.03), CAKE0 + 0.1 + i * 0.15, 1, 0.3 * (-1) ** i)
whoosh(CAKE0, 0.3, 0.04, 2000, 9000)
pop(SIYU41c_0 + 0.3, 0.06, -0.4)
# Lantern: plug click, hologram bloom + hum, scan sweep
click(DEV0 + 0.02, 0.12, 0.2); plip(DEV0 + 0.06, 2600, 0.04, 0.2)
n, t = tq(0.9); add((np.sin(2 * np.pi * np.cumsum(300 + 900 * (t / 0.9) ** 2) / SR) * np.minimum(t / 0.05, 1) * np.exp(-np.maximum(t - 0.7, 0) * 8) * 0.03).astype(np.float32), DEV0 + 0.55, 1, 0)
hum_on = ramp_(DEV0 + 0.7, DEV0 + 1.0, tt) * (1 - ramp_(FEINT0 + 1.0, FEINT0 + 1.4, tt))
hum = (np.sin(2 * np.pi * 110 * tt) * 0.5 + np.sin(2 * np.pi * 220.7 * tt) * 0.3 + np.sin(2 * np.pi * 331 * tt) * 0.12) * (0.8 + 0.2 * np.sin(2 * np.pi * 4 * tt))
add((hum * hum_on * 0.012).astype(np.float32), 0, 1, 0)
n, t = tq(0.8); add((np.sin(2 * np.pi * np.cumsum(2500 - 1800 * t / 0.8) / SR) * np.sin(np.pi * t / 0.8) * 0.025).astype(np.float32), SCAN0, 1, 0)   # scan sweep
whoosh(SCAN0 + 0.75, 0.6, 0.04, 500, 3000, -0.3); pop(SCAN0 + 0.9, 0.06, 0.5); blip(SCAN0 + 0.95, 1200, 1800, 0.08, 0.04, 0.5)
hit(REACH0 + 0.35, 0.08, 98.0); boing(REACH0 + 0.4, 0.03, 0, 200)
n, t = tq(0.9); add(onepole((np.sin(2 * np.pi * 55 * t) + np.sin(2 * np.pi * 58 * t)).astype(np.float32), 400) * np.sin(np.pi * t / 0.9) * 0.04, STARE0, 1, 0)
whoosh(FEINT0, 0.18, 0.12, 800, 7000, 0.5); blip(FEINT0 + 0.08, 1800, 1200, 0.1, 0.04, -0.5); blip(FEINT0 + 0.2, 1200, 1800, 0.1, 0.04, -0.5)
tok(CUP0 - 0.05, 0.05, 1800, -0.2); gasp_room(CUP0 + 0.05, 0.06)
chime(CUP0 + 0.1, 0.02, notes=(2093.0, 2637.0, 3136.0))
# coffee drop: whoosh, the cup clatters and splashes
whoosh(FLOOR0 + 0.05, 0.25, 0.08, 600, 5000, 0.3)
th = FLOOR0 + 0.32
n, t = tq(0.5); add((bp(noise(n), 400, 4000) * np.exp(-t * 9) * 0.6 + np.sin(2 * np.pi * 160 * t) * np.exp(-t * 25) * 0.3).astype(np.float32) * 0.18, th, 1, 0.3)
tok(th, 0.08, 500, 0.3); tok(th + 0.12, 0.04, 650, 0.35)
# Dengdeng Pro: cheap fan whine + glitch bleeps, then the wrong-answer buzzer
n, t = tq(FRIDGE0 + 1.95 - ZS3_0); bt = L['046'] + wt('046', '灯') - 0.05
add((bp(noise(n), 3000, 8000) * 0.004 + np.sin(2 * np.pi * 7800 * t) * 0.002).astype(np.float32), ZS3_0, 1, -0.3)
for c in np.arange(bt, PANIC0 - 0.2, 0.17): blip(c, rng.uniform(400, 2500), rng.uniform(400, 2500), 0.05, 0.025, rng.uniform(-0.5, 0.5))
buzz(FRIDGE0 + 0.6, 0.05, 0.22); buzz(FRIDGE0 + 0.85, 0.06, 0.4)
n, t = tq(0.8); add(onepole(noise(n), 300) * np.exp(-t * 4) * 0.01, FRIDGE0 + 0.6, 1, 0)   # fridge hum (joke)
add((np.sin(2 * np.pi * 120 * tq(1.0)[1]) * 0.006).astype(np.float32), FRIDGE0 + 0.6, 1, 0)
# laptop slam
n, t = tq(0.4); add((np.sin(2 * np.pi * 90 * t) * np.exp(-t * 20) * 0.6 + bp(noise(n), 800, 5000) * np.exp(-t * 40) * 0.5).astype(np.float32) * 0.22, PANIC0, 1, 0)
hit(PANIC0, 0.06, 110.0)
# Siyu's zoom: camera beep + whir
blip(ZOOM0 + 0.05, 1800, 1800, 0.06, 0.03, 0.3); n, t = tq(1.2); add((np.sin(2 * np.pi * np.cumsum(500 + 300 * t) / SR) * 0.006).astype(np.float32), ZOOM0 + 0.1, 1, 0.3)
pop(ZOOM0 + 1.3, 0.05, 0)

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
tmp = S3 + 'audio/premix.wav'
with wave.open(tmp, 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
st = subprocess.run(['ffmpeg', '-hide_banner', '-i', tmp, '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
js = json.loads(st[st.rindex('{'):st.rindex('}') + 1])
af = (f"loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}:"
      f"measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true")
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', tmp, '-af', af, '-ar', str(SR), sys.argv[1]], check=True)
os.remove(tmp)
print('audio', sys.argv[1], round(T_END, 2), 's; FX/speech 400ms-RMS ratio dB:', round(20 * math.log10(rms_win(fx.mean(1)).max() / v_rms), 1))

