"""Gerçek kayıtlardan çalkalama sesi: plastik kutuda sıvı çalkalama ritmi (135) + buz-cam vuruşları (2834) her darbede."""
import sys, subprocess, numpy as np, wave
D = sys.argv[1]; SR = 44100
rng = np.random.default_rng(3)


def load(f):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", f, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, "<i2").astype(float) / 32768


base = load(f"{D}/_calkalama_kaynak.mp3"); ice = load(f"{D}/buz.mp3")
dur = 3.0; n = int(dur * SR); y = np.zeros(n)
# 1) liquid/rattle rhythm: loop the 135 recording (crossfaded) to 3 s
seg = base[int(.2 * SR):int(2.6 * SR)]; seg = seg / (np.abs(seg).max() + 1e-9)
pos = 0; xf = int(.05 * SR)
while pos < n:
    L = min(len(seg), n - pos); s_ = seg[:L].copy()
    s_[:min(xf, L)] *= np.linspace(0, 1, min(xf, L)); s_[-min(xf, L):] *= np.linspace(1, 0, min(xf, L))
    y[pos:pos + L] += s_ * .7; pos += len(seg) - xf
# 2) real ice-on-glass hits on each shake stroke (~4.5 strokes/s)
grains = [(.30, .52), (.92, 1.15)]
t = .05
while t < dur - .2:
    a, b = grains[rng.integers(0, 2)]; st = rng.uniform(a, b - .14)
    g = ice[int(st * SR):int((st + .14) * SR)].copy()
    g *= np.hanning(len(g)) ** .5
    rate = rng.uniform(.92, 1.08); idx = np.arange(0, len(g) - 1, rate); g = np.interp(idx, np.arange(len(g)), g)
    k = int(t * SR); y[k:k + len(g)] += g * rng.uniform(.5, .9)
    t += 0.224 + rng.uniform(-.015, .015)
fade = int(.15 * SR); y[-fade:] *= np.linspace(1, 0, fade); y[:int(.02 * SR)] *= np.linspace(0, 1, int(.02 * SR))
y = y / (np.abs(y).max() + 1e-9) * .9
with wave.open(f"{D}/calkalama.wav", "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y * 32767).astype("<i2").tobytes())
