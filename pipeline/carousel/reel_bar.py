"""Reels 30-32 ortak çizimleri: coupe (kadeh), jar (kavanoz/shaker yerine, kapaklı), slush (çilekli buzlu bardak),
peel (portakal kabuğu), sugar_cube, bubbly (köpüklü şişe: folyo, tel, mantar), flute (uzun kadeh)."""
import math, random
from PIL import Image, ImageDraw
from reelfx import CREAM
from reel_glass import ice, lighter


def coupe(level=0.0, col=(236, 232, 180), t=0.0, scale=1.4, lime=False, frost=False):
    L = Image.new("RGBA", (420, 520), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    cx, top, bot = 210, 110, 250
    d.chord((cx - 170, top - 140, cx + 170, bot), 0, 180, fill=(236, 244, 246, 60))
    if level > .01:
        y = bot - (bot - top) * level; w = 3 * math.sin(t * 7)
        hw = 170 * math.sqrt(max(0, 1 - ((y - (top - 140 + bot) / 2) / ((bot - top + 140) / 2)) ** 2))
        lay = Image.new("RGBA", L.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        ld.chord((cx - 170, top - 140, cx + 170, bot), 0, 180, fill=col)
        ld.rectangle((0, 0, 420, int(y)), fill=(0, 0, 0, 0))
        L.alpha_composite(lay); d = ImageDraw.Draw(L)
        d.line((cx - hw + 8, y + w, cx + hw - 8, y - w), fill=lighter(col), width=7)
    d.arc((cx - 170, top - 140, cx + 170, bot), 0, 180, fill=CREAM, width=8)
    d.line((cx - 170, top - 70 + 70, cx + 170, top), fill=CREAM, width=7)
    d.rectangle((cx - 7, bot - 4, cx + 7, 470), fill=CREAM); d.ellipse((cx - 90, 462, cx + 90, 492), fill=CREAM)
    d.arc((cx - 140, top - 110, cx + 140, bot - 20), 110, 150, fill=(255, 255, 255, 150), width=8)
    if frost:
        rf = random.Random(4)
        for _ in range(40):
            a = rf.uniform(.1, 3.0); r = rf.uniform(60, 160); x = cx + r * math.cos(a); y = top + 30 + .8 * r * math.sin(a)
            d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=(255, 255, 255, 160))
    if lime:
        x, y = cx + 150, top - 4; r = 46
        d.ellipse((x - r, y - r, x + r, y + r), fill=(110, 160, 50)); d.ellipse((x - r + 8, y - r + 8, x + r - 8, y + r - 8), fill=(205, 228, 140))
        for k in range(8):
            a = k * math.pi / 4 + .2 * math.sin(t); d.line((x, y, x + (r - 12) * math.cos(a), y + (r - 12) * math.sin(a)), fill=(240, 240, 200), width=3)
        d.line((x - 4, y - r, x + 4, y + 4), fill=(0, 0, 0, 0), width=10)
    return L.resize((int(L.width * scale), int(L.height * scale)), Image.LANCZOS)


def jar(level=0.0, col=(236, 232, 180), n_ice=0, lid=False, t=0.0, scale=1.5, lidcol=(200, 60, 70)):
    L = Image.new("RGBA", (300, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    x0, x1, top, bot = 40, 260, 70, 400
    d.rounded_rectangle((x0, top, x1, bot), 40, fill=(236, 244, 246, 70))
    if level > .01:
        lt = bot - 12 - (bot - top - 40) * level
        d.rounded_rectangle((x0 + 10, lt + 3 * math.sin(t * 8), x1 - 10, bot - 10), 30, fill=col)
    rr = random.Random(3)
    spots = [(100, 330), (190, 320), (140, 250), (210, 240), (95, 180), (180, 160)]
    for i in range(min(6, n_ice)):
        cx, cy = spots[i]; ice(d, cx, cy + 4 * math.sin(t * 6 + i), 38, rr.uniform(-.5, .5) + (t * 3 if lid else 0), 220)
    d.rounded_rectangle((x0, top, x1, bot), 40, outline=CREAM, width=9)
    d.rectangle((x0 + 20, top - 30, x1 - 20, top + 4), fill=(236, 244, 246, 90), outline=CREAM, width=7)
    d.line((x0 + 26, top + 40, x0 + 30, bot - 60), fill=(255, 255, 255, 150), width=10)
    if lid:
        d.rounded_rectangle((x0 + 10, top - 50, x1 - 10, top - 6), 12, fill=lidcol)
        d.line((x0 + 30, top - 36, x1 - 30, top - 36), fill=lighter(lidcol, 60), width=6)
    return L.resize((int(L.width * scale), int(L.height * scale)), Image.LANCZOS)


def slush(t=0.0, scale=1.0):
    """çilekli buzlu (frozen) bardak: kubbe gibi taşan pembe buz + çilek + pipet"""
    L = Image.new("RGBA", (360, 560), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    cx, top, bot = 180, 170, 520
    d.polygon([(cx - 120, top), (cx - 80, bot), (cx + 80, bot), (cx + 120, top)], fill=(236, 90, 110))
    rr = random.Random(7)
    for _ in range(60):
        x = cx + rr.uniform(-100, 100); y = rr.uniform(top, bot - 20); r = rr.uniform(3, 8)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(250, 170, 180))
    d.ellipse((cx - 130, top - 90, cx + 130, top + 40), fill=(240, 110, 130))
    for _ in range(30):
        x = cx + rr.uniform(-110, 110); y = top - 40 + rr.uniform(-30, 50); r = rr.uniform(3, 7)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 200, 206))
    d.rectangle((cx + 30, 10, cx + 50, top - 40), fill=(250, 220, 90))
    sx, sy = cx - 70, top - 80 + 4 * math.sin(t * 4)
    d.ellipse((sx - 40, sy - 30, sx + 40, sy + 50), fill=(214, 30, 50)); d.polygon([(sx - 30, sy - 30), (sx, sy - 60), (sx + 30, sy - 30)], fill=(80, 160, 60))
    d.line([(cx - 120, top), (cx - 80, bot), (cx + 80, bot), (cx + 120, top)], fill=CREAM, width=8)
    return L.resize((int(L.width * scale), int(L.height * scale)), Image.LANCZOS)


def peel(ang=0.0, scale=1.0):
    L = Image.new("RGBA", (300, 120), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((10, 20, 290, 100), 40, fill=(240, 140, 30)); d.rounded_rectangle((26, 34, 274, 86), 30, fill=(250, 176, 60))
    rr = random.Random(2)
    for _ in range(30):
        x, y = rr.uniform(30, 270), rr.uniform(36, 84); d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=(226, 120, 20))
    L = L.resize((int(300 * scale), int(120 * scale)), Image.LANCZOS)
    return L.rotate(ang, expand=True, resample=Image.BICUBIC)


def sugar_cube(s=70, ang=0.0):
    L = Image.new("RGBA", (s + 20, s + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((10, 10, s + 10, s + 10), 8, fill=(252, 250, 244), outline=(220, 214, 200), width=3)
    rr = random.Random(s)
    for _ in range(12):
        x, y = rr.uniform(16, s + 4), rr.uniform(16, s + 4); d.rectangle((x, y, x + 3, y + 3), fill=(226, 222, 210))
    return L.rotate(ang, expand=True, resample=Image.BICUBIC)


def bubbly(cork=1.0, cage=1.0, foil=1.0, scale=1.0, glass=(40, 86, 56), label="ŞAMPANYA"):
    """köpüklü şişe, ağzı yukarıda. cork: 1 yerinde, 0 çıkmış; cage: 1 tel takılı, 0.5 gevşek; foil: 1 folyolu"""
    L = Image.new("RGBA", (260, 900), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    cx = 130
    d.rounded_rectangle((cx - 100, 380, cx + 100, 880), 40, fill=glass)
    d.polygon([(cx - 100, 400), (cx - 34, 220), (cx + 34, 220), (cx + 100, 400)], fill=glass)
    d.rectangle((cx - 34, 120, cx + 34, 230), fill=glass)
    d.line((cx - 70, 440, cx - 66, 820), fill=lighter(glass, 50), width=12)
    d.rounded_rectangle((cx - 90, 520, cx + 90, 700), 14, fill=(246, 234, 214))
    from reelfx import B, _D
    f = B(54); w = _D.textlength(label, font=f); d.text((cx - w / 2, 580), label, font=f, fill=(150, 30, 40))
    if foil > .01:
        d.rectangle((cx - 38, 120 + (1 - foil) * 100, cx + 38, 240), fill=(214, 176, 80))
    cy = 120 - 60 * (1 - cork) - 400 * max(0, (1 - cork) - .5)
    if cork > -1:
        d.rounded_rectangle((cx - 30, cy - 60, cx + 30, cy + 20), 14, fill=(214, 186, 140))
        d.line((cx - 26, cy - 24, cx + 26, cy - 24), fill=(180, 150, 104), width=4)
        if cage > .01:
            loose = 1 - cage
            d.rectangle((cx - 36, cy - 66 - 10 * loose, cx + 36, cy - 54 - 10 * loose), fill=(200, 200, 206))
            for s in (-1, 1):
                d.line((cx + s * 34, cy - 60, cx + s * (36 + 14 * loose), 140), fill=(200, 200, 206), width=5)
            d.line((cx - 40, 136, cx + 40, 136), fill=(200, 200, 206), width=6)
    return L.resize((int(L.width * scale), int(L.height * scale)), Image.LANCZOS)


def flute(level=0.0, t=0.0, scale=1.2, col=(244, 220, 140), foam=0.0, over=0.0):
    L = Image.new("RGBA", (300, 640), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    cx, top, bot = 150, 60, 430
    hw = lambda y: 70 - 18 * (y - top) / (bot - top)
    d.polygon([(cx - 70, top), (cx + 70, top), (cx + 52, bot), (cx - 52, bot)], fill=(236, 244, 246, 50))
    if level > .01:
        y = bot - 10 - (bot - top - 30) * level; w = 3 * math.sin(t * 7)
        d.polygon([(cx - hw(y) + 8, y + w), (cx + hw(y) - 8, y - w), (cx + 46, bot - 8), (cx - 46, bot - 8)], fill=col)
        if foam > .01:
            fh = 60 * foam; d.rounded_rectangle((cx - hw(y - fh) + 6, y - fh, cx + hw(y - fh) - 6, y + 6), 20, fill=(255, 248, 236))
        rr = random.Random(int(t * 14))
        for _ in range(12):
            x = cx + rr.uniform(-40, 40); yy = rr.uniform(y + 10, bot - 20); r = rr.uniform(2, 5)
            d.ellipse((x - r, yy - r, x + r, yy + r), outline=(255, 250, 230), width=2)
    if over > .01:
        d.rounded_rectangle((cx - 82, top - 46 * over, cx + 82, top + 26), 30, fill=(255, 248, 236))
        for s in (-1, 1):
            d.rounded_rectangle((cx + s * 70 - 14, top, cx + s * 70 + 14, top + 150 * over), 14, fill=(255, 248, 236))
    d.line([(cx - 70, top), (cx - 52, bot), (cx + 52, bot), (cx + 70, top)], fill=CREAM, width=8)
    d.ellipse((cx - 70, top - 10, cx + 70, top + 10), outline=CREAM, width=6)
    d.rectangle((cx - 7, bot, cx + 7, 600), fill=CREAM); d.ellipse((cx - 80, 590, cx + 80, 618), fill=CREAM)
    d.line((cx - 50, top + 30, cx - 38, bot - 60), fill=(255, 255, 255, 150), width=8)
    return L.resize((int(L.width * scale), int(L.height * scale)), Image.LANCZOS)


def xmark(d, cx, cy, r, col=(214, 34, 44)):
    d.line((cx - r, cy - r, cx + r, cy + r), fill=col, width=30); d.line((cx - r, cy + r, cx + r, cy - r), fill=col, width=30)


def check(d, cx, cy, r, col=(150, 196, 70)):
    d.line((cx - r, cy, cx - r * .3, cy + r * .6), fill=col, width=26); d.line((cx - r * .3, cy + r * .6, cx + r, cy - r * .7), fill=col, width=26)
