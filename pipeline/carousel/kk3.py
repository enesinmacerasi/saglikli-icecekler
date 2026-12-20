"""Shared helpers (2026-11-29): generic cover scaffold, recipe card, new flat illustrations
(Mai Tai, Espresso Martini, French 75)."""
import math, random, shutil
import kk
from bold import *
from styles import wobble, sk_rect

CREAM = (246, 234, 214)


# ---------------- generic pieces ----------------
def backdrop_wheel(img, rind, pith, flesh, flesh_l, cx=770, cy=940, R=400, n=10, alpha=1.0):
    lw = Image.new("RGBA", img.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lw)
    cx, cy, R = cx * S, cy * S, R * S
    ld.ellipse((cx - R, cy - R, cx + R, cy + R), fill=rind)
    ld.ellipse((cx - R * .92, cy - R * .92, cx + R * .92, cy + R * .92), fill=pith)
    for i in range(n):
        a0 = i * 2 * math.pi / n + 0.06; a1 = (i + 1) * 2 * math.pi / n - 0.06
        pts = [(cx + 30 * S * math.cos((a0 + a1) / 2), cy + 30 * S * math.sin((a0 + a1) / 2))]
        pts += [(cx + R * .85 * math.cos(a0 + (a1 - a0) * j / 16), cy + R * .85 * math.sin(a0 + (a1 - a0) * j / 16)) for j in range(17)]
        ld.polygon(pts, fill=flesh)
        rr = random.Random(i)
        for _ in range(40):
            a = rr.uniform(a0 + .04, a1 - .04); r0 = rr.uniform(60 * S, R * .8); r1 = min(R * .83, r0 + rr.uniform(15, 50) * S)
            ld.line((cx + r0 * math.cos(a), cy + r0 * math.sin(a), cx + r1 * math.cos(a), cy + r1 * math.sin(a)), fill=flesh_l, width=int(rr.uniform(3, 7) * S))
    if alpha < 1:
        lw.putalpha(lw.split()[3].point(lambda v: int(v * alpha)))
    img.alpha_composite(lw)


def motion(d, bx, by, col, angs=(-0.5, 0, 0.5)):
    for a in angs:
        d.line((bx * S + 20 * S * math.cos(a), by * S + 20 * S * math.sin(a), bx * S + 75 * S * math.cos(a), by * S + 75 * S * math.sin(a)), fill=col, width=8 * S)


def bubble(img, l1, l2, l3, c1, c3, tilt=2, size=124):
    INK_ = (34, 24, 20)
    bub = Image.new("RGBA", (980 * S, 560 * S), (0, 0, 0, 0)); bd = ImageDraw.Draw(bub)
    bx0, by0, bx1, by1 = 20 * S, 20 * S, 950 * S, 420 * S
    bd.rounded_rectangle((bx0, by0, bx1, by1), 60 * S, fill=CREAM, outline=INK_, width=7 * S)
    bd.polygon([(250 * S, by1 - 6 * S), (330 * S, 540 * S), (380 * S, by1 - 6 * S)], fill=CREAM)
    bd.line([(250 * S, by1), (330 * S, 540 * S), (380 * S, by1)], fill=INK_, width=7 * S)
    bd.text((70 * S, 45 * S), l1, font=F(BEBAS, 86), fill=c1)
    s = size
    f = F(BEBAS, s)
    while max(bd.textlength(l2, font=f), bd.textlength(l3, font=f)) > 820 * S:
        s -= 4; f = F(BEBAS, s)
    bd.text((70 * S, 135 * S), l2, font=f, fill=INK_)
    bd.text((70 * S, 268 * S), l3, font=f, fill=c3)
    shadow = Image.new("RGBA", bub.size, (0, 0, 0, 0))
    shadow.paste((0, 0, 0, 150), (0, 0), bub)
    shadow = shadow.filter(ImageFilter.GaussianBlur(14 * S)).rotate(tilt, expand=True, resample=Image.BICUBIC)
    bub = bub.rotate(tilt, expand=True, resample=Image.BICUBIC)
    img.alpha_composite(shadow, (int(60 * S), int(178 * S)))
    img.alpha_composite(bub, (int(45 * S), int(160 * S)))


def cover_footer(img, P, series, name):
    d = ImageDraw.Draw(img)
    tag = f"KONUŞAN KOKTEYL #{series}"; ft = F(BEBAS, 44)
    d.text((W - MX - d.textlength(tag, font=ft), 100 * S), tag, font=ft, fill=P["num"])
    wordmark(img, MX, H - 200 * S, 140 * S, *P["logo"])
    fn = F(BEBAS, 72)
    nw = d.textlength(name, font=fn)
    d.rounded_rectangle((W - MX - nw - 40 * S, H - 205 * S, W - MX + 30 * S, H - 60 * S), 28 * S, fill=P["bg"])
    d.text((W - MX - nw, H - 190 * S), name, font=fn, fill=CREAM)
    fk = F(FIRA, 32)
    d.text((W - MX - d.textlength("kaydır →", font=fk), H - 108 * S), "kaydır →", font=fk, fill=P["num"])


def save_cover(img, out):
    img.convert("RGB").resize((W // S, H // S), Image.LANCZOS).save(out, quality=93)


def recipe_page(P, pal, name, items, note1, note2, out7, out8=None, idx=7):
    img = bg(P, 77); header(img, P, idx, "TARİF")

    def recipe(n, w, h):
        d = ImageDraw.Draw(n)
        fnm = F(BEBAS, 110)
        while d.textlength(name, font=fnm) > w - 400 * S: fnm = F(BEBAS, fnm.size // S - 6)
        d.text((70 * S, 70 * S), name, font=fnm, fill=DARK_T)
        d.text((70 * S, 190 * S), "MALZEMELER", font=F(BEBAS, 44), fill=ORG)
        y = 260 * S
        fn_ = F(FIRA, 50)
        for it in items:
            wobble(d, sk_rect(72 * S, y + 16 * S, 104 * S, y + 48 * S, 4), DARK_T, 3 * S, closed=True, jitter=2, passes=1)
            d.text((140 * S, y), it, font=fn_, fill=DARK_T)
            d.line((70 * S, y + 74 * S, w - 70 * S, y + 74 * S), fill=(225, 218, 205), width=2 * S)
            y += 84 * S
        y += 24 * S if len(items) < 5 else 6 * S
        d.text((70 * S, y), "BARMEN NOTU", font=F(BEBAS, 40), fill=ORG)
        fb = F(BRUSH, 40)
        while max(d.textlength(note1, font=fb), d.textlength(note2, font=fb)) > w - 140 * S: fb = F(BRUSH, fb.size // S - 2)
        d.text((70 * S, y + 46 * S), note1, font=fb, fill=DARK_T)
        d.text((70 * S, y + 92 * S), note2, font=fb, fill=DARK_T)
        y += 156 * S
        fsd = F(BEBAS, 58)
        while d.textlength("ÖLÇÜLER VE SIRLARIN DEVAMI", font=fsd) > w - 70 * S - 110 * S - 70 * S: fsd = F(BEBAS, fsd.size // S - 2)
        tw = d.textlength("ÖLÇÜLER VE SIRLARIN DEVAMI", font=fsd)
        tx = w - 70 * S - 110 * S - tw
        d.text((tx, y + 40 * S), "ÖLÇÜLER VE SIRLARIN DEVAMI", font=fsd, fill=ORG)
        ay = y + 72 * S; ax0 = w - 70 * S - 95 * S; ax1 = w - 75 * S
        wobble(d, [(ax0, ay), (ax1, ay)], ORG, 5 * S, jitter=2, passes=2)
        wobble(d, [(ax1 - 26 * S, ay - 20 * S), (ax1, ay), (ax1 - 26 * S, ay + 20 * S)], ORG, 5 * S, jitter=2, passes=2)
        kk.wordmark(n, w - 240 * S, 60 * S, 110 * S, DARK_T, ORG)

    card(img, P, recipe, W // 2, 730 * S, 900 * S, 1080 * S, -1.5)
    save(img, out7)
    if out8: shutil.copy(f"KK_{pal}_08.jpg", out8)


def run_pages(P, prefix, pages):
    for i, (idx, lab, big, art, axy, rot, dxy, dc, parts) in enumerate(pages):
        img = bold_page(P, idx, lab, big, art, axy, rot, dxy, parts, 70 + i, dc)
        save(img, f"{prefix}_0{idx}.jpg")


# ---------------- new flat illustrations ----------------
def two_bottles(c1, l1, c2, l2):
    a = art_bottle(c1, glass=(230, 214, 190), label=l1, h=600)
    b = art_bottle(c2, glass=(214, 200, 176), label=l2, h=540, cap=(120, 40, 30))
    L = Image.new("RGBA", (a.width + b.width - 20 * S, a.height), (0, 0, 0, 0))
    L.alpha_composite(b, (a.width - 20 * S, a.height - b.height))
    L.alpha_composite(a, (0, 0))
    return L


def almond(d, cx, cy, l, w, ang, col=(196, 140, 90), hi=(226, 180, 130)):
    pts = []
    for i in range(40):
        t = 2 * math.pi * i / 40
        x = l / 2 * math.cos(t); y = w / 2 * math.sin(t) * ((1 + math.cos(t)) / 2) ** 0.6
        pts.append((x, y))
    ca, sa = math.cos(ang), math.sin(ang)
    P_ = [(cx + x * ca - y * sa, cy + x * sa + y * ca) for x, y in pts]
    d.polygon(P_, fill=col)
    d.line((cx - l * .3 * ca, cy - l * .3 * sa, cx + l * .3 * ca, cy + l * .3 * sa), fill=hi, width=int(5 * S))


def art_orgeat():
    b = art_bottle((244, 238, 224), glass=(220, 214, 200), label="ORGEAT", h=600, cap=(196, 140, 90))
    L = Image.new("RGBA", (b.width + 380 * S, b.height + 40 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    L.alpha_composite(b, (60 * S, 0))
    for (x, y, a) in [(b.width + 120, b.height - 120, .4), (b.width + 250, b.height - 60, -.3), (b.width + 60, b.height - 20, 1.2), (b.width + 300, b.height - 190, .9)]:
        almond(d, x * 1.0, y * 1.0, 170 * S, 100 * S, a)
    return L


def art_tiki_sign(line1="TRADER VIC'S", line2="OAKLAND", year="1944"):
    L = Image.new("RGBA", (860 * S, 820 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    # palm
    d.polygon([(640 * S, 800 * S), (680 * S, 800 * S), (720 * S, 200 * S), (700 * S, 196 * S)], fill=(150, 100, 60))
    for i in range(8):
        y = 780 - i * 75
        d.line(((650 + i * 6) * S, y * S, (690 + i * 5) * S, (y - 10) * S), fill=(110, 70, 40), width=6 * S)
    from mj_art import draw_leaf
    for a in (-2.8, -2.2, -1.4, -0.7, -0.1, 0.5):
        draw_leaf(d, 710 * S + 150 * S * math.cos(a), 200 * S + 110 * S * math.sin(a), 330 * S, 60 * S, a, col=(60, 140, 70), vein=(120, 190, 110))
    # sign board on posts
    d.rectangle((90 * S, 380 * S, 120 * S, 800 * S), fill=(110, 70, 40))
    d.rectangle((520 * S, 380 * S, 550 * S, 800 * S), fill=(110, 70, 40))
    d.rounded_rectangle((30 * S, 260 * S, 610 * S, 560 * S), 30 * S, fill=(176, 110, 60))
    d.rounded_rectangle((50 * S, 280 * S, 590 * S, 540 * S), 22 * S, fill=(232, 196, 140))
    for i in range(5):
        d.line((60 * S, (300 + i * 52) * S, 580 * S, (304 + i * 52) * S), fill=(214, 176, 120), width=4 * S)
    f = F(BEBAS, 92); tw = d.textlength(line1, font=f)
    d.text((320 * S - tw / 2, 300 * S), line1, font=f, fill=INK)
    f2 = F(BEBAS, 70); t2 = f"{line2} · {year}"; tw = d.textlength(t2, font=f2)
    d.text((320 * S - tw / 2, 420 * S), t2, font=f2, fill=(170, 50, 50))
    return L


def art_pineapple():
    L = Image.new("RGBA", (620 * S, 880 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    from mj_art import draw_leaf
    for a, l in [(-1.57, 300), (-2.0, 260), (-1.15, 260), (-2.4, 200), (-0.75, 200)]:
        draw_leaf(d, 310 * S + l * .45 * S * math.cos(a), 330 * S + l * .45 * S * math.sin(a), l * S, 46 * S, a, col=(70, 150, 70), vein=(130, 200, 120))
    d.ellipse((90 * S, 300 * S, 530 * S, 860 * S), fill=(226, 160, 40))
    for i in range(-6, 8):
        d.line(((90 + i * 60) * S, 300 * S, (90 + i * 60 + 400) * S, 860 * S), fill=(190, 120, 30), width=7 * S)
        d.line(((530 - i * 60) * S, 300 * S, (530 - i * 60 - 400) * S, 860 * S), fill=(190, 120, 30), width=7 * S)
    mask = Image.new("L", L.size, 0); ImageDraw.Draw(mask).ellipse((90 * S, 300 * S, 530 * S, 860 * S), fill=255)
    body_ = Image.new("RGBA", L.size, (0, 0, 0, 0)); bd = ImageDraw.Draw(body_)
    bd.ellipse((90 * S, 300 * S, 530 * S, 860 * S), fill=(232, 168, 46))
    for i in range(-6, 9):
        bd.line(((60 + i * 62) * S, 290 * S, (60 + i * 62 + 420) * S, 880 * S), fill=(186, 116, 30), width=8 * S)
        bd.line(((560 - i * 62) * S, 290 * S, (560 - i * 62 - 420) * S, 880 * S), fill=(186, 116, 30), width=8 * S)
    rr = random.Random(4)
    for _ in range(40):
        x = rr.uniform(130, 490) * S; y = rr.uniform(340, 820) * S
        bd.ellipse((x - 6 * S, y - 6 * S, x + 6 * S, y + 6 * S), fill=(250, 210, 110))
    d.rectangle((0, 300 * S, L.width, L.height), fill=(0, 0, 0, 0))
    L.paste(body_, (0, 0), mask)
    d = ImageDraw.Draw(L)
    d.line((160 * S, 420 * S, 190 * S, 700 * S), fill=(255, 230, 150), width=14 * S)
    return L


def art_maitai(k=1.0):
    """double rocks with crushed ice, amber drink, lime shell + mint sprig"""
    s = S * k; L = Image.new("RGBA", (int(720 * s), int(760 * s)), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    from mj_art import draw_leaf
    x0, x1, top, bot = 80 * s, 640 * s, 230 * s, 720 * s
    lt = top + 40 * s
    d.polygon([(x0 + 14 * s, lt), (x0 + 28 * s, bot - 34 * s), (x1 - 28 * s, bot - 34 * s), (x1 - 14 * s, lt)], fill=(214, 120, 50))
    rr = random.Random(8)
    for _ in range(26):  # crushed ice pebbles inside
        x = rr.uniform(x0 + 70 * s, x1 - 70 * s); y = rr.uniform(lt + 30 * s, bot - 90 * s); r = rr.uniform(26, 40) * s
        d.rounded_rectangle((x - r, y - r * .8, x + r, y + r * .8), int(12 * s), fill=(236, 168, 110))
        d.line((x - r * .5, y - r * .4, x + r * .2, y - r * .5), fill=(250, 214, 170), width=int(5 * s))
    for _ in range(30):  # mound of ice above rim
        x = rr.uniform(x0 + 50 * s, x1 - 50 * s); y = rr.uniform(top - 30 * s, lt + 10 * s); r = rr.uniform(26, 40) * s
        d.rounded_rectangle((x - r, y - r * .8, x + r, y + r * .8), int(12 * s), fill=(246, 242, 234), outline=(224, 218, 206), width=int(3 * s))
    # lime shell (half dome) + mint
    d.chord((180 * s, 120 * s, 400 * s, 340 * s), 180, 360, fill=(80, 130, 40))
    d.chord((196 * s, 140 * s, 384 * s, 320 * s), 180, 360, fill=(220, 232, 170))
    for a, l in [(-1.9, 200), (-1.2, 220), (-0.6, 180), (-2.5, 170)]:
        draw_leaf(d, 470 * s + l * .45 * s * math.cos(a), 220 * s + l * .45 * s * math.sin(a), l * s, 44 * s, a)
    d.rectangle((x0 + 28 * s, bot - 38 * s, x1 - 28 * s, bot), fill=(240, 228, 210))
    d.line([(x0, top), (x0 + 28 * s, bot), (x1 - 28 * s, bot), (x1, top)], fill=CREAM, width=int(11 * s))
    d.ellipse((x0, top - 28 * s, x1, top + 28 * s), outline=CREAM, width=int(9 * s))
    d.line((x0 + 60 * s, top + 70 * s, x0 + 80 * s, top + 360 * s), fill=(255, 250, 240), width=int(12 * s))
    return L


def coffee_bean(d, cx, cy, l, w, ang, col=(120, 70, 40), crease=(60, 34, 20), hi=(160, 100, 60)):
    pts = []
    for i in range(48):
        t = 2 * math.pi * i / 48
        pts.append((l / 2 * math.cos(t), w / 2 * math.sin(t)))
    ca, sa = math.cos(ang), math.sin(ang)
    tr = lambda x, y: (cx + x * ca - y * sa, cy + x * sa + y * ca)
    d.polygon([tr(x, y) for x, y in pts], fill=col)
    # highlight arc
    d.line([tr(-l * .3 + l * .6 * j / 10, -w * .3 + w * .06 * math.sin(j / 10 * math.pi)) for j in range(11)], fill=hi, width=max(2, int(w * .08)))
    # S-shaped crease
    d.line([tr(-l * .42 + l * .84 * j / 20, w * .12 * math.sin(j / 20 * 2 * math.pi)) for j in range(21)], fill=crease, width=max(3, int(min(w * .1, 22 * S))), joint="curve")


def art_espresso():
    L = Image.new("RGBA", (820 * S, 640 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.ellipse((40 * S, 470 * S, 700 * S, 600 * S), fill=CREAM)  # saucer
    d.ellipse((90 * S, 485 * S, 650 * S, 575 * S), fill=(226, 214, 194))
    # cup
    d.chord((160 * S, 100 * S, 580 * S, 560 * S), 0, 180, fill=CREAM)
    d.rectangle((160 * S, 210 * S, 580 * S, 330 * S), fill=CREAM)
    d.arc((540 * S, 250 * S, 700 * S, 420 * S), 270, 110, fill=CREAM, width=34 * S)
    d.ellipse((160 * S, 170 * S, 580 * S, 250 * S), fill=(214, 160, 100))  # crema
    d.ellipse((200 * S, 185 * S, 540 * S, 238 * S), fill=(186, 120, 66))
    d.ellipse((260 * S, 196 * S, 440 * S, 226 * S), fill=(220, 170, 110))
    d.line((200 * S, 280 * S, 230 * S, 420 * S), fill=(255, 255, 250), width=14 * S)
    for (x, y, a) in [(720, 560, .6), (110, 600, -.4), (760, 470, 2.0)]:
        coffee_bean(d, x * S, y * S, 110 * S, 76 * S, a)
    # steam
    for x in (300, 380, 460):
        d.line([((x + 20 * math.sin(j / 3)) * S, (150 - j * 12) * S) for j in range(10)], fill=(240, 230, 214), width=9 * S, joint="curve")
    return L


def art_alarm():
    L = Image.new("RGBA", (720 * S, 760 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    cx, cy, R = 360 * S, 400 * S, 270 * S
    d.ellipse((150 * S, 60 * S, 300 * S, 210 * S), fill=(220, 210, 196))  # bells
    d.ellipse((420 * S, 60 * S, 570 * S, 210 * S), fill=(220, 210, 196))
    d.line((340 * S, 120 * S, 380 * S, 120 * S), fill=(200, 190, 176), width=20 * S)
    d.line((200 * S, 620 * S, 150 * S, 730 * S), fill=(200, 190, 176), width=26 * S)
    d.line((520 * S, 620 * S, 570 * S, 730 * S), fill=(200, 190, 176), width=26 * S)
    d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=(196, 60, 50))
    d.ellipse((cx - R * .82, cy - R * .82, cx + R * .82, cy + R * .82), fill=CREAM)
    for i in range(12):
        a = i * math.pi / 6
        d.line((cx + R * .68 * math.cos(a), cy + R * .68 * math.sin(a), cx + R * .76 * math.cos(a), cy + R * .76 * math.sin(a)), fill=INK, width=10 * S)
    d.line((cx, cy, cx + R * .45 * math.cos(-2.1), cy + R * .45 * math.sin(-2.1)), fill=INK, width=16 * S)
    d.line((cx, cy, cx + R * .62 * math.cos(-0.5), cy + R * .62 * math.sin(-0.5)), fill=INK, width=11 * S)
    d.ellipse((cx - 18 * S, cy - 18 * S, cx + 18 * S, cy + 18 * S), fill=INK)
    # coffee bean on face
    coffee_bean(d, cx, cy + R * .4, 90 * S, 62 * S, .3)
    return L


def art_vglass(liquid=(70, 40, 24), foam=(214, 168, 112), k=1.0, beans=True):
    s = S * k; L = Image.new("RGBA", (int(760 * s), int(820 * s)), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    cx, top = 380 * s, 80 * s
    rim = 340 * s; depth = 380 * s
    d.polygon([(cx - rim, top), (cx + rim, top), (cx, top + depth)], fill=liquid)
    d.ellipse((cx - rim, top - 34 * s, cx + rim, top + 34 * s), fill=foam)
    d.ellipse((cx - rim * .8, top - 22 * s, cx + rim * .8, top + 22 * s), fill=tuple(min(255, c + 20) for c in foam))
    if beans:
        for i, dx in enumerate((-60, 0, 60)):
            coffee_bean(d, cx + dx * s, top - 2 * s + (8 if i == 1 else 0) * s, 64 * s, 44 * s, 1.57 + (i - 1) * .5, col=(90, 50, 28), crease=(40, 22, 12), hi=(130, 80, 46))
    d.line([(cx - rim, top), (cx, top + depth), (cx + rim, top)], fill=CREAM, width=int(9 * s))
    d.line((cx, top + depth, cx, top + depth + 300 * s), fill=CREAM, width=int(14 * s))
    d.ellipse((cx - 170 * s, top + depth + 285 * s, cx + 170 * s, top + depth + 330 * s), fill=CREAM)
    d.line((cx - rim * .6, top + 50 * s, cx - rim * .3, top + 170 * s), fill=(255, 250, 240), width=int(12 * s))
    return L


def art_flute(liquid=(240, 214, 130), k=1.0, twist=True):
    s = S * k; L = Image.new("RGBA", (int(460 * s), int(1000 * s)), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    cx, top, bot = 230 * s, 120 * s, 620 * s
    hw = 110 * s
    d.polygon([(cx - hw, top), (cx + hw, top), (cx + hw * .8, bot - 100 * s), (cx, bot), (cx - hw * .8, bot - 100 * s)], fill=liquid)
    d.ellipse((cx - hw, top - 18 * s, cx + hw, top + 18 * s), fill=(250, 240, 190))
    rr = random.Random(5)
    for _ in range(60):
        x = rr.uniform(cx - hw * .7, cx + hw * .7); y = rr.uniform(top + 30 * s, bot - 80 * s); r = rr.uniform(3, 8) * s
        d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 250, 220))
    if twist:
        pts = [(cx + hw * .6 + 40 * s * math.sin(j / 3), top - 60 * s + j * 22 * s) for j in range(14)]
        d.line(pts, fill=(250, 210, 40), width=int(18 * s), joint="curve")
    d.line([(cx - hw, top), (cx - hw * .8, bot - 100 * s), (cx, bot), (cx + hw * .8, bot - 100 * s), (cx + hw, top)], fill=CREAM, width=int(9 * s))
    d.line((cx, bot, cx, bot + 300 * s), fill=CREAM, width=int(14 * s))
    d.ellipse((cx - 140 * s, bot + 285 * s, cx + 140 * s, bot + 325 * s), fill=CREAM)
    d.line((cx - hw * .55, top + 40 * s, cx - hw * .45, top + 330 * s), fill=(255, 255, 245), width=int(10 * s))
    return L


def art_champagne(h=700):
    s = S; L = Image.new("RGBA", (int(320 * s), int((h + 40) * s)), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    cx = 160 * s; top = 20 * s; H_ = h * s
    g = (40, 90, 56)
    d.rectangle((cx - 42 * s, top + 40 * s, cx + 42 * s, top + H_ * .4), fill=g)
    d.polygon([(cx - 42 * s, top + H_ * .35), (cx - 130 * s, top + H_ * .52), (cx + 130 * s, top + H_ * .52), (cx + 42 * s, top + H_ * .35)], fill=g)
    d.rounded_rectangle((cx - 130 * s, top + H_ * .5, cx + 130 * s, top + H_), 30 * s, fill=g)
    d.polygon([(cx - 48 * s, top), (cx + 48 * s, top), (cx + 52 * s, top + H_ * .3), (cx - 52 * s, top + H_ * .3)], fill=(220, 180, 70))  # foil
    d.rounded_rectangle((cx - 110 * s, top + H_ * .62, cx + 110 * s, top + H_ * .82), 14 * s, fill=CREAM)
    f = F(BEBAS, 54); t = "BRUT"; tw = d.textlength(t, font=f)
    d.text((cx - tw / 2, top + H_ * .65), t, font=f, fill=INK)
    d.line((cx - 90 * s, top + H_ * .55, cx - 90 * s, top + H_ * .95), fill=(120, 170, 130), width=int(14 * s))
    return L


def art_cannon():
    L = Image.new("RGBA", (920 * S, 640 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    # trail
    d.polygon([(330 * S, 400 * S), (420 * S, 380 * S), (80 * S, 600 * S), (30 * S, 580 * S)], fill=(90, 100, 70))
    # barrel (raised)
    bar = [(300 * S, 330 * S), (860 * S, 150 * S), (880 * S, 210 * S), (330 * S, 420 * S)]
    d.polygon(bar, fill=(110, 122, 84))
    d.polygon([(300 * S, 330 * S), (520 * S, 260 * S), (540 * S, 350 * S), (330 * S, 420 * S)], fill=(90, 100, 70))
    d.ellipse((840 * S, 140 * S, 900 * S, 220 * S), fill=(60, 66, 48))
    d.line((360 * S, 330 * S, 840 * S, 172 * S), fill=(160, 172, 126), width=10 * S)
    # shield
    d.polygon([(380 * S, 240 * S), (520 * S, 200 * S), (560 * S, 470 * S), (420 * S, 500 * S)], fill=(130, 140, 100))
    f = F(BEBAS, 130)
    d.text((410 * S, 280 * S), "75", font=f, fill=CREAM)
    # wheel
    cx, cy, R = 470 * S, 470 * S, 150 * S
    d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=(80, 56, 36))
    d.ellipse((cx - R * .8, cy - R * .8, cx + R * .8, cy + R * .8), fill=(0, 0, 0, 0))
    d.ellipse((cx - R * .8, cy - R * .8, cx + R * .8, cy + R * .8), outline=(120, 86, 56), width=8 * S)
    for i in range(12):
        a = i * math.pi / 6
        d.line((cx, cy, cx + R * .82 * math.cos(a), cy + R * .82 * math.sin(a)), fill=(120, 86, 56), width=12 * S)
    d.ellipse((cx - 26 * S, cy - 26 * S, cx + 26 * S, cy + 26 * S), fill=(60, 40, 26))
    d.ellipse((560 * S, 120 * S, 720 * S, 280 * S), fill=CREAM, outline=INK, width=6 * S)
    f75 = F(BEBAS, 120); tw = d.textlength("75", font=f75)
    d.text((640 * S - tw / 2, 138 * S), "75", font=f75, fill=(170, 50, 50))
    # smoke puffs
    for (x, y, r) in [(880, 110, 40), (850, 60, 30), (905, 40, 22)]:
        d.ellipse(((x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S), fill=(236, 228, 214))
    return L


def art_model80s():
    """generic flat 80s fashion model (invented figure): big hair, shoulder pads, sleepy eyes, raising a coffee cocktail"""
    L = Image.new("RGBA", (800 * S, 860 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    HAIR = (70, 40, 30); HAIR_L = (110, 66, 46); SKIN = (232, 186, 150); SKIN_D = (206, 156, 122)
    JACKET = (40, 120, 140); JACKET_L = (70, 156, 176); LIP = (190, 40, 60)
    cx = 330 * S
    # big 80s hair (behind)
    for (x, y, r) in [(-150, 250, 150), (150, 250, 150), (-110, 140, 140), (110, 140, 140), (0, 110, 160), (-170, 380, 120), (170, 380, 120)]:
        d.ellipse((cx + (x - r) * S, (y - r) * S, cx + (x + r) * S, (y + r) * S), fill=HAIR)
    for (x, y, r) in [(-60, 90, 70), (80, 120, 60), (-150, 230, 60)]:
        d.ellipse((cx + (x - r) * S, (y - r) * S, cx + (x + r) * S, (y + r) * S), fill=HAIR_L)
    # neck + shoulder-padded jacket
    d.rectangle((cx - 45 * S, 380 * S, cx + 45 * S, 520 * S), fill=SKIN_D)
    d.polygon([(cx - 300 * S, 560 * S), (cx - 60 * S, 490 * S), (cx, 600 * S), (cx + 60 * S, 490 * S), (cx + 300 * S, 560 * S),
               (cx + 260 * S, 860 * S), (cx - 260 * S, 860 * S)], fill=JACKET)
    d.polygon([(cx - 300 * S, 560 * S), (cx - 170 * S, 520 * S), (cx - 150 * S, 600 * S), (cx - 290 * S, 640 * S)], fill=JACKET_L)  # pad
    d.polygon([(cx + 300 * S, 560 * S), (cx + 170 * S, 520 * S), (cx + 150 * S, 600 * S), (cx + 290 * S, 640 * S)], fill=JACKET_L)
    d.polygon([(cx - 60 * S, 490 * S), (cx, 600 * S), (cx + 60 * S, 490 * S)], fill=SKIN_D)
    # face
    d.ellipse((cx - 115 * S, 170 * S, cx + 115 * S, 440 * S), fill=SKIN)
    # fringe
    d.chord((cx - 125 * S, 130 * S, cx + 125 * S, 300 * S), 180, 360, fill=HAIR)
    # sleepy half-closed eyes + lashes
    for ex in (-50, 50):
        d.chord((cx + (ex - 32) * S, 280 * S, cx + (ex + 32) * S, 318 * S), 0, 180, fill=(60, 36, 30))
        d.line((cx + (ex - 34) * S, 299 * S, cx + (ex + 34) * S, 299 * S), fill=(40, 24, 20), width=6 * S)
        d.arc((cx + (ex - 40) * S, 250 * S, cx + (ex + 40) * S, 300 * S), 200, 340, fill=(150, 90, 150), width=10 * S)  # 80s eyeshadow
    # blush + lips + earrings
    for ex in (-70, 70):
        d.ellipse((cx + (ex - 26) * S, 335 * S, cx + (ex + 26) * S, 362 * S), fill=(236, 150, 140))
    d.ellipse((cx - 28 * S, 375 * S, cx + 28 * S, 400 * S), fill=LIP)
    for ex in (-118, 118):
        d.ellipse((cx + (ex - 20) * S, 340 * S, cx + (ex + 20) * S, 380 * S), fill=(240, 200, 80))
    # raised hand holding a V-glass of coffee cocktail
    hx, hy = cx + 330 * S, 400 * S
    d.polygon([(cx + 230 * S, 620 * S), (cx + 290 * S, 600 * S), (hx + 20 * S, hy + 40 * S), (hx - 30 * S, hy + 50 * S)], fill=JACKET)
    d.ellipse((hx - 40 * S, hy - 10 * S, hx + 30 * S, hy + 60 * S), fill=SKIN)
    g = art_vglass((70, 40, 24), (214, 168, 112), k=.42)
    L.alpha_composite(g, (int(hx - g.width / 2), int(hy - g.height * .78)))
    return L
