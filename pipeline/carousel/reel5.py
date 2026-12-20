"""Reels 5: 'Sangria'ya pahalı şarap koyma' – yılbaşı kalabalığına sürahide Sangria (10 bardak). 1080x1920, 30 fps.
Kanca 0. saniyede, ilk karede sonuç (dolu sürahi + bardaklar); son sahne gönderilerin 8. sayfası gibi:
E-KİTAPLARIN LİNKİ PROFİL AÇIKLAMASINDA + iki kitap + LANSMANA ÖZEL %20 İNDİRİM etiketi + shopier linki."""
import sys, os, subprocess, math, glob
import numpy as np
from kk7 import *
import sfx
from reel_cta import cta_yilbasi

OUT = sys.argv[1] if len(sys.argv) > 1 else "reel_sangria.mp4"
ONLY = [float(a) for a in sys.argv[2:]]  # preview: render only these seconds as PNG
FR = "reel5_frames"; os.makedirs(FR, exist_ok=True)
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


STEP = .8
SC = [(0, 1.3), (1.3, 1.5 + STEP * 4), (1.5 + STEP * 4, 4.0 + STEP * 4), (4.0 + STEP * 4, 5.8 + STEP * 4), (5.8 + STEP * 4, 7.6 + STEP * 4),
      (7.6 + STEP * 4, 9.4 + STEP * 4), (9.4 + STEP * 4, 11.8 + STEP * 4), (11.8 + STEP * 4, 13.2 + STEP * 4), (13.2 + STEP * 4, 18.0 + STEP * 4)]
PF = 6  # püf noktası scene index
CT = 8  # CTA scene index
TOTAL = SC[-1][1]; N = int(TOTAL * FPS)
PX = RW / 2


def hook_frame(img, t):
    paste_c(img, pitcher(1, 4, t, scale=.95), PX - 120, 1260)
    for j, x in enumerate((780, 960)):
        paste_c(img, tumbler(1, scale=1.0), x - j * 40, 1380 + j * 110)
    return ImageDraw.Draw(img)


def frame(fi):
    t = fi / FPS
    img = base.copy()
    if t < SC[CT][0]:
        ob = ORBIG.rotate(-t * 5, resample=Image.BICUBIC)
        img.alpha_composite(ob, (int(RW - ob.width * .38), int(1780 - ob.height / 2)))
    d = ImageDraw.Draw(img)
    if t < SC[0][1]:
        d = hook_frame(img, t)
        ctext(d, 150, "SANGRIA'YA", B(170), CREAM)
        f2 = B(190); t2 = "PAHALI ŞARAP"
        w2 = d.textlength(t2, font=f2); x2 = RW / 2 - w2 / 2
        d.text((x2, 320), t2, font=f2, fill=ACC)
        # hand-drawn double underline under PAHALI ŞARAP
        for k, yy in enumerate((500, 524)):
            pts = [(x2 - 10 + (w2 + 20) * j / 12, yy + 5 * math.sin(j * 1.7 + k)) for j in range(13)]
            d.line(pts, fill=ACC, width=10 - 3 * k, joint="curve")
        # KOYMA: big, red highlight box, slight tilt + pulse
        f3 = B(int(230 * (1 + .05 * math.sin(t * 9)))); t3 = "KOYMA!"
        w3 = d.textlength(t3, font=f3)
        box = Image.new("RGBA", (int(w3 + 90), f3.size + 50), (0, 0, 0, 0)); bd_ = ImageDraw.Draw(box)
        bd_.rounded_rectangle((0, 0, box.width - 1, box.height - 1), 30, fill=(214, 34, 44))
        bd_.text((45, 8), t3, font=f3, fill=CREAM)
        box = box.rotate(-3, expand=True, resample=Image.BICUBIC)
        paste_c(img, box, RW / 2, 700)
        d = ImageDraw.Draw(img)
    elif t < SC[1][1]:
        lt = t - SC[1][0]
        ctext(d, 180, "1. MEYVELERİ", B(160), CREAM); ctext(d, 340, "SÜRAHİYE AT.", B(160), ACC)
        j = min(3, int(max(0, lt - .2) // STEP)); ph = max(0, lt - .2) % STEP
        paste_c(img, pitcher(0, j + (1 if ph > .45 else 0), t, scale=.95), PX, 1320)
        d = ImageDraw.Draw(img)
        for k, (it, _) in enumerate(FRUITS):
            if lt > .2 + k * STEP: pill(d, 520 + k * 90, it, B(64), CREAM if k % 2 == 0 else ACC, INK)
        if ph < .45 and lt > .2:
            yy = 920 + ph / .45 * 400; kind = FRUITS[j][1]
            if kind == "orange":
                img.alpha_composite(ORW.resize((130, 130)), (int(PX - 65), int(yy - 65))); img.alpha_composite(ORW.resize((110, 110)), (int(PX + 40), int(yy - 110)))
            elif kind == "apple":
                for q in range(4): apple_cube(d, PX - 70 + q * 45, yy - (q % 2) * 40, 22, q)
            elif kind == "pom":
                rr2 = random.Random(2)
                for q in range(14): pom_seed(d, PX - 90 + rr2.uniform(0, 180), yy - rr2.uniform(0, 90), q)
            else:
                cinnamon(d, PX, yy, 260, .5 + ph * 3)
                for q in range(4): clove(d, PX - 120 + q * 80, yy - 60 - (q % 2) * 30, 1.0)
    elif t < SC[2][1]:
        lt = t - SC[2][0]
        ctext(d, 180, "2. ŞEKER VE", B(160), CREAM); ctext(d, 340, "SERT İÇKİ EKLE.", B(160), ACC)
        paste_c(img, pitcher(.12 if lt > 1.0 else 0, 4, t, scale=.95), PX, 1330)
        d = ImageDraw.Draw(img)
        pill(d, 530, "3 YEMEK KAŞIĞI ŞEKER YA DA BAL", B(68), CREAM, INK)
        if lt > .8: pill(d, 626, "YARIM SU BARDAĞI BRENDİ YA DA VOTKA", B(68), ACC, INK)
        if lt > 1.4: pill(d, 722, "İSTERSEN BİRAZ ELMA LİKÖRÜ", B(68), CREAM, INK)
        if lt > 1.7:
            f_ = B(56); tt = "(BUNLAR TERCİHİNE KALMIŞ)"
            d.text((RW / 2 - d.textlength(tt, font=f_) / 2, 812), tt, font=f_, fill=(240, 210, 190))
        if lt < .8:  # spoon of sugar tipping in
            yy = 960; d.ellipse((PX - 90, yy - 30, PX + 30, yy + 30), fill=(200, 200, 206)); d.line((PX + 20, yy, PX + 170, yy - 60), fill=(200, 200, 206), width=18)
            d.ellipse((PX - 70, yy - 20, PX + 10, yy + 14), fill=(250, 246, 236))
            for q in range(6):
                y_ = yy + 30 + ((lt * 3 + q * .17) % 1) * 300; d.rectangle((PX - 40 + q * 8, y_, PX - 34 + q * 8, y_ + 6), fill=(250, 246, 236))
        else:
            bt = BRANDY.rotate(125, expand=True, resample=Image.BICUBIC)
            paste_c(img, bt, PX + 280, 1050)
            d = ImageDraw.Draw(img)
            d.line([(PX + 165, 1110), (PX + 90, 1130), (PX + 10, 1180)], fill=(214, 140, 60), width=14, joint="curve")
    elif t < SC[3][1]:
        lt = t - SC[3][0]
        ctext(d, 180, "3. 2 ŞİŞE", B(160), CREAM); ctext(d, 340, "ŞARABI DÖK.", B(160), ACC)
        paste_c(img, pitcher(.12 + .85 * ease(lt / 1.6), 4, t, scale=.95), PX - 40, 1250)
        bt = BOTTLE.rotate(125, expand=True, resample=Image.BICUBIC)
        paste_c(img, bt, PX + 250, 800)
        d = ImageDraw.Draw(img)
        if lt < 1.6: d.line([(PX + 105, 880), (PX + 40, 920), (PX - 20, 1000)], fill=WINE_L, width=20, joint="curve")
        pill(d, 530, "UCUZ, MEYVEMSİ BİR ŞARAP YETER.", B(68), CREAM, INK)
    elif t < SC[4][1]:
        lt = t - SC[4][0]
        ctext(d, 180, "4. EN AZ 4 SAAT", B(160), CREAM); ctext(d, 340, "BUZDOLABINDA BEKLET.", B(150), ACC)
        paste_c(img, fridge(t, 1).resize((520, 721)), PX - 120, 1150)
        paste_c(img, clock(lt), PX + 280, 930)
        d = ImageDraw.Draw(img)
        pill(d, 530, "MİSAFİR GELMEDEN HAZIR OLSUN.", B(68), CREAM, INK)
    elif t < SC[5][1]:
        lt = t - SC[5][0]
        ctext(d, 180, "5. BUZU BARDAĞA KOY,", B(150), CREAM); ctext(d, 340, "SÜRAHİYE DEĞİL.", B(160), ACC)
        pv = pitcher(.8, 4, t, scale=.62).rotate(38, expand=True, resample=Image.BICUBIC)
        paste_c(img, pv, PX + 160, 960)
        paste_c(img, tumbler(ease(lt / 1.4), scale=1.4), PX - 140, 1260)
        d = ImageDraw.Draw(img)
        if lt < 1.4: d.line([(PX - 50, 930), (PX - 110, 980), (PX - 140, 1120)], fill=WINE_L, width=16, joint="curve")
    elif t < SC[PF][1]:
        lt = t - SC[PF][0]
        # star badge + title
        f_ = B(150); tt = "PÜF NOKTASI:"; w_ = d.textlength(tt, font=f_)
        d.rounded_rectangle((RW / 2 - w_ / 2 - 40, 160, RW / 2 + w_ / 2 + 40, 160 + 170), 40, fill=ACC)
        d.text((RW / 2 - w_ / 2, 172), tt, font=f_, fill=INK)
        ctext(d, 370, "SERVİSTE ÜSTÜNE EKLE:", B(130), CREAM)
        for k, it in enumerate(["ZENCEFİLLİ TONİK", "SODA", "YA DA GAZOZ"]):
            if lt > .25 + k * .4: pill(d, 540 + k * 100, it, B(72), ACC if k % 2 == 0 else CREAM, INK)
        paste_c(img, tumbler(1, scale=1.45), PX - 120, 1300)
        lab = ["TONİK", "SODA", "GAZOZ"][min(2, int(lt / .8))]
        sb = down(art_soda_bottle((230, 236, 200), label=lab, cap=(60, 140, 80), glass=(170, 214, 196))).rotate(120, expand=True, resample=Image.BICUBIC)
        paste_c(img, sb, PX + 210, 1000)
        d = ImageDraw.Draw(img)
        d.line([(PX + 75, 1060), (PX + 20, 1090), (PX - 70, 1160)], fill=(236, 240, 220), width=12, joint="curve")
        rr = random.Random(int(t * 12))
        for _ in range(26):  # fizz
            x = PX - 120 + rr.uniform(-120, 120); y = 1130 + rr.uniform(-90, 220); r = rr.uniform(4, 10)
            d.ellipse((x - r, y - r, x + r, y + r), outline=(255, 236, 230), width=3)
        pill(d, 1460, "FERAHLATIR, KALABALIKTA DAHA ÇOK BARDAK ÇIKAR.", B(60), CREAM, INK)
    elif t < SC[7][1]:
        lt = t - SC[7][0]
        ctext(d, 180, "BİTTİ.", B(190), CREAM); ctext(d, 370, "10 BARDAK SANGRIA.", B(170), ACC)
        for j in range(10):
            k = ease((lt - j * .05) / .35)
            x = 130 + (j % 5) * 205; y = 900 + (j // 5) * 290 + 200 * (1 - k)
            paste_c(img, tumbler(1, scale=.8), x, y)
        d = ImageDraw.Draw(img)
    else:
        lt = t - SC[CT][0]
        cta_yilbasi(img, lt)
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


put("dokme", 0.0, 1.1, .6)
put("vuus", SC[1][0], .4, .45)
for j in range(4):
    put("pop", SC[1][0] + .2 + j * STEP, .3, .4); put("plop", SC[1][0] + .2 + j * STEP + .4, .5, .6)
put("vuus", SC[2][0], .4, .4); put("pop", SC[2][0] + .3, .3, .4); put("dokme", SC[2][0] + .85, .9, .7)
put("dokme", SC[3][0], 1.8, .95)
put("vuus", SC[4][0], .4, .4); put("kapak", SC[4][0] + .3, .5, .5)
put("buz", SC[5][0], 1.0, .8); put("dokme", SC[5][0] + .2, 1.2, .8)
put("vuus", SC[PF][0], .4, .4); put("kopuk_dokme", SC[PF][0] + .3, 1.6, .9)
put("serefe", SC[7][0] + .4, 1.2)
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
