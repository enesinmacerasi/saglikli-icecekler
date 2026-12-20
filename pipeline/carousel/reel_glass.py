"""Reels 17-18 ortak çizimleri (reel16'nın kısa-geniş bardağı ve sürahisi, renk parametreli; tuzsuz).
glass(level, col, n_ice, t, wedge=<dilim görseli|None>, scale) · jug(level, col, n_ice, t, scale) · ice(d, ...) · spoon_layer(ang)"""
import math, random
from PIL import Image, ImageDraw
from reelfx import CREAM


def ice(d, cx, cy, r, a, alpha=255):
    pts = [(cx + r * math.cos(a + i * math.pi / 2), cy + r * math.sin(a + i * math.pi / 2)) for i in range(4)]
    d.polygon(pts, fill=(236, 242, 248, alpha)); d.line(pts + [pts[0]], fill=(255, 255, 255, alpha), width=5)


def lighter(c, k=40): return tuple(min(255, x + k) for x in c[:3])


def glass(level=0.0, col=(240, 150, 40), n_ice=0, t=0.0, wedge=None, scale=1.25, bubbles=False, tall=False):
    H0 = 700 if tall else 560
    L = Image.new("RGBA", (460, H0), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    x0, x1, top, bot = (80, 380, 110, H0 - 30) if tall else (60, 400, 110, 530)
    d.polygon([(x0, top), (x0 + 24, bot), (x1 - 24, bot), (x1, top)], fill=(236, 244, 246, 60))
    if level > .01:
        lt = bot - 30 - (bot - top - 50) * level; w = 3 * math.sin(t * 7)
        d.polygon([(x0 + 10, lt + w), (x0 + 30, bot - 28), (x1 - 30, bot - 28), (x1 - 10, lt - w)], fill=col)
        d.line([(x0 + 14, lt + w), (x1 - 14, lt - w)], fill=lighter(col), width=8)
        if bubbles:
            rb = random.Random(int(t * 12))
            for _ in range(14):
                bx = rb.uniform(x0 + 40, x1 - 40); by = rb.uniform(lt + 20, bot - 40); r = rb.uniform(3, 7)
                d.ellipse((bx - r, by - r, bx + r, by + r), outline=lighter(col, 70), width=2)
    rr = random.Random(3)
    sp = [(150, 440), (300, 430), (225, 350), (140, 270), (310, 260), (225, 190)]
    if tall: sp = [(170, 590), (290, 580), (230, 490), (170, 400), (290, 390), (230, 300)]
    for i in range(min(n_ice, 6)):
        cx, cy = sp[i]; ice(d, cx, cy + 4 * math.sin(t * 6 + i), 46 if tall else 50, rr.uniform(-.5, .5), 210)
    d.line([(x0, top), (x0 + 24, bot), (x1 - 24, bot), (x1, top)], fill=CREAM, width=9)
    d.rectangle((x0 + 26, bot - 22, x1 - 26, bot), fill=(240, 228, 210))
    d.ellipse((x0, top - 18, x1, top + 18), outline=CREAM, width=7)
    d.line((x0 + 44, top + 50, x0 + 60, bot - 70), fill=(255, 255, 255, 150), width=10)
    if wedge is not None:
        w = wedge.resize((170, 170)).crop((0, 0, 170, 92))
        L.alpha_composite(w.rotate(-25 + 6 * math.sin(t * 2), expand=True, resample=Image.BICUBIC), (x1 - 130, top - 80))
    return L.resize((int(L.width * scale), int(L.height * scale)), Image.LANCZOS)


def jug(level=.8, col=(200, 120, 40), n_ice=0, t=0.0, scale=1.0, frost=0.0):
    L = Image.new("RGBA", (420, 520), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    x0, x1, top, bot = 70, 330, 90, 490
    if level > .01:
        y = bot - 20 - (bot - top - 60) * level
        d.rounded_rectangle((x0 + 12, y + 4 * math.sin(t * 6), x1 - 12, bot - 12), 30, fill=col)
        rr = random.Random(2)
        for k, (cx, cy) in enumerate([(140, y + 60), (250, y + 90), (190, y + 170)][:n_ice]):
            ice(d, cx, cy + 4 * math.sin(t * 5 + cx), 40, rr.uniform(-.5, .5), 200)
    d.rounded_rectangle((x0, top, x1, bot), 40, outline=CREAM, width=9)
    d.polygon([(x0 + 2, top + 64), (x0 - 40, top + 8), (x0 + 44, top - 4)], fill=CREAM)
    d.arc((x1 - 40, top + 60, x1 + 70, top + 260), -90, 90, fill=CREAM, width=18)
    if frost > 0:  # soğuk buğu noktaları
        rf = random.Random(9)
        for _ in range(int(60 * frost)):
            x = rf.uniform(x0 + 20, x1 - 20); yy = rf.uniform(top + 30, bot - 30); r = rf.uniform(2, 5)
            d.ellipse((x - r, yy - r, x + r, yy + r), fill=(255, 255, 255, 170))
    return L.resize((int(L.width * scale), int(L.height * scale)), Image.LANCZOS)


def spoon_layer(ang):
    """uzun bar kaşığı, ang derece eğik"""
    L = Image.new("RGBA", (60, 620), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rectangle((26, 0, 34, 560), fill=(210, 214, 220)); d.ellipse((12, 540, 48, 610), fill=(210, 214, 220))
    return L.rotate(ang, expand=True, resample=Image.BICUBIC)


def screwdriver(ang):
    """tornavida (sarı-kırmızı sap)"""
    L = Image.new("RGBA", (90, 640), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((15, 0, 75, 230), 26, fill=(230, 60, 40)); d.rectangle((15, 70, 75, 100), fill=(246, 196, 60))
    d.rectangle((38, 230, 52, 600), fill=(200, 206, 214)); d.polygon([(38, 600), (52, 600), (49, 636), (41, 636)], fill=(170, 176, 186))
    return L.rotate(ang, expand=True, resample=Image.BICUBIC)
