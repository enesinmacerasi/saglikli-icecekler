"""Reels ortak iskeleti (19 Aralık, Reels 46'dan itibaren): sahne listesi, başlıklar, panel, ses yatağı, render. Örnek: reel46.py."""
import os, json, sys
from reelfx import *
try:
    from reel_cta import cta_kitaplar, cta_yilbasi, book_badges  # Konuşan Kokteyller kapanışları (yeni sayfada yok)
except Exception:
    pass
from reel_bar import xmark, check
PX = RW / 2


def load_sc(default):
    return [tuple(x) for x in json.load(open(os.environ["REEL_SC"]))] if os.environ.get("REEL_SC") else default


def steps(img, lt, l1, l2, acc, s=1, big=150):
    slide(img, 180, l1, B(116), CREAM, lt, 0, s); slide(img, 310, l2, B(big), acc, lt, .2, -s)


def title(img, t, y=140, size=190):
    d = ImageDraw.Draw(img); f = fit(t, B(size)); d.text((RW / 2 - d.textlength(t, font=f) / 2, y), t, font=f, fill=CREAM)


def panel(img, lt, y0, y1, bg, d0=1.5):
    if lt > d0:
        pn = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); ImageDraw.Draw(pn).rounded_rectangle((30, y0, RW - 30, y1), 30, fill=bg + (int(240 * ease((lt - d0) / .3)),)); img.alpha_composite(pn)


def parade(img, lt, t, g):
    for i in range(3):
        x = (lt * 200 + i * 420) % (RW + 300) - 150
        paste_c(img, g.rotate(10 * math.sin(t * 3 + i), expand=True, resample=Image.BICUBIC), x, 1810 + 14 * math.sin(t * 4 + i))


def rot(L, a): return L.rotate(a, expand=True, resample=Image.BICUBIC)


def label(img, x, y, t, size=70):
    d = ImageDraw.Draw(img); f = B(size); w = d.textlength(t, font=f) / 2
    d.rounded_rectangle((x - w - 24, y - 6, x + w + 24, y + size + 14), 24, fill=(16, 14, 22)); d.text((x - w, y), t, font=f, fill=CREAM)


def floaters(seed, n=15, lo=.35, hi=.75):
    rs = random.Random(seed)
    return [(rs.uniform(0, RW), rs.uniform(0, RH), rs.uniform(lo, hi), rs.uniform(100, 190), rs.uniform(0, 6.28), i) for i in range(n)]


def backdrop(t, bg, disc, items, arts, down_=True):
    """dönen büyük daire + süzülen küçük çizimler (başlık bölgesinde görünmez)"""
    img = Image.new("RGBA", (RW, RH), bg + (255,)); d = ImageDraw.Draw(img); r = 640 + 24 * math.sin(t * 2)
    d.ellipse((PX - r, 1130 - r, PX + r, 1130 + r), fill=disc)
    for (x, y, s, sp, a, i) in items:
        A = arts[i % len(arts)]; w = A.resize((int(A.width * s), int(A.height * s))).rotate(math.degrees(a) + t * 34, expand=True, resample=Image.BICUBIC)
        yy = (y + t * sp * (1 if down_ else -1)) % (RH + 160) - 80
        if yy < 470: continue
        if yy < 640: w.putalpha(w.split()[3].point(lambda v, k=(yy - 470) / 170: int(v * k)))
        img.alpha_composite(w, (int(x + 30 * math.sin(t + a)) % RW, int(yy)))
    return img


def go(frame, SC, FR, OUT, ONLY, cues, music="muzik"):
    """cues: [(ses, sahne no, gecikme, süre, seviye)]"""
    TOTAL = SC[-1][1]; N = int(TOTAL * FPS); CT = len(SC) - 1
    if not render(frame, N, FR, OUT, None, ONLY): return
    A = Audio(TOTAL)
    for a, _ in SC[1:]: A.put("vuus", a, .4, .5)
    for a, _ in SC[1:CT]: A.put("pop", a + .25, .25, .4)
    for n, s, dl, du, g in cues: A.put(n, SC[s][0] + dl, du, g)
    for i in range(3): A.put("pop", SC[CT - 1][0] + 1.6 + 1.6 * i, .2, .3)
    A.put("pop", SC[CT][0] + .3, .3, .5); A.put("pop", SC[CT][0] + 1.4, .3, .55)
    A.finish(f"{FR}/audio.wav", music); encode(FR, f"{FR}/audio.wav", OUT)
    print("ok", OUT, N, "frames", round(TOTAL, 1), "s; durağan kare:", stillness(FR))
