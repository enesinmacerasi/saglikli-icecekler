"""Reels 17 (TARİF, 11 Aralık 15:30): Votka portakal / Screwdriver – 'VOTKA PORTAKALIN ADI: TORNAVİDA!'
Bilgi: 'screwdriver' adı ilk kez 1940'larda Ankara kaynaklı haberlerde (Wikipedia 'Screwdriver (cocktail)': Ankara 1943-44, Newsweek 1944;
Tasting Table/Oxford Reference: Ankara'daki Amerikalı havacılar, 1943). Kaşık yerine tornavidayla karıştırma hikâyesi RİVAYET
(Wikipedia: 'unattributed but popular story'; VinePair). Ölçü yok (Enes, 10 Aralık); kapanış cta_tarif; ses r17 (tek parça)."""
import sys, os, json
from reelfx import *
from bold import art_bottle, art_wheel
from reel_cta import cta_tarif
from reel_glass import glass, ice, spoon_layer, screwdriver

OUT = sys.argv[1] if len(sys.argv) > 1 else "reel_screwdriver.mp4"
ONLY = [float(a) for a in sys.argv[2:]]
FR = "reel17_frames"
BG = (26, 40, 60); ACC = (255, 186, 80); OJ = (246, 150, 36); VOD = (236, 238, 240)
O_R, O_F, O_FL = (230, 110, 20), (250, 160, 40), (255, 205, 110)

VODKA = down(art_bottle((232, 238, 240), glass=(200, 214, 224), label="VOTKA", cap=(180, 30, 40), h=400))
OJB = down(art_bottle(OJ, glass=(250, 200, 140), label="PORTAKAL", cap=(80, 150, 60), h=420, round_=True))
OW = down(art_wheel(O_R, O_F, O_FL, r=90, seg=10, seed=4))
OBIG = down(art_wheel(O_R, O_F, O_FL, r=520, seg=12, seed=6))

rs = random.Random(5)
DOTS = [(rs.uniform(0, RW), rs.uniform(0, RH), rs.uniform(3, 8), rs.randint(60, 170), rs.uniform(40, 120)) for _ in range(90)]


def background(t):
    img = Image.new("RGBA", (RW, RH), BG + (255,))
    ob = OBIG.rotate(-t * 8, resample=Image.BICUBIC)
    img.alpha_composite(ob, (int(-ob.width * .62), int(1760 - ob.height / 2)))
    d = ImageDraw.Draw(img)
    for (x, y, r, a, sp) in DOTS:
        yy = (y - t * sp) % RH; xx = x + 20 * math.sin(t + y)
        d.ellipse((xx - r / 2, yy - r / 2, xx + r / 2, yy + r / 2), fill=(255, 210, 140, a))
    return img


SC = [(0, 3.7), (3.7, 6.8), (6.8, 8.2), (8.2, 11.2), (11.2, 13.0), (13.0, 23.7), (23.7, 28.0), (28.0, 32.6)]
CT = 7
if os.environ.get("REEL_SC"):
    SC = [tuple(x) for x in json.load(open(os.environ["REEL_SC"]))]
TOTAL = SC[-1][1]; N = int(TOTAL * FPS)
PX = RW / 2; GX, GY = PX - 30, 1130
RIM = (GX + 30, 860)


def steps(img, lt, l1, l2, s=1, big=150):
    slide(img, 180, l1, B(120), CREAM, lt, 0, s)
    slide(img, 310, l2, B(big), ACC, lt, .2, -s)


def frame(fi):
    t = fi / FPS
    img = background(t)
    sc, lt = scene_of(SC, t)
    bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        g = glass(.88, OJ, 6, t, wedge=OW, scale=1.5 * (1 + .02 * math.sin(t * 4)))
        paste_c(img, g.rotate(2 * math.sin(t * 2.5), expand=True, resample=Image.BICUBIC), PX - 60, 1290 + bob)
        sd = screwdriver(-18 + 8 * math.sin(t * 3))
        paste_c(img, sd, PX + 270, 1130 + bob, shadow=True)
        d = ImageDraw.Draw(img)
        f = fit("VOTKA PORTAKALIN", B(170)); d.text((RW / 2 - d.textlength("VOTKA PORTAKALIN", font=f) / 2, 150), "VOTKA PORTAKALIN", font=f, fill=CREAM)
        slide(img, 340, "ASIL ADI:", B(130), ACC, t, .15, 1)
        hook_box(img, 510, "TORNAVİDA!", t, size=200)
        return img
    if sc == 1:
        steps(img, lt, "1. BARDAĞI AĞZINA KADAR", "BUZLA DOLDUR.", -1, 160)
        n = min(6, int(lt / .3))
        paste_c(img, glass(0, n_ice=n, t=t), GX, GY + bob * .5)
        d = ImageDraw.Draw(img)
        if n < 6:
            y = 560 + 420 * ((lt % .3) / .3) ** 2
            ice(d, GX + 60 * math.sin(n * 2), y, 46, lt * 6)
        pop(img, 1560, "BOL BUZ, GEÇ ERİR", B(70), INK, lt, 1.0, box=CREAM)
    elif sc == 2:
        steps(img, lt, "2. ÖNCE", "VOTKA,", 1, 170)
        paste_c(img, glass(.3 * ease((lt - .4) / .8), VOD, 6, t=t), GX, GY + bob * .5)
        bottle_pour(img, VODKA, RIM, lt, t_in=.0, t_tilt=.25, t_back=1.0, t_out=1.25, stream=((GX + 10, GY - 120), (236, 240, 244)))
    elif sc == 3:
        steps(img, lt, "3. ÜSTÜNE TAZE SIKILMIŞ", "PORTAKAL SUYU.", -1, 160)
        paste_c(img, glass(.3 + .58 * ease((lt - .5) / 1.2), OJ, 6, t=t, wedge=OW if lt > 2.0 else None), GX, GY + bob * .5)
        bottle_pour(img, OJB, RIM, lt, t_in=.0, t_tilt=.3, t_back=1.7, t_out=2.0, stream=((GX + 10, GY - 120), OJ))
        pop(img, 1560, "SOĞUK OLSUN, KUTU DEĞİL", B(70), INK, lt, .9, box=CREAM)
    elif sc == 4:
        steps(img, lt, "4. KAŞIKLA", "HAFİFÇE KARIŞTIR.", 1, 160)
        paste_c(img, glass(.88, OJ, 6, t=t, wedge=OW), GX, GY + bob * .5)
        a = lt * 9
        paste_c(img, spoon_layer(12 * math.sin(a)), GX + 40 * math.cos(a), GY - 200, shadow=False)
    elif sc == 5:
        slide(img, 170, "NEDEN TORNAVİDA?", B(150), CREAM, lt, 0, -1)
        pop(img, 390, "İSİM İLK ANKARA'DA DUYULDU!", B(104), ACC, lt, .35, rot=-2, pulse=.02)
        g = glass(.88, OJ, 6, t, wedge=OW, scale=1.0).rotate(4 * math.sin(t * 2), expand=True, resample=Image.BICUBIC)
        paste_c(img, g, PX - 120, 860 + bob)
        k = ease((lt - 2.5) / .6)
        if lt > 2.5:
            paste_c(img, screwdriver(-40 + 25 * math.sin(t * 5)), PX + 170 + (1 - k) * 600, 760 + bob)
        if lt > 1.1:
            pn = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); ImageDraw.Draw(pn).rounded_rectangle((30, 1190, RW - 30, 1600), 30, fill=BG + (int(240 * ease((lt - 1.1) / .3)),)); img.alpha_composite(pn)
        fade_lines(img, 1220, ["Votka portakalın İngilizce adı Screwdriver,", "yani tornavida. Bu ad ilk kez 1940'larda", "Ankara'dan gelen haberlerde geçer.",
                               "Rivayete göre kaşık bulamayan Amerikalılar", "içkiyi tornavidayla karıştırmış."], lt, 1.2, step=1.1)
    elif sc == 6:
        slide(img, 170, "ÖLÇÜSÜ VE PÜF NOKTALARI", B(118), CREAM, lt, 0, 1)
        pop(img, 360, "100 KLASİK KOKTEYL'DE!", B(120), ACC, lt, .25, pulse=.02)
        paste_c(img, glass(.88, OJ, 6, t, wedge=OW, scale=1.3).rotate(3 * math.sin(t * 3), expand=True, resample=Image.BICUBIC), PX, 1080 + bob)
        pop(img, 1560, "E-KİTAPTA", B(76), INK, lt, .8, box=CREAM)
    else:
        cta_tarif(img, lt)
        g = glass(.85, OJ, 3, t, scale=.38)
        for i in range(3):
            x = (lt * 200 + i * 420) % (RW + 300) - 150
            paste_c(img, g.rotate(10 * math.sin(t * 3 + i), expand=True, resample=Image.BICUBIC), x, 1790 + 14 * math.sin(t * 4 + i))
    return punch(img, lt)


if render(frame, N, FR, OUT, None, ONLY):
    A = Audio(TOTAL)
    A.put("kadeh", .1, .4, .4); A.put("pop", .35, .3, .5); A.put("pop", .9, .3, .5)
    for a, _ in SC[1:]: A.put("vuus", a, .4, .5)
    for a, _ in SC[1:7]: A.put("pop", a + .25, .25, .4)
    for k in range(6): A.put("buz", SC[1][0] + .1 + k * .3, .25, .5)
    A.put("dokme", SC[2][0] + .4, .7, .7); A.put("dokme", SC[3][0] + .5, 1.1, .7)
    A.put("pop", SC[5][0] + .35, .3, .6)
    for i in range(5): A.put("pop", SC[5][0] + 1.2 + 1.1 * i, .2, .3)
    A.put("pop", SC[6][0] + .3, .3, .5); A.put("pop", SC[6][0] + .8, .3, .5)
    A.put("pop", SC[CT][0] + .3, .3, .5); A.put("pop", SC[CT][0] + 1.6, .3, .55)
    A.finish(f"{FR}/audio.wav", "muzik")
    encode(FR, f"{FR}/audio.wav", OUT)
    print("ok", OUT, N, "frames", round(TOTAL, 1), "s; durağan kare:", stillness(FR))
