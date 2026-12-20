"""Reels 31 (KİTAP, 15 Aralık 18:30, %20 + yapay zeka/barmen notu): Old Fashioned – 'OLD FASHIONED'DA MEYVE EZME!'
Barmen notu: meyve ezme; şekeri bitter ve biraz suyla erit, viskiyi iri buzla karıştır, portakal kabuğunu üstünde sık.
Kaynak: punchdrink.com/recipes/old-fashioned ('spirits, sugar, bitters and water'; Prohibition'da 'adding fruit and cherries to
distract from the available crude spirits'; garnitür portakal kabuğu); food52.com why-are-there-so-many-variations-on-the-old-fashioned
('It wasn't until Prohibition that fruit crept into the drink'). Ölçü yok. Kapanış cta_kitaplar(ai=True); ses r31 (tek parça, atempo 1.05)."""
import sys, os, json
from reelfx import *
from bold import art_bottle, art_wheel
from reel_cta import cta_kitaplar
from reel_glass import glass, ice, spoon_layer
from reel_bar import peel, sugar_cube, xmark, check

OUT = sys.argv[1] if len(sys.argv) > 1 else "reel_old_fashioned.mp4"
ONLY = [float(a) for a in sys.argv[2:]]
FR = "reel31_frames"
BG = (40, 24, 18); ACC = (255, 190, 90); RED = (214, 34, 44)
WH = (196, 116, 36); MUSH = (214, 120, 60)
WHB = down(art_bottle((206, 132, 44), glass=(230, 190, 140), label="VİSKİ", cap=(30, 30, 30), h=420))
BIT = down(art_bottle((120, 40, 20), glass=(150, 70, 40), label="BİTTER", cap=(230, 200, 60), h=300, round_=True))
OW = down(art_wheel((230, 120, 20), (250, 160, 40), (255, 210, 120), r=80, seg=10, seed=5))

rs = random.Random(31)
SPARK = [(rs.uniform(0, RW), rs.uniform(0, RH), rs.uniform(30, 70), rs.uniform(90, 170), rs.uniform(0, 6.28)) for _ in range(26)]


def background(t):
    img = Image.new("RGBA", (RW, RH), BG + (255,))
    lay = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for (x, y, s, sp, a) in SPARK:  # süzülen buz küpü silüetleri ve amber ışıklar
        yy = (y - t * sp) % (RH + 160) - 80; xx = x + 30 * math.sin(t * .9 + y)
        aa = a + t * .8; pts = [(xx + s * math.cos(aa + i * math.pi / 2), yy + s * math.sin(aa + i * math.pi / 2)) for i in range(4)]
        d.polygon(pts, outline=(255, 190, 110, 90), width=4)
        d.ellipse((xx - 5, yy + 2 * s - 5, xx + 5, yy + 2 * s + 5), fill=(255, 200, 120, 70))
    img.alpha_composite(lay)
    return img


def muddler(ang=0):
    L = Image.new("RGBA", (70, 560), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((18, 0, 52, 500), 16, fill=(196, 150, 96)); d.rounded_rectangle((10, 470, 60, 556), 14, fill=(170, 124, 74))
    d.line((26, 20, 26, 460), fill=(220, 180, 130), width=5)
    return L.rotate(ang, expand=True, resample=Image.BICUBIC)


def rocks(level=0.0, col=WH, n_ice=0, t=0.0, mush=False, scale=1.35, peel_on=False):
    g = glass(level, col, n_ice, t, scale=scale)
    d = ImageDraw.Draw(g); k = scale / 1.25
    if mush:  # ezilmiş portakal ve kiraz lapası
        rr = random.Random(8)
        for i in range(34):
            x = 230 * k + rr.uniform(-140, 140) * k; y = 470 * k - rr.uniform(0, 90) * k; r = rr.uniform(8, 18) * k
            d.ellipse((x - r, y - r * .6, x + r, y + r * .6), fill=(240, 150, 40) if i % 3 else (180, 20, 40))
    if peel_on:
        g.alpha_composite(peel(-30 + 5 * math.sin(t * 2), .8 * k), (int(250 * k), int(40 * k)))
    return g


SC = [(0, 4.31), (4.31, 9.48), (9.48, 13.87), (13.87, 17.69), (17.69, 26.22), (26.22, 34.5)]
CT = 5
if os.environ.get("REEL_SC"):
    SC = [tuple(x) for x in json.load(open(os.environ["REEL_SC"]))]
TOTAL = SC[-1][1]; N = int(TOTAL * FPS)
PX = RW / 2; GX, GY = PX - 20, 1170
RIM = (GX + 30, 880)


def steps(img, lt, l1, l2, s=1, big=150):
    slide(img, 180, l1, B(120), CREAM, lt, 0, s)
    slide(img, 310, l2, B(big), ACC, lt, .2, -s)


def frame(fi):
    t = fi / FPS
    sc, lt = scene_of(SC, t)
    img = background(t)
    bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        g = rocks(.55, MUSH, 2, t, mush=True, scale=1.6)
        paste_c(img, g.rotate(2 * math.sin(t * 2.5), expand=True, resample=Image.BICUBIC), PX, 1320 + bob)
        hit = abs(math.sin(t * 7))
        paste_c(img, muddler(4 * math.sin(t * 7)), PX + 20, 1080 - 110 * hit, shadow=False)
        paste_c(img, OW.rotate(t * 90, resample=Image.BICUBIC), PX - 300, 1000 + 20 * math.sin(t * 4))
        d = ImageDraw.Draw(img)
        f = fit("OLD FASHIONED'DA", B(170)); d.text((RW / 2 - d.textlength("OLD FASHIONED'DA", font=f) / 2, 150), "OLD FASHIONED'DA", font=f, fill=CREAM)
        hook_box(img, 350, "MEYVE EZME!", t, size=190)
        slide(img, 640, "ASLINDA MEYVE YOK.", B(130), ACC, t, .3, 1)
        if t > 1.5: xmark(ImageDraw.Draw(img), PX, 1300, 200 * ease((t - 1.5) / .25))
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. ŞEKER, BİTTER", "VE BİRAZ SU", -1, 180)
        melt = ease((lt - 3.0) / 1.5)
        paste_c(img, rocks(.08 + .04 * melt, (170, 70, 30), 0, t), GX, GY + bob * .5)
        if lt > .2:
            y = min(GY + 130, 560 + 1400 * (lt - .2) ** 2)
            sc_ = sugar_cube(90, lt * 200 if y < GY + 130 else 15)
            if melt < 1: sc_.putalpha(sc_.split()[3].point(lambda a: a * (1 - melt)))
            paste_c(img, sc_, GX + 10, y, shadow=False)
        if 1.1 < lt < 3.0:  # bitter damlaları
            ang = 150 + 10 * math.sin(lt * 20)
            paste_c(img, BIT.rotate(ang, expand=True, resample=Image.BICUBIC), GX + 150, 690)
            d = ImageDraw.Draw(img)
            for k in range(3):
                y = 790 + ((lt * 700 + k * 110) % 330); d.ellipse((GX + 100 - 10, y - 14, GX + 100 + 10, y + 14), fill=(150, 40, 20))
        if lt > 3.0:
            d = ImageDraw.Draw(img)
            for k in range(2):
                y = 700 + ((lt * 600 + k * 160) % 400); d.ellipse((GX - 12, y - 16, GX + 12, y + 16), fill=(200, 230, 250))
        pop(img, 1680, "ŞEKERİ ERİT", B(84), INK, lt, 1.0, box=CREAM)
    elif sc == 2:
        steps(img, lt, "2. VİSKİ VE İRİ BUZ,", "KAŞIKLA KARIŞTIR.", 1, 160)
        u = ease((lt - .3) / 1.0)
        paste_c(img, rocks(.12 + .5 * u, WH, 2 if lt > 1.6 else 0, t), GX, GY + bob * .5)
        bottle_pour(img, WHB, RIM, lt, t_in=.0, t_tilt=.25, t_back=1.2, t_out=1.5, stream=((GX + 10, GY - 60), WH))
        if 1.4 < lt < 1.8:
            d = ImageDraw.Draw(img); y = 600 + (lt - 1.4) / .4 * 450; ice(d, GX, y, 60, lt * 4)
        if lt > 1.9:
            paste_c(img, spoon_layer(8 * math.sin(lt * 6)), GX + 50 * math.sin(lt * 6), GY - 150, shadow=False)
        if lt > .4:
            pn = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); ImageDraw.Draw(pn).rounded_rectangle((60, 1600, RW - 60, 1790), 30, fill=(214, 34, 44, 235)); img.alpha_composite(pn)
            slide(img, 1625, "BARMEN NOTU: MEYVE EZME", B(96), CREAM, lt, .5, 1)
    elif sc == 3:
        steps(img, lt, "3. PORTAKAL KABUĞUNU", "ÜSTÜNDE SIK.", -1, 170)
        paste_c(img, rocks(.62, WH, 2, t, peel_on=lt > 2.4), GX, GY + bob * .5)
        if lt < 2.4:
            sq = .5 + .5 * math.sin(lt * 10)
            paste_c(img, peel(15 * math.sin(lt * 5) + 30 * sq, 1.4), GX + 10, 690 + 20 * sq, shadow=False)
            if lt > .6:
                d = ImageDraw.Draw(img); rr = random.Random(int(lt * 20))
                for _ in range(24):
                    x = GX + rr.uniform(-120, 120); y = 760 + rr.uniform(0, 160); r = rr.uniform(3, 7)
                    d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 200, 80, 200))
        pop(img, 1680, "YAĞI İÇKİYE DÜŞSÜN", B(84), INK, lt, 1.0, box=CREAM)
    elif sc == 4:
        slide(img, 170, "NEDEN?", B(160), CREAM, lt, 0, -1)
        pop(img, 390, "MEYVE İÇKİ YASAĞIYLA GELDİ!", B(96), ACC, lt, .35, rot=-2, pulse=.02)
        paste_c(img, rocks(.55, MUSH, 2, t, mush=True, scale=.85), PX - 230, 860 + bob)
        paste_c(img, rocks(.62, WH, 2, t, peel_on=True, scale=.85), PX + 230, 860 - bob)
        d = ImageDraw.Draw(img)
        if lt > .8: xmark(d, PX - 230, 860, 120 * ease((lt - .8) / .25))
        if lt > 1.1: check(d, PX + 230, 860, 110)
        if lt > 1.5:
            pn = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); ImageDraw.Draw(pn).rounded_rectangle((30, 1220, RW - 30, 1660), 30, fill=BG + (int(240 * ease((lt - 1.5) / .3)),)); img.alpha_composite(pn)
        fade_lines(img, 1255, ["İlk tarif: viski, şeker, bitter ve su.", "Meyveyi içki yasağı döneminde,", "kötü içkinin tadını örtmek",
                               "için eklediler."], lt, 1.6, step=1.6, size=54)
    else:
        cta_kitaplar(img, lt, ai=True)
        g = rocks(.6, WH, 2, t, peel_on=True, scale=.42)
        for i in range(3):
            x = (lt * 200 + i * 420) % (RW + 300) - 150
            paste_c(img, g.rotate(10 * math.sin(t * 3 + i), expand=True, resample=Image.BICUBIC), x, 1840 + 14 * math.sin(t * 4 + i))
    return punch(img, lt)


if render(frame, N, FR, OUT, None, ONLY):
    A = Audio(TOTAL)
    A.put("kadeh", .1, .4, .4); A.put("pop", .35, .3, .5); A.put("pop", .6, .3, .5)
    for a, _ in SC[1:]: A.put("vuus", a, .4, .5)
    for a, _ in SC[1:5]: A.put("pop", a + .25, .25, .4)
    A.put("plop", SC[1][0] + .6, .3, .5)
    A.put("dokme", SC[2][0] + .3, .9, .7); A.put("buz", SC[2][0] + 1.75, .3, .6)
    A.put("pop", SC[4][0] + .35, .3, .6)
    for i in range(4): A.put("pop", SC[4][0] + 1.6 + 1.6 * i, .2, .3)
    A.put("pop", SC[CT][0] + .3, .3, .5); A.put("pop", SC[CT][0] + 1.4, .3, .55)
    A.finish(f"{FR}/audio.wav", "muzik")
    encode(FR, f"{FR}/audio.wav", OUT)
    print("ok", OUT, N, "frames", round(TOTAL, 1), "s; durağan kare:", stillness(FR))
