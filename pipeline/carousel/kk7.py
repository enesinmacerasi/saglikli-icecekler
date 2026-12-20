"""New flat illustrations (2026-12-03): Paloma, Bloody Mary (iştah açıcı parça sayfaları), Boulevardier."""
from kk6 import *
from mj_art import draw_leaf

GF_RIND = (240, 150, 70); GF_PITH = (252, 232, 206); GF = (236, 92, 96); GF_L = (255, 160, 150)
OR_RIND = (232, 120, 20); OR_PITH = (252, 236, 200); ORANGE = (250, 150, 40); ORANGE_L = (255, 200, 110)
PALOMA = (244, 138, 130)
SALT = (252, 250, 244)


def shade(c, dv):
    return tuple(max(0, min(255, x + dv)) for x in c)


def outline_layer(L, col=CREAM, px=13):
    ol = Image.new("RGBA", L.size, (0, 0, 0, 0))
    ol.paste(col + (255,), (0, 0), L.split()[3].filter(ImageFilter.MaxFilter(px)))
    ol.alpha_composite(L)
    return ol


def put_cover_glass(img, g, gx, gy):
    sh = Image.new("RGBA", g.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 170), (0, 0), g); sh = sh.filter(ImageFilter.GaussianBlur(16 * S))
    img.alpha_composite(sh, ((gx + 16) * S, (gy + 22) * S)); img.alpha_composite(g, (gx * S, gy * S))


def put_obj(img, L, x, y, outline=True):
    if outline: L = outline_layer(L)
    sh = Image.new("RGBA", L.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 150), (0, 0), L); sh = sh.filter(ImageFilter.GaussianBlur(12 * S))
    img.alpha_composite(sh, ((x + 14) * S, (y + 18) * S)); img.alpha_composite(L, (x * S, y * S))


# ---------------- Paloma ----------------
def art_paloma(k=1.0, salt=True, wedge=True):
    """highball full of pink paloma: ice, bubbles, salt rim, grapefruit wedge"""
    s = S * k; L = Image.new("RGBA", (int(600 * s), int(920 * s)), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    x0, x1, top, bot = 100 * s, 460 * s, 180 * s, 880 * s
    lt = top + 50 * s
    d.rectangle((x0 + 12 * s, lt, x1 - 12 * s, bot - 30 * s), fill=PALOMA)
    d.ellipse((x0 + 12 * s, lt - 18 * s, x1 - 12 * s, lt + 18 * s), fill=(252, 180, 170))
    rr = random.Random(21)
    for (cx, cy) in [(190, 290), (350, 280), (265, 430), (185, 570), (350, 560)]:
        a = rr.uniform(-.4, .4); r = 64 * s
        pts = [(cx * s + r * math.cos(a + i * math.pi / 2), cy * s + r * math.sin(a + i * math.pi / 2)) for i in range(4)]
        d.polygon(pts, fill=(252, 196, 188)); d.line(pts + [pts[0]], fill=(255, 236, 230), width=int(5 * s))
    for _ in range(90):
        x = rr.uniform(x0 + 30 * s, x1 - 30 * s); y = rr.uniform(lt + 10 * s, bot - 60 * s); r = rr.uniform(3, 9) * s
        d.ellipse((x - r, y - r, x + r, y + r), outline=(255, 226, 220), width=int(2 * s))
    d.rectangle((x0 + 12 * s, bot - 34 * s, x1 - 12 * s, bot), fill=(240, 228, 210))
    d.line([(x0, top), (x0 + 12 * s, bot), (x1 - 12 * s, bot), (x1, top)], fill=CREAM, width=int(11 * s))
    d.ellipse((x0, top - 22 * s, x1, top + 22 * s), outline=CREAM, width=int(8 * s))
    if salt:  # salt crust on the rim (front half)
        d.rectangle((x0 - 4 * s, top - 6 * s, x1 + 4 * s, top + 34 * s), fill=SALT)
        for _ in range(60):
            x = rr.uniform(x0, x1); y = rr.uniform(top + 26 * s, top + 46 * s); r = rr.uniform(3, 6) * s
            d.rectangle((x - r, y - r, x + r, y + r), fill=SALT)
    d.line((x0 + 40 * s, top + 70 * s, x0 + 52 * s, bot - 120 * s), fill=(255, 240, 236), width=int(12 * s))
    if wedge:
        w = art_wheel(GF_RIND, GF, GF_L, pith=GF_PITH, r=int(105 * k), seg=10, seed=5)
        w = w.crop((0, 0, w.width, w.height // 2 + 4 * S))
        L.alpha_composite(w.rotate(-22, expand=True), (int(340 * s), int(70 * s)))
    return L


def art_salt_shaker(k=1.0):
    s = S * k; L = Image.new("RGBA", (int(260 * s), int(440 * s)), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    cx = 130 * s
    d.rounded_rectangle((cx - 80 * s, 20 * s, cx + 80 * s, 120 * s), int(40 * s), fill=(190, 196, 200))
    d.rectangle((cx - 80 * s, 70 * s, cx + 80 * s, 130 * s), fill=(170, 176, 182))
    for (x, y) in [(-35, 50), (0, 40), (35, 50), (-18, 75), (18, 75)]:
        d.ellipse((cx + (x - 7) * s, (y - 7) * s, cx + (x + 7) * s, (y + 7) * s), fill=(90, 90, 96))
    d.rounded_rectangle((cx - 95 * s, 125 * s, cx + 95 * s, 420 * s), int(40 * s), fill=(214, 232, 236))
    d.rounded_rectangle((cx - 80 * s, 200 * s, cx + 80 * s, 405 * s), int(30 * s), fill=SALT)
    d.line((cx - 60 * s, 150 * s, cx - 60 * s, 390 * s), fill=(255, 255, 255), width=int(12 * s))
    return L


def art_soda_bottle(liquid, label="SODA", k=1.0, cap=(60, 140, 80), glass=(150, 210, 190), label_col=CREAM):
    s = S * k; L = Image.new("RGBA", (int(260 * s), int(700 * s)), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    cx = 130 * s
    d.rectangle((cx - 30 * s, 20 * s, cx + 30 * s, 60 * s), fill=cap)
    d.polygon([(cx - 30 * s, 60 * s), (cx + 30 * s, 60 * s), (cx + 40 * s, 230 * s), (cx + 90 * s, 340 * s), (cx + 90 * s, 680 * s),
               (cx - 90 * s, 680 * s), (cx - 90 * s, 340 * s), (cx - 40 * s, 230 * s)], fill=glass)
    d.polygon([(cx - 22 * s, 120 * s), (cx + 22 * s, 120 * s), (cx + 30 * s, 240 * s), (cx + 76 * s, 350 * s), (cx + 76 * s, 664 * s),
               (cx - 76 * s, 664 * s), (cx - 76 * s, 350 * s), (cx - 30 * s, 240 * s)], fill=liquid)
    rr = random.Random(2)
    for _ in range(30):
        x = rr.uniform(cx - 60 * s, cx + 60 * s); y = rr.uniform(260 * s, 640 * s); r = rr.uniform(3, 7) * s
        d.ellipse((x - r, y - r, x + r, y + r), outline=(255, 236, 230), width=int(2 * s))
    d.rounded_rectangle((cx - 84 * s, 420 * s, cx + 84 * s, 550 * s), int(14 * s), fill=label_col)
    f = F(BEBAS, int(60 * k))
    while d.textlength(label, font=f) > 150 * s: f = F(BEBAS, f.size // S - 4)
    tw = d.textlength(label, font=f)
    d.text((cx - tw / 2, 485 * s - f.size * .55), label, font=f, fill=INK)
    d.line((cx - 56 * s, 360 * s, cx - 56 * s, 400 * s), fill=(220, 250, 240), width=int(10 * s))
    d.line((cx - 56 * s, 570 * s, cx - 56 * s, 640 * s), fill=(220, 250, 240), width=int(10 * s))
    return L


def art_grapefruit_soda():
    """soda bottle + grapefruit half beside it"""
    L = Image.new("RGBA", (860 * S, 760 * S), (0, 0, 0, 0))
    b = art_soda_bottle((246, 150, 140), "GREYFURT", k=1.05)
    w = art_wheel(GF_RIND, GF, GF_L, pith=GF_PITH, r=210, seg=10, seed=8)
    L.alpha_composite(w, (360 * S, 300 * S))
    L.alpha_composite(outline_layer(b, CREAM, 9), (120 * S, 20 * S))
    return L


def art_lime_salt():
    """lime half + small bowl heaped with salt"""
    L = Image.new("RGBA", (880 * S, 700 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    # bowl of salt
    d.pieslice((420 * S, 250 * S, 860 * S, 690 * S), 0, 180, fill=(70, 110, 150))
    d.chord((440 * S, 230 * S, 840 * S, 420 * S), 180, 360, fill=SALT)
    rr = random.Random(5)
    for _ in range(120):
        x = rr.uniform(470, 820) * S; y = rr.uniform(300, 470) * S; r = rr.uniform(4, 8) * S
        d.rectangle((x - r, y - r, x + r, y + r), fill=(236, 236, 230) if rr.random() < .4 else SALT)
    d.rectangle((420 * S, 460 * S, 860 * S, 476 * S), fill=(110, 150, 190))
    d.line((470 * S, 520 * S, 540 * S, 640 * S), fill=(120, 160, 200), width=14 * S)
    w = art_wheel(LIME_D, LIME, LIME_L, r=250, seg=10, seed=11)
    L.alpha_composite(w, (10 * S, 150 * S))
    return L


def art_margarita(k=1.0):
    """margarita coupe with salt rim + lime wheel"""
    L = art_coupe((214, 228, 150), k=k, garnish="lime")
    d = ImageDraw.Draw(L); s = S * k
    cx, top, rim = L.width / 2, 120 * s, 330 * s
    rr = random.Random(3)
    for _ in range(90):
        x = rr.uniform(cx - rim, cx + rim * .6); y = top + rr.uniform(-8, 14) * s; r = rr.uniform(4, 7) * s
        d.rectangle((x - r, y - r, x + r, y + r), fill=SALT)
    return L


def art_dove():
    """flat white dove in flight"""
    L = Image.new("RGBA", (900 * S, 680 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    W1 = (250, 248, 242); G1 = (214, 214, 214); G2 = (180, 186, 194)
    # back wing (up)
    d.polygon([(420 * S, 330 * S), (520 * S, 60 * S), (640 * S, 40 * S), (600 * S, 200 * S), (520 * S, 340 * S)], fill=G1)
    # body
    d.ellipse((200 * S, 290 * S, 700 * S, 500 * S), fill=W1)
    # tail
    d.polygon([(640 * S, 360 * S), (860 * S, 300 * S), (880 * S, 380 * S), (850 * S, 450 * S), (650 * S, 450 * S)], fill=W1)
    for y in (330, 380, 425):
        d.line((690 * S, (y + 20) * S, 850 * S, y * S), fill=G1, width=6 * S)
    # head + beak + eye
    d.ellipse((120 * S, 220 * S, 330 * S, 410 * S), fill=W1)
    d.polygon([(130 * S, 300 * S), (40 * S, 325 * S), (132 * S, 345 * S)], fill=(240, 160, 90))
    d.ellipse((185 * S, 285 * S, 215 * S, 315 * S), fill=INK)
    # front wing (up, big)
    pts = [(330 * S, 360 * S), (330 * S, 120 * S), (420 * S, 10 * S), (560 * S, 60 * S), (520 * S, 200 * S), (470 * S, 380 * S)]
    d.polygon(pts, fill=W1)
    for i, (a, b) in enumerate([((350, 140), (440, 40)), ((380, 200), (500, 80)), ((410, 280), (520, 170))]):
        d.line((a[0] * S, a[1] * S, b[0] * S, b[1] * S), fill=G2, width=7 * S)
    # olive sprig
    d.line((90 * S, 330 * S, 0 * S, 420 * S), fill=(90, 120, 50), width=8 * S)
    for (x, y, a) in [(50, 370, 2.4), (25, 395, .8), (70, 352, 1.0)]:
        draw_leaf(d, x * S, y * S, 70 * S, 24 * S, a, col=(120, 160, 70), vein=(170, 200, 120))
    return L


# ---------------- Bloody Mary (iştah açıcı) ----------------
def ice_cube(d, cx, cy, r, a, fill=(214, 236, 244), edge=(255, 255, 255)):
    pts = [(cx + r * math.cos(a + i * math.pi / 2), cy + r * math.sin(a + i * math.pi / 2)) for i in range(4)]
    d.polygon(pts, fill=fill); d.line(pts + [pts[0]], fill=edge, width=int(6 * S))
    d.line((cx - r * .3, cy - r * .35, cx + r * .05, cy - r * .55), fill=edge, width=int(6 * S))


def art_vodka_ice():
    """frosty vodka bottle standing in ice cubes, condensation drops"""
    L = Image.new("RGBA", (860 * S, 800 * S), (0, 0, 0, 0))
    b = art_bottle((232, 242, 246), glass=(196, 222, 232), label="VOTKA", cap=(170, 50, 50), h=640)
    bd = ImageDraw.Draw(b)
    rr = random.Random(7)
    for _ in range(26):  # condensation
        x = rr.uniform(40, b.width / S - 40) * S; y = rr.uniform(260, 560) * S; r = rr.uniform(6, 12) * S
        if 330 * S < y < 520 * S: continue
        bd.ellipse((x - r * .7, y - r, x + r * .7, y + r), fill=(255, 255, 255, 200))
    L.alpha_composite(b, (300 * S, 20 * S))
    d = ImageDraw.Draw(L)
    for (x, y, r, a) in [(220, 640, 110, .3), (380, 690, 100, -.2), (620, 670, 115, .5), (760, 620, 90, -.4), (120, 700, 80, .1), (520, 740, 80, .2)]:
        ice_cube(d, x * S, y * S, r * S, a)
    return L


def tomato_half(d, cx, cy, R):
    d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=TOM_D)
    d.ellipse((cx - R * .94, cy - R * .94, cx + R * .94, cy + R * .94), fill=TOM)
    rr = random.Random(4)
    for i in range(4):
        a = i * math.pi / 2 + .4
        lx = cx + R * .5 * math.cos(a); ly = cy + R * .5 * math.sin(a)
        d.ellipse((lx - R * .27, ly - R * .27, lx + R * .27, ly + R * .27), fill=TOM_L)
        for _ in range(7):
            b = rr.uniform(0, 2 * math.pi); q = rr.uniform(0, R * .17)
            x = lx + q * math.cos(b); y = ly + q * math.sin(b)
            d.ellipse((x - R * .035, y - R * .05, x + R * .035, y + R * .05), fill=SEED)
    d.ellipse((cx - R * .18, cy - R * .18, cx + R * .18, cy + R * .18), fill=(240, 110, 90))


def art_tomato_juice():
    """whole tomato + tomato half + glass of thick tomato juice with drips"""
    L = Image.new("RGBA", (900 * S, 800 * S), (0, 0, 0, 0))
    t = art_tomato(r=230)
    L.alpha_composite(t, (0, 170 * S))
    # juice glass
    g = Image.new("RGBA", (360 * S, 560 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    x0, x1, top, bot = 30 * S, 330 * S, 60 * S, 540 * S
    d.polygon([(x0 + 10 * S, top + 40 * S), (x0 + 30 * S, bot - 20 * S), (x1 - 30 * S, bot - 20 * S), (x1 - 10 * S, top + 40 * S)], fill=(200, 36, 30))
    d.ellipse((x0 + 10 * S, top + 24 * S, x1 - 10 * S, top + 56 * S), fill=(232, 80, 60))
    d.polygon([(x0 + 40 * S, top + 40 * S), (x0 + 60 * S, top + 40 * S), (x0 + 64 * S, top + 140 * S), (x0 + 44 * S, top + 150 * S)], fill=(200, 36, 30))  # drip
    d.ellipse((x0 + 38 * S, top + 130 * S, x0 + 66 * S, top + 166 * S), fill=(200, 36, 30))
    d.line([(x0, top), (x0 + 30 * S, bot), (x1 - 30 * S, bot), (x1, top)], fill=CREAM, width=10 * S)
    d.ellipse((x0, top - 18 * S, x1, top + 18 * S), outline=CREAM, width=8 * S)
    d.line((x0 + 60 * S, top + 200 * S, x0 + 76 * S, bot - 70 * S), fill=(255, 200, 190), width=12 * S)
    L.alpha_composite(g, (520 * S, 60 * S))
    d = ImageDraw.Draw(L)
    tomato_half(d, 620 * S, 620 * S, 170 * S)
    return L


def pepper_grinder(d, cx, top, h):
    W_ = h * .26
    d.ellipse((cx - W_ * .3, top, cx + W_ * .3, top + W_ * .5), fill=(70, 46, 30))
    d.rounded_rectangle((cx - W_ * .55, top + W_ * .35, cx + W_ * .55, top + h * .38), int(W_ * .25), fill=(120, 76, 44))
    d.rectangle((cx - W_ * .62, top + h * .36, cx + W_ * .62, top + h * .42), fill=(190, 190, 196))
    d.polygon([(cx - W_ * .55, top + h * .42), (cx + W_ * .55, top + h * .42), (cx + W_ * .42, top + h * .95), (cx - W_ * .42, top + h * .95)], fill=(120, 76, 44))
    d.rounded_rectangle((cx - W_ * .5, top + h * .92, cx + W_ * .5, top + h), int(W_ * .1), fill=(90, 58, 34))
    d.line((cx - W_ * .28, top + h * .48, cx - W_ * .22, top + h * .86), fill=(160, 110, 70), width=int(W_ * .1))


def art_spices():
    """Worcestershire + hot sauce bottles, celery stalk, lemon half, pepper grinder, peppercorns"""
    L = Image.new("RGBA", (920 * S, 820 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    # celery stalk leaning at the back
    d.polygon([(720 * S, 40 * S), (770 * S, 30 * S), (840 * S, 620 * S), (785 * S, 630 * S)], fill=CELERY_D)
    d.line((745 * S, 50 * S, 815 * S, 620 * S), fill=CELERY, width=16 * S)
    for (cx, cy, a) in [(690, 60, -2.4), (760, 10, -1.5), (810, 60, -.6)]:
        draw_leaf(d, cx * S, cy * S + 20 * S, 130 * S, 40 * S, a, col=(110, 170, 70), vein=(170, 210, 120))
    wb = art_bottle((70, 40, 24), glass=(110, 70, 44), label="WORCESTER", cap=(236, 224, 200), h=600)
    L.alpha_composite(wb, (60 * S, 120 * S))
    hs = art_hotsauce(1.05)
    L.alpha_composite(hs, (300 * S, 170 * S))
    d = ImageDraw.Draw(L)
    pepper_grinder(d, 640 * S, 400 * S, 380 * S)
    lemon_half(d, 800 * S, 700 * S, 100 * S)
    rr = random.Random(3)
    for _ in range(14):
        x = rr.uniform(120, 560) * S; y = rr.uniform(770, 800) * S; r = rr.uniform(8, 12) * S
        d.ellipse((x - r, y - r, x + r, y + r), fill=(50, 34, 26))
    return L


# ---------------- Boulevardier ----------------
BLV = (150, 36, 32)


def art_blv(k=1.0):
    """rocks glass with deep red-amber boulevardier and one big clear cube"""
    L = art_rocks(BLV, k=k, cube=False)
    d = ImageDraw.Draw(L); s = S * k
    lt = (110 + 130) * s
    cb = [(240 * s, lt - 80 * s), (470 * s, lt - 100 * s), (495 * s, lt + 140 * s), (265 * s, lt + 160 * s)]
    d.polygon(cb, fill=(206, 96, 84)); d.line(cb + [cb[0]], fill=(250, 196, 180), width=int(7 * s))
    top = [(240 * s, lt - 80 * s), (470 * s, lt - 100 * s), (474 * s, lt - 10 * s), (246 * s, lt + 8 * s)]
    d.polygon(top, fill=(236, 214, 206)); d.line(top + [top[0]], fill=(255, 246, 240), width=int(7 * s))
    d.line((280 * s, lt - 50 * s, 380 * s, lt - 60 * s), fill=(255, 255, 255), width=int(9 * s))
    return L


def art_peel(k=1.0):
    """pinched orange peel: curved band, rind outside, pith inside (concave side down)"""
    s = S * k; L = Image.new("RGBA", (int(420 * s), int(240 * s)), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    cx, cy = 210 * s, 230 * s
    def band(r0, r1, a0=200, a1=340, n=40):
        out = [(cx + r1 * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + r1 * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
        inn = [(cx + r0 * math.cos(math.radians(a1 - (a1 - a0) * i / n)), cy + r0 * math.sin(math.radians(a1 - (a1 - a0) * i / n))) for i in range(n + 1)]
        return out + inn
    d.polygon(band(120 * s, 205 * s), fill=OR_RIND)
    d.polygon(band(132 * s, 196 * s, 204, 336), fill=ORANGE)
    d.polygon(band(120 * s, 134 * s, 202, 338), fill=OR_PITH)
    rr = random.Random(9)
    for _ in range(46):
        a = math.radians(rr.uniform(206, 334)); r = rr.uniform(145, 190) * s
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        d.ellipse((x - 4 * s, y - 4 * s, x + 4 * s, y + 4 * s), fill=ORANGE_L)
    return L


def art_magazine(title="BOULEVARDIER", city="PARIS", year="1927"):
    L = Image.new("RGBA", (660 * S, 860 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rectangle((40 * S, 30 * S, 620 * S, 830 * S), fill=(240, 228, 196))
    d.rectangle((40 * S, 30 * S, 620 * S, 200 * S), fill=(30, 60, 90))
    f = F(BEBAS, 112)
    while d.textlength(title, font=f) > 530 * S: f = F(BEBAS, f.size // S - 4)
    tw = d.textlength(title, font=f); d.text((330 * S - tw / 2, 60 * S), title, font=f, fill=CREAM)
    f2 = F(BEBAS, 56); t2 = f"{city} · {year}"; tw = d.textlength(t2, font=f2)
    d.text((330 * S - tw / 2, 215 * S), t2, font=f2, fill=(170, 50, 50))
    # art-deco illustration: top hat + cocktail glass
    d.ellipse((150 * S, 330 * S, 510 * S, 690 * S), fill=(232, 190, 90))
    d.rectangle((210 * S, 380 * S, 360 * S, 560 * S), fill=INK)
    d.rectangle((170 * S, 550 * S, 400 * S, 585 * S), fill=INK)
    d.rectangle((210 * S, 510 * S, 360 * S, 530 * S), fill=(170, 50, 50))
    d.polygon([(370 * S, 470 * S), (490 * S, 470 * S), (430 * S, 540 * S)], fill=(170, 50, 50))
    d.line((370 * S, 470 * S, 490 * S, 470 * S), fill=INK, width=6 * S)
    d.line((430 * S, 540 * S, 430 * S, 620 * S), fill=INK, width=8 * S)
    d.line((395 * S, 620 * S, 465 * S, 620 * S), fill=INK, width=8 * S)
    for i in range(3):
        y = (720 + i * 32) * S
        d.line((100 * S, y, (560 if i % 2 == 0 else 470) * S, y), fill=(140, 126, 106), width=10 * S)
    d.rectangle((40 * S, 30 * S, 620 * S, 830 * S), outline=INK, width=6 * S)
    return L


def art_barbook(year="1927", t1="BARFLIES", t2="AND COCKTAILS", recipe=("1/3 CAMPARI", "1/3 VERMUT", "1/3 BURBON")):
    L = Image.new("RGBA", (920 * S, 700 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.polygon([(40 * S, 120 * S), (460 * S, 160 * S), (880 * S, 120 * S), (880 * S, 660 * S), (460 * S, 690 * S), (40 * S, 660 * S)], fill=(30, 60, 90))
    d.polygon([(70 * S, 110 * S), (460 * S, 150 * S), (460 * S, 660 * S), (70 * S, 630 * S)], fill=(242, 232, 206))
    d.polygon([(460 * S, 150 * S), (850 * S, 110 * S), (850 * S, 630 * S), (460 * S, 660 * S)], fill=(236, 224, 196))
    d.line((460 * S, 150 * S, 460 * S, 660 * S), fill=(200, 180, 150), width=6 * S)
    f = F(BEBAS, 120); tw = d.textlength(year, font=f)
    d.text((265 * S - tw / 2, 190 * S), year, font=f, fill=(170, 50, 50))
    for i, t in enumerate((t1, t2)):
        f2 = F(BEBAS, 58 if i == 0 else 44); tw = d.textlength(t, font=f2)
        d.text((265 * S - tw / 2, (345 + i * 64) * S), t, font=f2, fill=INK)
    for i in range(3):
        y = (500 + i * 40) * S
        d.line((120 * S, y, (410 if i % 2 else 360) * S, y), fill=(150, 136, 116), width=9 * S)
    f3 = F(BEBAS, 70); t = "BOULEVARDIER"; tw = d.textlength(t, font=f3)
    d.text((655 * S - tw / 2, 175 * S), t, font=f3, fill=INK)
    for i, t in enumerate(recipe):
        f4 = F(BEBAS, 48); tw = d.textlength(t, font=f4)
        d.rounded_rectangle((655 * S - tw / 2 - 16 * S, (280 + i * 82) * S, 655 * S + tw / 2 + 16 * S, (342 + i * 82) * S), 14 * S, fill=(255, 210, 110))
        d.text((655 * S - tw / 2, (285 + i * 82) * S), t, font=f4, fill=INK)
    for i in range(2):
        y = (550 + i * 40) * S
        d.line((520 * S, y, (800 if i % 2 else 760) * S, y), fill=(150, 136, 116), width=9 * S)
    return L
