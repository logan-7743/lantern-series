# Pure-numpy synthesis toolkit for the ep01 score: band-limited additive oscillators with a per-harmonic
# "filter", plucks, FM e-piano, bells, drums, FFT filters, convolution reverb, tape effects.
# No samples, no soundfonts, no scipy.  Everything is deterministic (fixed seeds).
import math
import numpy as np

SR = 48000
_NOTE = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}
_cache = {}


def P(name):
    """'F#4' / 'Bb2' -> midi number (C4 = 60)."""
    if isinstance(name, (int, float)): return name
    n = _NOTE[name[0]]; i = 1
    while i < len(name) and name[i] in '#b':
        n += 1 if name[i] == '#' else -1; i += 1
    return n + 12 * (int(name[i:]) + 1)


def hz(m): return 440.0 * 2 ** ((P(m) - 69) / 12)


CH = {'': [0, 4, 7], 'm': [0, 3, 7], 'maj7': [0, 4, 7, 11], 'm7': [0, 3, 7, 10], '7': [0, 4, 7, 10], 'm9': [0, 3, 7, 10, 14],
      '9': [0, 4, 7, 10, 14], 'sus4': [0, 5, 7], 'add9': [0, 4, 7, 14], 'maj9': [0, 4, 7, 11, 14], '6': [0, 4, 7, 9], 'dim': [0, 3, 6]}


def chord(root, q=''):
    r = P(root)
    return [r + i for i in CH[q]]


def cached(fn):
    def w(*a, **k):
        key = (fn.__name__, a, tuple(sorted(k.items())))
        if key not in _cache: _cache[key] = fn(*a, **k)
        return _cache[key]
    return w


def adsr(n, a, d, s, r):
    t = np.arange(n) / SR; hold = n / SR - r
    e = np.where(t < a, t / max(a, 1e-4), s + (1 - s) * np.exp(-(t - a) / max(d, 1e-4)))
    return (e * np.clip((n / SR - t) / max(r, 1e-4), 0, 1)).astype(np.float32) if hold > 0 else (e * np.clip(1 - t / (n / SR), 0, 1)).astype(np.float32)


@cached
def tone(f, dur, wave='saw', fc0=2000.0, fc1=None, fdec=0.2, res=0.0, a=0.005, d=0.2, s=0.7, r=0.06, det=0.0, voices=1,
         vib=0.0, vibr=5.5, vibdel=0.15, kmax=40, seed=0):
    """Band-limited additive oscillator.  Each harmonic k is scaled by a 12 dB/oct low-pass response at cutoff fc(t)
    (fc0 decaying to fc1 with time constant fdec), which gives a subtractive-synth sound with zero aliasing."""
    n = int((dur + r) * SR); t = np.arange(n) / SR
    rng = np.random.default_rng(int(f * 7) + seed)
    fc = fc0 if fc1 is None else fc1 + (fc0 - fc1) * np.exp(-t / fdec)
    fcmax = max(fc0, fc1 or 0)
    out = np.zeros(n)
    for v in range(voices):
        fv = f * 2 ** (det * (v - (voices - 1) / 2) / 1200)
        ph = 2 * np.pi * fv * t
        if vib: ph = ph + (vib * fv / vibr) * np.sin(2 * np.pi * vibr * t) * np.clip((t - vibdel) / 0.25, 0, 1)
        K = max(1, min(kmax, int(0.42 * SR / fv), int(math.ceil(6 * fcmax / fv))))
        p0 = rng.uniform(0, 2 * np.pi) if voices > 1 else 0.0
        for k in range(1, K + 1):
            if wave in ('square', 'tri') and k % 2 == 0: continue
            b = 1 / k if wave in ('saw', 'square') else (1 / k ** 2 if wave == 'tri' else (1.0 if k == 1 else 0.0))
            if b == 0: continue
            x = k * fv / fc
            H = 1 / np.sqrt(1 + x ** 4)
            if res: H = H + res * np.exp(-((x - 1) / 0.25) ** 2)
            out += b * H * np.sin(k * ph + k * p0)
    return (out / voices * adsr(n, a, d, s, r)).astype(np.float32)


@cached
def pluck(f, dur=1.0, bright=1.0, damp=3.0, body=0.0):
    """Plucked string (banjo / pizzicato / guitar-ish): harmonics with frequency-dependent decay + slight inharmonicity."""
    n = int(dur * SR); t = np.arange(n) / SR; out = np.zeros(n)
    K = max(1, min(32, int(0.42 * SR / f)))
    for k in range(1, K + 1):
        fk = k * f * math.sqrt(1 + 0.00012 * k * k)
        if fk > 0.45 * SR: break
        out += (1 / k) * math.exp(-0.12 * (k - 1) / bright) * np.sin(2 * np.pi * fk * t) * np.exp(-t * damp * (1 + 0.35 * k))
    if body: out += body * np.sin(2 * np.pi * 180 * t) * np.exp(-t * 40)          # banjo-head thump
    return (out * np.clip(t / 0.002, 0, 1) * np.clip((dur - t) / 0.02, 0, 1)).astype(np.float32)


@cached
def epiano(f, dur=1.0, vel=0.8):
    """FM electric piano: 1:1 FM with a decaying index plus a short tine partial."""
    r = 0.12; n = int((dur + r) * SR); t = np.arange(n) / SR
    idx = (0.4 + 1.6 * vel) * np.exp(-t * 6) + 0.25
    y = np.sin(2 * np.pi * f * t + idx * np.sin(2 * np.pi * f * t)) * np.exp(-t * (1.2 + f / 900))
    if 7 * f < 15000: y += 0.12 * vel * np.sin(2 * np.pi * 7 * f * t) * np.exp(-t * 28)
    return (y * np.clip(t / 0.003, 0, 1) * np.clip((dur + r - t) / r, 0, 1)).astype(np.float32)


@cached
def bell(f, dur=1.5, soft=0.0):
    n = int(dur * SR); t = np.arange(n) / SR; out = np.zeros(n)
    for ratio, amp, dec in ((1, 1, 3.0), (2.0, 0.35 * (1 - soft), 4.0), (2.76, 0.45 * (1 - soft), 5.0), (5.4, 0.2 * (1 - soft), 8.0), (8.93, 0.08 * (1 - soft), 12.0)):
        if ratio * f < 17000: out += amp * np.sin(2 * np.pi * ratio * f * t) * np.exp(-t * dec)
    return (out * np.clip(t / 0.002, 0, 1) * np.clip((dur - t) / 0.03, 0, 1)).astype(np.float32)


@cached
def marimba(f, dur=0.6):
    n = int(dur * SR); t = np.arange(n) / SR
    y = np.sin(2 * np.pi * f * t) * np.exp(-t * 9) + (0.3 * np.sin(2 * np.pi * 4 * f * t) * np.exp(-t * 30) if 4 * f < 16000 else 0)
    return (y * np.clip(t / 0.002, 0, 1) * np.clip((dur - t) / 0.03, 0, 1)).astype(np.float32)


# ---------------------------------------------------------------- noise + filters
def noise(n, seed=1): return np.random.default_rng(seed).standard_normal(n)


def filt(x, lo=None, hi=None, order=2):
    """Zero-phase FFT filter with Butterworth-shaped magnitude (high-pass at lo, low-pass at hi)."""
    X = np.fft.rfft(x, axis=0); f = np.fft.rfftfreq(x.shape[0], 1 / SR); g = np.ones_like(f)
    if hi: g *= 1 / np.sqrt(1 + (f / hi) ** (2 * order))
    if lo: g *= 1 / np.sqrt(1 + (lo / np.maximum(f, 1e-3)) ** (2 * order))
    if x.ndim == 2: g = g[:, None]
    return np.fft.irfft(X * g, n=x.shape[0], axis=0).astype(np.float32)


def shelf(x, f0, db, width=1.0):
    """Zero-phase bell EQ (gaussian in log-frequency)."""
    X = np.fft.rfft(x, axis=0); f = np.fft.rfftfreq(x.shape[0], 1 / SR)
    g = 10 ** (db / 20 * np.exp(-(np.log2(np.maximum(f, 1) / f0) / width) ** 2))
    if x.ndim == 2: g = g[:, None]
    return np.fft.irfft(X * g, n=x.shape[0], axis=0).astype(np.float32)


# ---------------------------------------------------------------- drums
@cached
def kick(f0=150.0, f1=46.0, dec=9.0, dur=0.45, click=0.25):
    n = int(dur * SR); t = np.arange(n) / SR
    ph = 2 * np.pi * (f1 * t + (f0 - f1) / 28 * (1 - np.exp(-28 * t)))
    y = np.sin(ph) * np.exp(-t * dec) + click * filt(noise(n, 3), 1500, 6000) * np.exp(-t * 300)
    return (y * np.clip((dur - t) / 0.03, 0, 1)).astype(np.float32)


@cached
def snare(dec=18.0, tone_=0.5, dur=0.35, lo=1200.0):
    n = int(dur * SR); t = np.arange(n) / SR
    y = tone_ * np.sin(2 * np.pi * (185 * t + 60 / 40 * (1 - np.exp(-40 * t)))) * np.exp(-t * 24) + filt(noise(n, 5), lo, 9000) * np.exp(-t * dec) * 0.7
    return (y * np.clip((dur - t) / 0.03, 0, 1)).astype(np.float32)


@cached
def hat(open_=False, lo=7000.0):
    dur = 0.4 if open_ else 0.08; n = int(dur * SR); t = np.arange(n) / SR
    return (filt(noise(n, 7), lo, 14000) * np.exp(-t * (9 if open_ else 70)) * np.clip((dur - t) / 0.01, 0, 1)).astype(np.float32)


@cached
def taiko(f=62.0, dur=1.4, slap=0.5):
    n = int(dur * SR); t = np.arange(n) / SR
    ph = 2 * np.pi * (f * t + (f * 0.6) / 18 * (1 - np.exp(-18 * t)))
    y = (np.sin(ph) + 0.35 * np.sin(1.52 * ph) + 0.15 * np.sin(2.3 * ph)) * np.exp(-t * 4.2)
    y += slap * filt(noise(n, 9), 80, 1100) * np.exp(-t * 32)
    return (y * np.clip(t / 0.001, 0, 1) * np.clip((dur - t) / 0.1, 0, 1)).astype(np.float32)


@cached
def timp(f, dur=1.6):
    n = int(dur * SR); t = np.arange(n) / SR
    y = (np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * 1.5 * f * t) * np.exp(-t * 3) + 0.25 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t * 5)) * np.exp(-t * 2.6)
    y += 0.3 * filt(noise(n, 11), 100, 1500) * np.exp(-t * 40)
    return (y * np.clip(t / 0.001, 0, 1) * np.clip((dur - t) / 0.1, 0, 1)).astype(np.float32)


@cached
def wood(f=900.0):
    n = int(0.12 * SR); t = np.arange(n) / SR
    return ((np.sin(2 * np.pi * f * t) + 0.4 * np.sin(2 * np.pi * 2.7 * f * t)) * np.exp(-t * 55) * np.clip(t / 0.001, 0, 1)).astype(np.float32)


@cached
def rim():
    n = int(0.08 * SR); t = np.arange(n) / SR
    return ((np.sin(2 * np.pi * 1700 * t) * 0.6 + filt(noise(n, 13), 800, 5000)) * np.exp(-t * 90)).astype(np.float32)


@cached
def snap():
    n = int(0.12 * SR); t = np.arange(n) / SR
    return (filt(noise(n, 15), 1400, 3800) * np.exp(-t * 55) * np.clip(t / 0.001, 0, 1)).astype(np.float32)


@cached
def crash(dur=2.2, lo=3500.0):
    n = int(dur * SR); t = np.arange(n) / SR
    return (filt(noise(n, 17), lo, 13000) * np.exp(-t * 2.4) * np.clip(t / 0.002, 0, 1) * np.clip((dur - t) / 0.2, 0, 1)).astype(np.float32)


@cached
def riser(dur=1.0, lo=1500.0, power=2.5):
    n = int(dur * SR); t = np.arange(n) / SR
    return (filt(noise(n, 19), lo, 11000) * (t / dur) ** power).astype(np.float32)


@cached
def shaker():
    n = int(0.07 * SR); t = np.arange(n) / SR
    return (filt(noise(n, 21), 5000, 12000) * np.sin(np.pi * t / 0.07) ** 2).astype(np.float32)


# ---------------------------------------------------------------- buffer + fx
class Buf:
    """Stereo mix buffer.  dur seconds of music plus a tail for ring-outs / reverb."""
    def __init__(self, dur, tail=3.0):
        self.dur = dur; self.n = int((dur + tail) * SR); self.x = np.zeros((self.n, 2), np.float32)

    def add(self, y, t, g=1.0, pan=0.0):
        k = int(round(t * SR))
        if k < 0: y = y[-k:]; k = 0
        m = min(len(y), self.n - k)
        if m <= 0: return
        if y.ndim == 1:
            a = (pan + 1) * math.pi / 4
            self.x[k:k + m, 0] += y[:m] * (g * math.cos(a) * 1.414); self.x[k:k + m, 1] += y[:m] * (g * math.sin(a) * 1.414)
        else:
            self.x[k:k + m] += y[:m] * g


_ir = {}


def reverb(x, t60=1.6, wet=0.22, pre=0.015, lo=250.0, hi=6000.0):
    """Convolution reverb with a synthetic decaying-noise stereo impulse response."""
    key = (t60, pre, lo, hi)
    if key not in _ir:
        n = int(t60 * 1.3 * SR); t = np.arange(n) / SR
        ir = np.stack([noise(n, 101), noise(n, 202)], 1) * np.exp(-6.91 * t / t60)[:, None]
        ir = filt(ir, lo, hi, 1); ir[: int(pre * SR)] = 0
        ir /= np.sqrt((ir ** 2).sum(0)).mean()
        _ir[key] = ir
    ir = _ir[key]; N = x.shape[0]; M = 1 << int(math.ceil(math.log2(N + ir.shape[0])))
    w = np.fft.irfft(np.fft.rfft(x, M, axis=0) * np.fft.rfft(ir, M, axis=0), M, axis=0)[:N]
    return (x + wet * w).astype(np.float32)


def tapestop(x, t0, length):
    """Slow the 'tape' to a halt over `length` seconds starting at t0 (pitch and speed drop together)."""
    k0 = int(t0 * SR); n = min(int(length * SR), x.shape[0] - k0)
    if n < 8: return x
    u = np.arange(n) / n
    pos = np.clip(k0 + np.cumsum(1 - u) - 1, 0, x.shape[0] - 1)          # read position: rate falls 1 -> 0
    out = x.copy(); idx = np.arange(x.shape[0])
    for c in range(2): out[k0:k0 + n, c] = np.interp(pos, idx, x[:, c]) * (1 - u) ** 0.5
    out[k0 + n:] = 0
    return out


def wow(x, rate=0.6, depth=0.0015):
    """Tape wow: slow sinusoidal pitch drift."""
    n = x.shape[0]; t = np.arange(n) / SR
    pos = np.arange(n) + depth * SR / (2 * np.pi * rate) * np.sin(2 * np.pi * rate * t)
    pos = np.clip(pos, 0, n - 1); idx = np.arange(n)
    return np.stack([np.interp(pos, idx, x[:, c]) for c in range(2)], 1).astype(np.float32)


def level_db(x):
    """LUFS-like level without K-weighting: 10 log10(mean L^2 + mean R^2)."""
    if x.size == 0: return -120.0
    p = float((x.astype(np.float64) ** 2).mean(0).sum()) if x.ndim == 2 else float((x.astype(np.float64) ** 2).mean())
    return 10 * math.log10(p + 1e-12)
