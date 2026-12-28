# Ep03 scene 4 (Just wrestling) sound design (copied from ep02/scene3/scripts/audio.py): TTS dialogue + procedurally synthesised ambience / foley / anime SFX (numpy + scipy, no samples),
# plus a light score built with ep01/music/synth.py + score.py (numpy only), ducked >= 12 dB under dialogue.
# Writes OUT.wav (full mix, -16 LUFS) and, next to it, <name>.sfx_dialogue.wav (music-free stem, same gain) and <name>.music.wav (ducked music stem).
# SFX palette copied from ep02/scene1/scripts/audio.py (itself from ep01/scene6).   usage: audio.py OUT.wav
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

# ================================================================ ep03 scene 4: new SFX (all synthesised; no vocal sounds are sent to the voice service)
def breath(t0, d=0.6, g=0.05, out=True, pan=0.0, lo=500, hi=2600):
    """one breath of air through an open mouth: band-limited noise; exhale = fast attack, long fall; inhale = slow rise, brighter."""
    n, t = tq(d)
    e = (np.minimum(t / 0.05, 1) * np.exp(-t / (d * 0.38))) if out else (np.sin(np.pi * np.clip(t / d, 0, 1)) ** 1.6)
    y = bp(noise(n), lo if out else lo * 1.5, hi if out else hi * 1.6) * e
    add((y * g).astype(np.float32), t0, 1, pan)
def pant(t0, n_=3, period=1.15, g=0.05, pan=0.0):
    for i in range(n_): breath(t0 + i * period, 0.42, g * 0.8, False, pan); breath(t0 + i * period + 0.48, 0.55, g, True, pan)
def cloth(t0, d=0.3, g=0.05, pan=0.0):
    n, t = tq(d); add(bp(noise(n), 900, 5000) * np.sin(np.pi * t / d) ** 0.8 * (0.6 + 0.4 * np.sin(2 * np.pi * 19 * t)) * g, t0, 1, pan)
def scuff(t0, g=0.06, pan=0.0):
    n, t = tq(0.16); add(bp(noise(n), 1200, 6000) * np.exp(-t * 22) * np.minimum(t / 0.01, 1) * g, t0, 1, pan); step(t0, g * 0.8, pan, 120)
def slowwind(t0, d=3.0, g=0.09):
    """slow-motion air: a long low noise swell that rises in pitch, plus a sub rumble."""
    n, t = tq(d); u = t / d
    y = np.zeros(n, np.float32)
    for lo, hi, w in ((120, 420, 1.0), (300, 900, 0.7), (700, 1900, 0.35)):
        y += bp(noise(n), lo, hi) * w * (u ** (1.2 + lo / 400))
    y *= (0.75 + 0.25 * np.sin(2 * np.pi * 0.7 * t)) * np.clip((d - t) / 0.08, 0, 1)
    add((y * g).astype(np.float32), t0, 1, 0)
    add((np.sin(2 * np.pi * 38 * t) * u ** 2 * np.clip((d - t) / 0.08, 0, 1) * g * 1.4).astype(np.float32), t0, 1, 0)
def crack(t0, g=0.3, pan=0.0):
    """concrete cracking: a sharp dry snap, then a run of small crumbling grains."""
    n, t = tq(0.12); add(np.tanh(hp(noise(n), 900) * np.exp(-t * 60) * 2.5).astype(np.float32) * g, t0, 1, pan)
    n, t = tq(0.9); gr = (rng.uniform(0, 1, n) < 0.012 * np.exp(-t * 3)).astype(np.float32) * rng.uniform(0.3, 1, n).astype(np.float32)
    add(bp(gr * 9, 700, 5000) * g * 0.5, t0 + 0.05, 1, pan)
def bodyslam(t0, g=1.0, pan=0.0):
    boom(t0, 0.5 * g, 55); thud(t0, 2.2 * g, pan); hit(t0 + 0.005, 0.22 * g, 82)
def creak(t0, d=0.9, g=0.05, f0=420, f1=120):
    """a big tree going over: a groaning swept creak."""
    n, t = tq(d); f = f0 * (f1 / f0) ** (t / d)
    y = np.tanh(np.sin(2 * np.pi * np.cumsum(f) / SR) * 3) * (0.5 + 0.5 * np.sin(2 * np.pi * 31 * t * (1 + t))) * np.sin(np.pi * t / d) ** 0.7
    add(onepole(y.astype(np.float32), 1800) * g, t0, 1, 0)
def snore(t0, g=0.12, pan=-0.1, d=1.25):
    """one snore: a rough low rattling inhale (noise gated by a ~27 Hz flutter), a pause, then a soft blown exhale with a little whistle."""
    n, t = tq(d); fl = 27 + 5 * np.sin(2 * np.pi * 0.9 * t)
    gate = np.clip(np.sin(2 * np.pi * np.cumsum(fl) / SR) * 2.2 + 0.2, 0, 1) ** 2
    y = (bp(noise(n), 90, 520) * 1.0 + bp(noise(n), 500, 1400) * 0.25) * gate * np.sin(np.pi * np.clip(t / d, 0, 1)) ** 0.8
    y += np.sin(2 * np.pi * 74 * t) * gate * 0.25 * np.sin(np.pi * t / d)
    add((y * g).astype(np.float32), t0, 1, pan)
    n, t = tq(0.9)
    y = bp(noise(n), 700, 2600) * np.minimum(t / 0.12, 1) * np.exp(-np.maximum(t - 0.12, 0) / 0.3) * 0.35
    y += np.sin(2 * np.pi * (1150 - 250 * t) * t) * np.exp(-((t - 0.25) / 0.16) ** 2) * 0.05
    add((y * g).astype(np.float32), t0 + d + 0.18, 1, pan)
def drip(t0, g=0.02, pan=0.5):
    plip(t0, 1300 + rng.uniform(-150, 150), g, pan)
def fry(t0, d=0.35, g=0.03, f=38):
    """strained throat: a few irregular low glottal clicks (not a word)."""
    n, t = tq(d); ph = np.cumsum(f * (1 + 0.35 * rng.normal(0, 1, n).cumsum() / 4000)) / SR
    pulses = (np.diff(np.floor(ph), prepend=0) > 0).astype(np.float32)
    y = bp(lfilter([1], [1, -0.992], pulses), 180, 1800) * np.sin(np.pi * t / d)
    add((y / max(1e-6, np.abs(y).max()) * g).astype(np.float32), t0, 1, 0.05)

# ---------------------------------------------------------------- dialogue
for lid in L:
    x = load(AU + lid + '.wav')
    if lid == '01':                                   # inner voice: softer, darker, with a short echo (the ep01 scene 5 "thought" treatment)
        x = onepole(x, 3200) * 0.9; e = np.zeros_like(x); k = int(0.11 * SR); e[k:] = x[:-k] * 0.28; x = x + e
    vadd(x, L[lid], 1.0 if lid != '07' else 0.9)
rv = np.zeros_like(voice)                             # the garage: bare concrete, a short slap-back on the spoken lines
for d_, g_ in ((0.07, 0.10), (0.13, 0.06), (0.21, 0.03)):
    k = int(d_ * SR); r_ = np.zeros_like(voice); r_[k:] = voice[:-k] * g_; rv += r_
SPOKEN = np.interp(tt, [L['07'] - 0.1, L['07'], T_END], [0, 1, 1]).astype(np.float32)     # not on the inner voice
voice = voice + onepole(rv, 3000) * SPOKEN

# ================================================================ v2 (Dec 28): fight foley.  Effort sounds are synthesised here; nothing non-verbal goes to the voice service.
def grunt(t0, f0=118, d=0.22, g=0.07, pan=0.0, strain=0.0):
    """a short closed-mouth effort sound: a falling glottal pulse train through two low formants plus a puff of breath (not a word, no vowel glide)."""
    n, t = tq(d); f = f0 * (1.08 - 0.22 * t / d) * (1 + 0.02 * np.sin(2 * np.pi * 31 * t))
    ph = np.cumsum(f) / SR; pulses = (np.diff(np.floor(ph), prepend=0) > 0).astype(np.float32)
    src = lfilter([1], [1, -0.985], pulses) + noise(n) * (0.02 + 0.05 * strain)
    y = bp(src, 380, 760) + 0.45 * bp(src, 950, 1350) + 0.12 * bp(noise(n), 1500, 4200) * np.exp(-t * 14)
    y = y * np.minimum(t / 0.012, 1) * np.exp(-np.maximum(t - d * 0.35, 0) / (d * 0.3))
    add((y / max(1e-6, np.abs(y).max()) * g).astype(np.float32), t0, 1, pan)
def strain(t0, d=1.0, g=0.03, pan=0.0, f=46):
    """held effort through the teeth: a slow irregular creak plus hissed air."""
    fry(t0, d, g, f); n, t = tq(d); add(bp(noise(n), 2200, 6500) * np.sin(np.pi * t / d) ** 0.6 * g * 0.5, t0, 1, pan)
def shoe(t0, g=0.05, pan=0.0, up=True):
    """rubber sole on painted concrete: a short pitched chirp with a gritty edge."""
    n, t = tq(0.13); f = (1500 + 900 * t / 0.13) if up else (2300 - 900 * t / 0.13)
    y = np.tanh(np.sin(2 * np.pi * np.cumsum(f) / SR) * 2.5) * np.sin(np.pi * t / 0.13) ** 0.7 * (0.7 + 0.3 * np.sin(2 * np.pi * 140 * t))
    add((bp(y.astype(np.float32), 900, 5200) * g).astype(np.float32), t0, 1, pan)
def bigstep(t0, g=1.0, pan=0.0): step(t0, 0.16 * g, pan, 80); thud(t0, 0.5 * g, pan); scuff(t0 + 0.04, 0.05 * g, pan)
def grip(t0, g=0.06, pan=0.0): cloth(t0, 0.16, g, pan); tok(t0 + 0.03, g * 0.6, 240, pan)      # a hand clamping on cloth

# ---------------------------------------------------------------- ambience: the garage after the alarm has stopped
room = onepole(noise(N), 90) * 0.045 + bp(noise(N), 200, 900) * 0.0024 + hp(sum(np.sin(2 * np.pi * 100 * k * tt + k) / k for k in (1, 2, 3, 5)).astype(np.float32), 150) * 0.0011
add((room * np.clip(tt / 0.4, 0, 1)).astype(np.float32), 0, 1, 0)
for d_ in (1.9, 5.2, WIDE0 + 1.6, WIDE0 + 3.5): drip(d_, 0.014, 0.5)

# ---------------------------------------------------------------- cue sheet
tok(DISC0 + 0.25, 0.03, 900, 0.0); clink(DISC0 + 0.3, 0.012, 0.0)                                 # the flat disc on the concrete
crunch(PHONE0 + 0.1, 0.5, 0.1); clink(PHONE0 + 0.22, 0.012, 0.2)
cloth(WIPE0 + 0.15, 0.4, 0.04, 0.0); sniff(WIPE0 + 0.75, 1.0, 0.16, 0.0); breath(WIPE0 + 1.2, 0.7, 0.05, True)
cloth(STANCE0 - 0.12, 0.3, 0.05); shoe(STANCE0 + 0.05, 0.035, 0.2); scuff(STANCE0 + 0.4, 0.05, 0.3); breath(STANCE0 + 1.3, 0.6, 0.05, True)
# 2: the wind-up
slowwind(WIND0 + 0.1, PALM0 - WIND0 - 0.1, 0.07); cloth(WIND0 + 0.3, 0.9, 0.04, -0.3); bigstep(WIND0 + 0.5, 0.7, -0.3)
heartbeat(EYES0 + 0.1, 1, 0.16); breath(EYES0 + 0.45, 0.4, 0.05, False)
slowwind(PALM0, DUCK0 - PALM0, 0.13)
# level change + arm drag
whoosh(DUCK0 - 0.2, 0.55, 0.24, 220, 5000, 0.0); whoosh(DUCK0 + 0.0, 0.3, 0.16, 1200, 9000, 0.4)       # the slap goes over his head
shoe(DUCK0 + 0.06, 0.06, -0.2); cloth(DUCK0 + 0.1, 0.25, 0.07, -0.2); grunt(DUCK0 + 0.3, 124, 0.16, 0.05, -0.1)
shoe(DRAG0 - 0.08, 0.06, -0.3, False); grip(DRAG0 + 0.02, 0.09, -0.2); thud(DRAG0 + 0.05, 0.7, -0.2); whoosh(DRAG0 + 0.05, 0.3, 0.1, 400, 4000, -0.3)
grunt(DRAG0 + 0.3, 120, 0.22, 0.07, -0.2, 0.3); bigstep(DRAG0 + 0.55, 0.8, 0.2); scuff(DRAG0 + 1.0, 0.07, -0.3); shoe(DRAG0 + 1.25, 0.05, -0.3)
hit(DEYES0, 0.14, 150)                                                                                # his eyes
# climbing on
whoosh(CLIMB0 - 0.12, 0.3, 0.14, 300, 4000, 0.0); cloth(CLIMB0, 0.4, 0.1); thud(CLIMB0 + 0.08, 0.9, 0.0); grunt(CLIMB0 + 0.15, 82, 0.3, 0.08, 0.15, 0.2)
shoe(CLIMB0 + 0.45, 0.05, 0.2); cloth(CLIMB0 + 0.6, 0.4, 0.07, -0.1); bigstep(CLIMB0 + 0.8, 0.8, 0.2)
# 4: back take, hooks, grip fight
thud(BACK0, 0.9, 0.0); grip(BACK0 + 0.03, 0.1, 0.0); pop(CARDB, 0.06, -0.4)
breath(BACK0 + 0.5, 0.35, 0.07, False, 0.2); breath(BACK0 + 0.95, 0.4, 0.07, True, 0.2); bigstep(BACK0 + 1.2, 0.7, -0.2)
cloth(HOOK0 - 0.05, 0.3, 0.1, -0.2); thud(HOOK0 + 0.05, 0.5, -0.3); thud(HOOK0 + 0.3, 0.5, 0.3); cloth(HOOK0 + 0.3, 0.25, 0.08, 0.3)      # two heels dig in
grip(GRIP0, 0.12, 0.0); grunt(GRIP0 + 0.1, 80, 0.3, 0.09, 0.1, 0.5); cloth(GRIP0 + 0.5, 0.3, 0.09); grip(GRIP0 + 0.55, 0.12, 0.0); grunt(GRIP0 + 0.62, 122, 0.2, 0.06, -0.1, 0.6)
for i, st_ in enumerate((STAG0, STAG0 + 0.45, STAG0 + 0.85)): bigstep(st_, 0.8 + 0.1 * i, 0.3 - 0.3 * i)
grunt(STAG0 + 0.2, 78, 0.35, 0.09, 0.1, 0.6); cloth(STAG0 + 0.3, 0.7, 0.07); breath(STAG0 + 0.7, 0.3, 0.07, False, -0.1); shoe(STAG0 + 1.05, 0.05, 0.2)
# the run
for i, st_ in enumerate((FEET0 + 0.02, FEET0 + 0.24, FEET0 + 0.46, RUN0 + 0.02, RUN0 + 0.3, RUN0 + 0.55, RUN0 + 0.78)):
    bigstep(st_, 0.8 + 0.09 * i, 0.5 - 0.15 * i); crunch(st_ + 0.03, 0.3, 0.3 - 0.1 * i)
breath(RUN0 + 0.25, 0.35, 0.08, False, -0.2)                                                           # Logan sees it coming
whoosh(SLAM0 - 0.3, 0.32, 0.2, 200, 3000, -0.3)
# 5: the pillar
bodyslam(SLAM0, 1.0, -0.2); crack(SLAM0 + 0.03, 0.4, -0.3); boom(SLAM0 + 0.02, 0.3, 48); crack(SLAM0 + 0.35, 0.16, -0.4)
for i in range(8): crunch(SLAM0 + 0.45 + i * 0.12 + rng.uniform(0, 0.05), 0.7 - 0.06 * i, -0.4 + 0.1 * rng.uniform(-1, 1))
breath(SLAM0 + 0.16, 0.5, 0.13, True, -0.2, 400, 2200)                                                 # the air goes out of him
strain(GRIT0 + 0.05, 1.0, 0.035, 0.0); breath(GRIT0 + 0.15, 0.3, 0.07, False); breath(GRIT0 + 0.6, 0.45, 0.08, True)
# 6: hand fight -> slide -> lock
for i, st_ in enumerate((FIGHT0, FIGHT0 + 0.6, FIGHT0 + 1.15)): grip(st_, 0.11, 0.2 - 0.2 * i); cloth(st_ + 0.1, 0.3, 0.07)
grunt(FIGHT0 + 0.25, 80, 0.3, 0.08, 0.1, 0.5); grunt(FIGHT0 + 0.85, 124, 0.2, 0.06, -0.1, 0.6); bigstep(FIGHT0 + 1.4, 0.6, 0.2)
cloth(SLIDE0 - 0.05, 0.45, 0.1, -0.1); whoosh(SLIDE0, 0.25, 0.1, 800, 6000, -0.2); grunt(SLIDE0 + 0.2, 76, 0.4, 0.08, 0.1, 0.8); cloth(SLIDE0 + 0.7, 0.5, 0.08)
thud(LOCK0, 0.8, 0.0); grip(LOCK0 + 0.02, 0.13, 0.0); hit(LOCK0 + 0.01, 0.16, 96); pop(CARDR, 0.06, -0.4)
strain(LOCK0 + 0.3, 1.1, 0.03, 0.0); bigstep(LOCK0 + 0.7, 0.6, -0.2); bigstep(LOCK0 + 1.2, 0.6, 0.3)
heartbeat(RNC0 + 0.05, 2, 0.13); cloth(RNC0 + 0.3, 0.8, 0.06); strain(RNC0 + 0.5, 1.2, 0.03, 0.0); shoe(RNC0 + 1.1, 0.04, 0.3)
heartbeat(RNCS0 + 0.1, 2, 0.15); strain(RNCS0 + 0.2, 1.1, 0.03, -0.1); bigstep(RNCS0 + 0.9, 0.5, 0.2)
# 7: near-silence: his pulse, slowing
heartbeat(L['07'] - 0.35, 1, 0.13); heartbeat(L['07'] + 1.55, 1, 0.12); heartbeat(L['07'] + 2.6, 1, 0.11)       # between his syllables, never on them
fry(L['07'] + 0.38, 0.5, 0.03); fry(L['07'] + 2.45, 0.7, 0.035, 30)
cloth(HANDS0 + 0.2, 0.6, 0.035)
pop(CNT0, 0.05, 0.4)
ding(CNT1 + 0.06, 0.06); chime(CNT1 + 0.1, 0.025, notes=(1568.0, 2093.0, 2637.0), pan=0.4)           # 8: 真的听懂: 1
# the squeeze
heartbeat(SQZ0 + 0.0, 1, 0.14); heartbeat(SQZ0 + 0.9, 1, 0.12); heartbeat(SQZ2 + 0.7, 1, 0.09); heartbeat(EYER0 + 0.55, 1, 0.06)
strain(SQZ0 + 0.1, 1.0, 0.03); cloth(SQZ0 + 0.3, 0.9, 0.05); strain(SQZ2 + 0.1, 0.9, 0.03)
breath(EYER0 + 0.1, 0.7, 0.05, True, 0.1, 300, 1500)                                                   # the last of his air
thud(KNEES0 + 0.02, 1.0, -0.1); thud(KNEES0 + 0.14, 0.9, 0.1); scuff(KNEES0 + 0.1, 0.06)             # 9: knees on the concrete
creak(DOWN0 - 0.95, 0.9, 0.05)
whoosh(DOWN0 - 0.3, 0.3, 0.14, 150, 2500, 0.0)
bodyslam(DOWN0, 0.9, 0.0); crack(DOWN0 + 0.05, 0.1, 0.2)
for i in range(4): crunch(DOWN0 + 0.45 + i * 0.16, 0.4, rng.uniform(-0.4, 0.4))
pant(DOWN0 + 0.9, 2, 1.0, 0.08, 0.25)                                                                 # Logan on his back, chest heaving
SNORES = [WIDE0 + 0.7, WIDE0 + 0.7 + 2.6]
for s_ in SNORES: snore(s_, 0.13, -0.1)
breath(WIDE0 + 0.25, 0.5, 0.03, True, 0.2)
# ---------------------------------------------------------------- premix: limit FX vs speech
def rms_win(x, w=0.4):
    k = int(w * SR); c = np.cumsum(np.concatenate([[0], x.astype(np.float64) ** 2]))
    return np.sqrt(np.maximum((c[k:] - c[:-k]) / k, 1e-12))
v_peak = np.abs(voice).max(); vr = rms_win(voice); v_rms = np.percentile(vr[vr > 1e-3], 95)
fx = np.stack([FL, FR], 1)
f_rms = rms_win(fx.mean(1)).max()
lim = v_rms * 10 ** (3 / 20)
if f_rms > lim: fx *= lim / f_rms
ceil = v_peak * 10 ** (2 / 20)
fx = np.tanh(fx / ceil) * ceil
NT = int(T_END * SR)
edge = np.clip(np.minimum(tt / 0.05, (T_END - tt) / 0.03), 0, 1)[:, None]     # hard cut at the end: 30 ms, no fade-out
dry = ((fx + voice[:, None]) * edge)[:NT]
dry = dry / np.abs(dry).max() * 0.5
vo = (voice * edge[:, 0])[:NT]

# ---------------------------------------------------------------- music (ep01/music synth + score)
sys.path.insert(0, '/Users/loganbishop/Documents/Personal/lantern-series/ep01/music')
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
# v2: fight music from the first exchange.  Percussion-led (taiko, kick, snare, low strings ostinato), built in three waves, written to the cut:
#   0 .. WIND0      a low drone and a slow drum under the inner voice (tension, not silence)
#   WIND0 .. DUCK0  the drum speeds up into the slap
#   DUCK0 .. SLAM0  full drive; brass stabs on the drag, the back take and the stagger; everything stops dead on the pillar
#   GRIT0 .. LOCK0  half-time, climbing (the hand fight)
#   LOCK0 .. FACE0  full drive again, a tone higher
#   FACE0 .. CNT1   near-silence: one low held note fading out; nothing at all under 认输？这次我听懂了
#   CNT1  ..        release: the series theme, soft, as 真的听懂: 1 lands; music box over the sleeping giant
BPM = 152.0; BT = 60 / BPM
def drive(dur, root='D2', level=1.0, lift=0, half=False, cres=False, hits=()):
    B = SY.Buf(dur, 1.5); r = SY.P(root) + lift; nb = int(dur / BT) + 1
    for i in range(nb * 4):                                            # sixteenths
        t = i * BT / 4
        if t > dur - 0.02: break
        u = t / dur; g = (0.45 + 0.55 * u) if cres else 1.0; b16 = i % 16
        if half:
            if b16 in (0, 6, 8, 14): B.add(SY.taiko(58.0, 1.2, 0.5), t, 0.7 * g, -0.15)
            if b16 % 2 == 0: B.add(SY.hat(), t, 0.10 * g, 0.3)
            if b16 in (0, 8): B.add(SC.bassn(r, BT * 1.6, 900.0), t, 0.5 * g)
            if b16 == 12: B.add(SY.rim(), t, 0.3 * g, -0.3)
        else:
            if b16 in (0, 3, 6, 8, 11, 14): B.add(SY.taiko(62.0, 0.9, 0.6), t, (0.8 if b16 in (0, 8) else 0.5) * g, -0.15)
            if b16 in (0, 6, 8): B.add(SY.kick(), t, 0.7 * g)
            if b16 in (4, 12): B.add(SY.snare(), t, 0.45 * g, 0.05)
            if b16 in (10, 13, 15): B.add(SY.taiko(96.0, 0.5, 0.7), t, 0.35 * g, 0.35)                 # a higher drum answering
            B.add(SY.hat(), t, (0.16 if b16 % 2 == 0 else 0.08) * g, 0.3)
            if b16 % 2 == 0: B.add(SC.bassn(r + (12 if b16 in (6, 14) else 0), BT * 0.42, 1500.0), t, 0.42 * g)
            if b16 in (0, 6): 
                for m_ in (r + 24, r + 31): B.add(SY.tone(SY.hz(m_), BT * 0.5, 'saw', fc0=1800.0, a=0.01, d=0.12, s=0.4, r=0.05, det=10.0, voices=2), t, 0.07 * g, -0.3)
    if cres:                                                            # a rising string line under the build
        n = int(dur * SR); t = np.arange(n) / SR; f = SY.hz(r + 24) * 2 ** (t / dur * 5 / 12); ph = 2 * np.pi * np.cumsum(f) / SR
        B.add(((np.sin(ph) + 0.5 * np.sin(2 * ph) + 0.3 * np.sin(3 * ph)) * (t / dur) ** 1.3 * (0.75 + 0.25 * np.sin(2 * np.pi * BPM / 60 * 2 * t)) * np.clip((dur - t) / 0.02, 0, 1)).astype(np.float32), 0, 0.16)
    for th in hits:
        if 0 <= th < dur:
            B.add(SY.taiko(50.0, 1.6, 0.8), th, 1.1); B.add(SY.crash(1.0), th, 0.14)
            for m_ in (r + 12, r + 19, r + 24): B.add(SC.brass(m_, 0.32), th, 0.2, 0.1)
    return SY.reverb(B.x * level, 0.9, 0.12)
def slowdrum(dur):
    B = SY.Buf(dur, 2.0); n = int(dur * SR); t = np.arange(n) / SR; u = t / dur
    low = SY.tone(SY.hz('D2'), dur, 'saw', fc0=240.0, a=0.8, d=1.0, s=1.0, r=0.3, det=18.0, voices=3)[:n] * 0.5 + SY.tone(SY.hz('A2'), dur, 'saw', fc0=280.0, a=1.2, d=1.0, s=1.0, r=0.3, det=14.0, voices=3)[:n] * 0.22
    B.add((low * (0.5 + 0.5 * u) * np.clip(t / 1.0, 0, 1)).astype(np.float32), 0, 1.0)
    tt_ = 0.6
    while tt_ < dur - 0.2:
        g = 0.35 + 0.65 * tt_ / dur; B.add(SY.taiko(52.0, 1.4, 0.3), tt_, 0.55 * g); B.add(SY.taiko(52.0, 1.4, 0.3), tt_ + 0.24, 0.3 * g); tt_ += 1.58
    return SY.reverb(B.x, 2.2, 0.28)
def accel(dur):
    B = SY.Buf(dur, 1.0); t_ = 0.0; k = 0
    while t_ < dur - 0.03:
        u = t_ / dur; B.add(SY.taiko(58.0 + 10 * u, 1.0, 0.5), t_, 0.4 + 0.6 * u, -0.1 if k % 2 == 0 else 0.2)
        if u > 0.5: B.add(SY.snare(22.0, 0.3, 0.2), t_ + 0.05, 0.25 * u)
        t_ += 0.62 - 0.5 * u; k += 1
    B.add(SY.riser(round(dur, 3), 1200.0, 2.2), 0, 0.3)
    low = SY.tone(SY.hz('D2'), dur, 'saw', fc0=300.0, a=0.3, d=1.0, s=1.0, r=0.1, det=18.0, voices=3)[:int(dur * SR)] * 0.5
    B.add(low.astype(np.float32), 0, 0.9)
    return SY.reverb(B.x, 0.9, 0.14)
place(slowdrum(WIND0), 0.0, WIND0, D_LVL - 10.0, fade_in=0.8, end='cut')
place(accel(DUCK0 - WIND0), WIND0, DUCK0 - WIND0, D_LVL - 6.0, fade_in=0.05, end='cut')
place(drive(SLAM0 - DUCK0, 'D2', hits=(0.0, DRAG0 - DUCK0, BACK0 - DUCK0, STAG0 - DUCK0)), DUCK0, SLAM0 - DUCK0, D_LVL - 2.5, fade_in=0.01, end='cut')
place(drive(LOCK0 - GRIT0 - 0.1, 'D2', half=True, cres=True), GRIT0 + 0.1, LOCK0 - GRIT0 - 0.1, D_LVL - 6.0, fade_in=0.15, end='cut')
place(drive(FACE0 - LOCK0, 'D2', lift=2, hits=(0.0, RNC0 - LOCK0, RNCS0 - LOCK0)), LOCK0, FACE0 - LOCK0, D_LVL - 2.0, fade_in=0.01, end='cut')
_n = int((LCL0 - FACE0) * SR); _t = np.arange(_n) / SR                                              # one low note, dying away
_h = (SY.tone(SY.hz('D2'), LCL0 - FACE0, 'saw', fc0=220.0, a=0.05, d=1.0, s=1.0, r=0.2, det=16.0, voices=3)[:_n] * np.exp(-_t / 1.6)).astype(np.float32)
place(np.stack([_h, _h], 1), FACE0, LCL0 - FACE0, D_LVL - 20.0, fade_in=0.05, end='cut')
# nothing from LCL0 to CNT1.  Release: the series theme, soft, on the counter; it stops when the giant lands.
M0 = CNT1 - 0.05
place(SC.st_theme(DOWN0 - 0.2 - M0, {'variant': 'soft'}, {}), M0, DOWN0 - 0.2 - M0, D_LVL - 9.0, fade_in=0.35, end='cut')
M1 = WIDE0 - 0.6
place(SC.st_theme(T_END - M1, {'variant': 'musicbox'}, {}), M1, T_END - M1, D_LVL - 11.0, fade_in=0.3, end='cut')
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
def soft(x):   # look-ahead peak limiter (ep03 scene 4: a quiet scene with a few big hits needs ~11 dB of make-up gain; a tanh clip overshot in true peak)
    from scipy.ndimage import maximum_filter1d, uniform_filter1d
    c = 10 ** (-3.0 / 20); k = int(0.004 * SR) | 1
    a = np.abs(x).max(1) if x.ndim == 2 else np.abs(x)
    env = maximum_filter1d(a, 2 * k + 1)                       # peak over +-4 ms
    g = np.minimum(1.0, c / np.maximum(env, 1e-9))
    g = uniform_filter1d(maximum_filter1d(-g, int(0.03 * SR)) * -1, k)   # hold the reduction 30 ms, smooth 4 ms
    y = x * (g[:, None] if x.ndim == 2 else g)
    return np.clip(y, -c * 1.02, c * 1.02)
for _ in range(3):   # the limiter takes a little loudness off: correct the gain until the limited mix measures -16 LUFS
    wr(tmp, soft(mix * gain))
    st = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', tmp, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    li = float(st[st.rfind('I:') + 2:].split('LUFS')[0])
    if abs(li + 16.0) < 0.15: break
    gain *= 10 ** ((-16.0 - li) / 20)
wr(out, soft(mix * gain)); wr(base + '.sfx_dialogue.wav', soft(dry * gain)); wr(base + '.music.wav', music * gain)
wr(base + '.music_unducked.wav', raw_music * gain)
st = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', out, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
s_ = st[st.rfind('Summary:'):]
os.remove(tmp)
print('audio', out, round(T_END, 2), 's; pre-gain peak', round(20 * math.log10(pk), 1), 'dBFS')
print(' '.join(x.strip() for x in s_.splitlines() if 'I:' in x or 'Peak:' in x or 'LRA:' in x))
print('dialogue+SFX minus music, dB, per line:', rep, ' min', min(r[1] for r in rep))
sec = []
for nm, a_, b_ in (('open', 0.5, WIND0), ('windup', WIND0, DUCK0), ('drive1', DUCK0, SLAM0), ('pillar', SLAM0, GRIT0), ('handfight', GRIT0, LOCK0), ('drive2', LOCK0, FACE0), ('face', FACE0, LCL0), ('line8', LCL0, CNT1), ('squeeze', CNT1, KNEES0), ('fall', KNEES0, WIDE0), ('wide', WIDE0, T_END)):
    ka, kb = int(a_ * SR), int(b_ * SR); sec.append((nm, round(lvl(music[ka:kb] * gain), 1), round(lvl(dry[ka:kb] * gain), 1)))
print('section levels dB (music, dialogue+SFX):', sec)
json.dump({'sections_music_vs_dry_db': sec, 'lufs_target': -16, 'gain_db': round(20 * math.log10(gain), 2), 'margin_db_per_line': rep, 'summary': s_}, open(base + '.report.json', 'w'), ensure_ascii=False, indent=1)
