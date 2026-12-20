"""New flat illustrations (2026-12-01): Whiskey Sour, Martini, Pina Colada."""
from kk4 import *

FOAM = (250, 244, 228); FOAM_D = (226, 214, 190)
STEEL = (190, 196, 202); STEEL_D = (140, 146, 154); STEEL_L = (232, 236, 240)
OLIVE = (120, 150, 50); OLIVE_D = (80, 104, 30); OLIVE_L = (170, 196, 90); PIMENTO = (210, 50, 40)
PINE = (250, 212, 80); PINE_L = (255, 236, 150); PINE_D = (214, 160, 40); PINE_RIND = (150, 110, 40)


def olive(d, cx, cy, rx, ry, ang=0.0):
    d.ellipse((cx - rx, cy - ry, cx + rx, cy + ry), fill=OLIVE)
    d.ellipse((cx - rx * .7, cy - ry * .75, cx - rx * .1, cy - ry * .2), fill=OLIVE_L)
    d.ellipse((cx + rx * .35 - ry * .32, cy - ry * .32, cx + rx * .35 + ry * .32, cy + ry * .32), fill=PIMENTO)


# ---------------- backdrops ----------------
def backdrop_olive(img, cx, cy, R):
    """giant halved olive: green flesh with red pimento heart"""
    lw = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lw)
    cx, cy, R = cx * S, cy * S, R * S
    rx, ry = R, R * .82
    d.ellipse((cx - rx, cy - ry, cx + rx, cy + ry), fill=OLIVE_D)
    d.ellipse((cx - rx * .94, cy - ry * .93, cx + rx * .94, cy + ry * .93), fill=OLIVE)
    rr = random.Random(5)
    for _ in range(260):
        a = rr.uniform(0, 2 * math.pi); r = rr.uniform(.45, .9)
        x = cx + rx * r * math.cos(a); y = cy + ry * r * math.sin(a); s_ = rr.uniform(4, 10) * S
        d.ellipse((x - s_, y - s_ * .6, x + s_, y + s_ * .6), fill=OLIVE_L)
    d.ellipse((cx - rx * .42, cy - ry * .4, cx + rx * .42, cy + ry * .4), fill=(150, 30, 26))
    d.ellipse((cx - rx * .38, cy - ry * .36, cx + rx * .38, cy + ry * .36), fill=PIMENTO)
    for _ in range(40):
        a = rr.uniform(0, 2 * math.pi); r = rr.uniform(.05, .34)
        x = cx + rx * r * math.cos(a); y = cy + ry * r * math.sin(a)
        d.line((x, y, x + 20 * S * math.cos(a), y + 20 * S * math.sin(a)), fill=(236, 96, 80), width=5 * S)
    img.alpha_composite(lw)


def backdrop_pineapple(img, cx, cy, R):
    """giant pineapple ring slice"""
    lw = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lw)
    cx, cy, R = cx * S, cy * S, R * S
    d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=PINE_RIND)
    rr = random.Random(3)
    for i in range(70):  # rind eyes
        a = i * 2 * math.pi / 70; r = R * .965
        x = cx + r * math.cos(a); y = cy + r * math.sin(a)
        d.ellipse((x - 9 * S, y - 9 * S, x + 9 * S, y + 9 * S), fill=(110, 80, 30))
    d.ellipse((cx - R * .91, cy - R * .91, cx + R * .91, cy + R * .91), fill=PINE_D)
    d.ellipse((cx - R * .88, cy - R * .88, cx + R * .88, cy + R * .88), fill=PINE)
    for i in range(140):
        a = rr.uniform(0, 2 * math.pi); r0 = rr.uniform(R * .3, R * .8); r1 = min(R * .86, r0 + rr.uniform(20, 70) * S)
        d.line((cx + r0 * math.cos(a), cy + r0 * math.sin(a), cx + r1 * math.cos(a), cy + r1 * math.sin(a)), fill=PINE_L, width=int(rr.uniform(4, 8) * S))
    d.ellipse((cx - R * .26, cy - R * .26, cx + R * .26, cy + R * .26), fill=(255, 240, 180))
    d.ellipse((cx - R * .2, cy - R * .2, cx + R * .2, cy + R * .2), fill=(255, 248, 210))
    img.alpha_composite(lw)


# ---------------- glasses ----------------
def art_sour(k=1.0, garnish=True, overflow=True):
    """rocks glass, amber sour with a thick egg-white foam head spilling over the rim"""
    s = S * k; L = Image.new("RGBA", (int(760 * s), int(780 * s)), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    x0, x1, top, bot = 100 * s, 660 * s, 240 * s, 740 * s
    lt = top + 120 * s
    d.polygon([(x0 + 12 * s, top + 10 * s), (x0 + 28 * s, bot - 34 * s), (x1 - 28 * s, bot - 34 * s), (x1 - 12 * s, top + 10 * s)], fill=(206, 130, 50))
    cb = [(260 * s, lt + 40 * s), (470 * s, lt + 20 * s), (500 * s, lt + 230 * s), (290 * s, lt + 250 * s)]
    d.polygon(cb, fill=(232, 168, 96)); d.line(cb + [cb[0]], fill=(250, 214, 160), width=int(6 * s))
    # foam band inside the glass + dome above rim
    d.polygon([(x0 + 12 * s, top + 10 * s), (x0 + 18 * s, lt), (x1 - 18 * s, lt), (x1 - 12 * s, top + 10 * s)], fill=FOAM)
    d.line((x0 + 18 * s, lt, x1 - 18 * s, lt), fill=FOAM_D, width=int(8 * s))
    rr = random.Random(7)
    d.ellipse((x0 - 6 * s, top - 70 * s, x1 + 6 * s, top + 60 * s), fill=FOAM)
    for _ in range(9):
        x = rr.uniform(x0 + 40 * s, x1 - 40 * s); r = rr.uniform(50, 80) * s
        d.ellipse((x - r, top - 60 * s - r * .5, x + r, top - 60 * s + r * .5), fill=FOAM)
    if overflow:  # drips running down the outside
        for (x, ln, r) in [(x0 + 4, 230, 22), (x0 + 60, 120, 16), (x1 - 8, 300, 24), (x1 - 80, 150, 18), (x0 + 200, 70, 14)]:
            xx = x * 1.0
            d.rounded_rectangle((xx - r * s, top - 10 * s, xx + r * s, top + ln * s), int(r * s), fill=FOAM)
            d.ellipse((xx - r * 1.25 * s, top + (ln - r * 1.6) * s, xx + r * 1.25 * s, top + (ln + r * .9) * s), fill=FOAM)
    for _ in range(40):  # foam bubbles
        x = rr.uniform(x0 + 30 * s, x1 - 30 * s); y = rr.uniform(top - 90 * s, lt - 10 * s); r = rr.uniform(3, 8) * s
        d.ellipse((x - r, y - r, x + r, y + r), outline=FOAM_D, width=int(2 * s))
    d.rectangle((x0 + 28 * s, bot - 38 * s, x1 - 28 * s, bot), fill=(240, 228, 210))
    d.line([(x0 + 12 * s, top + 40 * s), (x0 + 28 * s, bot), (x1 - 28 * s, bot), (x1 - 12 * s, top + 40 * s)], fill=CREAM, width=int(11 * s))
    d.line((x0 + 60 * s, lt + 30 * s, x0 + 76 * s, bot - 80 * s), fill=(255, 236, 200), width=int(12 * s))
    if garnish:
        w = art_wheel(ORANGE_D, ORANGE, ORANGE_L, pith=(255, 236, 200), r=int(120 * k), seg=9, seed=3)
        L.alpha_composite(w.rotate(-20, expand=True), (int(470 * s), int(20 * s)))
        d = ImageDraw.Draw(L)
        cherry(d, 300 * s, 140 * s, 44 * s, s=s)
    return L


def art_martini(liquid=(226, 232, 206), k=1.0, spoon=True, olives=True):
    """V glass full of clear martini, swirl lines, bar spoon stirring, olive pick"""
    s = S * k; L = Image.new("RGBA", (int(800 * s), int(900 * s)), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    cx, top = 400 * s, 200 * s
    rim = 340 * s; depth = 380 * s
    d.polygon([(cx - rim + 14 * s, top + 8 * s), (cx + rim - 14 * s, top + 8 * s), (cx, top + depth)], fill=liquid)
    d.ellipse((cx - rim + 14 * s, top - 26 * s, cx + rim - 14 * s, top + 30 * s), fill=tuple(min(255, c + 18) for c in liquid))
    for i, r in enumerate((260, 190, 120)):  # swirl
        d.arc((cx - r * s, top - 18 * s - i * 2 * s, cx + r * s, top + 26 * s), 200, 340, fill=(255, 255, 245), width=int(6 * s))
    if olives:
        d.line((cx - 120 * s, top - 150 * s, cx + 20 * s, top + 220 * s), fill=(200, 170, 110), width=int(9 * s))
        for t in (.45, .62, .79):
            x = cx - 120 * s + 140 * s * t; y = top - 150 * s + 370 * s * t
            olive(d, x, y, 46 * s, 36 * s)
    if spoon:  # twisted bar spoon going into the drink
        x0, y0, x1, y1 = cx + 250 * s, top - 110 * s, cx + 90 * s, top + 140 * s
        d.line((x0, y0, x1, y1), fill=STEEL, width=int(14 * s))
        for j in range(12):
            t = j / 12
            x = x0 + (x1 - x0) * t; y = y0 + (y1 - y0) * t
            d.ellipse((x - 10 * s, y - 5 * s, x + 10 * s, y + 5 * s), fill=STEEL_L)
        d.ellipse((x0 - 22 * s, y0 - 22 * s, x0 + 22 * s, y0 + 22 * s), fill=STEEL_D)
    d.line([(cx - rim, top), (cx, top + depth), (cx + rim, top)], fill=CREAM, width=int(9 * s))
    d.ellipse((cx - rim, top - 34 * s, cx + rim, top + 34 * s), outline=CREAM, width=int(8 * s))
    d.line((cx, top + depth, cx, top + depth + 260 * s), fill=CREAM, width=int(14 * s))
    d.ellipse((cx - 170 * s, top + depth + 245 * s, cx + 170 * s, top + depth + 290 * s), fill=CREAM)
    d.line((cx - rim * .62, top + 50 * s, cx - rim * .32, top + 170 * s), fill=(255, 255, 250), width=int(12 * s))
    return L


def hurricane_profile(t):
    # half-width (in local px) of a hurricane glass along height t in [0,1]
    pts = [(0, 170), (.2, 150), (.45, 118), (.7, 160), (.88, 168), (1.0, 120)]
    for (t0, w0), (t1, w1) in zip(pts, pts[1:]):
        if t0 <= t <= t1:
            u = (t - t0) / (t1 - t0); u = (1 - math.cos(math.pi * u)) / 2
            return w0 + (w1 - w0) * u
    return 120


def art_hurricane(liquid=(250, 236, 180), k=1.0, garnish=True):
    s = S * k; L = Image.new("RGBA", (int(640 * s), int(1080 * s)), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    cx, top, hgt = 300 * s, 230 * s, 620 * s
    left = [(cx - hurricane_profile(i / 40) * s, top + hgt * i / 40) for i in range(41)]
    right = [(cx + hurricane_profile(i / 40) * s, top + hgt * i / 40) for i in range(41)][::-1]
    inner = [(x + 12 * s, y) for x, y in left] + [(x - 12 * s, y) for x, y in right]
    d.polygon(inner, fill=liquid)
    rr = random.Random(11)
    # creamy dome of crushed ice above rim
    d.ellipse((cx - 175 * s, top - 70 * s, cx + 175 * s, top + 50 * s), fill=(255, 248, 222))
    for _ in range(26):
        x = rr.uniform(cx - 150 * s, cx + 150 * s); y = rr.uniform(top - 60 * s, top + 20 * s); r = rr.uniform(14, 26) * s
        d.rounded_rectangle((x - r, y - r * .8, x + r, y + r * .8), int(8 * s), fill=(255, 252, 240), outline=(236, 222, 190), width=int(2 * s))
    for _ in range(50):  # texture inside
        x = rr.uniform(cx - 100 * s, cx + 100 * s); y = rr.uniform(top + 60 * s, top + hgt - 40 * s); r = rr.uniform(4, 9) * s
        d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 246, 210))
    d.line(left, fill=CREAM, width=int(10 * s)); d.line(right, fill=CREAM, width=int(10 * s))
    d.line((cx, top + hgt, cx, top + hgt + 120 * s), fill=CREAM, width=int(30 * s))
    d.ellipse((cx - 150 * s, top + hgt + 100 * s, cx + 150 * s, top + hgt + 150 * s), fill=CREAM)
    d.line([(cx - 120 * s, top + 60 * s), (cx - 96 * s, top + 220 * s)], fill=(255, 255, 250), width=int(12 * s))
    d.line([(cx - 130 * s, top + 470 * s), (cx - 118 * s, top + 560 * s)], fill=(255, 255, 250), width=int(12 * s))
    if garnish:
        # straw
        d.line((cx + 40 * s, top + 40 * s, cx + 150 * s, top - 230 * s), fill=(214, 60, 50), width=int(22 * s))
        # pineapple wedge on rim
        wx, wy = cx - 150 * s, top - 40 * s
        d.pieslice((wx - 150 * s, wy - 150 * s, wx + 150 * s, wy + 150 * s), 200, 300, fill=PINE_RIND)
        d.pieslice((wx - 132 * s, wy - 132 * s, wx + 132 * s, wy + 132 * s), 200, 300, fill=PINE)
        for a in (215, 235, 255, 275):
            ar = math.radians(a)
            d.line((wx + 30 * s * math.cos(ar), wy + 30 * s * math.sin(ar), wx + 120 * s * math.cos(ar), wy + 120 * s * math.sin(ar)), fill=PINE_L, width=int(6 * s))
        from mj_art import draw_leaf
        draw_leaf(d, wx - 40 * s, wy - 190 * s, 140 * s, 30 * s, -1.9, col=(70, 150, 70), vein=(130, 200, 120))
        cherry(d, cx + 60 * s, top - 60 * s, 40 * s, s=s)
    return L


# ---------------- objects ----------------
def art_egg():
    """whole eggs + a cracked shell pouring egg white"""
    L = Image.new("RGBA", (880 * S, 760 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    SHELL = (240, 214, 176); SHELL_D = (214, 182, 140)
    for (cx, cy, rx, ry, a) in [(250, 520, 170, 220, -12), (520, 600, 140, 180, 18)]:
        e = Image.new("RGBA", L.size, (0, 0, 0, 0)); ed = ImageDraw.Draw(e)
        ed.ellipse(((cx - rx) * S, (cy - ry) * S, (cx + rx) * S, (cy + ry) * S), fill=SHELL)
        ed.ellipse(((cx - rx * .6) * S, (cy - ry * .7) * S, (cx - rx * .15) * S, (cy - ry * .2) * S), fill=(252, 236, 210))
        ed.chord(((cx - rx) * S, (cy - ry) * S, (cx + rx) * S, (cy + ry) * S), 20, 160, fill=SHELL_D)
        L.alpha_composite(e.rotate(a, center=(cx * S, cy * S), resample=Image.BICUBIC))
    d = ImageDraw.Draw(L)
    # cracked half shell, top right, tipping
    hx, hy = 680, 220
    d.chord(((hx - 150) * S, (hy - 120) * S, (hx + 150) * S, (hy + 160) * S), 0, 180, fill=SHELL)
    zz = [((hx - 150 + i * 30) * S, (hy + 20 + (14 if i % 2 else -14)) * S) for i in range(11)]
    d.polygon(zz + [((hx + 150) * S, (hy + 40) * S), ((hx - 150) * S, (hy + 40) * S)], fill=(0, 0, 0, 0))
    d.line(zz, fill=SHELL_D, width=6 * S)
    d.ellipse(((hx - 60) * S, (hy + 50) * S, (hx + 40) * S, (hy + 120) * S), fill=(214, 120, 30))  # yolk stays in shell
    # stream of egg white
    WHITE = (250, 250, 240)
    d.line([((hx - 110) * S, (hy + 40) * S), ((hx - 170) * S, (hy + 160) * S), ((hx - 190) * S, (hy + 300) * S)], fill=WHITE, width=34 * S, joint="curve")
    d.ellipse(((hx - 230) * S, (hy + 280) * S, (hx - 150) * S, (hy + 360) * S), fill=WHITE)
    for (x, y, r) in [(hx - 240, hy + 220, 12), (hx - 140, hy + 250, 9), (hx - 260, hy + 300, 8)]:
        d.ellipse(((x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S), fill=WHITE)
    return L


def art_shaker(k=1.0):
    s = S * k; L = Image.new("RGBA", (int(360 * s), int(760 * s)), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    cx = 180 * s
    d.polygon([(cx - 150 * s, 300 * s), (cx + 150 * s, 300 * s), (cx + 120 * s, 740 * s), (cx - 120 * s, 740 * s)], fill=STEEL)
    d.polygon([(cx - 140 * s, 300 * s), (cx + 140 * s, 300 * s), (cx + 120 * s, 200 * s), (cx - 120 * s, 200 * s)], fill=STEEL_D)
    d.polygon([(cx - 110 * s, 200 * s), (cx + 110 * s, 200 * s), (cx + 50 * s, 90 * s), (cx - 50 * s, 90 * s)], fill=STEEL)
    d.rounded_rectangle((cx - 56 * s, 30 * s, cx + 56 * s, 100 * s), int(20 * s), fill=STEEL_D)
    d.rectangle((cx - 150 * s, 330 * s, cx + 150 * s, 350 * s), fill=STEEL_D)
    d.line((cx - 90 * s, 380 * s, cx - 72 * s, 700 * s), fill=STEEL_L, width=int(18 * s))
    return L


def art_shake_scene():
    """shaker splashing foam into a sour glass"""
    L = Image.new("RGBA", (980 * S, 820 * S), (0, 0, 0, 0))
    sh = art_shaker(.9).rotate(28, expand=True, resample=Image.BICUBIC)
    L.alpha_composite(sh, (20 * S, 0))
    g = art_sour(.72, garnish=False)
    L.alpha_composite(g, (420 * S, 260 * S))
    d = ImageDraw.Draw(L)
    for (x, y, r) in [(420, 230, 20), (470, 200, 14), (520, 250, 12), (380, 280, 10), (560, 190, 9)]:
        d.ellipse(((x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S), fill=FOAM)
    return L


def art_mixing_vs_shaker():
    """mixing glass + bar spoon with a green check, shaker with a red cross"""
    L = Image.new("RGBA", (980 * S, 820 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    # mixing glass (left)
    x0, x1, top, bot = 60 * S, 440 * S, 260 * S, 780 * S
    d.rectangle((x0 + 14 * S, top + 80 * S, x1 - 14 * S, bot - 20 * S), fill=(214, 222, 200))
    rr = random.Random(2)
    for (cx, cy) in [(150, 380), (300, 360), (220, 500), (350, 560), (140, 640), (290, 690)]:
        a = rr.uniform(-.4, .4); r = 58 * S
        pts = [(cx * S + r * math.cos(a + i * math.pi / 2), cy * S + r * math.sin(a + i * math.pi / 2)) for i in range(4)]
        d.polygon(pts, fill=(240, 246, 236)); d.line(pts + [pts[0]], fill=(255, 255, 255), width=5 * S)
    d.line([(x0, top), (x0 + 10 * S, bot), (x1 - 10 * S, bot), (x1, top)], fill=CREAM, width=12 * S)
    d.ellipse((x0, top - 24 * S, x1, top + 24 * S), outline=CREAM, width=9 * S)
    d.polygon([(x1 - 10 * S, top - 10 * S), (x1 + 40 * S, top - 30 * S), (x1 + 10 * S, top + 20 * S)], fill=CREAM)
    sx0, sy0, sx1, sy1 = 380 * S, 40 * S, 250 * S, 560 * S
    d.line((sx0, sy0, sx1, sy1), fill=STEEL, width=16 * S)
    for j in range(14):
        t = j / 14
        d.ellipse((sx0 + (sx1 - sx0) * t - 11 * S, sy0 + (sy1 - sy0) * t - 6 * S, sx0 + (sx1 - sx0) * t + 11 * S, sy0 + (sy1 - sy0) * t + 6 * S), fill=STEEL_L)
    d.ellipse((sx0 - 24 * S, sy0 - 24 * S, sx0 + 24 * S, sy0 + 24 * S), fill=STEEL_D)
    d.arc((120 * S, 180 * S, 380 * S, 300 * S), 160, 380, fill=(255, 255, 255), width=8 * S)
    # check badge
    d.ellipse((40 * S, 60 * S, 200 * S, 220 * S), fill=(120, 170, 60))
    d.line([(80 * S, 140 * S), (112 * S, 176 * S), (166 * S, 100 * S)], fill=CREAM, width=18 * S, joint="curve")
    # shaker (right)
    sh = art_shaker(.85)
    L.alpha_composite(sh, (620 * S, 160 * S))
    d = ImageDraw.Draw(L)
    d.ellipse((760 * S, 40 * S, 920 * S, 200 * S), fill=(200, 60, 50))
    d.line((800 * S, 80 * S, 880 * S, 160 * S), fill=CREAM, width=18 * S)
    d.line((880 * S, 80 * S, 800 * S, 160 * S), fill=CREAM, width=18 * S)
    return L


def art_olive_pick():
    """three olives on a pick + loose olives + a lemon peel twist"""
    L = Image.new("RGBA", (900 * S, 760 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.line((90 * S, 120 * S, 780 * S, 520 * S), fill=(214, 180, 110), width=18 * S)
    d.polygon([(780 * S, 520 * S), (830 * S, 560 * S), (770 * S, 540 * S)], fill=(214, 180, 110))
    for i in range(3):
        t = .25 + i * .22
        olive(d, (90 + 690 * t) * S, (120 + 400 * t) * S, 110 * S, 86 * S)
    olive(d, 170 * S, 600 * S, 90 * S, 70 * S)
    olive(d, 360 * S, 680 * S, 80 * S, 62 * S)
    # lemon peel twist
    pts = [((560 + 110 * math.cos(t / 6)) * S + t * 9 * S, (640 + 40 * math.sin(t / 2.2)) * S) for t in range(0, 34)]
    d.line(pts, fill=LEMON_D, width=40 * S, joint="curve")
    d.line(pts, fill=LEMON, width=26 * S, joint="curve")
    return L


def art_book(year="1888", title="MARTINI", sub="BARMEN KİTABI"):
    """old open bar manual with the recipe page"""
    L = Image.new("RGBA", (920 * S, 700 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.polygon([(40 * S, 120 * S), (460 * S, 160 * S), (880 * S, 120 * S), (880 * S, 660 * S), (460 * S, 690 * S), (40 * S, 660 * S)], fill=(120, 60, 40))
    d.polygon([(70 * S, 110 * S), (460 * S, 150 * S), (460 * S, 660 * S), (70 * S, 630 * S)], fill=(242, 232, 206))
    d.polygon([(460 * S, 150 * S), (850 * S, 110 * S), (850 * S, 630 * S), (460 * S, 660 * S)], fill=(236, 224, 196))
    d.line((460 * S, 150 * S, 460 * S, 660 * S), fill=(200, 180, 150), width=6 * S)
    f = F(BEBAS, 130); tw = d.textlength(year, font=f)
    d.text((265 * S - tw / 2, 200 * S), year, font=f, fill=(170, 50, 50))
    f2 = F(BEBAS, 50); tw = d.textlength(sub, font=f2)
    d.text((265 * S - tw / 2, 360 * S), sub, font=f2, fill=INK)
    for i in range(4):
        y = (450 + i * 40) * S
        d.line((120 * S, y, (410 if i % 2 else 360) * S, y), fill=(150, 136, 116), width=9 * S)
    f3 = F(BEBAS, 92); tw = d.textlength(title, font=f3)
    d.text((655 * S - tw / 2, 170 * S), title, font=f3, fill=INK)
    for i, t in enumerate(["OLD TOM CİN", "TATLI VERMUT"]):
        f4 = F(BEBAS, 54); tw = d.textlength(t, font=f4)
        d.rounded_rectangle((655 * S - tw / 2 - 16 * S, (300 + i * 90) * S, 655 * S + tw / 2 + 16 * S, (370 + i * 90) * S), 14 * S, fill=(255, 210, 110))
        d.text((655 * S - tw / 2, (306 + i * 90) * S), t, font=f4, fill=INK)
    for i in range(3):
        y = (500 + i * 40) * S
        d.line((520 * S, y, (800 if i % 2 else 760) * S, y), fill=(150, 136, 116), width=9 * S)
    return L


def art_coconut():
    L = Image.new("RGBA", (880 * S, 720 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    BR = (110, 70, 40); BR_D = (80, 50, 28)
    # whole coconut behind
    d.ellipse((480 * S, 60 * S, 840 * S, 400 * S), fill=BR)
    rr = random.Random(6)
    for _ in range(60):
        x = rr.uniform(510, 810) * S; y = rr.uniform(90, 370) * S
        d.line((x, y, x + rr.uniform(-20, 20) * S, y + rr.uniform(10, 30) * S), fill=BR_D, width=4 * S)
    for (x, y) in [(620, 150), (680, 140), (650, 200)]:
        d.ellipse(((x - 16) * S, (y - 16) * S, (x + 16) * S, (y + 16) * S), fill=BR_D)
    # cracked half, cream flesh (own layer so the clearing does not cut the whole coconut)
    H_ = Image.new("RGBA", L.size, (0, 0, 0, 0)); d = ImageDraw.Draw(H_)
    cx, cy = 340 * S, 420 * S
    d.ellipse((cx - 300 * S, cy - 170 * S, cx + 300 * S, cy + 250 * S), fill=BR)
    d.rectangle((cx - 320 * S, cy - 190 * S, cx + 320 * S, cy + 30 * S), fill=(0, 0, 0, 0))
    d.ellipse((cx - 300 * S, cy - 110 * S, cx + 300 * S, cy + 110 * S), fill=(250, 248, 240))
    d.ellipse((cx - 250 * S, cy - 80 * S, cx + 250 * S, cy + 80 * S), fill=(236, 230, 214))
    d.ellipse((cx - 210 * S, cy - 60 * S, cx + 210 * S, cy + 60 * S), fill=(252, 250, 244))
    for _ in range(40):
        x = rr.uniform(-280, 280); y = rr.uniform(40, 240)
        if (x / 300) ** 2 + ((y - 40) / 210) ** 2 < .9:
            d.line((cx + x * S, cy + y * S, cx + (x + rr.uniform(-15, 15)) * S, cy + (y + 20) * S), fill=BR_D, width=4 * S)
    L.alpha_composite(H_)
    return L


def art_can(k=1.0, label="KREMA"):
    s = S * k; L = Image.new("RGBA", (int(360 * s), int(460 * s)), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    cx = 180 * s
    d.rectangle((cx - 150 * s, 50 * s, cx + 150 * s, 410 * s), fill=(240, 238, 230))
    d.ellipse((cx - 150 * s, 380 * s, cx + 150 * s, 440 * s), fill=(240, 238, 230))
    d.ellipse((cx - 150 * s, 20 * s, cx + 150 * s, 80 * s), fill=STEEL)
    d.ellipse((cx - 130 * s, 30 * s, cx + 130 * s, 70 * s), fill=STEEL_D)
    d.rectangle((cx - 150 * s, 130 * s, cx + 150 * s, 330 * s), fill=(60, 120, 170))
    d.ellipse((cx - 70 * s, 160 * s, cx + 70 * s, 300 * s), fill=(110, 70, 40))
    d.chord((cx - 70 * s, 160 * s, cx + 70 * s, 300 * s), 200, 340, fill=(250, 248, 240))
    f = F(BEBAS, int(58 * k)); tw = d.textlength(label, font=f)
    d.rectangle((cx - tw / 2 - 12 * s, 340 * s, cx + tw / 2 + 12 * s, 400 * s), fill=(60, 120, 170))
    d.text((cx - tw / 2, 344 * s), label, font=f, fill=CREAM)
    d.line((cx - 120 * s, 90 * s, cx - 120 * s, 380 * s), fill=(255, 255, 255), width=int(12 * s))
    return L


def art_plaque(l1="BARRACHINA", l2="1963", l3="PIÑA COLADA"):
    """stone wall plaque"""
    L = Image.new("RGBA", (860 * S, 760 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for row in range(5):  # wall bricks behind
        for col in range(5):
            x = 20 + col * 170 + (85 if row % 2 else 0); y = 40 + row * 140
            d.rounded_rectangle((x * S, y * S, (x + 160) * S, (y + 130) * S), 10 * S, fill=(214, 150, 110) if (row + col) % 2 else (200, 136, 98))
    d.rounded_rectangle((110 * S, 120 * S, 750 * S, 640 * S), 30 * S, fill=(120, 116, 110))
    d.rounded_rectangle((135 * S, 145 * S, 725 * S, 615 * S), 22 * S, fill=(176, 170, 160))
    for (x, y) in [(165, 175), (695, 175), (165, 585), (695, 585)]:
        d.ellipse(((x - 14) * S, (y - 14) * S, (x + 14) * S, (y + 14) * S), fill=(110, 104, 96))
    f = F(BEBAS, 92); tw = d.textlength(l1, font=f)
    d.text((430 * S - tw / 2, 190 * S), l1, font=f, fill=INK)
    f2 = F(BEBAS, 170); tw = d.textlength(l2, font=f2)
    d.text((430 * S - tw / 2, 290 * S), l2, font=f2, fill=(150, 40, 34))
    f3 = F(BEBAS, 80); tw = d.textlength(l3, font=f3)
    d.text((430 * S - tw / 2, 485 * S), l3, font=f3, fill=INK)
    return L


EMOJI_FONT = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"


def emoji_img(ch, px):
    f = ImageFont.truetype(EMOJI_FONT, 109)
    t = Image.new("RGBA", (160, 160), (0, 0, 0, 0))
    ImageDraw.Draw(t).text((10, 10), ch, font=f, embedded_color=True)
    t = t.crop(t.getbbox())
    return t.resize((px, int(px * t.height / t.width)), Image.LANCZOS)


def bubble_emoji(img, l1, l2, l3, c1, c3, emoji, tilt=2, size=150):
    """same as kk3.bubble but appends a colour emoji after line 3"""
    INK_ = (34, 24, 20)
    bub = Image.new("RGBA", (980 * S, 560 * S), (0, 0, 0, 0)); bd = ImageDraw.Draw(bub)
    bx0, by0, bx1, by1 = 20 * S, 20 * S, 950 * S, 420 * S
    bd.rounded_rectangle((bx0, by0, bx1, by1), 60 * S, fill=CREAM, outline=INK_, width=7 * S)
    bd.polygon([(250 * S, by1 - 6 * S), (330 * S, 540 * S), (380 * S, by1 - 6 * S)], fill=CREAM)
    bd.line([(250 * S, by1), (330 * S, 540 * S), (380 * S, by1)], fill=INK_, width=7 * S)
    bd.text((70 * S, 45 * S), l1, font=F(BEBAS, 86), fill=c1)
    s = size; f = F(BEBAS, s)
    while max(bd.textlength(l2, font=f), bd.textlength(l3, font=f) + s * 1.15 * S) > 820 * S:
        s -= 4; f = F(BEBAS, s)
    bd.text((70 * S, 130 * S), l2, font=f, fill=INK_)
    bd.text((70 * S, 262 * S), l3, font=f, fill=c3)
    em = emoji_img(emoji, int(s * .95 * S))
    ex = int(70 * S + bd.textlength(l3, font=f) + 22 * S)
    bub.alpha_composite(em, (ex, int(262 * S + s * .12 * S)))
    shadow = Image.new("RGBA", bub.size, (0, 0, 0, 0))
    shadow.paste((0, 0, 0, 150), (0, 0), bub)
    shadow = shadow.filter(ImageFilter.GaussianBlur(14 * S)).rotate(tilt, expand=True, resample=Image.BICUBIC)
    bub = bub.rotate(tilt, expand=True, resample=Image.BICUBIC)
    img.alpha_composite(shadow, (int(60 * S), int(178 * S)))
    img.alpha_composite(bub, (int(45 * S), int(160 * S)))
