"""Geçiş sesi: defter sayfası çevirme (sentez, lisans derdi yok). Konuşan Kokteyller'deki 'vuus' yerine."""
import sys, numpy as np
sys.path.insert(0, '/home/claude/carousel'); import sfx
SR = sfx.SR; rng = np.random.default_rng(5)
n = int(.34 * SR); t = np.arange(n) / SR; x = rng.standard_normal(n)
hi = sfx.bp(x, 1800, 7500); lo = sfx.bp(rng.standard_normal(n), 180, 700)
env = np.clip(t / .02, 0, 1) * np.exp(-t / .11); flut = 1 + .55 * np.sin(2 * np.pi * 26 * t) * np.exp(-t / .12)
thup = np.zeros(n); k = int(.2 * SR); m = n - k; thup[k:] = lo[k:] * np.exp(-np.arange(m) / SR / .035)
y = hi * env * flut * .9 + thup * 1.6
y = y / np.max(np.abs(y)) * .8
import wave; w = wave.open(sys.argv[1] if len(sys.argv) > 1 else 'sayfa.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((y * 32767).astype('<i2').tobytes()); w.close()
