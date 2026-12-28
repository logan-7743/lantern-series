# Ep03 scene 2 (Rounds one and two) sound design (pipeline copied from ep02/scene3/scripts/audio.py): TTS dialogue + procedurally synthesised ambience / foley / anime SFX (numpy + scipy, no samples),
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

# ================================================================ ep03 scene 2: new SFX
def holo_hum(t0, d=2.4, g=0.03):
    """the hologram blooming: a shimmering chord that swells, with a slow tremolo and a rising glassy sweep."""
    n, t = tq(d); e = np.minimum(t / 0.5, 1) * np.clip((d - t) / 0.4, 0, 1)
    y = sum(np.sin(2 * np.pi * f * t + i) * (1 + 0.3 * np.sin(2 * np.pi * (5 + i) * t)) for i, f in enumerate((220.0, 330.0, 440.0, 660.0, 880.0))) / 5
    f = 900 * 2 ** (1.6 * t / d); y = y + 0.25 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / d)
    add((y * e).astype(np.float32) * g, t0, 1, 0)
def clang(t0, g=0.3, f0=520.0, dcy=5.0, pan=0.0):
    """struck steel: inharmonic partials ringing + a hard transient."""
    n, t = tq(1.6)
    y = sum(a * np.sin(2 * np.pi * f0 * r * t + rng.uniform(0, 6)) * np.exp(-t * dcy * (1 + 0.5 * i)) for i, (r, a) in enumerate(((1, 1), (2.41, .7), (3.89, .5), (5.3, .35), (7.1, .2))))
    y = y + hp(noise(n), 2500) * np.exp(-t * 60) * 1.2
    add(np.tanh(y * 1.3).astype(np.float32) * g, t0, 1, pan)
def body_thud(t0, g=0.4, pan=0.0):
    n, t = tq(0.6)
    y = np.sin(2 * np.pi * (80 * t - 45 * t * t)) * np.exp(-t * 10) + onepole(noise(n), 400) * np.exp(-t * 22) * 0.7
    add(np.tanh(y * 1.6).astype(np.float32) * g, t0, 1, pan)
def glass_crash(t0, g=0.3, pan=-0.2):
    n, t = tq(0.9)
    add((hp(noise(n), 3000) * np.exp(-t * 9) * 0.7).astype(np.float32) * g, t0, 1, pan)
    for k in range(26): clink(t0 + abs(rng.normal(0, 0.22)), g * 0.25 * rng.uniform(0.3, 1.0), pan + rng.uniform(-0.3, 0.3))
def pipe_roll(t0, g=0.06, pan=-0.3):
    tt_ = t0; gap = 0.16
    for k in range(9):
        clang(tt_, g * (0.9 ** k), 900.0 + 60 * (k % 3), 22.0, pan + 0.04 * k); tt_ += gap; gap *= 0.86
def car_alarm(t0, t1, g=0.05):
    """哔——哔——哔——: one beep per hazard blink (on for BLINK s, off for BLINK s), each beep a harsh two-tone warble.  Returns the mono signal."""
    y = np.zeros(N, np.float32); k = 0
    while t0 + k * 2 * BLINK < t1:
        a = t0 + k * 2 * BLINK; n, t = tq(min(BLINK, t1 - a))
        if n < 200: break
        f = np.where((t * 9).astype(int) % 2 == 0, 1050.0, 1320.0)
        b = np.tanh(np.sin(2 * np.pi * np.cumsum(f) / SR) * 3) * np.minimum(t / 0.008, 1) * np.clip((n / SR - t) / 0.012, 0, 1)
        i0 = int(a * SR); m = min(n, N - i0); y[i0:i0 + m] += b[:m].astype(np.float32); k += 1
    return bp(y, 600, 4500) * g
def scribble(t0, d=0.5, g=0.03, pan=0.2):
    n, t = tq(d); add(bp(noise(n), 2500, 8000) * (0.5 + 0.5 * np.sin(2 * np.pi * 11 * t)) ** 2 * np.sin(np.pi * t / d) * g, t0, 1, pan)
def drip(t0, g=0.03, pan=0.4): plip(t0, 1300, g, pan); plip(t0 + 0.05, 1900, g * 0.4, pan)
def inner(x):
    """inner voice: a little duller, with two short soft echoes."""
    y = onepole(x, 5000) ; out = np.zeros(len(y) + int(0.4 * SR), np.float32); out[:len(y)] += y
    for dt, gg in ((0.09, 0.28), (0.19, 0.14)): k = int(dt * SR); out[k:k + len(y)] += onepole(y, 2500) * gg
    return out
# ---------------------------------------------------------------- dialogue (丝雨 dry at her own desk; through the phone speaker when the picture is in the garage)
for lid in L:
    p = AU + lid + '.wav'
    if lid == '16b': vadd(speaker_eq(load(p)), L[lid], 1.15)
    elif lid == '12': vadd(inner(load(p)), L[lid], 1.0)
    elif lid == '18': vadd(load(p), L[lid], 1.15)
    else: vadd(load(p), L[lid], 1.0)

# ---------------------------------------------------------------- ambience (hard-cut with the picture)
def win(a, b, f=0.03): return ramp_(a - f, a + f, tt) * (1 - ramp_(b - f, b + f, tt))
DESK_W = win(BACK0, CHARGE0) + win(SHOUT0, PHONE0) + win(COUNT0, SHADOW0)
GAR_W = np.clip(1 - DESK_W, 0, 1) * (1 - win(HIT0, KNEE0)) * (1 - win(FARM0, SLAM0))
buzzz = sum(np.sin(2 * np.pi * 100 * k * tt + k) / k for k in (1, 2, 3, 5, 7)).astype(np.float32)
gar = hp(buzzz, 150) * 0.003 + onepole(noise(N), 90) * 0.03 + bp(noise(N), 200, 900) * 0.0012        # tubes + a big hollow concrete room
add((gar * GAR_W).astype(np.float32), 0, 1, 0)
for dt in (1.6, 4.9, 17.2, 20.4, 23.0, 29.9, 33.3, 43.9, 46.0): drip(dt, 0.02, 0.5)
room = onepole(noise(N), 110) * 0.010 + bp(noise(N), 300, 1500) * 0.0012 + np.sin(2 * np.pi * 50 * tt) * 0.001
add((room * DESK_W).astype(np.float32), 0, 1, 0)
spk = bp(noise(N), 500, 3000) * 0.001 * GAR_W                                                           # the open speakerphone line
add(spk.astype(np.float32), 0, 1, 0.1)
# the car alarm: from the slam to the cut; heard small through her laptop in her shot
al = car_alarm(ALARM0, T_END + 0.5, 0.05)
al_g = al * (1 - win(COUNT0, SHADOW0)) + speaker_eq(al) * 0.35 * win(COUNT0, SHADOW0)
add(al_g.astype(np.float32), 0, 1, -0.35)
# ---------------------------------------------------------------- cue sheet
tok(SETUP0 + 0.25, 0.08, 380, -0.1)                                                               # the puck set down on the hood
holo_hum(BLOOM - 0.1, 2.3, 0.03); chime(BLOOM, 0.022, notes=(1568.0, 2093.0, 2637.0), pan=0.0)
scan_sweep(SWEEP, 0.95, 0.035)
for i in range(4): blip(SWEEP + 0.25 + i * 0.2, 1500 + 140 * i, 1500 + 140 * i, 0.05, 0.04, -0.5 + 0.33 * i)
pop(HUD4, 0.08, 0.3); blip(HUD4 + 0.06, 1200, 1700, 0.09, 0.05, 0.3)
pop(CARDK, 0.07, -0.3)
boing(L['02b'] - 0.25, 0.03, 0.0, 240)                                                             # the head tilts
click(TAPREC, 0.1, 0.2); rec_beep(TAPREC + 0.04, 0.04)
for i in range(9): step(CHARGE0 + 0.15 + i * 0.3, 0.09 + 0.012 * i, -0.3 + 0.07 * i, 95); body_thud(CHARGE0 + 0.15 + i * 0.3, 0.05 + 0.008 * i, -0.3 + 0.07 * i)
pop(HUDP, 0.08, -0.3); blip(HUDP + 0.06, 1200, 1700, 0.09, 0.05, -0.3)
clang(DOWN0, 0.3, 430.0, 6.0, 0.0); body_thud(DOWN0 + 0.02, 0.55); boom(DOWN0 + 0.02, 0.2, 55)      # 哐！
boing(DOWN0 + 0.5, 0.04, -0.2, 160); cricket(DOWN0 + 1.1, 0.9, 0.008)
whoosh(SCALE0 - 0.05, 0.2, 0.05, 500, 6000, 0.0)
for i in range(10): blip(SCALE0 + 0.05 + i * (SETTLE - SCALE0) / 10, 900 + 90 * (i % 4), 900 + 90 * (i % 4), 0.04, 0.035, 0.1)
ding(SETTLE + 0.02, 0.06); blip(SETTLE, 1760, 1760, 0.12, 0.05, 0.1)
for dt in (0.1, 0.9, 1.7, 2.6): scribble(NOTE0 + dt, 0.5, 0.03, 0.2)
for i, dt in enumerate((0.05, 0.6)): step(STEP0 + dt, 0.09, 0.1, 120)
pop(CARDG, 0.07, -0.3); hit(STEP0 + 0.62, 0.1, 110)
pop(CARDF, 0.08, -0.3); buzz(CARDF + 0.08, 0.025, 0.2)
scan_sweep(SCAN0 + 0.05, 0.8, 0.035); pop(HUDN, 0.08, 0.3); blip(HUDN + 0.06, 700, 420, 0.2, 0.05, 0.3)
for i in range(5): blip(SCAN0 + 1.2 + i * 0.36, 1900, 1900, 0.05, 0.03, 0.2)                        # warning ticks
hit(L['09'] + wt('09', '上面') - 0.02, 0.1, 140)
pop(CARDS, 0.08, -0.3); buzz(L['10'] + speech_end('10') + 0.05, 0.04, 0.24)                         # wrong word
whoosh(SWING0 - 0.05, 0.42, 0.16, 300, 5000, 0.0)
clang(HIT0, 0.42, 610.0, 4.0, 0.0); body_thud(HIT0 + 0.01, 0.6); boom(HIT0, 0.3, 60)                # 当！
body_thud(KNEE0 + 0.12, 0.3, -0.1)                                                                 # the knee hits the concrete
gloom(SHUT0 + 0.1, 0.14)
heartbeat(SHUT0 + 0.25, 2, 0.09)
scan_sweep(GHOST2_0, 0.5, 0.03); blip(GHOST2_0 + 0.5, 1900, 1900, 0.05, 0.035, 0.2); blip(GHOST2_0 + 0.8, 1900, 1900, 0.05, 0.035, 0.2)
whoosh(DL0 - 0.18, 0.4, 0.14, 300, 5000, 0.0); body_thud(DL0 + 0.05, 0.4, 0.1)                      # 呼—— under the swing, shoulder into the hips
whoosh(DL0 + 0.75, 0.7, 0.1, 200, 3000, 0.0, up=True)                                               # the lift
chime(FARM0, 0.02, notes=(1568.0, 2349.3), step=0.05)
boom(SLAM0, 0.7, 58); body_thud(SLAM0 + 0.01, 0.7); clang(SLAM0 + 0.02, 0.2, 260.0, 7.0, -0.2); glass_crash(SLAM0 + 0.04, 0.3, -0.2)   # 轰！
pipe_roll(HOOD0 + 0.25, 0.07, -0.2)
twinkle(HOOD0 + 2.25, 0.02, 4)                                                                     # the puck, untouched
rustle(STAND0 + 0.15, 0.4, 0.03, 0.0)
pop(L['16'] + wt('16', '一个') - 0.03, 0.06, 0.2); pop(L['16'] + wt('16', '两个') - 0.03, 0.06, 0.2)
gloom(SHADOW0 + 0.35, 0.2); boom(SHADOW0 + 0.4, 0.12, 44)
for i, dt in enumerate((0.15, 0.95)): step(SHADOW0 + 0.5 + dt, 0.16, 0.3, 70); body_thud(SHADOW0 + 0.5 + dt, 0.22, 0.3)   # very heavy steps
step(BIG0 + 0.1, 0.16, 0.2, 70); body_thud(BIG0 + 0.1, 0.25, 0.2)
slap(CLAP, 0.32); puff(CLAP + 0.02, 0.1, 0.1); puff(CLAP + 0.12, 0.06, -0.1)                        # chalk
pop(HUDS, 0.08, -0.3); blip(HUDS + 0.06, 700, 420, 0.2, 0.05, -0.3)
for i in range(6): blip(HUDS + 0.5 + i * 0.09, 800 + 220 * i, 800 + 220 * i, 0.05, 0.03, -0.3)      # the meter runs up and pins
buzz(HUDS + 1.1, 0.03, 0.3)
boom(LOW0 + 0.02, 0.2, 46)
pop(CARDL, 0.07, 0.3)
heartbeat(T_END - 1.25, 1, 0.1)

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
# 1) the garage: a low uneasy drone while the Lantern wakes up and counts them
place(SC.st_drone(BACK0 - 0.3, {'root': 'D1', 'build': 0.7}, {}), 0.3, BACK0 - 0.3, D_LVL - 11.0, fade_in=1.2, end='cut')
# 2) her desk: a light comic pulse under the vlog
place(SC.st_sneak(CHARGE0 - BACK0, {'bpm': 108}, {}), BACK0, CHARGE0 - BACK0, D_LVL - 13.0, fade_in=0.15, end='cut')
# 3) round one: three seconds of fight music, cut dead by the clang
place(SC.st_fight(DOWN0 - CHARGE0, {'bpm': 168}, {}), CHARGE0, DOWN0 - CHARGE0, D_LVL - 8.0, fade_in=0.03, end='cut')
# 4) A Gun: tension from his first step to the pipe landing (cut dead on the hit)
place(SC.st_tension(HIT0 - STEP0, {'bpm': 100, 'build': 0.9, 'root': 'D2'}, {'hits': [SCAN0 - STEP0, SWING0 - STEP0 - 0.02]}), STEP0, HIT0 - STEP0, D_LVL - 10.0, fade_in=0.3, end='cut')
# 5) the second swing: a riser into the shot, fight music through the entry, cut by the cornfield
B = SY.Buf(GHOST2_0 + 1.3 - GHOST2_0, 0.5); B.add(SY.riser(DL0 - GHOST2_0, 1200.0, 2.2), 0.0, 0.5)
place(B.x, GHOST2_0, DL0 - GHOST2_0, D_LVL - 10.0, fade_in=0.05, end='cut')
place(SC.st_fight(FARM0 - DL0, {'bpm': 176}, {}), DL0, FARM0 - DL0, D_LVL - 7.0, fade_in=0.02, end='cut')
# 6) Iowa Harvest: the banjo sting from Ep 1, over the alarm
place(SC.st_banjo(2.6, {}, {}), HOOD0 + 0.55, 2.6, D_LVL - 8.0, fade_in=0.005, end='ring', tail=0.3)
# 7) her count: the vlog pulse again, cut when she stops
place(SC.st_sneak(SHADOW0 - COUNT0, {'bpm': 116}, {}), COUNT0, SHADOW0 - COUNT0, D_LVL - 13.0, fade_in=0.1, end='cut')
# 8) Da Shan: slow heavy tension to the hard cut, a big hit on the clap and on "my turn"
place(SC.st_tension(T_END - SHADOW0, {'bpm': 72, 'build': 1.0, 'root': 'C2'}, {'hits': [CLAP - SHADOW0, LOW0 - SHADOW0]}), SHADOW0 + 0.3, T_END - SHADOW0 - 0.3, D_LVL - 8.0, fade_in=0.8, end='cut')
B = SY.Buf(T_END - BIG0 + 0.2, 1.0)
for t_ in (CLAP - BIG0, LOW0 - BIG0 + 0.05): B.add(SY.taiko(46.0, 1.6, 0.4), t_, 0.9)
place(B.x, BIG0, T_END - BIG0, D_LVL - 6.0, fade_in=0.005, end='cut')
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
wr(out, soft(mix * gain)); wr(base + '.sfx_dialogue.wav', soft(dry * gain)); wr(base + '.music.wav', music * gain)
wr(base + '.music_unducked.wav', raw_music * gain)
os.remove(tmp)
st = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', out, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
s_ = st[st.rfind('Summary:'):]
print('audio', out, round(T_END, 2), 's; pre-gain peak', round(20 * math.log10(pk), 1), 'dBFS')
print(' '.join(x.strip() for x in s_.splitlines() if 'I:' in x or 'Peak:' in x or 'LRA:' in x))
print('dialogue+SFX minus music, dB, per line:', rep, ' min', min(r[1] for r in rep))
json.dump({'lufs_target': -16, 'gain_db': round(20 * math.log10(gain), 2), 'margin_db_per_line': rep, 'summary': s_}, open(base + '.report.json', 'w'), ensure_ascii=False, indent=1)
