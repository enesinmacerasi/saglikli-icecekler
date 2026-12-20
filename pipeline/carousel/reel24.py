"""Reels 24 (ÖRNEK, Enes 13 Aralık; eski hit 'votka enerji'nin konusu/perspektifi: "Bana enerji dökme, çarpıntı yapar"):
'VOTKAYA ENERJİ İÇECEĞİ DÖKME!' Yerine votka + soda/tonik + lime. Bilgi: cdc.gov 'Effects of mixing alcohol and caffeine'
(alkolü daha az hissettirir, daha çok içmeye yol açar; tansiyon yükselmesi, düzensiz kalp atışı); health.clevelandclinic.org
'Energy drinks and alcohol: a bad combination' (sarhoşluğu maskeleyip fazla içirir; tansiyonu yükseltir, kafein ve alkol ritim
bozukluğunu tetikler). Ölçü yok. Kapanış cta_kitaplar (e-kitaplar + %20); ses r24 (tek parça). Format reel23 ile aynı."""
import sys, os, json
from reelfx import *
from bold import art_bottle, art_wheel
from reel_cta import cta_kitaplar
from reel_glass import glass, ice, spoon_layer

OUT = sys.argv[1] if len(sys.argv) > 1 else "reel_votka_soda.mp4"
ONLY = [float(a) for a in sys.argv[2:]]
FR = "reel24_frames"
BG = (28, 32, 40); ACC = (255, 200, 100); RED = (214, 34, 44); GREEN = (150, 196, 70)
WH = (230, 236, 240); HB = (214, 232, 228); FLAT = (196, 226, 60)
WHB = down(art_bottle(WH, glass=(200, 214, 224), label="VOTKA", cap=(180, 30, 40), h=400))
from kk5 import art_can
CAN = down(art_can(.9, label="ENERJİ"))
SODA = down(art_bottle((226, 236, 240), glass=(190, 214, 226), label="SODA", cap=(60, 120, 180), h=420, round_=True))
LW = down(art_wheel((70, 110, 35), (150, 196, 70), (205, 228, 140), r=90, seg=10, seed=3))

rs = random.Random(13)
BUB = [(rs.uniform(0, RW), rs.uniform(0, RH), rs.uniform(4, 12), rs.randint(50, 150), rs.uniform(70, 180)) for _ in range(110)]


def background(t, fizz=1.0):
    img = Image.new("RGBA", (RW, RH), BG + (255,))
    d = ImageDraw.Draw(img)
    for (x, y, r, a, sp) in BUB:
        yy = (y - t * sp) % RH; xx = x + 16 * math.sin(t * 1.5 + y)
        d.ellipse((xx - r, yy - r, xx + r, yy + r), outline=(220, 240, 230, int(a * fizz)), width=3)
    return img


SC = [(0, 3.46), (3.46, 6.17), (6.17, 7.57), (7.57, 10.58), (10.58, 12.51), (12.51, 24.85), (24.85, 33.04)]
CT = 6
if os.environ.get("REEL_SC"):
    SC = [tuple(x) for x in json.load(open(os.environ["REEL_SC"]))]
TOTAL = SC[-1][1]; N = int(TOTAL * FPS)
PX = RW / 2; GX, GY = PX - 30, 1130
RIM = (GX + 30, 760)


def steps(img, lt, l1, l2, s=1, big=150):
    slide(img, 180, l1, B(120), CREAM, lt, 0, s)
    slide(img, 310, l2, B(big), ACC, lt, .2, -s)


def xmark(d, cx, cy, r):
    d.line((cx - r, cy - r, cx + r, cy + r), fill=RED, width=30); d.line((cx - r, cy + r, cx + r, cy - r), fill=RED, width=30)


def frame(fi):
    t = fi / FPS
    sc, lt = scene_of(SC, t)
    img = background(t, fizz=.4 if sc == 0 else 1.0)
    bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        g = glass(.85, FLAT, 6, t, tall=True, scale=1.3, bubbles=True)
        paste_c(img, g.rotate(2 * math.sin(t * 2.5), expand=True, resample=Image.BICUBIC), PX - 120, 1300 + bob)
        paste_c(img, CAN.rotate(-20 + 6 * math.sin(t * 3), expand=True, resample=Image.BICUBIC), PX + 250, 1180 - bob)
        d = ImageDraw.Draw(img)
        f = fit("VOTKAYA ENERJİ", B(190)); d.text((RW / 2 - d.textlength("VOTKAYA ENERJİ", font=f) / 2, 150), "VOTKAYA ENERJİ", font=f, fill=CREAM)
        hook_box(img, 370, "İÇECEĞİ DÖKME!", t, size=170)
        slide(img, 640, "KALBİNİ YORAR.", B(150), ACC, t, .3, 1)
        if t > 1.4: xmark(ImageDraw.Draw(img), PX + 60, 1250, 230 * ease((t - 1.4) / .25))
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. UZUN BARDAĞI AĞZINA", "KADAR BUZLA DOLDUR.", -1, 150)
        n = min(6, int(lt / .3))
        paste_c(img, glass(0, n_ice=n, t=t, tall=True, scale=1.3), GX, GY + bob * .5)
        d = ImageDraw.Draw(img)
        if n < 6:
            y = 560 + 420 * ((lt % .3) / .3) ** 2
            ice(d, GX + 60 * math.sin(n * 2), y, 46, lt * 6)
        pop(img, 1640, "BOL BUZ", B(76), INK, lt, 1.0, box=CREAM)
    elif sc == 2:
        steps(img, lt, "2. ÖNCE", "VOTKA.", 1, 190)
        paste_c(img, glass(.3 * ease((lt - .3) / .9), WH, 6, t=t, tall=True, scale=1.3), GX, GY + bob * .5)
        bottle_pour(img, WHB, RIM, lt, t_in=.0, t_tilt=.25, t_back=1.0, t_out=1.3, stream=((GX + 10, GY - 160), WH))
        pop(img, 1640, "ENERJİ İÇECEĞİ YOK", B(70), INK, lt, .9, box=CREAM)
    elif sc == 3:
        steps(img, lt, "3. SOĞUK SODA YA DA", "TONİK, LIME SIK.", -1, 160)
        u = ease((lt - .5) / 2.4)
        paste_c(img, glass(.3 + .55 * u, WH if u < .3 else HB, 6, t=t, tall=True, scale=1.3, bubbles=u > .2), GX, GY + bob * .5)
        bottle_pour(img, SODA, RIM, lt, t_in=.0, t_tilt=.35, t_back=3.0, t_out=3.4, ang_max=105, stream=((GX + 110, GY - 160), (226, 236, 240)))
        pop(img, 1640, "KAFEİNSİZ, FERAH", B(72), INK, lt, 1.0, box=CREAM)
    elif sc == 4:
        steps(img, lt, "4. KAŞIKLA", "BİR KEZ KARIŞTIR.", 1, 160)
        paste_c(img, glass(.85, HB, 6, t=t, tall=True, scale=1.3, bubbles=True, wedge=LW if lt > .8 else None), GX, GY + bob * .5)
        k = ease((lt - .4) / 1.2); sy = GY - 120 - 260 * k
        paste_c(img, spoon_layer(4 * math.sin(t * 3)), GX + 60, sy, shadow=False)
        d = ImageDraw.Draw(img)
        if lt > .4:
            d.line((GX + 200, GY + 120, GX + 200, GY - 160), fill=CREAM, width=14)
            d.polygon([(GX + 172, GY - 150), (GX + 228, GY - 150), (GX + 200, GY - 200)], fill=CREAM)
        pop(img, 1640, "AFİYET OLSUN", B(76), INK, lt, .9, box=CREAM)
    elif sc == 5:
        slide(img, 170, "NEDEN?", B(160), CREAM, lt, 0, -1)
        pop(img, 400, "KAFEİN SARHOŞLUĞU GİZLER!", B(110), ACC, lt, .35, rot=-2, pulse=.02)
        gl = glass(.85, FLAT, 6, t, tall=True, scale=.8, bubbles=True)
        gr = glass(.85, HB, 6, t, tall=True, scale=.8, bubbles=True)
        paste_c(img, gl, PX - 230, 860 + bob); paste_c(img, gr, PX + 230, 860 - bob)
        d = ImageDraw.Draw(img)
        if lt > .8: xmark(d, PX - 230, 860, 120 * ease((lt - .8) / .25))
        if lt > 1.1:
            d.line((PX + 150, 860, PX + 210, 930), fill=GREEN, width=26); d.line((PX + 210, 930, PX + 330, 760), fill=GREEN, width=26)
        if lt > 1.5:
            pn = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); ImageDraw.Draw(pn).rounded_rectangle((30, 1220, RW - 30, 1640), 30, fill=BG + (int(240 * ease((lt - 1.5) / .3)),)); img.alpha_composite(pn)
        fade_lines(img, 1250, ["Kafein alkolü daha az hissettirir:", "sarhoş olduğunu anlamazsın, daha çok", "içersin. İkisi birlikte tansiyonu",
                               "yükseltebilir, kalp ritmini bozabilir."], lt, 1.6, step=2.2, size=50)
    else:
        cta_kitaplar(img, lt)
        g = glass(.85, HB, 3, t, scale=.34, tall=True)
        for i in range(3):
            x = (lt * 200 + i * 420) % (RW + 300) - 150
            paste_c(img, g.rotate(10 * math.sin(t * 3 + i), expand=True, resample=Image.BICUBIC), x, 1840 + 14 * math.sin(t * 4 + i))
    return punch(img, lt)


if render(frame, N, FR, OUT, None, ONLY):
    A = Audio(TOTAL)
    A.put("kadeh", .1, .4, .4); A.put("pop", .35, .3, .5); A.put("pop", .6, .3, .5)
    for a, _ in SC[1:]: A.put("vuus", a, .4, .5)
    for a, _ in SC[1:6]: A.put("pop", a + .25, .25, .4)
    for k in range(6): A.put("buz", SC[1][0] + .1 + k * .3, .25, .5)
    A.put("dokme", SC[2][0] + .3, .8, .7); A.put("dokme", SC[3][0] + .5, 2.4, .6)
    A.put("pop", SC[5][0] + .35, .3, .6)
    for i in range(4): A.put("pop", SC[5][0] + 1.6 + 2.2 * i, .2, .3)
    A.put("pop", SC[CT][0] + .3, .3, .5); A.put("pop", SC[CT][0] + 1.4, .3, .55)
    A.finish(f"{FR}/audio.wav", "muzik")
    encode(FR, f"{FR}/audio.wav", OUT)
    print("ok", OUT, N, "frames", round(TOTAL, 1), "s; durağan kare:", stillness(FR))
