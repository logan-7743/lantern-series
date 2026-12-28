# Ep01 scene 3 v2 (spy van for the shadow boss, the steps outside Iron Fist, the pitch) sound design: TTS dialogue + procedurally synthesised ambience / foley / anime SFX / stings (numpy + scipy only, no samples).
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
def phone_eq(x):                      # speakerphone: band-limited, a little crunchy
    y = bp(x, 320, 3400); return (np.tanh(y * 2.2) / 2.2 * 1.25).astype(np.float32)
def load_deep(p, k=0.93):             # the shadow boss: same timing, pitch lowered ~7%
    return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-af', f'asetrate={int(SR * k)},aresample={SR},atempo={1 / k:.5f}',
                                         '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).copy()
for lid in L:
    if lid in ('031', '031c'): vadd(phone_eq(load_deep(AU + lid + '.wav')), L[lid], 1.15); continue
    vadd(load(AU + lid + '.wav'), L[lid], 1.0)
# outside is open air; the HQ is a big room: a light early reflection on HQ lines only
rv = np.zeros_like(voice); k0 = int(HQ0 * SR)
for d, g in ((0.045, 0.06), (0.09, 0.035)):
    k = int(d * SR); rv[k0 + k:] += voice[k0:-k] * g
voice = voice + onepole(rv, 3500)
# the long, tired billionaire sigh down the phone, then he hangs up
n, t = tq(1.5); e = np.minimum(t / 0.25, 1) * np.exp(-np.maximum(t - 0.5, 0) * 2.2)
sig = bp(noise(n), 250, 2200) * e * 0.09 + bp(noise(n), 90, 400) * e * 0.05
vadd(phone_eq(sig.astype(np.float32)), SIGH0 + 0.25, 1.0)
click(HANG0, 0.12, 0.0)   # v4: the click and the dead-line beeps now come after row 31c ("I am surrounded by goddamn idiots.")
for i in range(2):   # two short beeps of the dead line, done before the cut to the next day
    n, t = tq(0.16); add((np.sin(2 * np.pi * 480 * t) + np.sin(2 * np.pi * 620 * t)).astype(np.float32) * 0.012 * np.minimum(t / 0.01, 1), HANG0 + 0.1 + i * 0.24, 1, 0)

# ---- ambience: night street -> van hum (skybox = big empty arena air) -> sunny street -> HQ room tone
sky_on = np.maximum(ramp_(SKY0 - 0.05, SKY0 + 0.05, tt) * (1 - ramp_(VINT2_0 - 0.05, VINT2_0 + 0.05, tt)), ramp_(SIGH0 - 0.05, SIGH0 + 0.05, tt) * (1 - ramp_(VINT3_0 - 0.05, VINT3_0 + 0.05, tt)))   # v4: back in the van for row 31c
in_van = ramp_(VINT0 - 0.1, VINT0 + 0.1, tt) * (1 - ramp_(EXT0 - 0.1, EXT0 + 0.1, tt)) * (1 - sky_on)
city = onepole(noise(N), 120) * 0.03 * (1 - ramp_(VINT0 - 0.1, VINT0 + 0.1, tt))
vanhum = (onepole(noise(N), 200) * 0.02 + np.sin(2 * np.pi * 60 * tt) * 0.004 + bp(noise(N), 3000, 6000) * 0.0015) * in_van
arena = (onepole(noise(N), 70) * 0.05 + np.sin(2 * np.pi * 41 * tt) * 0.006) * sky_on
day = (bp(noise(N), 150, 1200) * 0.012 + onepole(noise(N), 90) * 0.02) * ramp_(EXT0 - 0.1, EXT0 + 0.1, tt) * (1 - ramp_(HQ0 - 0.1, HQ0 + 0.1, tt))
room = (onepole(noise(N), 180) * 0.022 + bp(noise(N), 200, 900) * 0.002) * ramp_(HQ0 - 0.2, HQ0 + 0.2, tt)
add((city + vanhum + arena + day + room).astype(np.float32) * np.clip(tt / 0.3, 0, 1), 0, 1, 0)
# spy-cutaway sting: pizzicato sneak motif
for i, (dt, f) in enumerate([(0.05, 196.0), (0.3, 233.1), (0.55, 196.0), (0.8, 293.7), (1.25, 277.2), (1.5, 196.0)]): add(pluck(f, 0.7, 0.06), dt, 1, 0.2 * (-1) ** i)
whoosh(0.0, 0.4, 0.04, 300, 3000)
for i, ts in enumerate((0.55, 0.95, 1.3)): seedcrack(ts - 0.15, 0.8, 0.5); tok(ts + 0.45, 0.02, 2600, 0.3)
seedcrack(VINT0 + 0.3, 1.2, -0.3); tok(VINT0 + 0.72, 0.03, 2800, -0.4)
munch(VINT0 + 0.4, FEED0 - 0.1, 0.5, 1.6, -0.3)
# the robot feed: muffled snoring through the monitor speaker + static
n, t = tq(shot_end('feed') - FEED0 + 0.3)
sn = bp(noise(n), 120, 900) * (np.sin(2 * np.pi * 0.7 * t - 1.2) > 0.3) * 0.05 + bp(noise(n), 2500, 7000) * 0.006
add(phone_eq(sn.astype(np.float32)), FEED0, 1, 0.2)
blip(FEED0 + 0.55, 1600, 1600, 0.05, 0.03, 0.3); blip(FEED0 + 0.65, 2000, 2000, 0.05, 0.03, 0.3)    # target lock
for c in np.arange(SHOU0 + 0.1, SHOU0 + 0.9, 0.11): click(c, 0.035, 0.3)          # typing
for c in np.arange(PANG0 + 0.2, PHONE0 - 0.2, 0.9): seedcrack(c, 0.7, -0.3)
# the phone buzzes on the console, speakerphone on
n, t = tq(0.45); add((np.sin(2 * np.pi * 170 * t) * (np.sin(2 * np.pi * 22 * t) > 0) * np.minimum(t / 0.01, 1)).astype(np.float32) * 0.05, PHONE0, 1, 0)
click(PHONE0 + 0.5, 0.1, 0.1)
# the shadow boss: low ominous drone; the ring taps the glass on MODEL and weights
n, t = tq(shot_end('sky') - SKY0 + 0.2)
add(onepole((np.sin(2 * np.pi * 49 * t) + 0.6 * np.sin(2 * np.pi * 73.4 * t) + 0.3 * np.sin(2 * np.pi * 51.9 * t)).astype(np.float32), 300) * np.minimum(t / 0.3, 1) * 0.05, SKY0, 1, 0)
boom(SKY0, 0.1, 55)
for w in ('MODEL', 'weights'): clink(L['031'] + wt('031', w), 0.05, 0.3); clink(L['031'] + wt('031', w) + 0.14, 0.035, 0.3)
pop(SKY0 + 0.3, 0.05, -0.4)
boing(VINT2_0 + 0.05, 0.03, 0, 300); pop(L['031a'] + 0.25, 0.05, -0.2); pop(L['031a'] + 0.45, 0.05, 0.2)
n, t = tq(WRITE_D); add((bp(noise(n), 2500, 7000) * (0.5 + 0.5 * np.sin(2 * np.pi * 14 * t)) * 0.03).astype(np.float32), WRITE0, 1, 0.2)   # pen scratch
n, t = tq(0.35); add((bp(noise(n), 2000, 6000) * np.sin(np.pi * t / 0.35) * 0.025).astype(np.float32), WRITE0 + WRITE_D + 0.15, 1, 0.2)  # circle
gloom(SIGH0 + 0.2, 0.2); pop(SIGH0 + 0.6, 0.05, -0.4)
# ---- act 2: outside Iron Fist
whoosh(EXT0 - 0.15, 0.35, 0.06, 300, 4000); chime(EXT0 + 0.15, 0.02, notes=(1568.0, 2093.0))
for b in (EXT0 + 0.9, EXT0 + 1.5): thud(b, 0.35, 0.4)                               # muffled bag thuds from inside
for c in np.arange(EXT0 + 0.2, EXT0 + 2.0, 0.42): tok(c, 0.015, 600, -0.1)           # footsteps on stone
pop(LCARD0 + 0.05, 0.07, 0); chime(LCARD0 + 0.1, 0.02, notes=(2093.0, 2637.0))
tok(L['032a'] + wt('032a', '三') + 0.05, 0.07, 300, 0.4)                              # stamp
twinkle(THUMBS0 + 0.15, 0.02, 4); chime(THUMBS0 + 0.2, 0.02, notes=(2637.0, 3136.0))
for i in range(3): blip(UNSURE0 + 0.12 + 0.18 * i, 700, 700, 0.04, 0.025, 0.3)     # ...
plip(UNSURE0 + 0.3, 1500, 0.05, 0.3)
# ---- inside
whoosh(HQ0 - 0.1, 0.3, 0.06, 300, 4000)
for b in (HQ0 + 0.15, HQ0 + 0.6): thud(b, 1.0, -0.3)
n, t = tq(0.25); add(bp(noise(n), 1500, 6000) * np.sin(np.pi * t / 0.25) * 0.02, L['033'] - 0.05, 1, -0.2)   # wrap snap
sniff(L['033'] - 0.15, 0.5)
click(SLIDE1_0 - 0.02, 0.1, -0.3); chime(SLIDE1_0 + 0.05, 0.025, notes=(1568.0, 2093.0, 2637.0))
# v3: Logan's chair rolls back as he stands; the clicker
n, t = tq(0.35); add(bp(noise(n), 300, 2500) * np.sin(np.pi * t / 0.35) * 0.03, RISE0 + 0.05, 1, -0.2)
tok(RISE0 + 0.1, 0.04, 300, -0.2)
# beat 38: dead silence, a cricket, Lei slowly raises his eyes
cricket(LECU0 + 0.05, 0.9)
n, t = tq(1.0); add(onepole(np.sin(2 * np.pi * 49 * t).astype(np.float32), 300) * np.sin(np.pi * t / 1.0) * 0.04, LECU0, 1, 0)
for c in np.arange(SHADY0 + 0.3, BOSS0, 0.5): sniff(c, 0.3, 0.06, 0.4)      # finger rub
bell(SHADY0 + 0.4, 2637.0, 0.015, 0.4, 5)
n, t = tq(shot_end('boss') - BOSS0)
pad = sum(np.sin(2 * np.pi * f * t) * a for f, a in ((73.4, 0.5), (110.0, 0.35), (138.6, 0.25), (164.8, 0.2)))
add(onepole(pad.astype(np.float32), 900) * np.minimum(t / 0.1, 1) * 0.03, BOSS0, 1, 0)
add(hp(noise(n) * (rng.uniform(0, 1, n) < 0.004), 2000) * 0.05, BOSS0, 1, 0.2)
boom(BOSS0, 0.12, 60)
pop(SIYU41_0 + 0.3, 0.06, -0.4); chime(SIYU41_0 + 0.35, 0.015, notes=(2637.0,))
twinkle(L['041a'] + wt('041a', '蛋糕') - 0.1, 0.012, 4)
for i, f in enumerate((1046.5, 1174.7, 1318.5, 1568.0, 1318.5)): add(mallet(f, 0.03), CAKE0 + 0.1 + i * 0.15, 1, 0.3 * (-1) ** i)
whoosh(CAKE0, 0.3, 0.04, 2000, 9000)
pop(SIYU41c_0 + 0.3, 0.06, -0.4)
for tk in (0.25, 0.6, 0.95): tok(WATCH0 + tk, 0.05, 2400, -0.2)                         # tap tap tap on the watch
for c in np.arange(WATCH0, WATCH0 + 2.0, 0.5): click(c, 0.02, 0.3)                      # clock tick
# Lantern: plug click, hologram bloom + hum (stays on to the end), scan sweep
click(DEV0 + 0.02, 0.12, 0.2); plip(DEV0 + 0.06, 2600, 0.04, 0.2)
n, t = tq(0.9); add((np.sin(2 * np.pi * np.cumsum(300 + 900 * (t / 0.9) ** 2) / SR) * np.minimum(t / 0.05, 1) * np.exp(-np.maximum(t - 0.7, 0) * 8) * 0.03).astype(np.float32), DEV0 + 0.55, 1, 0)
hum_on = ramp_(DEV0 + 0.7, DEV0 + 1.0, tt) * (1 - 0.6 * ramp_(SBS0 + 1.4, WOW0 + 0.1, tt) * (1 - ramp_(FINAL0 - 0.2, FINAL0 + 0.3, tt)))
hum = (np.sin(2 * np.pi * 110 * tt) * 0.5 + np.sin(2 * np.pi * 220.7 * tt) * 0.3 + np.sin(2 * np.pi * 331 * tt) * 0.12) * (0.8 + 0.2 * np.sin(2 * np.pi * 4 * tt))
add((hum * hum_on * 0.012).astype(np.float32), 0, 1, 0)
# v3 demo: footsteps of the assistant, the scan sweep, the gold ghost slip (soft, filtered), HUD blips
for c in np.arange(ASST0 + 0.05, ASST0 + SCAN_ON + 0.3, 0.36): tok(c, 0.025, 900, 0.3)
n, t = tq(SCAN_DUR); add((np.sin(2 * np.pi * np.cumsum(2500 - 1800 * t / SCAN_DUR) / SR) * np.sin(np.pi * t / SCAN_DUR) * 0.025).astype(np.float32), ASST0 + SCAN_ON, 1, 0)   # scan sweep
def squeak(t0, g=0.06, pan=0.3, d=0.32):       # shoe squeak on polish: a fast rising whistle with rasp
    n, t = tq(d); f = 1400 + 1700 * (t / d) ** 0.7 + 120 * np.sin(2 * np.pi * 38 * t)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / d) ** 0.5
    x = x + bp(noise(n), 1500, 5000) * 0.25 * np.sin(np.pi * t / d)
    add((x * g).astype(np.float32), t0, 1, pan)
def splash(t0, g=0.18, pan=0.3):
    n, t = tq(0.6); add((bp(noise(n), 400, 4000) * np.exp(-t * 8) * 0.6 + np.sin(2 * np.pi * 160 * t) * np.exp(-t * 25) * 0.3).astype(np.float32) * g, t0, 1, pan)
    for i in range(6): plip(t0 + 0.08 + 0.05 * i + 0.02 * (i % 2), 900 + 180 * i, 0.03, pan)
def ghostfx(x): return onepole(hp(x, 600), 2500) * 0.5
mark = len(FL)
squeak(GHOST0 - 0.05, 0.03, 0.2); whoosh(GSMEAR0 - 0.05, 0.25, 0.04, 800, 4000, 0.3)
plip(GLAND0, 1200, 0.03, 0.3); plip(GLAND0 + 0.1, 1600, 0.025, 0.3)
blip(GLAND0 + 0.15, 1200, 1800, 0.08, 0.04, 0.5); blip(GLAND0 + 0.3, 1800, 2400, 0.06, 0.03, 0.5)
n, t = tq(0.5); add((np.sin(2 * np.pi * 880 * t) * (np.sin(2 * np.pi * 10 * t) > 0) * np.exp(-t * 4) * 0.01).astype(np.float32), GLAND0 + 0.1, 1, 0.3)   # ring lock
# 44b: tension: low pulse under "wait for it"
for i in range(3): add(onepole(np.sin(2 * np.pi * 55 * np.arange(int(0.25 * SR)) / SR).astype(np.float32), 300) * np.exp(-np.arange(int(0.25 * SR)) / SR * 9) * 0.08, FINGER0 + 0.5 * i, 1, 0)
# 45: the real slip: footsteps, SQUEAK, whoosh, SPLASH + tray clatter
for c in (REAL0 + 0.05, REAL0 + 0.05 + COUNT_STEP, REAL0 + 0.05 + 2 * COUNT_STEP): tok(c, 0.03, 900, 0.3)
squeak(SLIP1_0 - 0.08, 0.085, 0.3); whoosh(SLIP1_0 + 0.05, 0.35, 0.09, 600, 6000, 0.3)
splash(SLIP2_0, 0.22, 0.3); hit(SLIP2_0, 0.07, 98.0)
tok(SLIP2_0 + 0.08, 0.06, 320, 0.1); tok(SLIP2_0 + 0.2, 0.04, 380, 0.0); tok(SLIP2_0 + 0.3, 0.025, 420, -0.1)   # tray clatter
blip(SBS0 + 0.05, 900, 1500, 0.09, 0.04, -0.3); blip(SBS0 + 0.25, 1500, 1500, 0.06, 0.03, 0.3); chime(SBS0 + 0.45, 0.02, notes=(2093.0, 2637.0, 3136.0))
# 45b: Lei's anime gasp: sparkle burst + room gasp
gasp_room(WOW0 + 0.02, 0.08); twinkle(WOW0 + 0.05, 0.03, 8); chime(WOW0 + 0.1, 0.03)
# v4 row 45c: 卧槽。 punch-in thump + the card
hit(WOWC0, 0.05, 98.0); pop(WOWC0 + 0.04, 0.07, -0.4); chime(WOWC0 + 0.09, 0.02, notes=(1568.0, 2093.0), pan=-0.4)
# end of scene: hold on Lei, the hum swells, an unresolved "he's interested" motif
motif(FINAL0 + 0.3, (220.0, 277.2, 329.6, 415.3), 0.32, 0.04)
n, t = tq(T_END - FINAL0); add(onepole((np.sin(2 * np.pi * 110 * t) + np.sin(2 * np.pi * 164.8 * t)).astype(np.float32), 500) * np.minimum(t / 1.0, 1) * 0.025, FINAL0, 1, 0)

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

