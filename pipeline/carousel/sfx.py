"""Procedural sound effects for Reels (no external samples): ice clink, ice drop, pour, lid twist, shake, whoosh, pop, glass ting.
Usage: from sfx import Mix; m = Mix(dur); m.add(clink(), t); m.write("out.wav")"""
import numpy as np
from scipy.signal import butter, sosfilt
import wave

SR = 44100
rng = np.random.default_rng(7)


def bp(x, lo, hi, order=2):
    sos = butter(order, [lo, hi], btype="band", fs=SR, output="sos"); return sosfilt(sos, x)


def lp(x, f, order=2):
    sos = butter(order, f, btype="low", fs=SR, output="sos"); return sosfilt(sos, x)


def hp(x, f, order=2):
    sos = butter(order, f, btype="high", fs=SR, output="sos"); return sosfilt(sos, x)


def env_exp(n, tau):
    return np.exp(-np.arange(n) / (tau * SR))


def clink(base=None, dur=.35, amp=1.0):
    """hard ice-on-glass tick: inharmonic partials + click"""
    n = int(dur * SR); t = np.arange(n) / SR
    base = base or rng.uniform(2600, 3600)
    y = np.zeros(n)
    for k, (m, a, tau) in enumerate([(1, 1, .06), (1.58, .7, .045), (2.31, .5, .03), (3.07, .35, .02), (0.62, .3, .09)]):
        f = base * m * rng.uniform(.98, 1.02)
        y += a * np.sin(2 * np.pi * f * t + rng.uniform(0, 6)) * env_exp(n, tau)
    click = hp(rng.standard_normal(n), 3000) * env_exp(n, .0015) * 1.2
    return amp * .5 * (y + click)


def glass_ting(dur=1.6, amp=.8):
    n = int(dur * SR); t = np.arange(n) / SR
    y = np.zeros(n)
    for m, a, tau in [(1, 1, .7), (2.76, .45, .35), (5.4, .2, .15)]:
        y += a * np.sin(2 * np.pi * 1750 * m * t) * env_exp(n, tau)
    y += hp(rng.standard_normal(n), 4000) * env_exp(n, .002) * .6
    return amp * .4 * y


def ice_drop(n_cubes=4, spread=.25, amp=1.0):
    """cubes landing into an empty jar: thud + several clinks"""
    dur = spread + .6; n = int(dur * SR); y = np.zeros(n)
    for i in range(n_cubes):
        st = int(rng.uniform(0, spread) * SR)
        th = lp(rng.standard_normal(int(.08 * SR)), 400) * env_exp(int(.08 * SR), .015) * 1.4
        y[st:st + len(th)] += th
        for _ in range(rng.integers(1, 3)):
            c = clink(amp=rng.uniform(.5, 1), dur=.3); s2 = st + int(rng.uniform(0, .05) * SR)
            y[s2:s2 + len(c)] += c[:max(0, n - s2)]
    return amp * y


def pour(dur=1.0, amp=.8, pitch=1.0):
    """liquid pour: band-limited noise + rising bubble chirps"""
    n = int(dur * SR); t = np.arange(n) / SR
    noise = bp(rng.standard_normal(n), 400 * pitch, 3500 * pitch)
    mod = 1 + .5 * np.sin(2 * np.pi * rng.uniform(5, 9) * t + rng.uniform(0, 6)) * lp(rng.standard_normal(n), 12) * 20
    y = noise * np.clip(mod, .2, 2) * .5
    for _ in range(int(dur * 22)):  # bubbles
        st = int(rng.uniform(0, dur - .05) * SR); L = int(rng.uniform(.015, .04) * SR)
        f0 = rng.uniform(500, 1100) * pitch; tt = np.arange(L) / SR
        ch = np.sin(2 * np.pi * (f0 * tt + 6000 * tt ** 2)) * np.hanning(L)
        y[st:st + L] += ch * rng.uniform(.2, .5)
    fade = np.minimum(1, np.minimum(t / .06, (dur - t) / .15))
    return amp * y * fade


def lid_twist(clicks=5, amp=.7):
    dur = .45; n = int(dur * SR); y = np.zeros(n)
    for i in range(clicks):
        st = int((.04 + i * .07) * SR); L = int(.012 * SR)
        y[st:st + L] += bp(rng.standard_normal(L), 1500, 6000) * np.hanning(L) * 1.2
    scr = bp(rng.standard_normal(n), 800, 2500) * .08
    return amp * (y + scr)


def shake(strokes_t, dur, amp=1.0):
    """jar shake: per stroke a burst of ice rattle + liquid slosh + hand thump"""
    n = int(dur * SR); y = np.zeros(n)
    for st_t in strokes_t:
        st = int(st_t * SR)
        for _ in range(rng.integers(5, 9)):
            c = clink(base=rng.uniform(2000, 3800), amp=rng.uniform(.25, .6), dur=.18)
            s2 = st + int(rng.uniform(-.02, .07) * SR)
            if 0 <= s2 < n: y[s2:s2 + len(c)] += c[:n - s2]
        L = int(.12 * SR)
        sl = bp(rng.standard_normal(L), 300, 1800) * np.hanning(L) * .5
        th = lp(rng.standard_normal(L), 180) * env_exp(L, .02) * 1.2
        if st + L < n: y[st:st + L] += sl + th
    return amp * y


def whoosh(dur=.45, amp=.6, up=True):
    n = int(dur * SR); t = np.arange(n) / SR
    x = rng.standard_normal(n); out = np.zeros(n); ch = 1024
    for i in range(0, n, ch):
        fr = (i / n) if up else 1 - i / n
        f = 300 + 3500 * fr
        seg = x[max(0, i - 2048):i + ch]
        out[i:i + ch] = bp(seg, f * .6, min(f * 1.6, 18000))[-len(out[i:i + ch]):]
    e = np.sin(np.pi * t / dur) ** 2
    return amp * out * e


def pop(amp=.6):
    n = int(.09 * SR); t = np.arange(n) / SR
    f = 700 * np.exp(-t * 25) + 250
    return amp * np.sin(2 * np.pi * np.cumsum(f) / SR) * env_exp(n, .03)


class Mix:
    def __init__(self, dur):
        self.L = np.zeros(int(dur * SR)); self.R = np.zeros(int(dur * SR))

    def add(self, x, t, pan=0.0, gain=1.0):
        st = int(t * SR); x = x[:max(0, len(self.L) - st)] * gain
        self.L[st:st + len(x)] += x * (1 - max(0, pan)); self.R[st:st + len(x)] += x * (1 + min(0, pan))

    def write(self, path, target=-1.0, room=True):
        st = np.stack([self.L, self.R], 1)
        # gentle room: short feedback delays
        for d_, g in ([(.023, .18), (.041, .12), (.067, .08)] if room else []):
            k = int(d_ * SR); st[k:] += st[:-k] * g
        peak = np.max(np.abs(st)) + 1e-9
        st = st / peak * (10 ** (target / 20))
        with wave.open(path, "wb") as w:
            w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
            w.writeframes((st * 32767).astype("<i2").tobytes())
