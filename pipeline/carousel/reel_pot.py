"""Tencere, kupa, tarçın, karanfil çizimleri (reel3.py'den ayrıldı; 19 Aralık, Reels 48) + badem, kuru üzüm, cam kupa."""
import math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from kk7 import *
from reel_glass import glass
WINE = (120, 18, 34); WINE_L = (170, 40, 56)

def down(L): return L.resize((max(1, L.width // S), max(1, L.height // S)), Image.LANCZOS)


ORW = down(art_wheel(OR_RIND, ORANGE, ORANGE_L, pith=OR_PITH, r=70, seg=10, seed=3))


def cinnamon(d, cx, cy, L, ang):
    dx, dy = L / 2 * math.cos(ang), L / 2 * math.sin(ang)
    d.line((cx - dx, cy - dy, cx + dx, cy + dy), fill=(120, 66, 34), width=26)
    d.line((cx - dx, cy - dy, cx + dx, cy + dy), fill=(160, 96, 52), width=12)
    for k in (-1, 1): d.ellipse((cx + k * dx - 13, cy + k * dy - 13, cx + k * dx + 13, cy + k * dy + 13), fill=(90, 48, 24))


def clove(d, cx, cy, s=1.0):
    d.line((cx, cy, cx, cy + 34 * s), fill=(70, 36, 20), width=int(8 * s))
    for a in range(4):
        aa = a * math.pi / 2 + .4
        d.ellipse((cx + 10 * s * math.cos(aa) - 7 * s, cy + 10 * s * math.sin(aa) - 7 * s, cx + 10 * s * math.cos(aa) + 7 * s, cy + 10 * s * math.sin(aa) + 7 * s), fill=(90, 46, 24))


def pot(level, t=0.0, steam=True, flame=False, contents=4):
    """tencere: kırmızı şarap, yüzen portakal dilimleri, tarçın, karanfil; buhar"""
    L = Image.new("RGBA", (820, 900), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    x0, x1, top, bot = 120, 700, 440, 800
    if flame:
        for k, (fx, h) in enumerate([(300, 70), (410, 90), (520, 70)]):
            hh = h + 12 * math.sin(t * 14 + k)
            d.polygon([(fx - 26, bot + 70), (fx, bot + 70 - hh), (fx + 26, bot + 70)], fill=(60, 120, 250))
            d.polygon([(fx - 12, bot + 70), (fx, bot + 70 - hh * .55), (fx + 12, bot + 70)], fill=(160, 210, 255))
        d.rectangle((200, bot + 70, 620, bot + 86), fill=(80, 80, 86))
    d.rounded_rectangle((x0 - 70, top + 40, x0 + 10, top + 90), 20, fill=(70, 70, 78))
    d.rounded_rectangle((x1 - 10, top + 40, x1 + 70, top + 90), 20, fill=(70, 70, 78))
    d.rounded_rectangle((x0, top, x1, bot), 50, fill=(150, 150, 160))
    d.rectangle((x0, top, x1, top + 60), fill=(150, 150, 160))
    d.ellipse((x0, top - 50, x1, top + 50), fill=(110, 110, 120))
    if level > .02:
        d.ellipse((x0 + 22, top - 36, x1 - 22, top + 36), fill=WINE)
        d.ellipse((x0 + 60, top - 24, x0 + 260, top + 6), fill=WINE_L)
        if contents >= 1:
            for (ox, oy) in [(300, top - 4), (500, top + 6)]:
                L.alpha_composite(ORW.resize((120, 120)), (ox - 60, oy - 40))
            d = ImageDraw.Draw(L)
        if contents >= 2: cinnamon(d, 420, top - 6, 170, .3)
        if contents >= 3:
            for (cx, cy) in [(250, top + 10), (380, top + 18), (560, top - 14), (610, top + 8), (470, top + 16)]: clove(d, cx, cy - 16, .8)
    d.line((x0 + 40, top + 90, x0 + 50, bot - 60), fill=(200, 200, 210), width=16)
    if steam:
        for k in range(4):
            ph = (t * .8 + k * .25) % 1.0
            sx = 260 + k * 110; sy = top - 70 - ph * 300
            pts = [(sx + 26 * math.sin(ph * 8 + j * .6 + k), sy - j * 22) for j in range(10)]
            al = int(200 * (1 - ph))
            d.line(pts, fill=(255, 245, 240, al), width=14, joint="curve")
    return L


def mug(fill=1.0):
    L = Image.new("RGBA", (300, 320), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((200, 90, 290, 220), 40, outline=CREAM, width=22)
    d.rounded_rectangle((20, 40, 230, 300), 30, fill=(236, 226, 206))
    d.ellipse((20, 20, 230, 70), fill=(214, 204, 186))
    if fill > .05:
        d.ellipse((34, 28, 216, 62), fill=WINE)
        L.alpha_composite(ORW.resize((70, 70)), (120, 10))
        d = ImageDraw.Draw(L)
        cinnamon(d, 90, 30, 120, -1.1)
    return L



def almond(s=1.0, ang=0.0):
    L = Image.new("RGBA", (90, 130), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.ellipse((10, 34, 80, 122), fill=(176, 104, 52)); d.polygon([(45, 4), (14, 66), (76, 66)], fill=(176, 104, 52))
    for x in (28, 45, 62): d.line((45, 18, x, 108), fill=(220, 156, 92), width=4)
    return L.resize((max(1, int(90 * s)), max(1, int(130 * s))), Image.LANCZOS).rotate(ang, expand=True, resample=Image.BICUBIC)


def raisin(s=1.0, ang=0.0):
    L = Image.new("RGBA", (90, 70), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.ellipse((6, 8, 84, 62), fill=(92, 44, 60)); d.ellipse((14, 14, 70, 46), fill=(118, 62, 78))
    for k in range(3): d.arc((16 + k * 18, 14, 50 + k * 18, 58), 100, 250, fill=(66, 26, 40), width=5)
    return L.resize((max(1, int(90 * s)), max(1, int(70 * s))), Image.LANCZOS).rotate(ang, expand=True, resample=Image.BICUBIC)


def hotglass(level=0.0, n=0, t=0.0, scale=1.2, steam=True, col=(150, 24, 44)):
    """kulplu cam kupa: dipte n adet badem/kuru üzüm, üstünde sıcak şarap, buhar"""
    G = glass(level, col, 0, t, scale=1.0); L = Image.new("RGBA", (620, 800), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.arc((390, 400, 590, 640), -100, 100, fill=CREAM, width=20)
    L.alpha_composite(G, (40, 230)); d = ImageDraw.Draw(L)
    sp = [(170, 690), (235, 700), (300, 688), (362, 700), (200, 648), (270, 642), (336, 648), (235, 600), (305, 598)]
    for i in range(min(n, len(sp))):
        x, y = sp[i]; a = almond(.62, 60 + i * 47) if i % 2 == 0 else raisin(.74, i * 40)
        y += 3 * math.sin(t * 4 + i); L.alpha_composite(a, (int(x - a.width / 2), int(y - a.height / 2)))
    if steam and level > .3:
        for k in range(3):
            ph = (t * .7 + k * .33) % 1; sx = 190 + k * 80; sy = 320 - ph * 200
            S_ = Image.new("RGBA", L.size, (0, 0, 0, 0)); ImageDraw.Draw(S_).line([(sx + 18 * math.sin(ph * 8 + j * .6 + k), sy - j * 14) for j in range(9)], fill=(255, 245, 240, int(190 * (1 - ph))), width=11, joint="curve"); L.alpha_composite(S_)
    return L.resize((int(L.width * scale), int(L.height * scale)), Image.LANCZOS)
