# Ep03 scene 3 (大山) sound design (copied from ep02/scene3/scripts/audio.py): TTS dialogue + procedurally synthesised ambience / foley / anime SFX (numpy + scipy, no samples),
# plus a light score built with ep01/music/synth.py + score.py (numpy only), ducked >= 12 dB under dialogue.
# Writes OUT.wav (full mix, -16 LUFS) and, next to it, <name>.sfx_dialogue.wav (music-free stem, same gain) and <name>.music.wav (ducked music stem).
# SFX palette copied from ep02/scene1/scripts/audio.py (itself from ep01/scene6).   usage: audio.py OUT.wav
import sys, os, subprocess, wave, math, json
import numpy as np
from scipy.signal import lfilter
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
_cp = REF + 'cast.json'
CASTX = json.load(open(_cp)) if os.path.exists(_cp) else {}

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


# ================================================================ ep02 scene 1: new SFX
def bird(t0, g=0.02, pan=0.0, kind=0):
    """a small songbird phrase: 2-5 short downward/upward sine chirps with fast vibrato."""
    k = int(rng.integers(2, 6)); t_ = t0
    for i in range(k):
        d = rng.uniform(0.05, 0.11); n, t = tq(d)
        f0 = rng.uniform(3200, 5200) if kind == 0 else rng.uniform(2300, 3300)
        f = f0 * (1 + rng.uniform(-0.25, 0.3) * t / d) * (1 + 0.03 * np.sin(2 * np.pi * rng.uniform(28, 45) * t))
        y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / d) ** 1.5
        add(y.astype(np.float32) * g * rng.uniform(0.6, 1.0), t_, 1, pan)
        t_ += d + rng.uniform(0.02, 0.07)
def knock(t0, g=0.3, pan=0.5):
    """knuckles on a hollow wooden door."""
    n, t = tq(0.22)
    y = (np.sin(2 * np.pi * 210 * t) * np.exp(-t * 38) + 0.6 * np.sin(2 * np.pi * 420 * t + 0.4) * np.exp(-t * 55) + 0.35 * np.sin(2 * np.pi * 96 * t) * np.exp(-t * 22))
    y = y + bp(noise(n), 900, 4000) * np.exp(-t * 160) * 0.7
    add(np.tanh(y * 1.5).astype(np.float32) * g, t0, 1, pan)
def keytick(t0, g=0.02, pan=-0.1):
    n, t = tq(0.03); add((hp(noise(n), 2500) * np.exp(-t * 260) * 0.7 + np.sin(2 * np.pi * 1400 * t) * np.exp(-t * 220) * 0.3).astype(np.float32) * g, t0, 1, pan)
def rustle(t0, d=0.35, g=0.04, pan=0.3):
    n, t = tq(d); e = (rng.uniform(0, 1, n) < 0.08).astype(np.float32)
    add(hp(onepole(noise(n) * e * 6, 9000), 3000) * np.sin(np.pi * t / d) * g, t0, 1, pan)
def latch(t0, g=0.1, pan=0.5):
    click(t0, g, pan); click(t0 + 0.07, g * 0.6, pan)
    n, t = tq(0.45); f = 300 + 500 * t / 0.45
    add((np.sin(2 * np.pi * np.cumsum(f) / SR) * (0.5 + 0.5 * np.sin(2 * np.pi * 23 * t)) * np.sin(np.pi * t / 0.45) * 0.012).astype(np.float32), t0 + 0.1, 1, pan)   # hinge creak
def paper_rip(t0, d=0.42, g=0.3):
    """one decisive paper tear: a bright zipper of noise grains rising in pitch, then a snap."""
    n, t = tq(d); u = t / d
    grains = (rng.uniform(0, 1, n) < (0.25 + 0.5 * u)).astype(np.float32) * rng.uniform(0.3, 1, n).astype(np.float32)
    y = hp(noise(n) * grains, 1800) * (0.4 + 0.6 * u) * np.minimum(t / 0.01, 1) * np.clip((d - t) / 0.03, 0, 1)
    y = y + bp(noise(n), 500, 2500) * 0.25 * np.sin(np.pi * u)
    add(np.tanh(y * 1.3).astype(np.float32) * g, t0, 1, 0.1)
    n, t = tq(0.08); add(hp(noise(n), 2500) * np.exp(-t * 70) * g * 0.9, t0 + d - 0.02, 1, 0.2)
def ding(t0, g=0.09):
    bell(t0, 2093.0, g, 0.0, 3.0); bell(t0, 3136.0, g * 0.5, 0.1, 4.0); bell(t0 + 0.015, 4186.0, g * 0.25, -0.1, 5.0)
def coin(t0, g=0.03, pan=0.3):
    bell(t0, 2637.0, g, pan, 9.0); bell(t0 + 0.06, 3520.0, g * 0.9, pan, 9.0)
def rec_beep(t0, g=0.035):
    blip(t0, 1320, 1320, 0.07, g, 0.2); blip(t0 + 0.11, 1760, 1760, 0.09, g, 0.2)

def alarm_beep(t0, g=0.05, pan=-0.3):
    """cheap digital alarm clock: four quick 2 kHz square-ish beeps."""
    for i in range(4):
        n, t = tq(0.06); y = np.tanh(np.sin(2 * np.pi * 2050 * t) * 3) * np.minimum(t / 0.003, 1) * np.clip((0.06 - t) / 0.006, 0, 1)
        add(onepole(y.astype(np.float32), 5000) * g, t0 + i * 0.105, 1, pan)
def ringtone(t0, g=0.05):
    """a generic made-up marimba ringtone phrase (not a real one) + the phone's buzz."""
    for i, f in enumerate((1318.5, 1568.0, 1318.5, 1046.5, 1174.7)):
        n, t = tq(0.3); y = (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * f * 4 * t) * np.exp(-t * 30)) * np.exp(-t * 14)
        add(y.astype(np.float32) * g, t0 + i * 0.11, 1, 0.1)
    n, t = tq(0.5); add((np.tanh(np.sin(2 * np.pi * 155 * t) * 4) * 0.5 * np.minimum(t / 0.01, 1) * np.clip((0.5 - t) / 0.02, 0, 1)).astype(np.float32) * onepole(np.ones(n, np.float32), 400) * g * 0.5, t0, 1, 0.1)
def scan_beep(t0, g=0.06): blip(t0, 1900, 1900, 0.09, g, 0.1)
def bike_bell(t0, g=0.02, pan=0.5):
    bell(t0, 2794.0, g, pan, 7.0); bell(t0 + 0.13, 2794.0, g * 0.8, pan, 7.0)
def scooter(t0, d=2.4, g=0.012, pan0=-0.7, pan1=0.7):
    n, t = tq(d); f = 92 * (1 + 0.12 * np.sin(np.pi * t / d)); y = np.tanh(np.sin(2 * np.pi * np.cumsum(f) / SR) * 2.5) * np.sin(np.pi * t / d) ** 2
    y = onepole(y.astype(np.float32), 700) * g; p = np.linspace(pan0, pan1, n)
    k0 = int(t0 * SR); m = min(n, N - k0); FL[k0:k0 + m] += (y * np.sqrt((1 - p) / 2))[:m]; FR[k0:k0 + m] += (y * np.sqrt((1 + p) / 2))[:m]
def plop(t0, g=0.2, pan=0.0):
    n, t = tq(0.18); add((np.sin(2 * np.pi * (140 - 200 * t) * t) * np.exp(-t * 30) + bp(noise(n), 300, 1800) * np.exp(-t * 60) * 0.5).astype(np.float32) * g, t0, 1, pan)

# ================================================================ ep02 scene 3: new SFX
def load_deep(p, k=0.94):     # Rex: same treatment as ep01 scene 6 (pitched down 6%, tempo kept)
    return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-af', f'asetrate={int(SR * k)},aresample={SR},atempo={1 / k:.5f}',
                                         '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).copy()
def speaker_eq(x):            # 丝雨 on the phone's loudspeaker: band-limited 350-3300 Hz, a small-speaker resonance, light saturation; kept intelligible
    y = bp(bp(x, 350, 3300), 300, 3600)
    y = y + 0.35 * bp(y, 1500, 2300)
    y = np.tanh(y * 2.4) / 2.4
    return (y / max(1e-6, np.abs(y).max()) * np.abs(x).max() * 0.92).astype(np.float32)
def squeak(t0, g=0.05, pan=-0.2, up=True):
    """a small metal folding chair complaining: two short swept squeals + a creak."""
    for i, (d, f0, f1) in enumerate(((0.16, 900, 1350), (0.22, 1250, 820)) if up else ((0.2, 1300, 850), (0.14, 800, 1150))):
        n, t = tq(d); f = f0 + (f1 - f0) * (t / d) ** 0.7
        y = np.sin(2 * np.pi * np.cumsum(f) / SR) * (1 + 0.4 * np.sin(2 * np.pi * 37 * t)) + 0.3 * np.sin(2 * np.pi * np.cumsum(f * 2.02) / SR)
        add((y * np.sin(np.pi * t / d) ** 1.5).astype(np.float32) * g, t0 + i * 0.2, 1, pan)
    n, t = tq(0.3); add(bp(noise(n) * (rng.uniform(0, 1, n) < 0.02) * 8, 200, 1200) * np.sin(np.pi * t / 0.3) * g * 0.6, t0 + 0.05, 1, pan)
def jingle(t0, g=0.03, n_=9, pan=0.2, d=0.6):
    for i in range(n_): clink(t0 + rng.uniform(0, d), g * rng.uniform(0.4, 1.0), pan + rng.uniform(-0.15, 0.15))
def paper_slide(t0, d=0.5, g=0.05, pan=0.0):
    n, t = tq(d); add(bp(noise(n), 1800, 7000) * np.sin(np.pi * t / d) ** 0.7 * (0.7 + 0.3 * np.sin(2 * np.pi * 31 * t)) * g, t0, 1, pan)
def scan_sweep(t0, d=1.0, g=0.035):
    n, t = tq(d); f = 500 * 2 ** (2.2 * t / d)
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * (0.6 + 0.4 * np.sin(2 * np.pi * 18 * t)) * np.sin(np.pi * t / d)
    add(y.astype(np.float32) * g, t0, 1, 0)
    for i in range(6): blip(t0 + 0.12 + i * 0.14, 1500 + 120 * i, 1500 + 120 * i, 0.04, g * 0.7, -0.3 + 0.12 * i)
def tube_tink(t0, g=0.03, pan=0.1):
    n, t = tq(0.05); add((hp(noise(n), 3500) * np.exp(-t * 160) + np.sin(2 * np.pi * 5200 * t) * np.exp(-t * 120) * 0.3).astype(np.float32) * g, t0, 1, pan)
def glass_tap(t0, g=0.06, pan=-0.1):
    tok(t0, g, 520, pan); bell(t0, 1760.0, g * 0.25, pan, 14.0)

# ================================================================ ep03 scene 3: new SFX
def big_slap(t0, g=0.7):
    """an open-palm slap from a slap-league champion: a dry whip crack + a meaty low thump + a short room slap-back."""
    n, t = tq(0.5)
    crack = hp(noise(n), 1800) * np.exp(-t * 85) * 1.2 + bp(noise(n), 700, 5000) * np.exp(-t * 32) * 0.8
    body = np.sin(2 * np.pi * (150 * t - 110 * t * t)) * np.exp(-t * 13) * 0.9
    y = np.tanh((crack + body) * 2.2)
    add(y.astype(np.float32) * g, t0, 1, 0)
    for dt, gg, pan in ((0.085, 0.28, -0.5), (0.15, 0.17, 0.5), (0.24, 0.09, -0.2)):         # concrete garage slap-back
        add(onepole(y.astype(np.float32), 2600) * g * gg, t0 + dt, 1, pan)
def glass_break(t0, g=0.3, d=1.3, pan=0.0):
    """a windscreen going: one crack, then a spray of small high pings thinning out."""
    n, t = tq(0.12); add(hp(noise(n), 2500) * np.exp(-t * 60) * g, t0, 1, pan)
    k = int(d * 70)
    for i in range(k):
        tt_ = t0 + 0.02 + d * rng.uniform(0, 1) ** 2.2
        f = rng.uniform(3200, 9000); n, t = tq(0.12)
        y = np.sin(2 * np.pi * f * t + rng.uniform(0, 6)) * np.exp(-t * rng.uniform(40, 90))
        add(y.astype(np.float32) * g * 0.09 * rng.uniform(0.3, 1.0), tt_, 1, pan + rng.uniform(-0.5, 0.5))
def metal_thud(t0, g=0.3, pan=0.0):
    """a body landing on a car bonnet: hollow sheet-metal boom."""
    n, t = tq(0.7)
    y = sum(np.sin(2 * np.pi * f * t + i) * np.exp(-t * dcy) * a_ for i, (f, dcy, a_) in enumerate(((78, 9, 1.0), (131, 12, 0.6), (212, 16, 0.4), (347, 22, 0.25))))
    y = y + onepole(noise(n), 700) * np.exp(-t * 28) * 0.7
    add(np.tanh(y * 1.5).astype(np.float32) * g, t0, 1, pan)
def temple_bell(t0, g=0.5):
    """a deep bronze temple bell: low fundamental with slow beating partials, long decay."""
    n, t = tq(5.0)
    y = np.zeros(n)
    for f, a_, dcy in ((82.0, 1.0, 0.75), (82.7, 0.7, 0.8), (164.6, 0.55, 1.0), (196.5, 0.3, 1.3), (247.0, 0.35, 1.5), (331.0, 0.2, 2.2), (415.0, 0.12, 3.0), (553.0, 0.07, 4.0)):
        y += a_ * np.sin(2 * np.pi * f * t + rng.uniform(0, 6)) * np.exp(-t * dcy)
    y *= np.minimum(t / 0.004, 1)
    strike = onepole(noise(n), 500) * np.exp(-t * 35) * 0.9                                    # the wooden beam hitting it
    add((y * 0.5 + strike).astype(np.float32) * g, t0, 1, 0)
def cap_crunch(t0, g=0.3, pan=0.1):
    """a tiny metal puck folding like a bottle cap: three quick creaks of thin metal + a snap."""
    for dt, f0 in ((0.0, 2600), (0.05, 1900), (0.11, 3300)):
        n, t = tq(0.07); y = np.sin(2 * np.pi * (f0 * t - f0 * 3 * t * t)) * np.exp(-t * 50) * 0.5 + hp(noise(n) * (rng.uniform(0, 1, n) < 0.3), 3000) * np.exp(-t * 45)
        add(y.astype(np.float32) * g, t0 + dt, 1, pan)
    n, t = tq(0.06); add(hp(noise(n), 1500) * np.exp(-t * 90) * g * 1.3, t0 + 0.16, 1, pan)
def power_down(t0, d=0.9, g=0.05):
    """the Lantern dying: a falling tone that stutters and drops out."""
    n, t = tq(d); f = 1300 * 2 ** (-3.2 * (t / d) ** 0.8)
    gate = ((np.sin(2 * np.pi * (9 + 22 * t / d) * t) > -0.2) | (t < 0.12)).astype(np.float32)
    y = (np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.3 * np.sin(4 * np.pi * np.cumsum(f) / SR)) * gate * (1 - t / d) ** 0.7
    add(y.astype(np.float32) * g, t0, 1, 0.1)
def zap(t0, g=0.05, pan=0.1):
    n, t = tq(0.05); add((hp(noise(n), 3000) * (rng.uniform(0, 1, n) < 0.4) * np.exp(-t * 50)).astype(np.float32) * g, t0, 1, pan)
def screen_crack(t0, g=0.3):
    """a phone screen under a heel: one flat crunch of glass and plastic."""
    n, t = tq(0.16); y = hp(noise(n) * (rng.uniform(0, 1, n) < 0.5), 1200) * np.exp(-t * 38) + np.sin(2 * np.pi * (240 * t - 500 * t * t)) * np.exp(-t * 30) * 0.5
    add(np.tanh(y * 2).astype(np.float32) * g, t0, 1, 0)
def chalk_puff(t0, g=0.05, pan=0.0):
    n, t = tq(0.3); add(bp(noise(n), 1500, 7000) * env(n, 0.005, 0.07) * g, t0, 1, pan)
def tweet(t0, g=0.02, pan=0.0):
    """dizzy birds: a short looping chirp."""
    for i in range(3):
        n, t = tq(0.07); f = 2600 + 900 * np.sin(np.pi * t / 0.07)
        add((np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / 0.07)).astype(np.float32) * g, t0 + i * 0.1, 1, pan)

# ---------------------------------------------------------------- dialogue
# 丝雨 is heard clean when the picture is at her desk, and through the phone's loudspeaker for the one line heard in the garage (20b, cut off by the heel).
DS_K = (CASTX.get('dashan') or {}).get('pitch_k')          # optional pitch-down for 大山 from the shared cast file
for lid in L:
    p = AU + lid + '.wav'
    if lid == '20b':
        x = speaker_eq(load(p)); k = int((CRACK2 - L[lid]) * SR); x = x[:k].copy(); x[-48:] *= np.linspace(1, 0, 48)     # hard stop on the crack
        vadd(x, L[lid], 1.15)
    elif J[lid]['speaker'] == '大山': vadd(load_deep(p, DS_K) if DS_K else load(p), L[lid], 1.1)
    else: vadd(load(p), L[lid], 1.0)

# ---------------------------------------------------------------- ambience (hard-cut with the picture)
def win(a, b, f=0.03): return ramp_(a - f, a + f, tt) * (1 - ramp_(b - f, b + f, tt))
DESK = [('side', 'siyu03'), ('siyu07', None), ('siyu10', 'siyu11'), ('chair', None)]           # shots at her desk: (first shot, last shot)
DESK_W = np.zeros(N, np.float32)
for a_, b_ in DESK: DESK_W += win(shot_start(a_), shot_end(b_ or a_)).astype(np.float32)
LIVE = win(-1, CRACK2, 0.004).astype(np.float32)                                              # everything in the garage stops dead when the phone goes
HUSH = (1 - win(KICK0 - 0.05, FLAT0, 0.05)).astype(np.float32)                                 # the kick: the bell, then nothing, until the cut to Logan on his back
GAR_W = (1 - DESK_W) * LIVE
garage = onepole(noise(N), 90) * 0.02 + bp(noise(N), 200, 900) * 0.0016 + hp(sum(np.sin(2 * np.pi * 100 * k * tt + k) / k for k in (1, 2, 3, 5)).astype(np.float32), 150) * 0.0016
add((garage * GAR_W * (0.25 + 0.75 * HUSH)).astype(np.float32), 0, 1, 0)
desk = onepole(noise(N), 140) * 0.008 + bp(noise(N), 300, 1500) * 0.001
add((desk * DESK_W * LIVE).astype(np.float32), 0, 1, 0)
# the car alarm (from scene 2): one long two-tone beep on every hazard flash.  Full in the garage, thin through her laptop at the desk, gone in the hush.
al = np.zeros(N, np.float32)
k_ = 0
while k_ * HZ_PER < CRACK2:
    t0_ = k_ * HZ_PER; n, t = tq(HZ_ON)
    y = (np.tanh(np.sin(2 * np.pi * 1180 * t) * 2.5) * 0.6 + np.tanh(np.sin(2 * np.pi * 1570 * t) * 2.5) * 0.4) * np.minimum(t / 0.004, 1) * np.clip((HZ_ON - t) / 0.01, 0, 1)
    i0 = int(t0_ * SR); m_ = min(n, N - i0); al[i0:i0 + m_] += y[:m_].astype(np.float32); k_ += 1
al = onepole(al, 4500)
al_far = (al + 0.35 * np.roll(al, int(0.07 * SR)) + 0.2 * np.roll(al, int(0.16 * SR)))        # across the garage, with slap-back
add((al_far * 0.02 * GAR_W * HUSH).astype(np.float32), 0, 1, 0.45)
add((speaker_eq(al) * 0.006 * DESK_W * LIVE).astype(np.float32), 0, 1, 0.1)
# ---------------------------------------------------------------- cue sheet
whoosh(SLAP1_0, CRACK1 - SLAP1_0 + 0.04, 0.2, 300, 5000, 0.0); big_slap(CRACK1, 0.8)                           # 1: the slap
metal_thud(CAR0 + 0.02, 0.4, -0.1); glass_break(CAR0 + 0.04, 0.3, 1.5, -0.1)                                   # 2: he lands on car C
for i in range(4): clink(CAR0 + 1.7 + i * 0.33 + rng.uniform(0, 0.1), 0.012, -0.2)                             # last bits of glass
blip(SIDE0 + 0.05, 700, 500, 0.1, 0.03, 0.2)
pop(CARD_LX, 0.08, 0.3)
rustle(TOUCH0 + 0.1, 0.3, 0.03, -0.1)
boing(FAT0 + 0.12, 0.03, -0.2, 220); pop(CARD_EG, 0.08, 0.3)
step(SCAN0 + 0.05, 0.12, 0.0, 90); step(SCAN0 + 0.5, 0.12, 0.0, 90)                                            # 6: he steps in
scan_sweep(SCAN0 + 0.2, 0.8, 0.035); pop(HUD1, 0.08, 0.3); blip(HUD1 + 0.06, 1200, 1700, 0.09, 0.05, 0.3)
for i in range(3): blip(HUD1 + 0.9 + i * 0.5, 1900, 1900, 0.05, 0.03, 0.3)                                    # countdown ticks
whoosh(THUMBS0 - 0.05, 0.2, 0.05, 500, 6000, 0.0); boing(THUMBS0 + 0.1, 0.03, 0.1, 260)
pop(CARD_ZY, 0.08, -0.3); buzz(L['08'] + speech_end('08') + 0.08, 0.03, 0.22)
whoosh(SLAP2_0, CRACK2A - SLAP2_0 + 0.04, 0.2, 300, 5000, 0.0); big_slap(CRACK2A, 0.8)                         # 9: the second slap
thud(SIT0 + 0.02, 0.9, 0.0)                                                                                    # he sits down hard
for i in range(4): tweet(SIT0 + 0.35 + i * 0.5, 0.016, -0.4 + 0.27 * i)                                        # stars
pop(CARD_DAN, 0.08, 0.3); ding(CARD_DAN + 0.05, 0.03)
tok(CHAIR0 + 0.05, 0.1, 300, 0.0)                                                                              # feet on the chair
whoosh(KICK0 + 0.02, DONG - KICK0, 0.14, 400, 6000, 0.0); temple_bell(DONG, 0.55)                              # 14: the kick, and the bell
cricket(DONG + 2.1, 1.0, 0.006)
pop(CARD_TDG, 0.08, 0.3)
thud(FLAT0 + 0.05, 0.5, 0.0)                                                                                   # his leg drops
step(PUCK0 + 0.05, 0.12, 0.2, 90); step(PUCK0 + 0.55, 0.12, 0.3, 90)                                           # 17: 大山 walks over to the bonnet
hum_n = int((CRUNCH - PUCK0) * SR); th_ = np.arange(hum_n) / SR                                               # the hologram's hum, until the crunch
add((np.sin(2 * np.pi * 660 * th_) * (0.6 + 0.4 * np.sin(2 * np.pi * 5 * th_)) * 0.006 * np.minimum(th_ / 0.2, 1)).astype(np.float32), PUCK0, 1, 0.2)
rustle(PINCH0 + 0.1, 0.4, 0.02, 0.2)
cap_crunch(CRUNCH, 0.35, 0.1); hit(CRUNCH + 0.02, 0.1, 90)
for i in range(7): zap(CRUNCH + 0.12 + i * 0.13 + rng.uniform(0, 0.05), 0.05 * (1 - i / 9), 0.2)               # the hologram stutters
power_down(CRUNCH + 0.25, 1.0, 0.05); blip(GOLD_OUT - 0.1, 500, 180, 0.2, 0.04, -0.3)                           # ...and the HUD goes out
pop(CARD_HL, 0.07, 0.3); buzz(CARD_HL + 0.3, 0.02, 0.2)
step(HEEL0 + 0.08, 0.12, 0.0, 90)                                                                            # a guilty step back
whoosh(HEEL0, 0.25, 0.05, 300, 3000, 0.0)
screen_crack(CRACK2 - 0.012, 0.4)                                                                              # 20: the phone.  then nothing at all.

# ---------------------------------------------------------------- premix: limit FX vs speech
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
NT = int(T_END * SR)
edge = np.clip(np.minimum(tt / 0.05, (T_END - tt) / 0.03), 0, 1)[:, None]     # hard cut at the end: 30 ms, no fade-out
dry = ((fx + voice[:, None]) * edge)[:NT]
dry = dry / np.abs(dry).max() * 0.5
vo = (voice * edge[:, 0])[:NT]

# ---------------------------------------------------------------- music (ep01/music synth + score)
sys.path.insert(0, E1 + 'music')
import score as SC
import synth as SY
def lvl(x): return SY.level_db(x)
music = np.zeros((NT, 2), np.float32)
def place(x, t0, dur, level, fade_in=0.4, end='cut', tail=0.0):
    x = SY.shelf(SY.filt(x, 40.0, 16000.0), 70.0, -7.0, 1.0)
    nd = int(dur * SR); g = 10 ** ((level - lvl(x[:nd])) / 20); g = min(g, 0.6 / max(1e-6, float(np.abs(x).max()))); x = x * g
    t = np.arange(len(x)) / SR
    if end == 'tape': x = SY.tapestop(x, dur - 0.45, 0.45); x[nd:] = 0
    elif end == 'ring': x = x * np.clip((dur + tail - t) / max(tail, 0.05), 0, 1)[:, None] ** 2
    else: x = x * np.clip((dur - t) / 0.025, 0, 1)[:, None]
    x = x * np.clip(t / max(fade_in, 0.005), 0, 1)[:, None]
    k0 = int(t0 * SR); n = min(len(x), NT - k0); music[k0:k0 + n] += x[:n]
D_LVL = lvl(dry)                                           # reference: the dry mix sits at D_LVL; cue levels are relative to it
# No score under the two slaps, the kick, or anything after the puck is crushed: the car alarm is the scene's bed.
# 1) rows 3-8: a nervous pulse from her first shout to the second slap (cut dead on the whoosh)
place(SC.st_tension(SLAP2_0 - SIDE0, {'bpm': 104, 'build': 0.7, 'root': 'D2'}, {}), SIDE0, SLAP2_0 - SIDE0, D_LVL - 12.0, fade_in=0.5, end='cut')
# 2) rows 10-13: the noodle argument: a sneaking comic pulse, cut dead by the kick
place(SC.st_sneak(KICK0 - SIYU10_0, {'bpm': 112}, {}), SIYU10_0, KICK0 - SIYU10_0, D_LVL - 12.0, fade_in=0.2, end='cut')
# 3) row 16: two falling notes after "Of course you did."
place(SC.st_fall(1.4, {}, {}), L['16'] + speech_end('16') + 0.15, 1.3, D_LVL - 10.0, fade_in=0.005, end='ring', tail=0.3)
# 4) rows 17-18: a low drone swelling under the hand and the puck, cut on the crunch
place(SC.st_drone(CRUNCH - PUCK0, {'root': 'D1', 'build': 0.8}, {}), PUCK0, CRUNCH - PUCK0, D_LVL - 11.0, fade_in=1.0, end='cut')
music = SY.shelf(music, 2500.0, -3.0, 1.0)
raw_music = music.copy()
# ducking: 10 dB under every spoken line (0.25 s in, 0.45 s out), then a hard guarantee of >= 13 dB under the dialogue+SFX stem in each line
LINES = [(L[k] - 0.05, L[k] + speech_end(k) + 0.1) for k in L]
tN = np.arange(NT) / SR; mask = np.zeros(NT, np.float32)
for a, b in LINES: mask = np.maximum(mask, np.interp(tN, [a - 0.25, a, b, b + 0.45], [0, 1, 1, 0]).astype(np.float32))
music = music * (10 ** (-10 * mask / 20))[:, None]
MARGIN = 13.0; rep = []
for _ in range(2):
    for a, b in LINES:
        ka, kb = max(0, int(a * SR)), min(NT, int(b * SR))
        d = lvl(dry[ka:kb]); m = lvl(music[ka:kb])
        if m > d - MARGIN + 0.05:
            music *= (10 ** ((d - MARGIN - m) * np.interp(tN, [a - 0.3, a - 0.05, b + 0.1, b + 0.5], [0, 1, 1, 0]) / 20))[:, None].astype(np.float32)
for kname, (a, b) in zip(L, LINES):
    ka, kb = max(0, int(a * SR)), min(NT, int(b * SR)); rep.append((kname, round(lvl(dry[ka:kb]) - lvl(music[ka:kb]), 1)))
music *= np.clip((NT - np.arange(NT)) / (0.03 * SR), 0, 1)[:, None].astype(np.float32)
mix = dry + music

# ---------------------------------------------------------------- normalise to -16 LUFS (same linear gain applied to the stems)
out = sys.argv[1]; base = out[:-4]
def wr(p, x):
    with wave.open(p, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())
tmp = base + '.premix.wav'; wr(tmp, mix)
st = subprocess.run(['ffmpeg', '-hide_banner', '-i', tmp, '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
js = json.loads(st[st.rindex('{'):st.rindex('}') + 1])
gain = 10 ** ((-16.0 - float(js['input_i'])) / 20)
pk = np.abs(mix).max() * gain; ceil_ = 10 ** (-3.6 / 20)
def soft(x):   # transparent below -4 dBFS, tanh knee above, never over -1.6 dBFS
    th = 10 ** (-5 / 20); a = np.abs(x); y = np.where(a <= th, a, th + (ceil_ - th) * np.tanh((a - th) / (ceil_ - th)))
    return np.sign(x) * y
def soft_tp(x):   # the slaps are broadband bursts: limit at 4x oversampling so the peaks BETWEEN samples stay under the ceiling too
    from scipy.signal import resample_poly
    y = soft(x)
    for _ in range(3):
        y = resample_poly(soft(resample_poly(y, 4, 1, axis=0)), 1, 4, axis=0)
    return y[:len(x)]
wr(out, soft_tp(mix * gain)); wr(base + '.sfx_dialogue.wav', soft_tp(dry * gain)); wr(base + '.music.wav', music * gain)
wr(base + '.music_unducked.wav', raw_music * gain)
os.remove(tmp)
st = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', out, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
s_ = st[st.rfind('Summary:'):]
print('audio', out, round(T_END, 2), 's; pre-gain peak', round(20 * math.log10(pk), 1), 'dBFS')
print(' '.join(x.strip() for x in s_.splitlines() if 'I:' in x or 'Peak:' in x or 'LRA:' in x))
print('dialogue+SFX minus music, dB, per line:', rep, ' min', min(r[1] for r in rep))
json.dump({'lufs_target': -16, 'gain_db': round(20 * math.log10(gain), 2), 'margin_db_per_line': rep, 'summary': s_}, open(base + '.report.json', 'w'), ensure_ascii=False, indent=1)
