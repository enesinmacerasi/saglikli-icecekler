"""Votka/içki hammaddeleri çizimleri (Reels 25, 13 Aralık): başak (buğday/çavdar), mısır koçanı, patates, üzüm salkımı.
Hepsi RGBA katman döndürür (1x, reel ölçüsü). t: kıpırtı için zaman."""
import math, random
from PIL import Image, ImageDraw

GOLD, GOLD_D, GOLD_L = (226, 178, 70), (176, 128, 40), (246, 214, 120)
RYE, RYE_D = (196, 150, 96), (140, 100, 60)
STEM = (190, 160, 80)


def stalk(t=0.0, col=GOLD, dark=GOLD_D, awn=False, scale=1.0, seed=1):
    """tek başak: sap + taneler (awn=True: çavdar gibi uzun kılçık)"""
    L = Image.new("RGBA", (220, 760), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    sw = 6 * math.sin(t * 2 + seed)
    d.line([(110, 750), (110 + sw * .5, 400), (110 + sw, 300)], fill=STEM, width=10)
    for k in range(9):
        y = 300 - k * 30; x = 110 + sw + k * .4 * sw
        for s in (-1, 1):
            cx = x + s * 22; cy = y - 8
            d.ellipse((cx - 20, cy - 32, cx + 20, cy + 32), fill=col, outline=dark, width=4)
            if awn: d.line((cx, cy - 30, cx + s * 30, cy - 110), fill=dark, width=3)
    d.ellipse((x - 18, 300 - 9 * 30 - 40, x + 18, 300 - 9 * 30 + 20), fill=col, outline=dark, width=4)
    d.line((110 + sw * .7, 520, 40, 470), fill=STEM, width=8); d.line((110 + sw * .8, 600, 185, 540), fill=STEM, width=8)
    return L.resize((int(L.width * scale), int(L.height * scale)), Image.LANCZOS)


def corn(t=0.0, scale=1.0):
    L = Image.new("RGBA", (360, 720), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.ellipse((90, 60, 270, 640), fill=(248, 206, 60), outline=(200, 150, 30), width=6)
    for r in range(15):
        y = 110 + r * 34
        half = 80 * math.sqrt(max(0, 1 - ((y - 350) / 290) ** 2))
        for c in range(-2, 3):
            x = 180 + c * half * .38
            d.ellipse((x - 15, y - 14, x + 15, y + 14), fill=(252, 220, 90), outline=(214, 166, 40), width=2)
    w = 8 * math.sin(t * 2.5)
    d.polygon([(110, 700), (60 + w, 300), (150, 520)], fill=(110, 170, 60))
    d.polygon([(250, 700), (300 - w, 280), (210, 520)], fill=(90, 150, 50))
    d.polygon([(150, 700), (180, 420), (210, 700)], fill=(130, 186, 70))
    for k in range(5):
        d.line((180 + (k - 2) * 8, 70, 180 + (k - 2) * 30 + w, 0), fill=(210, 170, 110), width=4)
    return L.resize((int(L.width * scale), int(L.height * scale)), Image.LANCZOS)


def potato(t=0.0, scale=1.0, peeled=0.0):
    L = Image.new("RGBA", (520, 400), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    pts = []
    for i in range(40):
        a = 2 * math.pi * i / 40
        r = 1 + .06 * math.sin(3 * a + 1) + .04 * math.sin(5 * a)
        pts.append((260 + 220 * r * math.cos(a), 200 + 150 * r * math.sin(a)))
    d.polygon(pts, fill=(196, 150, 92), outline=(130, 92, 50))
    d.line(pts + [pts[0]], fill=(130, 92, 50), width=8)
    if peeled > 0:
        d.ellipse((260 - 180 * peeled, 200 - 110 * peeled, 260 + 180 * peeled, 200 + 110 * peeled), fill=(246, 226, 160))
    rr = random.Random(5)
    for _ in range(9):
        x, y = rr.uniform(110, 410), rr.uniform(110, 290)
        d.ellipse((x - 9, y - 6, x + 9, y + 6), fill=(150, 108, 64))
    return L.resize((int(L.width * scale), int(L.height * scale)), Image.LANCZOS)


def grapes(t=0.0, scale=1.0, col=(120, 60, 130), hi=(170, 110, 180)):
    L = Image.new("RGBA", (420, 600), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.line((210, 120, 230, 20), fill=(110, 80, 40), width=12)
    w = 6 * math.sin(t * 2)
    d.polygon([(230, 60), (360 + w, 0), (330, 110)], fill=(100, 160, 60))
    rows = [5, 5, 4, 4, 3, 2, 1]
    for r, n in enumerate(rows):
        y = 150 + r * 62
        for c in range(n):
            x = 210 + (c - (n - 1) / 2) * 66
            d.ellipse((x - 36, y - 36, x + 36, y + 36), fill=col, outline=(70, 30, 80), width=3)
            d.ellipse((x - 20, y - 24, x - 6, y - 10), fill=hi)
    return L.resize((int(L.width * scale), int(L.height * scale)), Image.LANCZOS)
