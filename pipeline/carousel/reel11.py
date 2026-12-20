"""Reels 11 (Reels 10 devamı) – ÜST/ALT, SICAK/SOĞUK NE DEMEK? "BİRİ YÜZER, BİRİ BATAR!"
Ale mayası (S. cerevisiae) köpükle yüzeye çıkar (üst mayalanma), sıcakta (~15-24°C) hızlı, meyvemsi esterler;
lager mayası (S. pastorianus) dibe çöker (alt mayalanma), soğukta (~7-13°C) yavaş, haftalarca soğukta dinlendirilir (Britannica, Homebrewers Association, Craft Beer & Brewing).
Eski: Reels 10 (ek paylaşım, Enes'in örnek videosu gibi): LAGER · ALE · PILSNER · STOUT – "ASIL FARK RENK DEĞİL, MAYA."
Kraft zemin, bantlı kâğıt kart, 4 bardak, yırtık kâğıt etiketler, dev soru işareti; sonra tek tek fark. 1080x1920, 30 fps.
Bilgi: ale üst mayalanma (~15-24°C), lager alt mayalanma (~7-13°C), adı Almanca lagern (depolamak);
pilsner bir lager türü, 1842 Plzeň (Pilsner Urquell; Wikipedia, prazdroj.cz); stout koyu bir ale, rengi kavrulmuş arpa/maltdan;
Guinness Draught ~%4,2. Kapanış cta_yilbasi (Enes: ek paylaşımlar çoğunlukla kitap reklamı)."""
import sys
from reelfx import *
from reel_cta import cta_tarif, cta_yilbasi
_D = ImageDraw.Draw(Image.new("RGBA", (1, 1)))

OUT = sys.argv[1] if len(sys.argv) > 1 else "reel_maya.mp4"
ONLY = [float(a) for a in sys.argv[2:]]
FR = "reel11_frames"
KRAFT = (196, 164, 122); KRAFT_D = (170, 138, 98); PAPER = (246, 242, 232); TAPE = (226, 214, 184, 210)
INKD = (34, 26, 20); LAB = (204, 170, 112); ACC = (190, 40, 36)
FOAM = (250, 246, 236); FOAM_T = (196, 150, 100)
BEERS = {  # ad: (renk, açık renk, köpük, bardak tipi)
    "LAGER": ((232, 170, 40), (248, 206, 90), FOAM, "straight"),
    "ALE": ((196, 84, 30), (226, 120, 56), FOAM, "nonic"),
    "PILSNER": ((240, 200, 80), (252, 228, 140), FOAM, "pils"),
    "STOUT": ((30, 20, 16), (60, 40, 30), FOAM_T, "tulip"),
}
ORDER = ["LAGER", "ALE", "PILSNER", "STOUT"]


def glass(name, t=0.0, yeast=None, k=1.0, ypos=None):
    """düz renkli bira bardağı; yeast='top'/'bottom' ise maya noktaları yukarıda/aşağıda kaynar"""
    col, colL, foam, kind = BEERS[name]
    Wd, Hd = 300, 560
    L = Image.new("RGBA", (Wd, Hd), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    if kind == "straight": poly = [(30, 90), (270, 90), (255, 540), (45, 540)]; ftop = 60
    elif kind == "nonic": poly = [(20, 110), (280, 110), (268, 200), (255, 540), (45, 540), (32, 200)]; ftop = 80
    elif kind == "pils": poly = [(40, 40), (260, 40), (205, 470), (195, 540), (105, 540), (95, 470)]; ftop = 0
    else: poly = [(50, 120), (250, 120), (275, 300), (240, 540), (60, 540), (25, 300)]; ftop = 90
    m = Image.new("L", (Wd, Hd), 0); ImageDraw.Draw(m).polygon(poly, fill=255)
    liq = Image.new("RGBA", (Wd, Hd), col + (255,)); ld = ImageDraw.Draw(liq)
    ld.rectangle((Wd * .55, 0, Wd, Hd), fill=tuple(int(c * .88) for c in col) + (255,))
    rr = random.Random(hash(name) % 100)
    for i in range(18):  # yükselen kabarcıklar
        x = rr.uniform(60, 240); sp = rr.uniform(60, 140); y = (rr.uniform(0, Hd) - t * sp) % (Hd - 120) + 120; r = rr.uniform(3, 7)
        ld.ellipse((x - r, y - r, x + r, y + r), fill=colL + (200,))
    if yeast:
        for i in range(26):
            x = rr.uniform(60, 240); base = (175 if yeast == "top" else 490) if ypos is None else 175 + 315 * ypos
            y = base + 25 * math.sin(t * 6 + i) + rr.uniform(-20, 20); r = rr.uniform(5, 9)
            ld.ellipse((x - r, y - r, x + r, y + r), fill=(255, 236, 170, 255) if name != "STOUT" else (230, 200, 150, 255))
    L.paste(liq, (0, 0), m); d = ImageDraw.Draw(L)
    top = poly[0][1]
    fh = 60 + 6 * math.sin(t * 3)
    for j in range(7):  # köpük
        cx = poly[0][0] + (poly[1][0] - poly[0][0]) * j / 6
        d.ellipse((cx - 40, top - fh * .7 + 6 * math.sin(t * 4 + j), cx + 40, top + 30), fill=foam)
    d.rectangle((poly[0][0], top - 10, poly[1][0], top + 36), fill=foam)
    d.line(poly + [poly[0]], fill=(255, 255, 255, 220), width=7)
    d.line((poly[0][0] + 30, top + 70, poly[0][0] + 40, 470), fill=(255, 255, 255, 120), width=10)
    if k != 1: L = L.resize((int(Wd * k), int(Hd * k)), Image.LANCZOS)
    return L


def outlined(L, w=10):
    a = L.split()[3].filter(ImageFilter.MaxFilter(w * 2 + 1))
    O = Image.new("RGBA", L.size, (255, 255, 255, 0)); O.putalpha(a)
    base = Image.new("RGBA", (L.width + 0, L.height), (0, 0, 0, 0)); base.alpha_composite(O); base.alpha_composite(L)
    return base


def pad(L, p=16):
    N = Image.new("RGBA", (L.width + 2 * p, L.height + 2 * p), (0, 0, 0, 0)); N.alpha_composite(L, (p, p)); return N


def label(text, size=92, rot=0.0, seed=1):
    f = B(size); w = int(_D.textlength(text, font=f)) + 70; h = size + 36
    L = Image.new("RGBA", (w, h + 10), (0, 0, 0, 0)); d = ImageDraw.Draw(L); rr = random.Random(seed)
    pts = [(x, rr.uniform(0, 8)) for x in range(0, w + 1, 18)] + [(w - rr.uniform(0, 6), h / 2)] + \
          [(x, h - rr.uniform(0, 8)) for x in range(w, -1, -18)] + [(rr.uniform(0, 6), h / 2)]
    d.polygon(pts, fill=LAB); d.text((35, 14), text, font=f, fill=INKD)
    return L.rotate(rot, expand=True, resample=Image.BICUBIC)


def hop(s=1.0):
    L = Image.new("RGBA", (300, 340), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.polygon([(150, 40), (60, 0), (20, 60), (90, 70)], fill=(70, 140, 60)); d.polygon([(150, 40), (240, 0), (285, 70), (200, 70)], fill=(60, 128, 52))
    d.line((150, 10, 150, 70), fill=(90, 120, 50), width=8)
    rows = 7
    for row in range(rows):
        wdt = 30 + 90 * math.sin(math.pi * (row + .6) / (rows + .4))
        n = max(2, int(wdt / 26)); y = 70 + row * 36
        for c in range(n):
            x = 150 - wdt / 2 + (c + .5) * wdt / n + (row % 2) * 6
            d.polygon([(x - 26, y), (x, y - 16), (x + 26, y), (x + 4, y + 40)], fill=(156, 204, 86), outline=(96, 150, 52))
    return L.resize((int(300 * s), int(340 * s)))


def wheat(s=1.0):
    L = Image.new("RGBA", (220, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.line((110, 420, 110, 60), fill=(200, 150, 70), width=8)
    for i in range(8):
        y = 80 + i * 36
        for sgn in (-1, 1):
            d.ellipse((110 + sgn * 6 - 22 + sgn * 18, y - 16, 110 + sgn * 6 + 22 + sgn * 18, y + 22), fill=(222, 170, 80), outline=(176, 124, 50), width=3)
    d.ellipse((92, 30, 128, 86), fill=(222, 170, 80))
    return L.resize((int(220 * s), int(420 * s))).rotate(-25, expand=True)


def qmark(t):
    f = ImageFont.truetype("/home/claude/fonts/caveat-brush.ttf", 300)
    L = Image.new("RGBA", (260, 360), (0, 0, 0, 0)); ImageDraw.Draw(L).text((40, -10), "?", font=f, fill=INKD)
    return L.rotate(8 * math.sin(t * 3), expand=True, resample=Image.BICUBIC)


rs = random.Random(3)
SPECK = [(rs.uniform(0, RW), rs.uniform(0, RH), rs.uniform(2, 5), rs.uniform(50, 120)) for _ in range(320)]
HOP = hop(.95); WHEAT = wheat(.8)
GL = {n: pad(glass(n)) for n in ORDER}


def background(t):
    img = Image.new("RGBA", (RW, RH), KRAFT + (255,)); d = ImageDraw.Draw(img)
    for (x, y, r, sp) in SPECK:
        yy = (y + t * sp) % RH
        d.ellipse((x - r, yy - r, x + r, yy + r), fill=KRAFT_D)
    return img


def card(img, t, y0=330, y1=1480, rot=0.0):
    C = Image.new("RGBA", (RW - 60, y1 - y0), PAPER + (255,)); d = ImageDraw.Draw(C)
    rr = random.Random(2)
    for _ in range(500):
        x, y = rr.uniform(0, C.width), rr.uniform(0, C.height); d.point((x, y), fill=(232, 226, 212))
    C = C.rotate(rot, expand=True, resample=Image.BICUBIC, fillcolor=(0, 0, 0, 0))
    paste_c(img, C, RW / 2, (y0 + y1) / 2 + 12 * math.sin(t * 2.6))
    d = ImageDraw.Draw(img)
    for (x, y, a) in ((70, y0 + 10, 35), (RW - 70, y1 - 10, 35)):
        T = Image.new("RGBA", (220, 64), TAPE); T = T.rotate(a, expand=True)
        img.alpha_composite(T, (int(x - T.width / 2), int(y - T.height / 2)))


XS = [170, 410, 660, 905]
LBL = {n: label(n, 84, rot=[1.5, -1, 1, -1.5][i], seed=i + 3) for i, n in enumerate(ORDER)}


def lineup(img, t, lt, enter=True, hl=None):
    for i, n in enumerate(ORDER):
        g = GL[n]
        k = back((lt - .1 * i) / .35) if enter else 1
        if k <= 0: continue
        gg = g.resize((max(1, int(g.width * .8 * k)), max(1, int(g.height * .8 * k))))
        if hl and n != hl: gg.putalpha(gg.split()[3].point(lambda v: v * .35))
        gg = gg.rotate(2 * math.sin(t * 2.4 + i), expand=True, resample=Image.BICUBIC)
        paste_c(img, gg, XS[i], 1100 - (gg.height - 0) / 2 + 200)
        lb = LBL[n]; yy = 1330 + (40 if i % 2 else 0)
        if lt > .3 + .1 * i:
            kk_ = back((lt - .3 - .1 * i) / .3); l2 = lb.resize((max(1, int(lb.width * .62 * kk_)), max(1, int(lb.height * .62 * kk_))))
            paste_c(img, l2, XS[i], yy)



def thermo(hot, t):
    L = Image.new("RGBA", (180, 600), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    col = (214, 50, 40) if hot else (60, 140, 220)
    d.rounded_rectangle((60, 20, 120, 480), 30, fill=(250, 250, 250), outline=INKD, width=6)
    d.ellipse((30, 430, 150, 560), fill=col, outline=INKD, width=6)
    lvl = (140 if hot else 330) + 10 * math.sin(t * 4)
    d.rectangle((76, lvl, 104, 470), fill=col)
    for i in range(8): d.line((120, 60 + i * 50, 140, 60 + i * 50), fill=INKD, width=5)
    return L


def yeast_cell(t, k=1.0):
    L = Image.new("RGBA", (300, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.ellipse((30, 40, 210, 200), fill=(240, 214, 150), outline=INKD, width=6)
    d.ellipse((180 + 6 * math.sin(t * 5), 20, 270 + 6 * math.sin(t * 5), 100), fill=(240, 214, 150), outline=INKD, width=6)  # tomurcuk
    d.ellipse((90, 90, 140, 140), fill=(200, 160, 90))
    return L.resize((int(300 * k), int(260 * k)))


def sugar(t):
    L = Image.new("RGBA", (160, 160), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((20, 20, 140, 140), 14, fill=(255, 255, 255), outline=INKD, width=5)
    d.line((40, 50, 80, 50), fill=(220, 220, 220), width=8)
    return L.rotate(10 * math.sin(t * 3), expand=True)


def drift(img, lt, amt=.035):
    k = 1 + amt * lt; W2, H2 = int(RW * k), int(RH * k)
    z = img.resize((W2, H2), Image.BILINEAR)
    return z.crop(((W2 - RW) // 2, (H2 - RH) // 2, (W2 - RW) // 2 + RW, (H2 - RH) // 2 + RH))


def text_lines(img, lines, lt, tx, y0=580, maxw=470, size=56, step=.22):
    d = ImageDraw.Draw(img)
    for j, ln in enumerate(lines):
        dl = .4 + step * j
        if lt < dl: continue
        kq = ease((lt - dl) / .25); f = FI(size)
        while d.textlength(ln, font=f) > maxw: f = FI(f.size - 2)
        d.text((tx - d.textlength(ln, font=f) / 2 + (1 - kq) * 80, y0 + j * 76), ln, font=f, fill=INKD + (int(255 * kq),))


SC = [(0, 2.8), (2.8, 5.4), (5.4, 8.0), (8.0, 10.6), (10.6, 13.2), (13.2, 15.8), (15.8, 20.4)]
CT = 6
TOTAL = SC[-1][1]; N = int(TOTAL * FPS)


def header_title(img, t, y=150):
    tt = "BİRADA MAYA ÇEŞİTLERİ"; f = B(96); d = ImageDraw.Draw(img); w = d.textlength(tt, font=f)
    L = Image.new("RGBA", (int(w + 70), 124), (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
    ld.rounded_rectangle((0, 0, L.width - 1, L.height - 1), 22, fill=INKD); ld.text((35, 10), tt, font=f, fill=(246, 234, 214))
    L = L.rotate(-1 + .6 * math.sin(t * 2), expand=True, resample=Image.BICUBIC)
    img.alpha_composite(L, (int(RW / 2 - L.width / 2), int(y + 3 * math.sin(t * 3))))


def frame(fi):
    t = fi / FPS
    img = background(t)
    sc, lt = scene_of(SC, t)
    if sc == 0:
        card(img, t, 400, 1480, rot=-.6)
        header_title(img, t)
        q = qmark(t); paste_c(img, q, RW / 2, 620, shadow=False)
        ph = (t * .5) % 1
        a = pad(glass("ALE", t, yeast="top", k=1.15, ypos=max(0, .9 - 1.6 * ph))).rotate(3 * math.sin(t * 3), expand=True)
        b = pad(glass("LAGER", t, yeast="bottom", k=1.15, ypos=min(1, .1 + 1.6 * ph))).rotate(-3 * math.sin(t * 3), expand=True)
        paste_c(img, a, 280, 1010 + 10 * math.sin(t * 3)); paste_c(img, b, 800, 1010 - 10 * math.sin(t * 3))
        paste_c(img, label("ALE", 80, 2, 3), 280, 1390); paste_c(img, label("LAGER", 80, -2, 4), 800, 1390)
        d = ImageDraw.Draw(img)
        tt = "ÜST, ALT, SICAK, SOĞUK NE DEMEK?"; f = fit(tt, B(90)); d.text((RW / 2 - d.textlength(tt, font=f) / 2, 278), tt, font=f, fill=INKD)
        hook_box(img, 1520, "BİRİ YÜZER, BİRİ BATAR!", t, size=130, shake=(1.0, 1.3))
        return punch(img, lt)
    card(img, t, 300, 1520, rot=.5 * (-1) ** sc)
    header_title(img, t)
    if sc == 1:
        lb = label("MAYA NE YAPAR?", 110, -1.5, 7); k = back(lt / .3)
        paste_c(img, lb.resize((max(1, int(lb.width * k)), max(1, int(lb.height * k)))), RW / 2, 440)
        for i in range(3):
            x = 180 + i * 90 + 8 * math.sin(t * 4 + i); paste_c(img, sugar(t + i), x - (1 - ease(lt / .4)) * 500, 650)
        paste_c(img, yeast_cell(t, 1.0).rotate(6 * math.sin(t * 4), expand=True), 820, 650)
        d = ImageDraw.Draw(img); d.line((440, 650, 640, 650), fill=INKD, width=10); d.polygon([(640, 625), (680, 650), (640, 675)], fill=INKD)
        text_lines(img, ["Maya, şekeri yiyen", "minik bir mantar.", "Şekerden alkol ve", "gaz (köpük) yapar."], lt, RW / 2, 840, 900, 60)
        pop(img, 1340, "ŞEKERDEN ALKOL VE GAZ", B(90), CREAM, lt, .9, box=ACC, rot=-2)
        return punch(drift(img, lt), lt)
    specs = {2: ("ALE", "top", "ÜST", ["Ale mayası", "köpüğe tutunup", "yüzeye çıkar,", "üstte toplanır."], "ÜST MAYALANMA", None),
             3: ("LAGER", "bottom", "ALT", ["Lager mayası", "tankın dibine", "çöker, altta", "çalışır."], "ALT MAYALANMA", None),
             4: ("ALE", "top", "SICAK", ["15-24°C'de hızlı", "çalışır, birkaç", "günde biter.", "Meyvemsi koku", "çıkarır."], "HIZLI, MEYVEMSİ", True),
             5: ("LAGER", "bottom", "SOĞUK", ["7-13°C'de yavaş", "çalışır, sonra", "haftalarca soğukta", "dinlenir.", "Tadı sade, temiz."], "YAVAŞ, TEMİZ", False)}
    n, ye, ttl, lines, tag, hot = specs[sc]
    side = -1 if sc % 2 else 1
    gx = 300 if side < 0 else 780; tx = 780 if side < 0 else 300
    k = back(lt / .35)
    if hot is None:
        yp = (.9 - .9 * ease((lt - .3) / 1.4)) if ye == "top" else (.1 + .9 * ease((lt - .3) / 1.4))
        g = pad(glass(n, t, yeast=ye, k=1.35, ypos=yp)).rotate(5 * math.sin(t * 3), expand=True, resample=Image.BICUBIC)
        paste_c(img, g, gx + side * (1 - k) * 700, 900 + 14 * math.sin(t * 3.4))
    else:
        g = pad(glass(n, t, yeast=ye, k=1.0)).rotate(4 * math.sin(t * 3), expand=True)
        paste_c(img, g, gx + side * (1 - k) * 700 + 90 * side, 960)
        th = thermo(hot, t).rotate(4 * math.sin(t * 5), expand=True)
        paste_c(img, th, gx + side * (1 - k) * 700 - 150 * side, 880)
    lb = label(ttl, 120, rot=-2 * side, seed=sc)
    if lt > .15:
        kk_ = back((lt - .15) / .3); paste_c(img, lb.resize((max(1, int(lb.width * kk_)), max(1, int(lb.height * kk_)))), tx, 450)
    text_lines(img, lines, lt, tx)
    pop(img, 1340, tag, B(90), CREAM, lt, .6, box=ACC, rot=-2)
    return punch(drift(img, lt), lt) if sc < CT else img


def frame_all(fi):
    t = fi / FPS; sc, lt = scene_of(SC, t)
    if sc != CT: return frame(fi)
    img = Image.new("RGBA", (RW, RH), (58, 40, 28, 255)); dd = ImageDraw.Draw(img)
    for (x, y, r, sp) in SPECK: dd.ellipse((x - r, (y + t * sp) % RH - r, x + r, (y + t * sp) % RH + r), fill=(78, 56, 40))
    cta_yilbasi(img, lt)
    for i, n in enumerate(ORDER):
        g = GL[n].resize((int(GL[n].width * .38), int(GL[n].height * .38)))
        x = (lt * 200 + i * 300) % (RW + 300) - 150
        paste_c(img, g.rotate(8 * math.sin(t * 3 + i), expand=True), x, 1660 + 18 * math.sin(t * 4 + i))
    return punch(img, lt)


if render(frame_all, N, FR, OUT, None, ONLY):
    A = Audio(TOTAL)
    A.put("fokur", .1, 1.2, .35); A.put("pop", 1.0, .3, .55)
    for a, _ in SC[1:]: A.put("vuus", a, .4, .5)
    for a, _ in SC[1:6]: A.put("pop", a + .2, .25, .45); A.put("pop", a + .65, .25, .4)
    A.put("fokur", SC[2][0] + .3, 1.2, .4); A.put("kopuk_dokme", SC[3][0] + .2, .8, .35)
    A.put("pop", SC[CT][0] + 1.6, .3, .55)
    A.finish(f"{FR}/audio.wav", "muzik")
    encode(FR, f"{FR}/audio.wav", OUT)
    print("ok", OUT, N, "frames", round(TOTAL, 1), "s; durağan kare:", stillness(FR))
