"""Reels 38 (KİTAP, 16 Aralık 15:30, e-kitaplar + %20; Enes 16 Aralık satış verisi düzeni): 'APEROL SPRITZ'İ KAŞIKLA ÇEVİRME! GAZI KAÇAR.'
Kadeh buzla dolu; önce prosecco, sonra Aperol (en ağır malzeme, kendi aşağı iner ve karışır), en son soda + portakal dilimi.
Kaynak: chowhound.com/1572910/correct-order-pour-aperol-spritz ('Prosecco has to go first, followed by Aperol, and finally, a splash of
soda water'; 'Aperol liqueur is denser than any other ingredient'; 'will naturally sink downward and into the prosecco'; karıştırmak bubbles
için 'a sin'); tastingtable.com/1662434/aperol-spritz-mistake ('not to over-stir the drink, as that can deflate the bubbles'). Ölçü yok.
Kapanış cta_kitaplar + book_badges("kitaplar"); ses r38 (tek parça, atempo 1.03)."""
import sys, os, json
from reelfx import *
from reel_cta import cta_kitaplar, book_badges
from reel_glass import ice
from reel_bar import bubbly, xmark, check
from reel_party import wglass

OUT = sys.argv[1] if len(sys.argv) > 1 else "reel_aperol.mp4"
ONLY = [float(a) for a in sys.argv[2:]]
FR = "reel38_frames"
BG = (52, 22, 12); ACC = (255, 170, 70); RED = (214, 34, 44)
PALE = (238, 222, 150); ORG = (240, 104, 30); ORANGE = ((246, 140, 30), (255, 200, 120))
PRO = bubbly(glass=(70, 110, 60), label="PROSECCO"); APE = bubbly(glass=(226, 96, 30), label="APEROL"); SOD = bubbly(glass=(180, 214, 230), label="SODA")
sm = lambda b: b.resize((int(b.width * .6), int(b.height * .6)), Image.LANCZOS)
PB, AB, SB = sm(PRO), sm(APE), sm(SOD)

rs = random.Random(38)
BUB = [(rs.uniform(0, RW), rs.uniform(0, RH), rs.uniform(6, 16), rs.uniform(100, 220), rs.uniform(0, 6.28)) for _ in range(46)]
SLC = [(rs.uniform(0, RW), rs.uniform(0, RH), rs.uniform(30, 50), rs.uniform(40, 80), rs.uniform(0, 6.28)) for _ in range(8)]


def background(t):
    img = Image.new("RGBA", (RW, RH), BG + (255,))
    lay = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for (x, y, r, sp, a) in SLC:  # süzülen portakal dilimleri
        yy = (y + t * sp) % (RH + 120) - 60; aa = math.degrees(a + t * .6)
        d.pieslice((x - r, yy - r, x + r, yy + r), aa, aa + 180, fill=(240, 120, 40, 90))
    for (x, y, r, sp, a) in BUB:
        yy = (y - t * sp) % (RH + 60) - 30; xx = x + 22 * math.sin(t * 1.6 + a)
        d.ellipse((xx - r, yy - r, xx + r, yy + r), outline=(255, 200, 140, 130), width=3)
    img.alpha_composite(lay)
    return img


def mix(a, b, k): return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))


def spritz(level, col, t, scale, bubbles=1.0, n_ice=4, fruit=False):
    g = wglass(level, t, scale, bubbles=bubbles, lemon=ORANGE if fruit else False, col=col)
    d = ImageDraw.Draw(g); rr = random.Random(5)
    for i in range(n_ice):  # kadehte buz
        ice(d, g.width * (.36 + .14 * (i % 3)), g.height * (.28 + .07 * (i // 3)) + 4 * math.sin(t * 5 + i), 26 * scale / 1.3, rr.uniform(0, 1.5), 210)
    return g


def spoon(img, cx, cy, t):
    d = ImageDraw.Draw(img); a = t * 9
    x = cx + 40 * math.cos(a); d.line((x, cy - 380, cx + 30 * math.cos(a), cy), fill=(210, 214, 220), width=12)
    d.ellipse((cx + 30 * math.cos(a) - 26, cy - 14, cx + 30 * math.cos(a) + 26, cy + 14), fill=(210, 214, 220))


SC = [(0, 4.44), (4.44, 8.0), (8.0, 13.31), (13.31, 16.24), (16.24, 26.28), (26.28, 34.66)]
CT = 5
if os.environ.get("REEL_SC"):
    SC = [tuple(x) for x in json.load(open(os.environ["REEL_SC"]))]
TOTAL = SC[-1][1]; N = int(TOTAL * FPS)
PX = RW / 2; GX, GY = PX - 60, 1300


def steps(img, lt, l1, l2, s=1, big=150):
    slide(img, 180, l1, B(116), CREAM, lt, 0, s)
    slide(img, 310, l2, B(big), ACC, lt, .2, -s)


def frame(fi):
    t = fi / FPS
    sc, lt = scene_of(SC, t)
    img = background(t)
    bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        flat = ease((t - .8) / 1.2)
        paste_c(img, spritz(.65, ORG, t, 1.3, bubbles=1 - .8 * flat, fruit=True), PX + 120, 1210 + bob)
        spoon(img, PX + 120, 1100, t)
        d = ImageDraw.Draw(img)
        f = fit("APEROL SPRITZ'İ", B(200)); d.text((RW / 2 - d.textlength("APEROL SPRITZ'İ", font=f) / 2, 140), "APEROL SPRITZ'İ", font=f, fill=CREAM)
        hook_box(img, 380, "KAŞIKLA ÇEVİRME!", t, size=140)
        slide(img, 620, "GAZI KAÇAR.", B(140), ACC, t, .4, 1)
        if t > 2.0: xmark(ImageDraw.Draw(img), PX + 120, 1180, 200 * ease((t - 2.0) / .25))
        book_badges(img, t, SC, "kitaplar")
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. KADEHİ BUZLA DOLDUR,", "ÖNCE PROSECCO.", -1, 180)
        u = ease((lt - .5) / 1.8)
        paste_c(img, spritz(.45 * u, PALE, t, 1.35, n_ice=int(min(6, lt * 8))), GX, GY + bob * .4)
        bottle_pour(img, PB, (GX + 40, 820), lt, t_in=.3, t_tilt=.6, t_back=2.5, t_out=2.8, stream=((GX + 10, 1130), PALE))
    elif sc == 2:
        steps(img, lt, "2. SONRA APEROL:", "KENDİ KARIŞIR.", 1, 200)
        k = ease((lt - .8) / 2.5)
        paste_c(img, spritz(.45 + .2 * ease((lt - .3) / 1.4), mix(PALE, ORG, k), t, 1.35), GX, GY + bob * .4)
        bottle_pour(img, AB, (GX + 40, 820), lt, t_in=0, t_tilt=.3, t_back=1.8, t_out=2.1, stream=((GX + 10, 1130), ORG))
        d = ImageDraw.Draw(img)
        for k2 in range(3):  # aşağı inen oklar
            y = 1000 + ((lt * 160 + k2 * 90) % 270); x = GX + 230
            d.polygon([(x - 22, y), (x + 22, y), (x, y + 30)], fill=ACC)
        pop(img, 1770, "AĞIR OLDUĞU İÇİN AŞAĞI İNER", B(74), INK, lt, 1.2, box=CREAM)
    elif sc == 3:
        steps(img, lt, "3. EN SON SODA,", "YANINA PORTAKAL.", -1, 180)
        paste_c(img, spritz(.65 + .08 * ease((lt - .4) / 1.0), ORG, t, 1.35, bubbles=ease((lt - .4) / .8), fruit=lt > 1.9), GX, GY + bob * .4)
        bottle_pour(img, SB, (GX + 40, 820), lt, t_in=0, t_tilt=.3, t_back=1.4, t_out=1.7, stream=((GX + 10, 1130), (220, 240, 250)))
        pop(img, 1720, "KARIŞTIRMA YOK", B(84), INK, lt, 1.9, box=CREAM)
    elif sc == 4:
        slide(img, 170, "NEDEN?", B(160), CREAM, lt, 0, -1)
        pop(img, 390, "KABARCIKLAR KALSIN!", B(120), ACC, lt, .35, rot=-2, pulse=.02)
        paste_c(img, spritz(.65, ORG, t, .85, bubbles=.1), PX - 230, 860 + bob)
        spoon(img, PX - 230, 800, t)
        paste_c(img, spritz(.65, ORG, t, .85, bubbles=1.0, fruit=True), PX + 230, 860 - bob)
        d = ImageDraw.Draw(img)
        if lt > .8: xmark(d, PX - 230, 860, 120 * ease((lt - .8) / .25))
        if lt > 1.1: check(d, PX + 230, 860, 110)
        if lt > 1.5:
            pn = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); ImageDraw.Draw(pn).rounded_rectangle((30, 1220, RW - 30, 1660), 30, fill=BG + (int(240 * ease((lt - 1.5) / .3)),)); img.alpha_composite(pn)
        fade_lines(img, 1255, ["Aperol kadehteki en ağır malzeme;", "köpüklünün üstüne dökünce kendisi", "karışır. Kaşıkla çevirirsen",
                               "kabarcıklar patlar, içki düz kalır."], lt, 1.6, step=1.6, size=56)
    else:
        cta_kitaplar(img, lt, ai=False)
        g = spritz(.65, ORG, t, .34, fruit=True, n_ice=0)
        for i in range(3):
            x = (lt * 200 + i * 420) % (RW + 300) - 150
            paste_c(img, g.rotate(10 * math.sin(t * 3 + i), expand=True, resample=Image.BICUBIC), x, 1820 + 14 * math.sin(t * 4 + i))
        return punch(img, lt)
    book_badges(img, t, SC, "kitaplar")
    return punch(img, lt)


if render(frame, N, FR, OUT, None, ONLY):
    A = Audio(TOTAL)
    A.put("kadeh", .2, .4, .5); A.put("pop", 2.0, .3, .5)
    for a, _ in SC[1:]: A.put("vuus", a, .4, .5)
    for a, _ in SC[1:5]: A.put("pop", a + .25, .25, .4)
    for k in range(4): A.put("buz", SC[1][0] + .1 + k * .15, .2, .4)
    A.put("kopuk_dokme", SC[1][0] + .9, 1.6, .55)
    A.put("dokme", SC[2][0] + .5, 1.3, .55)
    A.put("kopuk_dokme", SC[3][0] + .5, .9, .5)
    A.put("pop", SC[4][0] + .35, .3, .6); A.put("kadeh", SC[4][0] + 1.0, .4, .4)
    for i in range(4): A.put("pop", SC[4][0] + 1.6 + 1.6 * i, .2, .3)
    A.put("pop", SC[CT][0] + .3, .3, .5); A.put("pop", SC[CT][0] + 1.4, .3, .55)
    A.finish(f"{FR}/audio.wav", "muzik")
    encode(FR, f"{FR}/audio.wav", OUT)
    print("ok", OUT, N, "frames", round(TOTAL, 1), "s; durağan kare:", stillness(FR))
