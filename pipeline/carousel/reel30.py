"""Reels 30 (KİTAP, 15 Aralık 15:30, e-kitaplar + %20): Daiquiri – 'DAIQUIRI ÇİLEKLİ BUZ DEĞİL! ASLI 3 MALZEME.'
Klasik Daiquiri: beyaz rom, taze lime, şeker; buzla çalkalanır, buzsuz kadehe süzülür. Buzlu (frozen) ve meyveli hâlleri sonradan.
Kaynak: vinepair.com/articles/daiquiri-bad-rep ('rum, citrus, and sugar', 'served up, not frozen'; Jennings Cox 'as the story goes');
tastingtable.com real-daiquiris-history-cuba-rum ('In the 1920s, a popular Havana bar began serving the mixture blended');
chowhound.com old-school-daquiri-cocktail-history-cuba ('never blended!', Daiquirí köyünde Amerikalı mühendis, 'purported').
Ölçü yok. Kapanış cta_kitaplar; ses r30 (tek parça)."""
import sys, os, json
from reelfx import *
from bold import art_bottle, art_wheel
from reel_cta import cta_kitaplar
from reel_glass import ice
from reel_bar import coupe, jar, slush, xmark, check

OUT = sys.argv[1] if len(sys.argv) > 1 else "reel_daiquiri.mp4"
ONLY = [float(a) for a in sys.argv[2:]]
FR = "reel30_frames"
BG = (16, 36, 46); ACC = (205, 228, 140); RED = (214, 34, 44)
DQ = (236, 234, 190); RUM = (240, 236, 222)
RUMB = down(art_bottle((240, 232, 214), glass=(220, 216, 200), label="BEYAZ ROM", cap=(160, 40, 40), h=440))
LW = down(art_wheel((70, 110, 35), (150, 196, 70), (205, 228, 140), r=110, seg=10, seed=3))

rs = random.Random(30)
FLOAT = [(rs.uniform(0, RW), rs.uniform(0, RH), rs.uniform(.35, .7), rs.uniform(90, 170), rs.uniform(-1, 1)) for _ in range(16)]
DOTS = [(rs.uniform(0, RW), rs.uniform(0, RH), rs.uniform(3, 7), rs.uniform(80, 160)) for _ in range(70)]
SMALLW = {k: LW.resize((int(LW.width * k), int(LW.height * k))) for k in (.35, .5, .7)}


def background(t):
    img = Image.new("RGBA", (RW, RH), BG + (255,))
    d = ImageDraw.Draw(img)
    for (x, y, r, sp) in DOTS:  # şeker tanecikleri yukarı
        yy = (y - t * sp) % RH; d.ellipse((x - r, yy - r, x + r, yy + r), fill=(60, 86, 96))
    for i, (x, y, k, sp, w) in enumerate(FLOAT):  # süzülen lime dilimleri
        kk_ = (.35, .5, .7)[i % 3]; L = SMALLW[kk_].rotate(t * 40 * w, resample=Image.BICUBIC)
        L.putalpha(L.split()[3].point(lambda a: a * .35))
        yy = (y + t * sp) % (RH + 200) - 100; img.alpha_composite(L, (int(x + 30 * math.sin(t + i)), int(yy)))
    return img


SC = [(0, 6.73), (6.73, 9.45), (9.45, 12.43), (12.43, 15.73), (15.73, 23.69), (23.69, 31.76)]
CT = 5
if os.environ.get("REEL_SC"):
    SC = [tuple(x) for x in json.load(open(os.environ["REEL_SC"]))]
TOTAL = SC[-1][1]; N = int(TOTAL * FPS)
PX = RW / 2; GX, GY = PX - 20, 1150
RIM = (GX + 30, 740)


def steps(img, lt, l1, l2, s=1, big=150):
    slide(img, 180, l1, B(120), CREAM, lt, 0, s)
    slide(img, 310, l2, B(big), ACC, lt, .2, -s)


def frame(fi):
    t = fi / FPS
    sc, lt = scene_of(SC, t)
    img = background(t)
    bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        d = ImageDraw.Draw(img)
        f = fit("DAIQUIRI", B(210)); d.text((RW / 2 - d.textlength("DAIQUIRI", font=f) / 2, 140), "DAIQUIRI", font=f, fill=CREAM)
        hook_box(img, 370, "ÇİLEKLİ BUZ DEĞİL!", t, size=150)
        if t < 2.6:
            paste_c(img, slush(t, 1.5).rotate(3 * math.sin(t * 3), expand=True, resample=Image.BICUBIC), PX, 1200 + bob)
            if t > 1.5: xmark(ImageDraw.Draw(img), PX, 1200, 230 * ease((t - 1.5) / .25))
        else:
            u = ease((t - 2.6) / .4)
            paste_c(img, coupe(.85, DQ, t, 1.6 * (.6 + .4 * back(min(1, (t - 2.6) / .4))), lime=True, frost=True), PX, 1250 + bob)
            slide(img, 620, "ASLI 3 MALZEME.", B(150), ACC, t - 2.6, 0, 1)
            pts = [("ROM", 250), ("LIME", 540), ("ŞEKER", 830)]
            for i, (nm, x) in enumerate(pts):
                if t > 3.4 + .5 * i:
                    k = ease((t - 3.4 - .5 * i) / .25); f2 = B(int(90 * k) + 1); w = d.textlength(nm, font=f2)
                    bx = Image.new("RGBA", (int(w + 50), f2.size + 30), (0, 0, 0, 0)); bd = ImageDraw.Draw(bx)
                    bd.rounded_rectangle((0, 0, bx.width - 1, bx.height - 1), 20, fill=CREAM); bd.text((25, 6), nm, font=f2, fill=INK)
                    img.alpha_composite(bx, (int(x - bx.width / 2), int(1680 + 6 * math.sin(t * 5 + i))))
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. SHAKER YA DA KAVANOZA", "BEYAZ ROM", -1, 190)
        u = ease((lt - .4) / 1.2)
        paste_c(img, jar(.35 * u, RUM, 0, False, t), GX, GY + bob * .5)
        bottle_pour(img, RUMB, RIM, lt, t_in=.0, t_tilt=.3, t_back=1.6, t_out=1.95, stream=((GX + 10, GY - 120), RUM))
        pop(img, 1640, "SADECE ÜÇ MALZEME", B(76), INK, lt, 1.0, box=CREAM)
    elif sc == 2:
        steps(img, lt, "2. TAZE LIME", "VE ŞEKER", 1, 190)
        u = ease(lt / 1.0)
        paste_c(img, jar(.35 + .15 * u, DQ, 0, False, t), GX, GY + bob * .5)
        if lt < 1.4:  # lime yarımı sıkılıyor
            sq = .5 + .5 * math.sin(lt * 14)
            half = LW.resize((int(LW.width * (1 - .12 * sq)), int(LW.height * (1 + .08 * sq))))
            paste_c(img, half, GX + 30, 620 + 40 * ease(lt / .3), shadow=False)
            d = ImageDraw.Draw(img)
            for k in range(6):
                y = 700 + ((lt * 900 + k * 70) % 300); d.ellipse((GX + 20 - 8, y - 8, GX + 20 + 8, y + 8), fill=(205, 228, 140))
        else:
            d = ImageDraw.Draw(img); rr = random.Random(int(lt * 30))
            for _ in range(36):
                x = GX + rr.uniform(-70, 70); y = 600 + (lt - 1.4) * 700 + rr.uniform(0, 200); d.rectangle((x - 5, y - 5, x + 5, y + 5), fill=(255, 255, 250))
        pop(img, 1640, "LIME TAZE SIKILMIŞ OLSUN", B(72), INK, lt, .8, box=CREAM)
    elif sc == 3:
        steps(img, lt, "3. BOL BUZLA SERT ÇALKALA,", "KADEHE SÜZ.", -1, 170)
        if lt < 1.9:
            n = min(6, int(lt / .15)); sh = ease((lt - .9) / .2)
            j = jar(.5, DQ, n, lt > .9, t)
            ang = 30 * math.sin(lt * 26) * sh; dx = 60 * math.sin(lt * 26) * sh
            paste_c(img, j.rotate(ang, expand=True, resample=Image.BICUBIC), GX + dx, GY - 60 * sh + bob)
            if lt < .9:
                d = ImageDraw.Draw(img)
                for k in range(4):
                    y = 520 + ((lt * 1000 + k * 140) % 420); ice(d, GX + 60 * math.sin(k * 1.9), y, 34, lt * 5 + k)
        else:
            u = ease((lt - 1.9) / 1.0)
            paste_c(img, coupe(.85 * u, DQ, t, 1.6, frost=True), PX, 1300 + bob)
            j = jar(.5 * (1 - u), DQ, 0, False, t).rotate(-120, expand=True, resample=Image.BICUBIC)
            paste_c(img, j, PX + 200, 820)
            if u < 1:
                ImageDraw.Draw(img).line((PX + 70, 900, PX + 20, 1190), fill=DQ, width=18)
        pop(img, 1700, "BUZ KADEHE GİRMEZ", B(76), INK, lt, 2.0, box=CREAM)
    elif sc == 4:
        slide(img, 170, "NEDEN?", B(160), CREAM, lt, 0, -1)
        pop(img, 390, "BUZLU HÂLİ SONRADAN ÇIKTI!", B(100), ACC, lt, .35, rot=-2, pulse=.02)
        gl = slush(t, .95); gr = coupe(.85, DQ, t, 1.0, lime=True, frost=True)
        paste_c(img, gl, PX - 240, 860 + bob); paste_c(img, gr, PX + 230, 880 - bob)
        d = ImageDraw.Draw(img)
        if lt > .8: xmark(d, PX - 240, 860, 120 * ease((lt - .8) / .25))
        if lt > 1.1: check(d, PX + 230, 850, 110)
        if lt > 1.5:
            pn = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); ImageDraw.Draw(pn).rounded_rectangle((30, 1220, RW - 30, 1660), 30, fill=BG + (int(240 * ease((lt - 1.5) / .3)),)); img.alpha_composite(pn)
        fade_lines(img, 1255, ["Rivayete göre Küba'da, Daiquirí", "maden kasabasında Amerikalı bir", "mühendis buldu. Buzlu, meyveli",
                               "hâlleri sonradan çıktı."], lt, 1.6, step=1.4, size=54)
    else:
        cta_kitaplar(img, lt, ai=False)
        g = coupe(.85, DQ, t, .42, lime=True)
        for i in range(3):
            x = (lt * 200 + i * 420) % (RW + 300) - 150
            paste_c(img, g.rotate(10 * math.sin(t * 3 + i), expand=True, resample=Image.BICUBIC), x, 1840 + 14 * math.sin(t * 4 + i))
    return punch(img, lt)


if render(frame, N, FR, OUT, None, ONLY):
    A = Audio(TOTAL)
    A.put("kadeh", .1, .4, .4); A.put("pop", .35, .3, .5); A.put("pop", 2.6, .3, .5)
    for i in range(3): A.put("pop", 3.4 + .5 * i, .25, .4)
    for a, _ in SC[1:]: A.put("vuus", a, .4, .5)
    for a, _ in SC[1:5]: A.put("pop", a + .25, .25, .4)
    A.put("dokme", SC[1][0] + .4, 1.2, .7)
    for k in range(6): A.put("buz", SC[3][0] + .1 + k * .15, .2, .45)
    A.put("kapak", SC[3][0] + .85, .3, .5); A.put("calkalama", SC[3][0] + .95, 1.0, .7)
    A.put("dokme", SC[3][0] + 1.9, .9, .6)
    A.put("pop", SC[4][0] + .35, .3, .6)
    for i in range(4): A.put("pop", SC[4][0] + 1.6 + 1.4 * i, .2, .3)
    A.put("pop", SC[CT][0] + .3, .3, .5); A.put("pop", SC[CT][0] + 1.4, .3, .55)
    A.finish(f"{FR}/audio.wav", "muzik")
    encode(FR, f"{FR}/audio.wav", OUT)
    print("ok", OUT, N, "frames", round(TOTAL, 1), "s; durağan kare:", stillness(FR))
