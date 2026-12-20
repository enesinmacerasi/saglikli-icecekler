"""Reels 6 (Tinto de Verano / Messi röportajı) – reel5 iskeletinden. Eski açıklama: Reels 5: 'Sangria'ya pahalı şarap koyma' – yılbaşı kalabalığına sürahide Sangria (10 bardak). 1080x1920, 30 fps.
Kanca 0. saniyede, ilk karede sonuç (dolu sürahi + bardaklar); son sahne gönderilerin 8. sayfası gibi:
E-KİTAPLARIN LİNKİ PROFİL AÇIKLAMASINDA + iki kitap + LANSMANA ÖZEL %20 İNDİRİM etiketi + shopier linki."""
import sys, os, subprocess, math, glob
import numpy as np
from kk7 import *
import sfx
from reel_cta import cta_yilbasi

OUT = sys.argv[1] if len(sys.argv) > 1 else "reel_tinto.mp4"
ONLY = [float(a) for a in sys.argv[2:]]  # preview: render only these seconds as PNG
FR = "reel6_frames"; os.makedirs(FR, exist_ok=True)
SND = os.environ.get("KK_SESLER", "/home/claude/kk-gorseller/sesler")
RW, RH, FPS = 1080, 1920, 30
BG = (52, 16, 26); ACC = (250, 170, 60); WINE = (128, 20, 40); WINE_L = (176, 46, 64)
FRUITS = [("2 PORTAKAL (DİLİMLE)", "orange"), ("1 ELMA (DOĞRA)", "apple"), ("1 AVUÇ NAR TANESİ", "pom"), ("1 ÇUBUK TARÇIN, 4 KARANFİL", "cinnamon")]
ITEMS = FRUITS
NI = len(ITEMS)
B = lambda s: ImageFont.truetype(BEBAS, s)
FI = lambda s: ImageFont.truetype(FIRA, s)


def ctext(d, y, t, f, col, maxw=1000):
    while d.textlength(t, font=f) > maxw: f = B(f.size - 4)
    d.text((RW / 2 - d.textlength(t, font=f) / 2, y), t, font=f, fill=col)


def pill(d, y, t, f, fill, col, maxw=940):
    while d.textlength(t, font=f) > maxw: f = B(f.size - 2)
    w = d.textlength(t, font=f)
    d.rounded_rectangle((RW / 2 - w / 2 - 34, y - 14, RW / 2 + w / 2 + 34, y + f.size + 18), 40, fill=fill)
    d.text((RW / 2 - w / 2, y), t, font=f, fill=col)


def ease(t): t = max(0, min(1, t)); return 1 - (1 - t) ** 3


def paste_c(img, L, cx, cy, shadow=True):
    x, y = int(cx - L.width / 2), int(cy - L.height / 2)
    if shadow:
        sh = Image.new("RGBA", L.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 150), (0, 0), L); sh = sh.filter(ImageFilter.GaussianBlur(14))
        img.alpha_composite(sh, (x + 14, y + 20))
    img.alpha_composite(L, (x, y))


def down(L): return L.resize((max(1, L.width // S), max(1, L.height // S)), Image.LANCZOS)




ORW = down(art_wheel(OR_RIND, ORANGE, ORANGE_L, pith=OR_PITH, r=70, seg=10, seed=3))
ORBIG = down(art_wheel(OR_RIND, ORANGE, ORANGE_L, pith=OR_PITH, r=520, seg=12, seed=6))
BOTTLE = down(art_bottle(WINE, glass=(60, 26, 32), label="ŞARAP", cap=(150, 30, 40), h=600))
BRANDY = down(art_bottle((196, 112, 40), glass=(214, 170, 110), label="BRENDİ", cap=(40, 30, 20), round_=True, h=380))


def cinnamon(d, cx, cy, L, ang):
    dx, dy = L / 2 * math.cos(ang), L / 2 * math.sin(ang)
    d.line((cx - dx, cy - dy, cx + dx, cy + dy), fill=(120, 66, 34), width=26)
    d.line((cx - dx, cy - dy, cx + dx, cy + dy), fill=(160, 96, 52), width=12)
    for k in (-1, 1): d.ellipse((cx + k * dx - 13, cy + k * dy - 13, cx + k * dx + 13, cy + k * dy + 13), fill=(90, 48, 24))


def pom_seed(d, cx, cy, a=0.0, r=13):
    pts = [(cx + r * 1.15 * math.cos(a + i * 2 * math.pi / 6) * (1.25 if i % 3 == 0 else 1), cy + r * math.sin(a + i * 2 * math.pi / 6)) for i in range(6)]
    d.polygon(pts, fill=(196, 22, 52)); d.ellipse((cx - r * .45, cy - r * .5, cx - r * .05, cy - r * .1), fill=(250, 140, 150))


def clove(d, cx, cy, s=1.0):
    d.line((cx, cy, cx, cy + 34 * s), fill=(70, 36, 20), width=int(8 * s))
    for a in range(4):
        aa = a * math.pi / 2 + .4
        d.ellipse((cx + 10 * s * math.cos(aa) - 7 * s, cy + 10 * s * math.sin(aa) - 7 * s, cx + 10 * s * math.cos(aa) + 7 * s, cy + 10 * s * math.sin(aa) + 7 * s), fill=(90, 46, 24))


def apple_cube(d, cx, cy, r=22, a=0.3):
    pts = [(cx + r * math.cos(a + i * math.pi / 2), cy + r * math.sin(a + i * math.pi / 2)) for i in range(4)]
    d.polygon(pts, fill=(250, 240, 200)); d.line(pts[:2], fill=(200, 40, 40), width=8)


def pitcher(level=1.0, fruit=4, t=0.0, scale=1.0):
    """large glass pitcher: wine level 0..1, orange wheels, apple cubes, cinnamon stick"""
    L = Image.new("RGBA", (700, 900), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    x0, x1, top, bot = 150, 530, 150, 840
    d.arc((x1 - 70, 260, x1 + 140, 640), 280, 80, fill=(236, 240, 244), width=36)  # handle
    body = [(x0, top), (x1, top), (x1 + 20, bot - 60), (x1 - 10, bot), (x0 + 10, bot), (x0 - 20, bot - 60)]
    d.polygon(body, fill=(255, 255, 255, 40))
    lt = bot - 20 - (bot - top - 60) * level
    def edge(y, side):
        u = (y - top) / (bot - 60 - top)
        return (x0 - 20 * min(1, u) + 14) if side < 0 else (x1 + 20 * min(1, u) - 14)
    if level > .02:
        poly = [(edge(y, -1), y) for y in range(int(lt), bot - 59, 10)] + [(x0 + 22, bot - 12), (x1 - 22, bot - 12)] + [(edge(y, 1), y) for y in range(bot - 60, int(lt) - 1, -10)]
        d.polygon(poly, fill=WINE)
        d.ellipse((edge(lt, -1), lt - 18, edge(lt, 1), lt + 18), fill=WINE_L)
    rr = random.Random(5)
    spots = [(260, .25), (420, .45), (300, .65), (460, .8), (230, .9)]
    if fruit >= 1:
        for i, (fx, fy) in enumerate(spots):
            y = bot - 40 - (bot - top - 120) * fy
            if level > .02 and y < lt + 30: y = lt + 30 + i * 6
            L.alpha_composite(ORW.resize((130, 130)).rotate(i * 40), (int(fx - 65), int(y - 65)))
        d = ImageDraw.Draw(L)
    if fruit >= 2:
        for i in range(7):
            ax = rr.uniform(x0 + 40, x1 - 40); ay = rr.uniform(max(lt + 60, top + 120) if level > .02 else top + 300, bot - 50)
            apple_cube(d, ax, ay, 20, rr.uniform(0, 1.5))
    if fruit >= 3:
        for i in range(16):
            px_ = rr.uniform(x0 + 40, x1 - 40); py_ = rr.uniform(max(lt + 40, top + 100) if level > .02 else top + 360, bot - 40)
            pom_seed(d, px_, py_, rr.uniform(0, 3))
    if fruit >= 4:
        cinnamon(d, 360, max(lt, top + 60) + 40, 300, -1.2)
        for i in range(4):
            clove(d, rr.uniform(x0 + 60, x1 - 60), max(lt, top + 60) + 10 + rr.uniform(-6, 14), .8)
    d.polygon([(x0 - 6, top - 6), (x0 - 60, top - 40), (x0 + 30, top + 4)], fill=(236, 240, 244))  # spout
    d.line(body + [body[0]], fill=(236, 240, 244), width=10)
    d.line((x0 + 30, top + 60, x0 + 10, bot - 120), fill=(255, 255, 255, 170), width=14)
    if scale != 1.0: L = L.resize((int(L.width * scale), int(L.height * scale)), Image.LANCZOS)
    return L


def tumbler(fill=1.0, ice=True, scale=1.0):
    L = Image.new("RGBA", (260, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    x0, x1, top, bot = 30, 230, 40, 280
    if ice:
        for (cx, cy, a) in [(90, 170, .2), (160, 140, .9), (120, 220, 1.4)]:
            r = 40; pts = [(cx + r * math.cos(a + i * math.pi / 2), cy + r * math.sin(a + i * math.pi / 2)) for i in range(4)]
            d.polygon(pts, fill=(220, 236, 244, 200))
    if fill > .03:
        lt = bot - 10 - (bot - top - 40) * fill
        d.rectangle((x0 + 10, lt, x1 - 10, bot - 10), fill=WINE)
        if ice:
            for (cx, cy, a) in [(90, 170, .2), (160, 140, .9), (120, 220, 1.4)]:
                if cy > lt:
                    r = 40; pts = [(cx + r * math.cos(a + i * math.pi / 2), cy + r * math.sin(a + i * math.pi / 2)) for i in range(4)]
                    d.polygon(pts, fill=WINE_L); d.line(pts + [pts[0]], fill=(230, 160, 170), width=4)
        if fill > .9: L.alpha_composite(ORW.resize((90, 90)), (150, 0))
        d = ImageDraw.Draw(L)
    d.line([(x0, top), (x0 + 8, bot), (x1 - 8, bot), (x1, top)], fill=CREAM, width=8)
    d.rectangle((x0 + 8, bot - 14, x1 - 8, bot), fill=CREAM)
    if scale != 1.0: L = L.resize((int(L.width * scale), int(L.height * scale)), Image.LANCZOS)
    return L


def fridge(t, k):
    L = Image.new("RGBA", (620, 860), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((20, 20, 600, 840), 40, fill=(214, 222, 228))
    d.rounded_rectangle((60, 60, 560, 800), 24, fill=(240, 246, 250))
    for y in (330, 560): d.rectangle((60, y, 560, y + 12), fill=(196, 206, 214))
    L.alpha_composite(pitcher(1, 4, scale=.36), (175, 340 - 324))
    L.alpha_composite(pitcher(1, 4, scale=.26), (60, 560 - 234)); L.alpha_composite(pitcher(1, 4, scale=.26), (330, 560 - 234))
    return L


def clock(t):
    L = Image.new("RGBA", (300, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.ellipse((10, 10, 290, 290), fill=CREAM, outline=INK, width=10)
    for i in range(12):
        a = i * math.pi / 6; d.line((150 + 112 * math.cos(a), 150 + 112 * math.sin(a), 150 + 128 * math.cos(a), 150 + 128 * math.sin(a)), fill=INK, width=8)
    a = -math.pi / 2 + t * 2 * math.pi * 1.2
    d.line((150, 150, 150 + 100 * math.cos(a), 150 + 100 * math.sin(a)), fill=(200, 40, 40), width=10)
    a2 = -math.pi / 2 + t * 2 * math.pi * .1
    d.line((150, 150, 150 + 70 * math.cos(a2), 150 + 70 * math.sin(a2)), fill=INK, width=14)
    return L


def mkbook(path, w_, spine):
    cv = Image.open(path).convert("RGBA")
    h_ = int(cv.height * w_ / cv.width)
    book = Image.new("RGBA", (w_ + 12, h_), (0, 0, 0, 0))
    ImageDraw.Draw(book).rectangle((0, 0, 12, h_), fill=spine)
    book.alpha_composite(cv.resize((w_, h_), Image.LANCZOS), (12, 0))
    return book


BK1 = mkbook("/home/claude/book/assets/cover_klasik.png", 420, (70, 14, 22)).rotate(-5, expand=True, resample=Image.BICUBIC)
BK2 = mkbook("/home/claude/book/assets/cover_evde.png", 420, (8, 8, 10)).rotate(4, expand=True, resample=Image.BICUBIC)


def sticker(R=190):
    st = Image.new("RGBA", (2 * R + 20, 2 * R + 20), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
    c = st.width / 2
    sd.ellipse((c - R, c - R, c + R, c + R), fill=ACC)
    sd.ellipse((c - R + 13, c - R + 13, c + R - 13, c + R - 13), outline=INK, width=4)
    k = R / 172
    for txt, fs, yy in (("LANSMANA ÖZEL", 36, -96), ("%20", 130, -60), ("İNDİRİM", 46, 66)):
        fs = int(fs * k); yy = yy * k; f_ = B(fs)
        top, bot = yy, yy + f_.size * .85; far = max(abs(top), abs(bot)); chord = 2 * max(1, (R - 30 * k) ** 2 - far ** 2) ** .5
        while sd.textlength(txt, font=f_) > chord * .92 and fs > 14:
            fs -= 1; f_ = B(fs); bot = yy + f_.size * .85; far = max(abs(top), abs(bot)); chord = 2 * max(1, (R - 30 * k) ** 2 - far ** 2) ** .5
        sd.text((c - sd.textlength(txt, font=f_) / 2, c + yy), txt, font=f_, fill=INK)
    return st.rotate(12, expand=True, resample=Image.BICUBIC)


STK = sticker()

base = Image.new("RGBA", (RW, RH), BG + (255,)); bd = ImageDraw.Draw(base)
rs = random.Random(11)
for _ in range(110):  # kar taneleri / yıldızlar
    x, y, r = rs.uniform(0, RW), rs.uniform(0, RH), rs.uniform(2, 6)
    bd.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, rs.randint(40, 130)))



LEMW = down(art_wheel((214, 160, 30), (250, 214, 70), (255, 238, 150), r=80, seg=10, seed=4))
SODA = down(art_soda_bottle((236, 240, 214), label="GAZOZ", cap=(60, 140, 80), glass=(170, 214, 196)))
TBASE = (40, 16, 22)


def glass(fill_w=0.0, fill_s=0.0, t=0.0, lemon=False, scale=1.9, fizz=False):
    """tall tumbler: ice, wine layer (fill_w) + soda layer on top (fill_s) -> wine colour lightens a bit; fizz bubbles"""
    L = Image.new("RGBA", (300, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    x0, x1, top, bot = 40, 260, 40, 400
    lvl = fill_w + fill_s
    for (cx, cy, a) in [(110, 140, .2), (190, 120, .9), (140, 230, 1.4), (200, 300, .6), (100, 320, 1.1)]:
        r = 46; pts = [(cx + r * math.cos(a + i * math.pi / 2), cy + r * math.sin(a + i * math.pi / 2)) for i in range(4)]
        d.polygon(pts, fill=(220, 236, 244, 190))
    if lvl > .02:
        lt = bot - 12 - (bot - top - 40) * lvl
        col = WINE if fill_s < .05 else (150, 30, 50)
        d.rectangle((x0 + 10, lt, x1 - 10, bot - 12), fill=col)
        for (cx, cy, a) in [(110, 140, .2), (190, 120, .9), (140, 230, 1.4), (200, 300, .6), (100, 320, 1.1)]:
            if cy > lt:
                r = 46; pts = [(cx + r * math.cos(a + i * math.pi / 2), cy + r * math.sin(a + i * math.pi / 2)) for i in range(4)]
                d.polygon(pts, fill=WINE_L); d.line(pts + [pts[0]], fill=(230, 160, 170), width=4)
        if fizz or fill_s > .05:
            rr = random.Random(int(t * 20))
            for _ in range(40):
                x = rr.uniform(x0 + 20, x1 - 20); y = rr.uniform(lt + 6, bot - 20); r = rr.uniform(3, 7)
                d.ellipse((x - r, y - r, x + r, y + r), outline=(255, 220, 226), width=2)
            d.ellipse((x0 + 10, lt - 10, x1 - 10, lt + 10), fill=(220, 120, 140))
    if lemon: L.alpha_composite(LEMW.resize((120, 120)), (170, -10))
    d = ImageDraw.Draw(L)
    d.line([(x0, top), (x0 + 8, bot), (x1 - 8, bot), (x1, top)], fill=CREAM, width=8)
    d.rectangle((x0 + 8, bot - 14, x1 - 8, bot), fill=CREAM)
    d.line((x0 + 30, top + 60, x0 + 38, bot - 60), fill=(255, 255, 255, 150), width=10)
    return L.resize((int(L.width * scale), int(L.height * scale)), Image.LANCZOS)


SC = [(0, 2.2), (2.2, 4.2), (4.2, 6.4), (6.4, 8.4), (8.4, 9.8), (9.8, 13.2), (13.2, 18.0)]
CT = 6
TOTAL = SC[-1][1]; N = int(TOTAL * FPS)
PX = RW / 2


def football(r=95):
    """flat vector football: white ball, black pentagon + seams"""
    L = Image.new("RGBA", (2 * r + 20, 2 * r + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(L); c = L.width / 2
    d.ellipse((c - r, c - r, c + r, c + r), fill=(250, 250, 246), outline=(30, 30, 30), width=6)
    def pent(cx, cy, rr, rot):
        return [(cx + rr * math.cos(rot + i * 2 * math.pi / 5), cy + rr * math.sin(rot + i * 2 * math.pi / 5)) for i in range(5)]
    d.polygon(pent(c, c, r * .32, -math.pi / 2), fill=(30, 30, 30))
    for i in range(5):
        a = -math.pi / 2 + i * 2 * math.pi / 5
        px, py = c + r * .32 * math.cos(a), c + r * .32 * math.sin(a)
        qx, qy = c + r * .78 * math.cos(a), c + r * .78 * math.sin(a)
        d.line((px, py, qx, qy), fill=(30, 30, 30), width=5)
        ox, oy = c + r * .98 * math.cos(a + math.pi / 5), c + r * .98 * math.sin(a + math.pi / 5)
        d.polygon(pent(ox, oy, r * .26, a + math.pi / 5), fill=(30, 30, 30))
    mask = Image.new("L", L.size, 0); ImageDraw.Draw(mask).ellipse((c - r, c - r, c + r, c + r), fill=255)
    out = Image.new("RGBA", L.size, (0, 0, 0, 0)); out.paste(L, (0, 0), mask)
    ImageDraw.Draw(out).ellipse((c - r, c - r, c + r, c + r), outline=(30, 30, 30), width=6)
    ImageDraw.Draw(out).ellipse((c - r * .7, c - r * .75, c - r * .25, c - r * .45), fill=(255, 255, 255, 200))
    return out


BALL = football(118)


def mic_pill(d, y, text, f, fill, col):
    """röportaj etiketi: mikrofon simgesi + yazı"""
    w = d.textlength(text, font=f); x0 = RW / 2 - (w + 90) / 2
    d.rounded_rectangle((x0 - 30, y - 14, x0 + w + 120, y + f.size + 18), 40, fill=fill)
    mx, my = x0 + 25, y + f.size * .45
    d.rounded_rectangle((mx - 16, my - 34, mx + 16, my + 14), 16, fill=col)
    d.arc((mx - 26, my - 20, mx + 26, my + 26), 0, 180, fill=col, width=6)
    d.line((mx, my + 26, mx, my + 40), fill=col, width=6); d.line((mx - 14, my + 40, mx + 14, my + 40), fill=col, width=6)
    d.text((x0 + 80, y), text, font=f, fill=col)


def pour(img, bottle, mouth_to, ang, length_col, t, w=18):
    bt = bottle.rotate(ang, expand=True, resample=Image.BICUBIC)
    paste_c(img, bt, mouth_to[0] + 170, mouth_to[1] - 170)
    d = ImageDraw.Draw(img)
    return d


def frame(fi):
    t = fi / FPS
    img = base.copy(); d = ImageDraw.Draw(img)
    if t < SC[0][1]:
        lt = t
        mic_pill(d, 180, "MESSI BİR RÖPORTAJINDA DEMİŞTİ:", B(76), CREAM, INK)
        ctext(d, 310, "“ŞARABI GAZOZLA", B(168), ACC)
        ctext(d, 470, "KARIŞTIRIRIM.”", B(168), ACC)
        paste_c(img, glass(.5, .45 * min(1, lt / 1.6), t, fizz=True), PX - 120, 1300)
        paste_c(img, SODA.resize((int(SODA.width * 1.4), int(SODA.height * 1.4))).rotate(120, expand=True, resample=Image.BICUBIC), PX + 270, 960)
        d = ImageDraw.Draw(img)
        d.line([(PX + 110, 1040), (PX + 30, 1060), (PX - 100, 1100)], fill=(236, 240, 214), width=16, joint="curve")
        bb = BALL.rotate(-lt * 120, resample=Image.BICUBIC); paste_c(img, bb, PX + 300, 1440)
    elif t < SC[1][1]:
        lt = t - SC[1][0]
        ctext(d, 200, "İSPANYA'DA BUNUN ADI VAR:", B(96), CREAM)
        ctext(d, 320, "TINTO DE VERANO.", B(170), ACC)
        if lt > .4: pill(d, 540, "YANİ: YAZ ŞARABI", B(72), CREAM, INK)
        paste_c(img, glass(.5, .45, t, lemon=True), PX, 1230)
    elif t < SC[2][1]:
        lt = t - SC[2][0]
        ctext(d, 200, "1. BARDAĞI BUZLA DOLDUR,", B(110), CREAM); ctext(d, 330, "YARISI KIRMIZI ŞARAP.", B(130), ACC)
        paste_c(img, glass(.5 * ease(lt / 1.6), 0, t), PX - 100, 1260)
        bt = BOTTLE.rotate(125, expand=True, resample=Image.BICUBIC); paste_c(img, bt, PX + 240, 830)
        d = ImageDraw.Draw(img)
        if lt < 1.6: d.line([(PX + 105, 905), (PX + 30, 935), (PX - 80, 1040)], fill=WINE_L, width=18, joint="curve")
    elif t < SC[3][1]:
        lt = t - SC[3][0]
        ctext(d, 200, "2. ÜSTÜNE", B(120), CREAM); ctext(d, 330, "YARISI GAZOZ.", B(150), ACC)
        paste_c(img, glass(.5, .45 * ease(lt / 1.5), t, fizz=True), PX - 100, 1260)
        sb = SODA.resize((int(SODA.width * 1.5), int(SODA.height * 1.5))).rotate(125, expand=True, resample=Image.BICUBIC); paste_c(img, sb, PX + 250, 830)
        d = ImageDraw.Draw(img)
        if lt < 1.5: d.line([(PX + 95, 905), (PX + 20, 935), (PX - 80, 1040)], fill=(236, 240, 214), width=16, joint="curve")
        pill(d, 520, "LİMONLU GAZOZ EN İYİSİ", B(72), CREAM, INK)
    elif t < SC[4][1]:
        lt = t - SC[4][0]
        ctext(d, 200, "3. BİR DİLİM LİMON.", B(130), CREAM); ctext(d, 340, "BİTTİ.", B(170), ACC)
        k = ease(lt / .5)
        paste_c(img, glass(.5, .45, t, lemon=k > .95, fizz=True), PX, 1260)
        if k < .95: img.alpha_composite(LEMW.resize((150, 150)), (int(PX - 10), int(700 + 300 * k)))
    elif t < SC[5][1]:
        lt = t - SC[5][0]
        ctext(d, 190, "PEKİ GERÇEKTEN", B(130), CREAM); ctext(d, 320, "DAHA ÇABUK ÇARPAR MI?", B(130), ACC)
        paste_c(img, glass(.5, .45, t, lemon=True, scale=1.5, fizz=True), PX, 1140)
        d = ImageDraw.Draw(img)
        if lt > .8:
            pill(d, 520, "KÜÇÜK BİR ARAŞTIRMA: 21 KİŞİDEN 14'ÜNDE EVET.", B(64), ACC, INK)
        if lt > 1.4:
            for i, ln in enumerate(["Alkol kana biraz daha hızlı geçti; fark ilk yarım saatte.", "Toplam miktar değişmiyor. Yine de yavaş iç, yanında su olsun."]):
                f = FI(42)
                while d.textlength(ln, font=f) > 980: f = FI(f.size - 2)
                d.text((RW / 2 - d.textlength(ln, font=f) / 2, 1430 + i * 60), ln, font=f, fill=CREAM)
    else:
        cta_yilbasi(img, t - SC[CT][0])
    return img


if ONLY:
    for s_ in ONLY:
        frame(int(s_ * FPS)).convert("RGB").resize((540, 960)).save(f"{FR}/prev_{s_:05.2f}.png")
    sys.exit()

for fi in range(N):
    frame(fi).convert("RGB").save(f"{FR}/{fi:04d}.jpg", quality=88)


def real(name, maxdur=None, fade=.08, trim=True):
    fs = sorted(glob.glob(f"{SND}/{name}.*"))
    if not fs: return None
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", fs[0], "-ac", "1", "-ar", str(sfx.SR), "-f", "s16le", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, "<i2").astype(float) / 32768
    if trim:
        nz = np.where(np.abs(x) > .02)[0]
        if len(nz): x = x[max(0, nz[0] - int(.01 * sfx.SR)):]
    if maxdur: x = x[:int(maxdur * sfx.SR)]
    k = min(len(x) // 2, int(fade * sfx.SR)); x[-k:] *= np.linspace(1, 0, k)
    return x / (np.max(np.abs(x)) + 1e-9) * .8


m = sfx.Mix(TOTAL)
def put(name, t, maxdur=None, gain=1.0):
    x = real(name, maxdur)
    if x is not None: m.add(x, t, gain=gain)


put("kopuk_dokme", 0.0, 1.8, .8)
put("vuus", SC[1][0], .4, .45); put("pop", SC[1][0] + .4, .3, .4)
put("vuus", SC[2][0], .4, .4); put("buz", SC[2][0] + .05, .9, .7); put("dokme", SC[2][0] + .3, 1.5, .9)
put("vuus", SC[3][0], .4, .4); put("kopuk_dokme", SC[3][0] + .1, 1.5, .95)
put("plop", SC[4][0] + .4, .5, .6)
put("vuus", SC[5][0], .4, .45); put("pop", SC[5][0] + .8, .3, .5)
put("vuus", SC[CT][0], .5, .45); put("pop", SC[CT][0] + .6, .3, .55)
mus = real("muzik_yilbasi", TOTAL + .5, fade=1.2, trim=False)
if mus is not None:
    mus = mus[:len(m.L)]; fi_ = int(.3 * sfx.SR); mus[:fi_] *= np.linspace(0, 1, fi_)
    env = np.abs(m.L) + np.abs(m.R); k_ = int(.08 * sfx.SR); env = np.convolve(env, np.ones(k_) / k_, mode="same")
    bed = mus * (1 - .45 * np.clip(env / .12, 0, 1)) * .34
    m.L[:len(bed)] += bed; m.R[:len(bed)] += bed
m.write(f"{FR}/audio.wav", target=-1.5, room=False)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{FR}/%04d.jpg", "-i", f"{FR}/audio.wav", "-shortest",
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", OUT], check=True)
print("ok", OUT, N, "frames", round(TOTAL, 1), "s")

