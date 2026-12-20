"""New flat illustrations (2026-12-02): Caipirinha, Sazerac, Bloody Mary."""
from kk5 import *

LIME = (150, 196, 70); LIME_L = (205, 228, 140); LIME_D = (70, 110, 35)
TOM = (220, 50, 40); TOM_D = (160, 26, 22); TOM_L = (250, 120, 96); SEED = (250, 220, 150)
GRAPE = (150, 96, 190); GRAPE_D = (90, 50, 120); GRAPE_L = (214, 176, 236)
GARLIC = (250, 244, 232); GARLIC_D = (220, 206, 186)
HONEY = (236, 168, 40); HONEY_L = (250, 206, 100)
CELERY = (150, 196, 90); CELERY_D = (100, 150, 60)


def garlic_clove(d, cx, cy, l, ang, s=S):
    """single garlic clove (crescent teardrop)"""
    pts = []
    for i in range(41):
        t = i / 40 * 2 * math.pi
        x = math.cos(t) * l * .5; y = math.sin(t) * l * .32 * (1 - .55 * math.cos(t))
        pts.append((x, y))
    def tr(p):
        x, y = p; return (cx + x * math.cos(ang) - y * math.sin(ang), cy + x * math.sin(ang) + y * math.cos(ang))
    d.polygon([tr(p) for p in pts], fill=GARLIC, outline=GARLIC_D)
    d.line([tr((-l * .4, 0)), tr((l * .45, -l * .02))], fill=GARLIC_D, width=int(4 * s))
    d.line([tr((l * .48, 0)), tr((l * .62, -l * .04))], fill=(200, 180, 150), width=int(8 * s))


def garlic_bulb(d, cx, cy, r):
    for dx in (-.55, .55, -.25, .25, 0):
        d.ellipse((cx + dx * r - r * .55, cy - r * .7, cx + dx * r + r * .55, cy + r * .75), fill=GARLIC, outline=GARLIC_D, width=4 * S)
    d.polygon([(cx - r * .18, cy - r * .6), (cx, cy - r * 1.3), (cx + r * .18, cy - r * .6)], fill=GARLIC_D)
    for dx in (-.3, 0, .3):
        d.line((cx + dx * r, cy + r * .7, cx + dx * r * 1.2, cy + r * .9), fill=(190, 170, 140), width=5 * S)


# ---------------- backdrops ----------------
def backdrop_tomato(img, cx, cy, R):
    """giant tomato cross-section"""
    lw = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lw)
    cx, cy, R = cx * S, cy * S, R * S
    d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=TOM_D)
    d.ellipse((cx - R * .95, cy - R * .95, cx + R * .95, cy + R * .95), fill=TOM)
    rr = random.Random(4)
    n = 5
    for i in range(n):
        a = i * 2 * math.pi / n + .3
        lx = cx + R * .52 * math.cos(a); ly = cy + R * .52 * math.sin(a)
        d.ellipse((lx - R * .27, ly - R * .27, lx + R * .27, ly + R * .27), fill=TOM_L)
        for _ in range(9):
            b = rr.uniform(0, 2 * math.pi); q = rr.uniform(0, R * .18)
            x = lx + q * math.cos(b); y = ly + q * math.sin(b)
            d.ellipse((x - 10 * S, y - 15 * S, x + 10 * S, y + 15 * S), fill=SEED)
    d.ellipse((cx - R * .2, cy - R * .2, cx + R * .2, cy + R * .2), fill=(240, 110, 90))
    for i in range(n):
        a = i * 2 * math.pi / n + .3 + math.pi / n
        d.line((cx, cy, cx + R * .9 * math.cos(a), cy + R * .9 * math.sin(a)), fill=(240, 100, 80), width=18 * S)
    img.alpha_composite(lw)


def grape(d, x, y, r, col=GRAPE, hi=GRAPE_L, dark=GRAPE_D):
    d.ellipse((x - r, y - r, x + r, y + r), fill=dark)
    d.ellipse((x - r * .92, y - r * .92, x + r * .86, y + r * .86), fill=col)
    d.ellipse((x - r * .55, y - r * .6, x - r * .15, y - r * .2), fill=hi)


def backdrop_grapes(img, cx, cy, R):
    """giant grape cluster with a vine leaf"""
    lw = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lw)
    cx, cy, R = cx * S, cy * S, R * S
    from mj_art import draw_leaf
    draw_leaf(d, cx - R * .2, cy - R * .95, R * 1.1, R * .38, -2.6, col=(90, 140, 60), vein=(150, 190, 100))
    d.line((cx, cy - R * 1.1, cx + R * .1, cy - R * .6), fill=(110, 80, 50), width=24 * S)
    r = R * .2
    rows = [(-.55, 5), (-.25, 5), (.05, 4), (.35, 4), (.62, 3), (.85, 2)]
    for (yy, k) in rows:
        for j in range(k):
            x = cx + (j - (k - 1) / 2) * r * 1.75
            grape(d, x, cy + yy * R * 1.25, r)
    img.alpha_composite(lw)


# ---------------- glasses ----------------
def art_caipi(k=1.0, sugar=False):
    """rocks glass packed with crushed ice and lime wedges"""
    s = S * k; L = Image.new("RGBA", (int(700 * s), int(680 * s)), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    x0, x1, top, bot = 70 * s, 630 * s, 150 * s, 640 * s
    d.polygon([(x0 + 12 * s, top + 20 * s), (x0 + 28 * s, bot - 34 * s), (x1 - 28 * s, bot - 34 * s), (x1 - 12 * s, top + 20 * s)], fill=(214, 232, 170))
    rr = random.Random(11)
    # lime wedges at the bottom (muddled)
    for (cx, cy, a) in [(190, 520, .3), (330, 545, 2.8), (470, 515, 1.2), (260, 430, 4.0), (430, 420, 5.5)]:
        R = 80 * s
        d.pieslice((cx * s - R, cy * s - R, cx * s + R, cy * s + R), math.degrees(a), math.degrees(a) + 150, fill=LIME_D)
        d.pieslice((cx * s - R * .86, cy * s - R * .86, cx * s + R * .86, cy * s + R * .86), math.degrees(a) + 6, math.degrees(a) + 144, fill=LIME)
        d.pieslice((cx * s - R * .45, cy * s - R * .45, cx * s + R * .45, cy * s + R * .45), math.degrees(a) + 10, math.degrees(a) + 140, fill=LIME_L)
    # crushed ice chunks
    for _ in range(26):
        cx = rr.uniform(130, 570) * s; cy = rr.uniform(130, 380) * s; r = rr.uniform(30, 50) * s; a = rr.uniform(0, 1.5)
        pts = [(cx + r * math.cos(a + i * 2 * math.pi / 5), cy + r * .8 * math.sin(a + i * 2 * math.pi / 5)) for i in range(5)]
        d.polygon(pts, fill=(238, 246, 236)); d.line(pts + [pts[0]], fill=(255, 255, 255), width=int(4 * s))
    if sugar:
        for _ in range(120):
            x = rr.uniform(x0 + 40 * s, x1 - 40 * s); y = rr.uniform(bot - 120 * s, bot - 50 * s)
            d.ellipse((x - 3 * s, y - 3 * s, x + 3 * s, y + 3 * s), fill=(255, 255, 255))
    for _ in range(26):
        x = rr.uniform(x0 + 40 * s, x1 - 40 * s); y = rr.uniform(top + 260 * s, bot - 60 * s); r = rr.uniform(3, 7) * s
        d.ellipse((x - r, y - r, x + r, y + r), outline=(255, 255, 255), width=int(2 * s))
    d.rectangle((x0 + 28 * s, bot - 38 * s, x1 - 28 * s, bot), fill=(240, 228, 210))
    d.line([(x0, top), (x0 + 28 * s, bot), (x1 - 28 * s, bot), (x1, top)], fill=CREAM, width=int(11 * s))
    d.ellipse((x0, top - 28 * s, x1, top + 28 * s), outline=CREAM, width=int(9 * s))
    d.line((x0 + 50 * s, top + 70 * s, x0 + 70 * s, bot - 90 * s), fill=(255, 255, 250), width=int(12 * s))
    # wedge on the rim
    w = art_wheel(LIME_D, LIME, LIME_L, r=int(95 * k), seg=8, seed=5)
    w = w.crop((0, 0, w.width, w.height // 2 + 4 * S))
    L.alpha_composite(w.rotate(-25, expand=True), (int(450 * s), int(40 * s)))
    return L


def art_sazerac(k=1.0, peel=True):
    """rocks glass, no ice, ruby-amber sazerac, lemon peel on the rim"""
    s = S * k; L = Image.new("RGBA", (int(700 * s), int(640 * s)), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    x0, x1, top, bot = 70 * s, 630 * s, 140 * s, 600 * s
    lt = top + 150 * s
    d.polygon([(x0 + 18 * s, lt), (x0 + 28 * s, bot - 34 * s), (x1 - 28 * s, bot - 34 * s), (x1 - 18 * s, lt)], fill=(184, 70, 40))
    d.ellipse((x0 + 18 * s, lt - 26 * s, x1 - 18 * s, lt + 26 * s), fill=(214, 104, 60))
    d.polygon([(x0 + 40 * s, lt + 40 * s), (x0 + 50 * s, bot - 50 * s), (x0 + 120 * s, bot - 50 * s), (x0 + 110 * s, lt + 40 * s)], fill=(206, 96, 54))
    d.rectangle((x0 + 28 * s, bot - 38 * s, x1 - 28 * s, bot), fill=(240, 228, 210))
    d.line([(x0, top), (x0 + 28 * s, bot), (x1 - 28 * s, bot), (x1, top)], fill=CREAM, width=int(11 * s))
    d.ellipse((x0, top - 28 * s, x1, top + 28 * s), outline=CREAM, width=int(9 * s))
    d.line((x0 + 60 * s, top + 60 * s, x0 + 76 * s, bot - 90 * s), fill=(255, 250, 240), width=int(12 * s))
    if peel:
        d.rounded_rectangle((430 * s, 70 * s, 660 * s, 140 * s), int(34 * s), fill=(250, 214, 60), outline=(214, 170, 30), width=int(6 * s))
    return L


def art_bm(k=1.0, celery=True):
    """highball full of tomato-red bloody mary, ice, celery stalk, lemon wedge"""
    s = S * k; L = Image.new("RGBA", (int(560 * s), int(980 * s)), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    x0, x1, top, bot = 100 * s, 460 * s, 240 * s, 940 * s
    lt = top + 60 * s
    if celery:
        d.polygon([(250 * s, 20 * s), (300 * s, 10 * s), (330 * s, 700 * s), (280 * s, 710 * s)], fill=CELERY_D)
        d.line((275 * s, 30 * s, 300 * s, 700 * s), fill=CELERY, width=int(16 * s))
        from mj_art import draw_leaf
        for (cx, cy, a) in [(230, 40, -2.4), (300, 0, -1.4), (330, 50, -.6)]:
            draw_leaf(d, cx * s, cy * s + 30 * s, 130 * s, 40 * s, a, col=(110, 170, 70), vein=(170, 210, 120))
    d.rectangle((x0 + 12 * s, lt, x1 - 12 * s, bot - 30 * s), fill=(196, 40, 34))
    d.ellipse((x0 + 12 * s, lt - 18 * s, x1 - 12 * s, lt + 18 * s), fill=(226, 80, 60))
    rr = random.Random(9)
    for (cx, cy) in [(200, 380), (350, 370), (270, 520)]:
        a = rr.uniform(-.4, .4); r = 60 * s
        pts = [(cx * s + r * math.cos(a + i * math.pi / 2), cy * s + r * math.sin(a + i * math.pi / 2)) for i in range(4)]
        d.polygon(pts, fill=(236, 120, 100)); d.line(pts + [pts[0]], fill=(250, 170, 150), width=int(5 * s))
    for _ in range(70):  # pepper flecks
        x = rr.uniform(x0 + 30 * s, x1 - 30 * s); y = rr.uniform(lt + 10 * s, bot - 60 * s)
        d.ellipse((x - 3 * s, y - 3 * s, x + 3 * s, y + 3 * s), fill=(110, 20, 18))
    d.rectangle((x0 + 12 * s, bot - 34 * s, x1 - 12 * s, bot), fill=(240, 228, 210))
    d.line([(x0, top), (x0 + 12 * s, bot), (x1 - 12 * s, bot), (x1, top)], fill=CREAM, width=int(11 * s))
    d.ellipse((x0, top - 22 * s, x1, top + 22 * s), outline=CREAM, width=int(8 * s))
    d.line((x0 + 40 * s, top + 70 * s, x0 + 52 * s, bot - 120 * s), fill=(255, 220, 210), width=int(12 * s))
    # celery tip over the rim + lemon wedge
    if celery:
        d.polygon([(268 * s, top - 30 * s), (300 * s, top - 34 * s), (304 * s, top + 40 * s), (272 * s, top + 44 * s)], fill=CELERY_D)
    w = art_wheel((214, 170, 30), (250, 214, 60), (255, 236, 150), r=int(80 * k), seg=8, seed=4)
    w = w.crop((0, 0, w.width, w.height // 2 + 4 * S))
    L.alpha_composite(w.rotate(-20, expand=True), (int(370 * s), int(175 * s)))
    return L


# ---------------- objects ----------------
def art_hotsauce(k=1.0, label="ACI SOS"):
    s = S * k; L = Image.new("RGBA", (int(260 * s), int(620 * s)), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    cx = 130 * s
    d.rounded_rectangle((cx - 30 * s, 10 * s, cx + 30 * s, 90 * s), int(10 * s), fill=(236, 224, 200))
    d.rectangle((cx - 24 * s, 80 * s, cx + 24 * s, 230 * s), fill=(200, 40, 30))
    d.polygon([(cx - 24 * s, 220 * s), (cx - 90 * s, 320 * s), (cx + 90 * s, 320 * s), (cx + 24 * s, 220 * s)], fill=(200, 40, 30))
    d.rounded_rectangle((cx - 90 * s, 310 * s, cx + 90 * s, 610 * s), int(26 * s), fill=(200, 40, 30))
    d.rounded_rectangle((cx - 80 * s, 380 * s, cx + 80 * s, 540 * s), int(14 * s), fill=(246, 234, 214))
    f = F(BEBAS, int(56 * k)); tw = d.textlength(label, font=f)
    d.text((cx - tw / 2, 425 * s), label, font=f, fill=INK)
    d.line((cx - 60 * s, 330 * s, cx - 60 * s, 590 * s), fill=(240, 110, 90), width=int(10 * s))
    return L


def art_tomato(r=300):
    R = r * S; L = Image.new("RGBA", (int(2 * R + 60 * S), int(2 * R + 140 * S)), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    cx, cy = L.width / 2, R + 110 * S
    d.ellipse((cx - R, cy - R * .9, cx + R, cy + R * .9), fill=TOM)
    d.ellipse((cx - R * .7, cy - R * .7, cx - R * .25, cy - R * .3), fill=TOM_L)
    from mj_art import draw_leaf
    for a in (-2.6, -1.9, -1.2, -.5, -3.4):
        draw_leaf(d, cx + 70 * S * math.cos(a), cy - R * .82 + 40 * S * math.sin(a), 150 * S, 40 * S, a, col=(80, 140, 60), vein=(130, 190, 100))
    d.line((cx, cy - R * .85, cx + 20 * S, cy - R * .85 - 90 * S), fill=(80, 130, 50), width=22 * S)
    return L


def art_remedy():
    """home-made remedy: honey jar, garlic bulb, lime halves, cachaça bottle"""
    L = Image.new("RGBA", (920 * S, 760 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    b = art_bottle((240, 240, 232), glass=(200, 220, 214), label="CACHAÇA", cap=(140, 90, 50), h=640)
    L.alpha_composite(b, (40 * S, 60 * S))
    d = ImageDraw.Draw(L)
    # honey jar
    d.rounded_rectangle((330 * S, 330 * S, 610 * S, 720 * S), 50 * S, fill=HONEY)
    d.rounded_rectangle((350 * S, 290 * S, 590 * S, 350 * S), 16 * S, fill=(170, 110, 60))
    d.rounded_rectangle((360 * S, 460 * S, 580 * S, 590 * S), 14 * S, fill=(246, 234, 214))
    f = F(BEBAS, 76); tw = d.textlength("BAL", font=f)
    d.text((470 * S - tw / 2, 478 * S), "BAL", font=f, fill=INK)
    d.line((360 * S, 380 * S, 366 * S, 680 * S), fill=HONEY_L, width=14 * S)
    garlic_bulb(d, 760 * S, 620 * S, 110 * S)
    for (x, y, ang) in [(650 * S, 400 * S, .4)]:
        garlic_clove(d, x, y, 120 * S, ang)
    # lime half
    w = art_wheel(LIME_D, LIME, LIME_L, r=105, seg=8, seed=8)
    L.alpha_composite(w, (650 * S, 160 * S))
    return L


def art_cognac():
    b = art_bottle((196, 112, 40), glass=(214, 170, 110), label="COGNAC", cap=(40, 30, 20), round_=True, h=620, label_col=(246, 234, 214))
    L = Image.new("RGBA", (b.width + 300 * S, b.height), (0, 0, 0, 0))
    L.alpha_composite(b, (0, 0))
    d = ImageDraw.Draw(L)
    r = 42 * S
    bx, by = b.width + 110 * S, b.height - 260 * S
    for (dx, dy) in [(-1, 0), (0, 0), (1, 0), (-.5, .85), (.5, .85), (0, 1.7), (-.5, -.85), (.5, -.85)]:
        grape(d, bx + dx * r * 1.8, by + dy * r * 1.8, r)
    d.line((bx, by - 3.2 * r, bx + 20 * S, by - 2 * r), fill=(110, 80, 50), width=12 * S)
    return L


def art_dead_vine():
    """withered grape cluster + phylloxera bug under a magnifier"""
    L = Image.new("RGBA", (900 * S, 760 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    from mj_art import draw_leaf
    d.line((120 * S, 60 * S, 360 * S, 140 * S), fill=(110, 80, 50), width=22 * S)
    draw_leaf(d, 200 * S, 160 * S, 260 * S, 90 * S, 2.4, col=(150, 120, 60), vein=(190, 160, 100))
    r = 46 * S; cx, cy = 340 * S, 260 * S
    for (yy, k) in [(0, 4), (1, 4), (2, 3), (3, 2), (4, 1)]:
        for j in range(k):
            grape(d, cx + (j - (k - 1) / 2) * r * 1.8, cy + yy * r * 1.6, r * (.85 if (j + yy) % 2 else .75),
                  col=(120, 96, 80), hi=(160, 136, 116), dark=(80, 60, 50))
    # magnifier
    mx, my, mr = 640 * S, 480 * S, 170 * S
    d.line((mx + mr * .7, my + mr * .7, mx + mr * 1.5, my + mr * 1.5), fill=(110, 70, 40), width=40 * S)
    d.ellipse((mx - mr, my - mr, mx + mr, my + mr), fill=(232, 240, 236), outline=(60, 60, 64), width=22 * S)
    # bug
    bx, by = mx, my
    for i in (-1, 0, 1):
        d.line((bx - 60 * S, by + i * 34 * S, bx - 110 * S, by + i * 50 * S + 10 * S), fill=(90, 60, 30), width=8 * S)
        d.line((bx + 60 * S, by + i * 34 * S, bx + 110 * S, by + i * 50 * S + 10 * S), fill=(90, 60, 30), width=8 * S)
    d.ellipse((bx - 70 * S, by - 90 * S, bx + 70 * S, by + 90 * S), fill=(214, 170, 60))
    d.ellipse((bx - 40 * S, by - 130 * S, bx + 40 * S, by - 70 * S), fill=(170, 120, 40))
    d.line((bx, by - 80 * S, bx, by + 85 * S), fill=(170, 120, 40), width=6 * S)
    return L


def art_paris_bar():
    """Eiffel tower silhouette behind a 'NEW YORK BAR' sign"""
    L = Image.new("RGBA", (880 * S, 820 * S), (0, 0, 0, 0))
    T = Image.new("RGBA", L.size, (0, 0, 0, 0)); d = ImageDraw.Draw(T)
    tx = 650 * S; IRON = (120, 100, 90)
    def half(sg):
        return [(tx + sg * 6 * S, 0), (tx + sg * 14 * S, 80 * S), (tx + sg * 34 * S, 260 * S), (tx + sg * 60 * S, 400 * S),
                (tx + sg * 100 * S, 560 * S), (tx + sg * 150 * S, 690 * S), (tx + sg * 210 * S, 810 * S)]
    d.polygon(half(-1) + half(1)[::-1], fill=IRON)
    d.rectangle((tx - 90 * S, 386 * S, tx + 90 * S, 410 * S), fill=(90, 74, 66))
    d.rectangle((tx - 50 * S, 250 * S, tx + 50 * S, 268 * S), fill=(90, 74, 66))
    for y in range(90, 560, 34):  # lattice
        w_ = 14 + (y / 560) ** 1.6 * 90
        d.line((tx - w_ * S, y * S, tx + w_ * S, (y + 30) * S), fill=(150, 130, 118), width=3 * S)
        d.line((tx + w_ * S, y * S, tx - w_ * S, (y + 30) * S), fill=(150, 130, 118), width=3 * S)
    m = Image.new("L", T.size, 0); md = ImageDraw.Draw(m)
    md.ellipse((tx - 120 * S, 640 * S, tx + 120 * S, 980 * S), fill=255)
    a = T.split()[3]; a.paste(0, (0, 0), m); T.putalpha(a)
    L.alpha_composite(T); d = ImageDraw.Draw(L)
    # sign
    d.rectangle((90 * S, 380 * S, 120 * S, 800 * S), fill=(60, 50, 46))
    d.rectangle((480 * S, 380 * S, 510 * S, 800 * S), fill=(60, 50, 46))
    d.rounded_rectangle((20 * S, 240 * S, 590 * S, 560 * S), 26 * S, fill=(40, 34, 32))
    d.rounded_rectangle((40 * S, 260 * S, 570 * S, 540 * S), 18 * S, fill=(246, 234, 214))
    f = F(BEBAS, 100); t = "NEW YORK BAR"; tw = d.textlength(t, font=f)
    d.text((305 * S - tw / 2, 280 * S), t, font=f, fill=(170, 50, 50))
    f2 = F(BEBAS, 72); t2 = "PARİS · 1921"; tw = d.textlength(t2, font=f2)
    d.text((305 * S - tw / 2, 420 * S), t2, font=f2, fill=INK)
    return L


# ---------------- Cuba Libre (2026-12-02, replaces Bloody Mary) ----------------
COLA = (70, 30, 18); COLA_L = (120, 60, 34); CAPRED = (200, 40, 36); CAPRED_D = (140, 20, 20)


def backdrop_cap(img, cx, cy, R):
    """giant crimped bottle cap (unbranded)"""
    lw = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lw)
    cx, cy, R = cx * S, cy * S, R * S
    pts = []
    for i in range(84):
        a = i * 2 * math.pi / 84; r = R if i % 2 == 0 else R * .93
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(pts, fill=CAPRED_D)
    d.ellipse((cx - R * .88, cy - R * .88, cx + R * .88, cy + R * .88), fill=CAPRED)
    d.ellipse((cx - R * .7, cy - R * .7, cx + R * .7, cy + R * .7), outline=(226, 80, 70), width=14 * S)
    d.ellipse((cx - R * .62, cy - R * .62, cx - R * .1, cy - R * .25), fill=(232, 96, 86))
    img.alpha_composite(lw)


def art_cola_glass(k=1.0):
    """highball full of dark cola, ice, fizz, lime wedge"""
    s = S * k; L = Image.new("RGBA", (int(560 * s), int(900 * s)), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    x0, x1, top, bot = 100 * s, 460 * s, 160 * s, 860 * s
    lt = top + 60 * s
    d.rectangle((x0 + 12 * s, lt, x1 - 12 * s, bot - 30 * s), fill=COLA)
    d.ellipse((x0 + 12 * s, lt - 18 * s, x1 - 12 * s, lt + 18 * s), fill=(190, 120, 80))
    rr = random.Random(13)
    for (cx, cy) in [(200, 300), (350, 290), (270, 440), (190, 580), (350, 560)]:
        a = rr.uniform(-.4, .4); r = 64 * s
        pts = [(cx * s + r * math.cos(a + i * math.pi / 2), cy * s + r * math.sin(a + i * math.pi / 2)) for i in range(4)]
        d.polygon(pts, fill=(150, 90, 60)); d.line(pts + [pts[0]], fill=(214, 160, 120), width=int(5 * s))
    # lime wedge sunk inside
    w = art_wheel(LIME_D, LIME, LIME_L, r=int(70 * k), seg=8, seed=6)
    L.alpha_composite(w.crop((0, 0, w.width, w.height // 2 + 4 * S)).rotate(160, expand=True), (int(160 * s), int(700 * s)))
    d = ImageDraw.Draw(L)
    for _ in range(80):
        x = rr.uniform(x0 + 30 * s, x1 - 30 * s); y = rr.uniform(lt + 10 * s, bot - 60 * s); r = rr.uniform(3, 8) * s
        d.ellipse((x - r, y - r, x + r, y + r), outline=(230, 190, 160), width=int(2 * s))
    d.rectangle((x0 + 12 * s, bot - 34 * s, x1 - 12 * s, bot), fill=(240, 228, 210))
    d.line([(x0, top), (x0 + 12 * s, bot), (x1 - 12 * s, bot), (x1, top)], fill=CREAM, width=int(11 * s))
    d.ellipse((x0, top - 22 * s, x1, top + 22 * s), outline=CREAM, width=int(8 * s))
    d.line((x0 + 40 * s, top + 60 * s, x0 + 52 * s, bot - 120 * s), fill=(255, 236, 220), width=int(12 * s))
    w = art_wheel(LIME_D, LIME, LIME_L, r=int(85 * k), seg=8, seed=3)
    w = w.crop((0, 0, w.width, w.height // 2 + 4 * S))
    L.alpha_composite(w.rotate(-20, expand=True), (int(360 * s), int(95 * s)))
    return L


def art_cola_bottle(k=1.0, text=True):
    """plain unbranded glass soda bottle full of cola"""
    s = S * k; L = Image.new("RGBA", (int(260 * s), int(700 * s)), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    cx = 130 * s
    d.rectangle((cx - 30 * s, 20 * s, cx + 30 * s, 60 * s), fill=CAPRED)
    d.polygon([(cx - 30 * s, 60 * s), (cx + 30 * s, 60 * s), (cx + 40 * s, 230 * s), (cx + 90 * s, 340 * s), (cx + 90 * s, 680 * s),
               (cx - 90 * s, 680 * s), (cx - 90 * s, 340 * s), (cx - 40 * s, 230 * s)], fill=(150, 200, 190))
    d.polygon([(cx - 22 * s, 120 * s), (cx + 22 * s, 120 * s), (cx + 30 * s, 240 * s), (cx + 76 * s, 350 * s), (cx + 76 * s, 664 * s),
               (cx - 76 * s, 664 * s), (cx - 76 * s, 350 * s), (cx - 30 * s, 240 * s)], fill=COLA)
    d.rounded_rectangle((cx - 80 * s, 420 * s, cx + 80 * s, 540 * s), int(14 * s), fill=CAPRED)
    if text:
        f = F(BEBAS, int(64 * k)); tw = d.textlength("KOLA", font=f)
        d.text((cx - tw / 2, 440 * s), "KOLA", font=f, fill=CREAM)
    d.line((cx - 56 * s, 360 * s, cx - 56 * s, 640 * s), fill=(200, 240, 230), width=int(10 * s))
    return L


def art_cuba_flag():
    L = Image.new("RGBA", (900 * S, 760 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rectangle((60 * S, 40 * S, 90 * S, 740 * S), fill=(150, 110, 70))
    x0, y0, x1, y1 = 90 * S, 60 * S, 860 * S, 520 * S
    hh = (y1 - y0) / 5
    for i in range(5):
        d.rectangle((x0, y0 + i * hh, x1, y0 + (i + 1) * hh), fill=(30, 70, 160) if i % 2 == 0 else (246, 240, 228))
    d.polygon([(x0, y0), (x0 + (y1 - y0) * .866, (y0 + y1) / 2), (x0, y1)], fill=(210, 40, 40))
    cx, cy, r = x0 + (y1 - y0) * .3, (y0 + y1) / 2, 70 * S
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5; rr_ = r if i % 2 == 0 else r * .4
        pts.append((cx + rr_ * math.cos(a), cy + rr_ * math.sin(a)))
    d.polygon(pts, fill=(255, 255, 255))
    return L
