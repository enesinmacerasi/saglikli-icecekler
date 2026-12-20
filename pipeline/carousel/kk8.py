"""New flat illustrations (2026-12-04): Dark 'n' Stormy, Gimlet, Irish Coffee."""
from kk7 import *

GING_SKIN = (176, 128, 70); GING_SKIN_D = (130, 90, 46); GING = (246, 222, 140); GING_L = (252, 238, 186); GING_RING = (226, 196, 110)
RUM = (92, 44, 20); RUM_L = (140, 74, 34)
GBEER = (232, 196, 110); GBEER_L = (246, 222, 160)
GIMLET = (214, 226, 160); GIMLET_L = (232, 240, 196)
COFFEE = (56, 30, 16); COFFEE_L = (96, 56, 30); CREAMY = (250, 242, 222)
WATER = (90, 150, 170)


def backdrop_ginger(img, cx, cy, R):
    """giant ginger 'hand': chunky body with knobbly fingers; finger ends cut to show pale yellow flesh"""
    L = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    skin, skin_d = (214, 168, 104), (160, 116, 62)

    def capsule(x0, y0, x1, y1, w, cut=False):
        d.line((x0 * S, y0 * S, x1 * S, y1 * S), fill=skin, width=int(2 * w * S))
        d.ellipse(((x0 - w) * S, (y0 - w) * S, (x0 + w) * S, (y0 + w) * S), fill=skin)
        d.ellipse(((x1 - w) * S, (y1 - w) * S, (x1 + w) * S, (y1 + w) * S), fill=skin)
        n = int(math.hypot(x1 - x0, y1 - y0) // (w * .9))
        ang = math.atan2(y1 - y0, x1 - x0)
        for i in range(1, n):  # skin rings
            t = i / n; px, py = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
            dx, dy = -math.sin(ang) * w * .85, math.cos(ang) * w * .85
            d.arc(((px - w * .3) * S, (py - w * .9) * S, (px + w * .3) * S, (py + w * .9) * S), 0, 360, fill=None) if False else None
            d.line(((px - dx) * S, (py - dy) * S, (px + dx) * S, (py + dy) * S), fill=skin_d, width=6 * S)
        if cut:
            d.ellipse(((x1 - w * .82) * S, (y1 - w * .82) * S, (x1 + w * .82) * S, (y1 + w * .82) * S), fill=GING)
            d.ellipse(((x1 - w * .5) * S, (y1 - w * .5) * S, (x1 + w * .5) * S, (y1 + w * .5) * S), outline=GING_RING, width=6 * S)
            rr = random.Random(int(x1))
            for _ in range(26):
                a_ = rr.uniform(0, 6.28); q = w * .7 * math.sqrt(rr.random())
                ex, ey = x1 + q * math.cos(a_), y1 + q * math.sin(a_)
                d.ellipse(((ex - 4) * S, (ey - 4) * S, (ex + 4) * S, (ey + 4) * S), fill=GING_L)
    r = R
    capsule(cx - .7 * r, cy + .1 * r, cx + .7 * r, cy - .1 * r, .42 * r)            # main body
    capsule(cx - .3 * r, cy - .1 * r, cx - .55 * r, cy - .85 * r, .26 * r, cut=True)  # finger up-left
    capsule(cx + .25 * r, cy - .15 * r, cx + .35 * r, cy - .95 * r, .24 * r, cut=True) # finger up
    capsule(cx + .6 * r, cy, cx + 1.25 * r, cy - .45 * r, .25 * r)                     # finger right
    capsule(cx - .1 * r, cy + .2 * r, cx + .15 * r, cy + .8 * r, .24 * r, cut=True)    # finger down
    capsule(cx - .7 * r, cy + .1 * r, cx - 1.15 * r, cy + .45 * r, .3 * r, cut=True)   # left cut end
    img.alpha_composite(L)


def art_dns(k=1.0, wedge=True):
    """highball: golden ginger beer + ice, dark rum cloud floating on top, lime wedge"""
    s = S * k; L = Image.new("RGBA", (int(600 * s), int(920 * s)), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    x0, x1, top, bot = 100 * s, 460 * s, 180 * s, 880 * s
    lt = top + 50 * s
    d.rectangle((x0 + 12 * s, lt, x1 - 12 * s, bot - 30 * s), fill=GBEER)
    rr = random.Random(5)
    for (cx, cy) in [(190, 420), (350, 470), (265, 600), (185, 720), (350, 730)]:
        a = rr.uniform(-.4, .4); r = 64 * s
        p = [(cx * s + r * math.cos(a + i * math.pi / 2), cy * s + r * math.sin(a + i * math.pi / 2)) for i in range(4)]
        d.polygon(p, fill=(246, 226, 176)); d.line(p + [p[0]], fill=(255, 244, 220), width=int(5 * s))
    for _ in range(80):
        x = rr.uniform(x0 + 30 * s, x1 - 30 * s); y = rr.uniform(lt + 160 * s, bot - 60 * s); r = rr.uniform(3, 9) * s
        d.ellipse((x - r, y - r, x + r, y + r), outline=(255, 240, 200), width=int(2 * s))
    # dark rum "storm cloud" layer, wispy lower edge
    cl = [(x0 + 12 * s, lt)]
    for j in range(21):
        x = x0 + 12 * s + (x1 - x0 - 24 * s) * j / 20
        cl.append((x, lt + 140 * s))
    cl.append((x1 - 12 * s, lt))
    d.polygon(cl, fill=RUM)
    for j in range(6):  # billowy storm-cloud bumps sinking into the ginger beer
        x = x0 + (60 + j * 56) * s; y = lt + (150 + 26 * math.sin(j * 1.7)) * s; r = (38 + 10 * math.sin(j * 2.1)) * s
        d.ellipse((x - r, y - r, x + r, y + r), fill=RUM)
        d.ellipse((x - r * .5, y - r * .7, x + r * .2, y - r * .1), fill=RUM_L)
    d.ellipse((x0 + 12 * s, lt - 18 * s, x1 - 12 * s, lt + 18 * s), fill=RUM_L)
    d.rectangle((x0 + 12 * s, bot - 34 * s, x1 - 12 * s, bot), fill=(240, 228, 210))
    d.line([(x0, top), (x0 + 12 * s, bot), (x1 - 12 * s, bot), (x1, top)], fill=CREAM, width=int(11 * s))
    d.ellipse((x0, top - 22 * s, x1, top + 22 * s), outline=CREAM, width=int(8 * s))
    d.line((x0 + 40 * s, top + 220 * s, x0 + 52 * s, bot - 120 * s), fill=(255, 246, 226), width=int(12 * s))
    if wedge:
        w = art_wheel(LIME_D, LIME, LIME_L, r=int(100 * k), seg=10, seed=6)
        w = w.crop((0, 0, w.width, w.height // 2 + 4 * S))
        L.alpha_composite(w.rotate(-22, expand=True), (int(340 * s), int(70 * s)))
    return L


def art_certificate(name="DARK 'N STORMY", year="1991"):
    L = Image.new("RGBA", (900 * S, 700 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rectangle((60 * S, 60 * S, 840 * S, 640 * S), fill=(246, 236, 210))
    d.rectangle((90 * S, 90 * S, 810 * S, 610 * S), outline=(170, 130, 60), width=10 * S)
    d.rectangle((108 * S, 108 * S, 792 * S, 592 * S), outline=(200, 170, 110), width=4 * S)
    def ctext(t, y, size, col):
        f = F(BEBAS, size)
        while d.textlength(t, font=f) > 640 * S: f = F(BEBAS, f.size // S - 4)
        d.text((450 * S - d.textlength(t, font=f) / 2, y * S), t, font=f, fill=col)
    ctext("MARKA TESCİL BELGESİ", 135, 56, (120, 80, 30))
    ctext(name, 215, 104, INK)
    ctext("®", 330, 110, (170, 50, 50))
    for i in range(3):
        y = (450 + i * 36) * S
        d.line((150 * S, y, (560 if i % 2 else 600) * S, y), fill=(190, 172, 140), width=8 * S)
    # red wax seal with year
    cx, cy, r = 690 * S, 520 * S, 96 * S
    pts = [(cx + (r + (10 * S if i % 2 else 0)) * math.cos(i * math.pi / 12), cy + (r + (10 * S if i % 2 else 0)) * math.sin(i * math.pi / 12)) for i in range(24)]
    d.polygon(pts, fill=(176, 36, 36))
    d.ellipse((cx - r * .72, cy - r * .72, cx + r * .72, cy + r * .72), outline=(230, 120, 110), width=5 * S)
    f = F(BEBAS, 58); tw = d.textlength(year, font=f)
    d.text((cx - tw / 2, cy - 34 * S), year, font=f, fill=CREAM)
    d.polygon([(cx - 60 * S, cy + 80 * S), (cx - 90 * S, cy + 170 * S), (cx - 40 * S, cy + 150 * S), (cx - 20 * S, cy + 95 * S)], fill=(176, 36, 36))
    return L


def art_bermuda_ship():
    L_ = Image.new("RGBA", (900 * S, 740 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L_)
    d.polygon([(90 * S, 470 * S), (810 * S, 470 * S), (720 * S, 620 * S), (180 * S, 620 * S)], fill=(120, 74, 44))
    d.rectangle((90 * S, 455 * S, 810 * S, 485 * S), fill=(86, 52, 32))
    for x in (260, 400, 540, 680):
        d.ellipse(((x - 16) * S, 520 * S, (x + 16) * S, 552 * S), fill=(40, 28, 22))
    for (mx, h, sw) in [(330, 400, 200), (580, 360, 180)]:
        d.rectangle(((mx - 9) * S, (470 - h) * S, (mx + 9) * S, 470 * S), fill=(86, 52, 32))
        d.polygon([((mx - sw / 2) * S, (470 - h + 40) * S), ((mx + sw / 2) * S, (470 - h + 40) * S), ((mx + sw / 2 - 20) * S, (470 - h / 2) * S), ((mx - sw / 2 + 20) * S, (470 - h / 2) * S)], fill=CREAM)
        d.polygon([((mx - sw / 2 - 10) * S, (470 - h / 2 + 15) * S), ((mx + sw / 2 + 10) * S, (470 - h / 2 + 15) * S), ((mx + sw / 2 - 10) * S, 440 * S), ((mx - sw / 2 + 10) * S, 440 * S)], fill=(236, 226, 200))
    d.polygon([(339 * S, 70 * S), (440 * S, 95 * S), (339 * S, 120 * S)], fill=(200, 50, 46))
    # rum barrels on deck
    for bx in (150, 700):
        d.rounded_rectangle(((bx - 45) * S, 370 * S, (bx + 45) * S, 458 * S), 26 * S, fill=(160, 100, 50))
        for yy in (392, 436):
            d.line(((bx - 45) * S, yy * S, (bx + 45) * S, yy * S), fill=(70, 44, 26), width=7 * S)
    for i, y in enumerate((640, 690)):
        pts = [(x * S, (y + 18 * math.sin(x / 45 + i)) * S) for x in range(40, 861, 10)]
        d.line(pts, fill=(110, 180, 190), width=16 * S)
    return L_


def art_gimlet(k=1.0):
    return art_coupe(GIMLET, k=k, garnish="lime")


def art_cordial():
    """old lime-cordial bottle + limes: lime juice preserved with sugar"""
    L = Image.new("RGBA", (880 * S, 760 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    b = art_bottle((170, 200, 90), glass=(110, 150, 90), label="LIME CORDIAL", cap=(196, 160, 80), h=680)
    L.alpha_composite(b, (300 * S, 0))
    for (x, y, r) in [(150, 600, 120), (720, 620, 110)]:
        d.ellipse(((x - r) * S, (y - r * .82) * S, (x + r) * S, (y + r * .82) * S), fill=LIME)
        d.ellipse(((x - r * .55) * S, (y - r * .6) * S, (x - r * .1) * S, (y - r * .3) * S), fill=LIME_L)
        d.ellipse(((x + r * .9) * S, (y - 12) * S, (x + r * 1.05) * S, (y + 12) * S), fill=LIME_D)
    # patent ribbon
    d.rounded_rectangle((40 * S, 60 * S, 330 * S, 170 * S), 20 * S, fill=(196, 50, 46))
    f = F(BEBAS, 70); t = "PATENT"; d.text((185 * S - d.textlength(t, font=f) / 2, 70 * S), t, font=f, fill=CREAM)
    f = F(BEBAS, 40); t = "1867"; d.text((185 * S - d.textlength(t, font=f) / 2, 128 * S), t, font=f, fill=(255, 214, 160))
    return L


def art_savoy(year="1930", t1="THE SAVOY", t2="COCKTAIL BOOK", title="GIMLET", recipe=("1/2 GIN", "1/2 LIME CORDIAL")):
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
    f3 = F(BEBAS, 80); tw = d.textlength(title, font=f3)
    d.text((655 * S - tw / 2, 175 * S), title, font=f3, fill=INK)
    for i, t in enumerate(recipe):
        f4 = F(BEBAS, 48)
        while d.textlength(t, font=f4) > 320 * S: f4 = F(BEBAS, f4.size // S - 4)
        tw = d.textlength(t, font=f4)
        d.rounded_rectangle((655 * S - tw / 2 - 16 * S, (290 + i * 90) * S, 655 * S + tw / 2 + 16 * S, (352 + i * 90) * S), 14 * S, fill=(214, 232, 150))
        d.text((655 * S - tw / 2, (295 + i * 90) * S), t, font=f4, fill=INK)
    for i in range(3):
        y = (500 + i * 40) * S
        d.line((520 * S, y, (800 if i % 2 else 760) * S, y), fill=(150, 136, 116), width=9 * S)
    return L


# ---------------- Irish Coffee ----------------
def art_irish(k=1.0, cream=True):
    """footed Irish-coffee glass with handle: black coffee + thick cream collar"""
    s = S * k; L = Image.new("RGBA", (int(640 * s), int(900 * s)), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    cx = 300 * s
    top, bowl_bot = 120 * s, 600 * s
    rt, rb = 190 * s, 150 * s
    # handle
    d.arc((cx + rb - 40 * s, 230 * s, cx + rb + 150 * s, 520 * s), 280, 90, fill=CREAM, width=int(34 * s))
    bowl = [(cx - rt, top), (cx + rt, top), (cx + rb, bowl_bot - 40 * s), (cx + 90 * s, bowl_bot), (cx - 90 * s, bowl_bot), (cx - rb, bowl_bot - 40 * s)]
    d.polygon(bowl, fill=COFFEE)
    for _ in range(0):
        pass
    if cream:
        d.polygon([(cx - rt + 2 * s, top + 10 * s), (cx + rt - 2 * s, top + 10 * s), (cx + rt - 10 * s, top + 130 * s), (cx - rt + 10 * s, top + 130 * s)], fill=CREAMY)
        d.ellipse((cx - rt, top - 40 * s, cx + rt, top + 50 * s), fill=CREAMY)
        d.ellipse((cx - rt * .6, top - 30 * s, cx + rt * .3, top + 14 * s), fill=(255, 250, 238))
        # soft wavy boundary cream/coffee
        d.line([(cx - rt + 10 * s + (2 * rt - 20 * s) * j / 20, top + (130 + 8 * math.sin(j * 1.3)) * s) for j in range(21)], fill=(226, 200, 160), width=int(10 * s))
    d.line(bowl + [bowl[0]], fill=CREAM, width=int(10 * s))
    # stem + foot
    d.rectangle((cx - 22 * s, bowl_bot - 4 * s, cx + 22 * s, 790 * s), fill=CREAM)
    d.ellipse((cx - 60 * s, bowl_bot - 10 * s, cx + 60 * s, bowl_bot + 40 * s), fill=CREAM)
    d.ellipse((cx - 170 * s, 770 * s, cx + 170 * s, 840 * s), fill=CREAM)
    d.line((cx - rt + 40 * s, top + 170 * s, cx - rb + 30 * s, bowl_bot - 80 * s), fill=(140, 100, 70), width=int(14 * s))
    return L


def backdrop_bean(img, cx, cy, R):
    L = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    coffee_bean(d, cx * S, cy * S, 2 * R * S, 1.45 * R * S, -0.55, col=(132, 80, 44), crease=(62, 34, 18), hi=(176, 116, 70))
    img.alpha_composite(L)


def art_spoon(k=1.0):
    s = S * k; L = Image.new("RGBA", (int(520 * s), int(160 * s)), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((10 * s, 62 * s, 350 * s, 92 * s), int(14 * s), fill=STEEL)
    d.ellipse((320 * s, 20 * s, 510 * s, 140 * s), fill=STEEL)
    d.ellipse((345 * s, 38 * s, 480 * s, 110 * s), fill=STEEL_L)
    return L


def art_flying_boat():
    """1940s flying boat on the water"""
    L = Image.new("RGBA", (940 * S, 640 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    body_c = (226, 230, 234); dark = (150, 160, 170); red = (190, 50, 46)
    # hull
    d.polygon([(90 * S, 330 * S), (700 * S, 300 * S), (860 * S, 330 * S), (880 * S, 360 * S), (700 * S, 420 * S), (300 * S, 440 * S), (120 * S, 400 * S)], fill=body_c)
    d.polygon([(120 * S, 400 * S), (300 * S, 440 * S), (700 * S, 420 * S), (880 * S, 360 * S), (700 * S, 450 * S), (300 * S, 470 * S)], fill=dark)
    # tail fin
    d.polygon([(90 * S, 330 * S), (60 * S, 160 * S), (150 * S, 170 * S), (210 * S, 325 * S)], fill=body_c)
    d.rectangle((40 * S, 250 * S, 220 * S, 270 * S), fill=dark)
    # cockpit + windows
    d.polygon([(760 * S, 308 * S), (820 * S, 300 * S), (850 * S, 328 * S), (780 * S, 330 * S)], fill=(60, 90, 120))
    for x in range(330, 700, 55):
        d.ellipse((x * S, 335 * S, (x + 24) * S, 359 * S), fill=(60, 90, 120))
    d.rectangle((150 * S, 376 * S, 860 * S, 388 * S), fill=red)
    # wing on top with 4 engines
    d.polygon([(260 * S, 222 * S), (860 * S, 200 * S), (870 * S, 250 * S), (260 * S, 268 * S)], fill=(206, 212, 218))
    d.rectangle((520 * S, 250 * S, 545 * S, 305 * S), fill=dark)
    for x in (380, 500, 620, 740):
        d.rounded_rectangle(((x - 40) * S, 236 * S, (x + 50) * S, 284 * S), 22 * S, fill=dark)
        d.ellipse(((x + 46) * S, 222 * S, (x + 62) * S, 298 * S), fill=(90, 96, 104))
    # wing floats
    for x in (360, 800):
        d.line((x * S, 258 * S, x * S, 330 * S), fill=dark, width=8 * S)
        d.ellipse(((x - 34) * S, 322 * S, (x + 34) * S, 350 * S), fill=body_c)
    # water
    for i, y in enumerate((480, 530, 580)):
        pts = [(x * S, (y + 14 * math.sin(x / 40 + i * 1.7)) * S) for x in range(20, 921, 10)]
        d.line(pts, fill=(110, 180, 196) if i % 2 == 0 else (80, 140, 160), width=16 * S)
    # rain streaks (bad weather)
    rr = random.Random(9)
    for _ in range(26):
        x = rr.uniform(40, 900); y = rr.uniform(20, 180)
        d.line((x * S, y * S, (x - 18) * S, (y + 50) * S), fill=(170, 200, 220), width=6 * S)
    return L


def art_carafe():
    L = Image.new("RGBA", (760 * S, 700 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    cx = 340 * S
    glass = (214, 228, 232)
    d.polygon([(cx - 120 * S, 120 * S), (cx + 120 * S, 120 * S), (cx + 230 * S, 520 * S), (cx + 200 * S, 640 * S), (cx - 200 * S, 640 * S), (cx - 230 * S, 520 * S)], fill=glass)
    d.polygon([(cx - 172 * S, 330 * S), (cx + 172 * S, 330 * S), (cx + 212 * S, 520 * S), (cx + 186 * S, 622 * S), (cx - 186 * S, 622 * S), (cx - 212 * S, 520 * S)], fill=COFFEE)
    d.ellipse((cx - 172 * S, 310 * S, cx + 172 * S, 350 * S), fill=COFFEE_L)
    d.rectangle((cx - 132 * S, 90 * S, cx + 132 * S, 130 * S), fill=(60, 50, 44))
    d.polygon([(cx - 132 * S, 90 * S), (cx - 190 * S, 70 * S), (cx - 132 * S, 120 * S)], fill=(60, 50, 44))
    d.arc((cx + 150 * S, 170 * S, cx + 320 * S, 470 * S), 280, 80, fill=(60, 50, 44), width=34 * S)
    d.line((cx - 150 * S, 380 * S, cx - 170 * S, 580 * S), fill=(255, 255, 255), width=14 * S)
    for x in (260, 340, 420):
        d.line([((x + 20 * math.sin(j / 3)) * S, (70 - j * 6) * S) for j in range(10)], fill=(240, 230, 214), width=9 * S, joint="curve")
    for (x, y, a) in [(640, 610, .5), (110, 650, -.3), (690, 520, 1.9), (40, 560, 2.4)]:
        coffee_bean(d, x * S, y * S, 100 * S, 70 * S, a)
    return L


def art_cream_bowl():
    L = Image.new("RGBA", (820 * S, 640 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    # whisk
    d.rounded_rectangle((520 * S, 40 * S, 560 * S, 260 * S), 18 * S, fill=(60, 50, 44))
    for i in range(5):
        x = 470 + i * 25
        d.line([((540 + (x - 540) * math.sin(t / 10 * math.pi)) * S, (250 + t * 16) * S) for t in range(11)], fill=STEEL_L, width=7 * S, joint="curve")
    # cream dome
    d.ellipse((120 * S, 250 * S, 700 * S, 420 * S), fill=CREAMY)
    for (x, y, r) in [(260, 290, 60), (400, 260, 80), (540, 290, 60), (330, 250, 40)]:
        d.ellipse(((x - r) * S, (y - r * .6) * S, (x + r) * S, (y + r * .6) * S), fill=(255, 250, 238))
    # bowl
    d.chord((90 * S, 120 * S, 730 * S, 620 * S), 0, 180, fill=(70, 120, 150))
    d.ellipse((90 * S, 340 * S, 730 * S, 400 * S), fill=(90, 146, 176))
    d.ellipse((130 * S, 345 * S, 690 * S, 390 * S), fill=CREAMY)
    d.line((170 * S, 430 * S, 230 * S, 540 * S), fill=(150, 196, 220), width=14 * S)
    # dripping drizzle on rim
    d.ellipse((600 * S, 380 * S, 640 * S, 440 * S), fill=CREAMY)
    return L


def art_jug(k=1.0):
    """small cream jug (creamer), upright; spout at top-left"""
    s = S * k; L = Image.new("RGBA", (int(360 * s), int(380 * s)), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.arc((230 * s, 90 * s, 350 * s, 280 * s), 270, 90, fill=CREAM, width=int(26 * s))
    d.polygon([(70 * s, 60 * s), (270 * s, 60 * s), (290 * s, 340 * s), (60 * s, 340 * s)], fill=CREAM)
    d.polygon([(70 * s, 60 * s), (20 * s, 30 * s), (110 * s, 50 * s)], fill=CREAM)
    d.ellipse((70 * s, 40 * s, 270 * s, 80 * s), fill=CREAMY)
    d.rectangle((60 * s, 180 * s, 290 * s, 220 * s), fill=(70, 120, 150))
    d.line((100 * s, 100 * s, 92 * s, 320 * s), fill=(255, 255, 255), width=int(12 * s))
    return L


def bubble_s(img, l1, l2, l3, c1, c3, tilt=2, size=124, scale=.86, x=45, y=150):
    """same speech bubble as kk3.bubble, scaled down to leave room for a tall glass + action"""
    INK_ = (34, 24, 20)
    bub = Image.new("RGBA", (980 * S, 560 * S), (0, 0, 0, 0)); bd = ImageDraw.Draw(bub)
    bx0, by0, bx1, by1 = 20 * S, 20 * S, 950 * S, 420 * S
    bd.rounded_rectangle((bx0, by0, bx1, by1), 60 * S, fill=CREAM, outline=INK_, width=7 * S)
    bd.polygon([(250 * S, by1 - 6 * S), (330 * S, 540 * S), (380 * S, by1 - 6 * S)], fill=CREAM)
    bd.line([(250 * S, by1), (330 * S, 540 * S), (380 * S, by1)], fill=INK_, width=7 * S)
    bd.text((70 * S, 45 * S), l1, font=F(BEBAS, 86), fill=c1)
    s = size; f = F(BEBAS, s)
    while max(bd.textlength(l2, font=f), bd.textlength(l3, font=f)) > 820 * S:
        s -= 4; f = F(BEBAS, s)
    bd.text((70 * S, 135 * S), l2, font=f, fill=INK_)
    bd.text((70 * S, 268 * S), l3, font=f, fill=c3)
    bub = bub.resize((int(bub.width * scale), int(bub.height * scale)), Image.LANCZOS)
    shadow = Image.new("RGBA", bub.size, (0, 0, 0, 0)); shadow.paste((0, 0, 0, 150), (0, 0), bub)
    shadow = shadow.filter(ImageFilter.GaussianBlur(14 * S)).rotate(tilt, expand=True, resample=Image.BICUBIC)
    bub = bub.rotate(tilt, expand=True, resample=Image.BICUBIC)
    img.alpha_composite(shadow, (int((x + 15) * S), int((y + 18) * S)))
    img.alpha_composite(bub, (int(x * S), int(y * S)))
