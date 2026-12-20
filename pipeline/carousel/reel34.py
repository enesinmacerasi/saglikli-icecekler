"""Reels 34 (KİTAP, 15 Aralık 18:30, %20 + yapay zeka/barmen notu; Enes'in isteğiyle Reels 31 Old Fashioned'ın yerine):
'VİSKİYE SU EKLEMEK AYIP DEĞİL! BİRKAÇ DAMLA TADINI AÇAR.' Barmen notu: birkaç damla oda sıcaklığında su damlat.
Kaynak: Karlsson & Friedman, Scientific Reports 2017 'Dilution of whisky – the molecular perspective' (doi 10.1038/s41598-017-06423-5);
phys.org/news/2017-08-whisky ('a few drops of water enhance the taste of whiskies', guaiakol 'the air-liquid interface');
popsci.com why-whiskey-tastes-better-with-splash-h2o ('Adding a bit of water moves guaiacol closer to the surface, where you can better smell
and taste it'). Ölçü yok. Kapanış cta_kitaplar(ai=True); ses r34 (atempo 1.06)."""
import sys, os, json
from reelfx import *
from bold import art_bottle
from reel_cta import cta_kitaplar
from reel_glass import glass
from reel_bar import xmark, check

OUT = sys.argv[1] if len(sys.argv) > 1 else "reel_viski_su.mp4"
ONLY = [float(a) for a in sys.argv[2:]]
FR = "reel34_frames"
BG = (22, 30, 44); ACC = (255, 196, 96); WH = (206, 132, 44); WATER = (190, 226, 250)
WHB = down(art_bottle(WH, glass=(230, 190, 140), label="VİSKİ", cap=(30, 30, 30), h=440))

rs = random.Random(34)
MOL = [(rs.uniform(0, RW), rs.uniform(0, RH), rs.uniform(14, 26), rs.uniform(80, 160), rs.uniform(0, 6.28)) for _ in range(40)]


def hexa(d, x, y, r, a, col, w=4):
    pts = [(x + r * math.cos(a + i * math.pi / 3), y + r * math.sin(a + i * math.pi / 3)) for i in range(6)]
    d.line(pts + [pts[0]], fill=col, width=w)


def background(t):
    img = Image.new("RGBA", (RW, RH), BG + (255,))
    lay = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for (x, y, r, sp, a) in MOL:  # yükselen koku molekülleri
        yy = (y - t * sp) % (RH + 80) - 40; xx = x + 25 * math.sin(t * .8 + y)
        hexa(d, xx, yy, r, a + t, (255, 196, 120, 80))
    img.alpha_composite(lay)
    return img


def tumbler(level=.35, t=0.0, scale=1.45, mol=None, drops=0):
    g = glass(level, WH, 0, t, scale=scale)
    if mol is not None:  # mol: 0 dipte, 1 yüzeyde
        d = ImageDraw.Draw(g); k = scale / 1.25
        bot = 500 * k; surf = (500 - (500 - 110 - 50) * level) * k + 40 * k
        rr = random.Random(2)
        for i in range(8):
            x = 230 * k + rr.uniform(-120, 120) * k
            y0 = bot - rr.uniform(10, 60) * k; y = y0 + (surf - y0) * mol + 4 * math.sin(t * 5 + i)
            hexa(d, x, y, 16 * k, t + i, (110, 50, 10), 5)
    return g


def nose(t):
    L = Image.new("RGBA", (220, 160), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.polygon([(20, 20), (150, 110), (40, 130)], fill=(230, 180, 140), outline=(200, 150, 110))
    d.ellipse((40, 100, 90, 140), fill=(230, 180, 140), outline=(200, 150, 110), width=4)
    return L


def aroma(img, cx, y0, t, n=3, col=(255, 210, 140, 200), h=200):
    d = ImageDraw.Draw(img)
    for k in range(n):
        x = cx - 60 * (n - 1) / 2 + 60 * k
        pts = [(x + 18 * math.sin(t * 5 + j * .6 + k), y0 - j * h / 8 - (t * 80 % 40)) for j in range(9)]
        d.line(pts, fill=col, width=6, joint="curve")


SC = [(0, 4.27), (4.27, 8.31), (8.31, 12.2), (12.2, 16.73), (16.73, 25.75), (25.75, 33.88)]
CT = 5
if os.environ.get("REEL_SC"):
    SC = [tuple(x) for x in json.load(open(os.environ["REEL_SC"]))]
TOTAL = SC[-1][1]; N = int(TOTAL * FPS)
PX = RW / 2; GX, GY = PX - 20, 1200
RIM = (GX + 30, 900)


def steps(img, lt, l1, l2, s=1, big=150):
    slide(img, 180, l1, B(120), CREAM, lt, 0, s)
    slide(img, 310, l2, B(big), ACC, lt, .2, -s)


def drops_fall(img, lt, x, y0, y1, n=3, period=.45):
    d = ImageDraw.Draw(img)
    for k in range(n):
        u = ((lt + k * period / n) % period) / period
        y = y0 + (y1 - y0) * u ** 2; d.ellipse((x - 12, y - 18, x + 12, y + 14), fill=WATER)


def pipette(ang=0):
    L = Image.new("RGBA", (80, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((15, 0, 65, 110), 24, fill=(214, 60, 60)); d.rectangle((28, 100, 52, 380), fill=(220, 236, 246)); d.polygon([(28, 380), (52, 380), (42, 418), (38, 418)], fill=(220, 236, 246))
    d.rectangle((32, 200, 48, 370), fill=WATER)
    return L.rotate(ang, expand=True, resample=Image.BICUBIC)


def frame(fi):
    t = fi / FPS
    sc, lt = scene_of(SC, t)
    img = background(t)
    bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        paste_c(img, tumbler(.4, t, 1.7).rotate(2 * math.sin(t * 2.5), expand=True, resample=Image.BICUBIC), PX, 1300 + bob)
        pp = pipette(-20 + 6 * math.sin(t * 3)); pp = pp.resize((int(pp.width * .7), int(pp.height * .7)))
        paste_c(img, pp, PX + 110, 950, shadow=False)
        drops_fall(img, t, PX + 75, 1090, 1170)
        d = ImageDraw.Draw(img)
        f = fit("VİSKİYE SU EKLEMEK", B(170)); d.text((RW / 2 - d.textlength("VİSKİYE SU EKLEMEK", font=f) / 2, 150), "VİSKİYE SU EKLEMEK", font=f, fill=CREAM)
        hook_box(img, 350, "AYIP DEĞİL!", t, size=200)
        slide(img, 640, "TADINI AÇAR.", B(150), ACC, t, .3, 1)
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. VİSKİNİ KADEHE KOY,", "ÖNCE SEK KOKLA.", -1, 170)
        u = ease((lt - .3) / 1.0)
        paste_c(img, tumbler(.4 * u, t), GX, GY + bob * .5)
        bottle_pour(img, WHB, RIM, lt, t_in=.0, t_tilt=.25, t_back=1.2, t_out=1.5, stream=((GX + 10, GY - 80), WH))
        if lt > 1.8:
            paste_c(img, nose(t), GX + 20, 820 + 10 * math.sin(t * 4), shadow=False)
            aroma(img, GX, 980, t, n=2, col=(255, 210, 140, 110), h=120)
        pop(img, 1680, "KÜÇÜK BİR YUDUM AL", B(84), INK, lt, 2.0, box=CREAM)
    elif sc == 2:
        steps(img, lt, "2. BİRKAÇ DAMLA", "SU EKLE.", 1, 220)
        paste_c(img, tumbler(.4, t), GX, GY + bob * .5)
        paste_c(img, pipette(-10 + 5 * math.sin(lt * 4)), GX + 40, 720, shadow=False)
        if lt > .5: drops_fall(img, lt, GX + 30, 920, 1010)
        if lt > .3:
            pn = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); ImageDraw.Draw(pn).rounded_rectangle((60, 1600, RW - 60, 1790), 30, fill=(214, 34, 44, 235)); img.alpha_composite(pn)
            slide(img, 1625, "BARMEN NOTU: ODA SICAKLIĞINDA SU", B(80), CREAM, lt, .4, 1)
    elif sc == 3:
        steps(img, lt, "3. HAFİFÇE ÇEVİR,", "YENİDEN KOKLA.", -1, 170)
        g = tumbler(.42, t)
        paste_c(img, g.rotate(6 * math.sin(t * 7), expand=True, resample=Image.BICUBIC), GX + 20 * math.sin(t * 7), GY + bob * .5)
        aroma(img, GX, 960, t, n=4, h=260)
        if lt > 1.2: paste_c(img, nose(t), GX + 20, 640 + 10 * math.sin(t * 4), shadow=False)
        pop(img, 1680, "FARKI HEMEN DUYARSIN", B(84), INK, lt, 1.5, box=CREAM)
    elif sc == 4:
        slide(img, 170, "NEDEN?", B(160), CREAM, lt, 0, -1)
        pop(img, 390, "SU, KOKUYU YÜZEYE ÇIKARIR!", B(100), ACC, lt, .35, rot=-2, pulse=.02)
        m = ease((lt - 1.0) / 1.5)
        paste_c(img, tumbler(.45, t, .95, mol=0.0), PX - 230, 880 + bob)
        paste_c(img, tumbler(.5, t, .95, mol=m), PX + 230, 880 - bob)
        d = ImageDraw.Draw(img)
        f = B(70)
        for x, s in ((PX - 230, "SEK"), (PX + 230, "BİRAZ SULU")):
            d.text((x - d.textlength(s, font=f) / 2, 560), s, font=f, fill=CREAM)
        if m > .8: aroma(img, PX + 230, 700, t, n=3, h=160)
        if lt > 1.5:
            pn = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); ImageDraw.Draw(pn).rounded_rectangle((30, 1220, RW - 30, 1660), 30, fill=BG + (int(240 * ease((lt - 1.5) / .3)),)); img.alpha_composite(pn)
        fade_lines(img, 1255, ["Kimyagerler gösterdi: viskinin isli", "kokusu alkolün içinde saklanır.", "Biraz su eklenince bu koku",
                               "yüzeye çıkar, burnuna ulaşır."], lt, 1.6, step=1.6, size=54)
    else:
        cta_kitaplar(img, lt, ai=True)
        g = tumbler(.4, t, .42)
        for i in range(3):
            x = (lt * 200 + i * 420) % (RW + 300) - 150
            paste_c(img, g.rotate(10 * math.sin(t * 3 + i), expand=True, resample=Image.BICUBIC), x, 1840 + 14 * math.sin(t * 4 + i))
    return punch(img, lt)


if render(frame, N, FR, OUT, None, ONLY):
    A = Audio(TOTAL)
    A.put("kadeh", .1, .4, .4); A.put("pop", .35, .3, .5); A.put("pop", .6, .3, .5)
    for a, _ in SC[1:]: A.put("vuus", a, .4, .5)
    for a, _ in SC[1:5]: A.put("pop", a + .25, .25, .4)
    A.put("dokme", SC[1][0] + .3, .9, .7)
    for k in range(4): A.put("plop", SC[2][0] + .6 + k * .45, .2, .4)
    A.put("pop", SC[4][0] + .35, .3, .6)
    for i in range(4): A.put("pop", SC[4][0] + 1.6 + 1.6 * i, .2, .3)
    A.put("pop", SC[CT][0] + .3, .3, .5); A.put("pop", SC[CT][0] + 1.4, .3, .55)
    A.finish(f"{FR}/audio.wav", "muzik")
    encode(FR, f"{FR}/audio.wav", OUT)
    print("ok", OUT, N, "frames", round(TOTAL, 1), "s; durağan kare:", stillness(FR))
