"""Reels 40 (KİTAP, 17 Aralık 15:30, e-kitaplar + %20, geri sayım): 'WHISKEY SOUR'A LİMON SOSU KOYMA! İÇİNDE LİMON YOK GİBİ.'
Yapılış (ölçüsüz): taze limonu kes, suyunu kavanoza sık; viski + şeker şurubu, buzla çalkala; buzlu bardağa süz, limon dilimi.
Neden: limon sosu çoğunlukla su + sitrik asit; limon suyu/konsantresi ~%2 ve aroma (migros.com.tr Fersan limon sosu içindekiler:
'Su, sitrik asit, limon konsantresi (%2,25)... limon aroması'; Doğanay limon sosu 'LİMON SUYU MİN.%2'). Taze limon: chowhound.com/1555685
('Juice from a real lemon will have a fresher (and better) taste'), whiskyadvocate.com/build-your-best-whiskey-sour ('fresh-squeezed lemon
juice', şişe narenciyede 'metallic note'). Elle hazırlık: limon kesme, limon sıkma, kavanoz çalkalama (reel_party).
Kapanış cta_kitaplar + book_badges("kitaplar"); ses r40 (tek parça, atempo 1.04). Render: REEL_DATE=2026-12-17."""
import sys, os, json
from reelfx import *
from reelfx import _D
from bold import art_bottle, art_wheel
from reel_cta import cta_kitaplar, book_badges
from reel_glass import glass, ice
from reel_bar import jar, xmark, check
from reel_party import cut_scene, squeeze_scene, LEMON

OUT = sys.argv[1] if len(sys.argv) > 1 else "reel_whiskey_sour.mp4"
ONLY = [float(a) for a in sys.argv[2:]]
FR = "reel40_frames"
BG = (44, 28, 18); ACC = (250, 206, 90); RED = (214, 34, 44)
WS = (236, 196, 110)

SOS = down(art_bottle((250, 236, 150), glass=(240, 236, 200), label="LİMON SOSU", cap=(230, 200, 40), h=440))
WHISKY = down(art_bottle((190, 110, 40), glass=(214, 170, 120), label="VİSKİ", cap=(60, 40, 30), h=420))
SYR = down(art_bottle((246, 240, 226), glass=(230, 232, 236), label="ŞURUP", cap=(200, 60, 70), h=360))
WHEEL = down(art_wheel(*LEMON, r=90, seg=10, seed=4))
BIG = down(art_wheel(*LEMON, r=520, seg=12, seed=6))

rs = random.Random(40)
SL = [(rs.uniform(0, RW), rs.uniform(0, RH), rs.uniform(.25, .5), rs.uniform(100, 190), rs.uniform(0, 6.28)) for _ in range(16)]


def background(t):
    img = Image.new("RGBA", (RW, RH), BG + (255,))
    ob = BIG.rotate(t * 8, resample=Image.BICUBIC)
    img.alpha_composite(ob, (int(-ob.width * .55), int(1700 - ob.height / 2)))
    for (x, y, s, sp, a) in SL:  # süzülen limon dilimleri
        w = WHEEL.resize((int(180 * s), int(180 * s))).rotate(math.degrees(a) + t * 30, resample=Image.BICUBIC)
        img.alpha_composite(w, (int(x + 30 * math.sin(t + a)) % RW, int((y + t * sp) % (RH + 100) - 50)))
    return img


def rocks(level=0.0, n_ice=0, t=0.0, scale=1.25, wheel=False):
    return glass(level, WS, n_ice, t, wedge=WHEEL if wheel else None, scale=scale)


SC = [(0, 3.5), (3.5, 5.86), (5.86, 7.72), (7.72, 11.74), (11.74, 14.89), (14.89, 23.8), (23.8, 34.53)]
CT = 6
if os.environ.get("REEL_SC"):
    SC = [tuple(x) for x in json.load(open(os.environ["REEL_SC"]))]
TOTAL = SC[-1][1]; N = int(TOTAL * FPS)
PX = RW / 2


def steps(img, lt, l1, l2, s=1, big=150):
    slide(img, 180, l1, B(116), CREAM, lt, 0, s)
    slide(img, 310, l2, B(big), ACC, lt, .2, -s)


def frame(fi):
    t = fi / FPS
    sc, lt = scene_of(SC, t)
    img = background(t)
    bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        paste_c(img, SOS.rotate(8 * math.sin(t * 3), expand=True, resample=Image.BICUBIC), PX - 240, 1150 + bob)
        paste_c(img, rocks(.8, 4, t, 1.15, True), PX + 200, 1230 - bob)
        d = ImageDraw.Draw(img)
        f = fit("WHISKEY SOUR'A", B(190)); d.text((RW / 2 - d.textlength("WHISKEY SOUR'A", font=f) / 2, 140), "WHISKEY SOUR'A", font=f, fill=CREAM)
        hook_box(img, 370, "LİMON SOSU KOYMA!", t, size=140)
        slide(img, 610, "İÇİNDE LİMON YOK GİBİ.", B(110), ACC, t, .4, 1)
        if t > 1.5: xmark(ImageDraw.Draw(img), PX - 240, 1150, 170 * ease((t - 1.5) / .25))
        book_badges(img, t, SC, "kitaplar")
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. TAZE LİMONU", "İKİYE KES.", -1, 200)
        cut_scene(img, lt, PX, 1150, LEMON, paste_c, t_cut=.55)
    elif sc == 2:
        steps(img, lt, "2. SUYUNU", "KAVANOZA SIK.", 1, 190)
        paste_c(img, jar(.12 * ease(lt / 1.6), (250, 236, 150), 0, False, t, 1.3), PX, 1330)
        squeeze_scene(img, lt, PX, 700, LEMON, paste_c, target_y=1250)
    elif sc == 3:
        steps(img, lt, "3. VİSKİ + ŞEKER ŞURUBU,", "BUZLA ÇALKALA.", -1, 170)
        shake = lt > 2.2
        if lt < 1.1:
            paste_c(img, jar(.15 + .3 * ease(lt / 1.0), WS, 0, False, t, 1.3), PX, 1280 + bob * .4)
            bottle_pour(img, WHISKY, (PX + 20, 980), lt, t_in=0, t_tilt=.2, t_back=.8, t_out=1.0, stream=((PX, 1080), (190, 110, 40)))
        elif lt < 2.2:
            n = min(5, int((lt - 1.1) / .12))
            paste_c(img, jar(.5, WS, n, lt > 1.9, t, 1.3), PX, 1280 + bob * .4)
            bottle_pour(img, SYR, (PX + 20, 980), lt - 1.1, t_in=0, t_tilt=.15, t_back=.5, t_out=.65, stream=((PX, 1080), (246, 240, 226)))
            if n < 5:
                ice(ImageDraw.Draw(img), PX + 40 * math.sin(n * 2), 700 + 450 * (((lt - 1.1) % .12) / .12) ** 2, 40, lt * 6)
        else:
            a = 22 * math.sin(lt * 24)
            j = jar(.5, WS, 5, True, t * 4, 1.3)
            paste_c(img, j.rotate(a, expand=True, resample=Image.BICUBIC), PX + 30 * math.sin(lt * 24), 1200)
            d = ImageDraw.Draw(img)
            for k in range(4):
                y = 980 + k * 100; d.line((PX - 330, y, PX - 250, y + 10 * math.sin(lt * 30 + k)), fill=ACC, width=10)
                d.line((PX + 250, y, PX + 330, y + 10 * math.sin(lt * 30 + k)), fill=ACC, width=10)
        pop(img, 1760, "SHAKER YOKSA KAPAKLI KAVANOZ", B(76), INK, lt, 2.3, box=CREAM)
    elif sc == 4:
        steps(img, lt, "4. BUZLU BARDAĞA SÜZ,", "LİMONLA SÜSLE.", 1, 170)
        u = ease((lt - .3) / 1.4)
        paste_c(img, rocks(.85 * u, 4, t, 1.35, lt > 2.0), PX, 1230 + bob * .4)
        if lt < 1.9:
            j = jar(.5 * (1 - u), WS, 3, True, t, 1.0).rotate(120, expand=True, resample=Image.BICUBIC)
            paste_c(img, j, PX + 250, 760)
            ImageDraw.Draw(img).line([(PX + 130, 830), (PX + 30, 1030)], fill=WS, width=16)
    elif sc == 5:
        slide(img, 170, "NEDEN?", B(160), CREAM, lt, 0, -1)
        pop(img, 390, "LİMON SOSU, LİMON SUYU DEĞİL!", B(100), ACC, lt, .35, rot=-2, pulse=.02)
        paste_c(img, SOS.rotate(6 * math.sin(t * 2), expand=True, resample=Image.BICUBIC), PX - 230, 850 + bob)
        paste_c(img, WHEEL.resize((300, 300)).rotate(t * 20, resample=Image.BICUBIC), PX + 230, 850 - bob)
        d = ImageDraw.Draw(img)
        if lt > .8: xmark(d, PX - 230, 850, 120 * ease((lt - .8) / .25))
        if lt > 1.1: check(d, PX + 230, 850, 110)
        if lt > 1.5:
            pn = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); ImageDraw.Draw(pn).rounded_rectangle((30, 1180, RW - 30, 1640), 30, fill=BG + (int(240 * ease((lt - 1.5) / .3)),)); img.alpha_composite(pn)
        fade_lines(img, 1215, ["Limon sosunun çoğu su ve sitrik asit;", "limon suyu çok az, kokusu aromadan.", "Ekşiyi taze limon verirse viskiyle",
                               "dengelenir, tadı yapay kalmaz."], lt, 1.6, step=1.6, size=56)
    else:
        cta_kitaplar(img, lt, ai=False)
        g = rocks(.85, 3, t, .4, True)
        for i in range(3):
            x = (lt * 200 + i * 420) % (RW + 300) - 150
            paste_c(img, g.rotate(10 * math.sin(t * 3 + i), expand=True, resample=Image.BICUBIC), x, 1810 + 14 * math.sin(t * 4 + i))
        return punch(img, lt)
    book_badges(img, t, SC, "kitaplar")
    return punch(img, lt)


if render(frame, N, FR, OUT, None, ONLY):
    A = Audio(TOTAL)
    A.put("kapak", .2, .4, .5); A.put("pop", 1.5, .3, .5)
    for a, _ in SC[1:]: A.put("vuus", a, .4, .5)
    for a, _ in SC[1:6]: A.put("pop", a + .25, .25, .4)
    A.put("kadeh", SC[1][0] + .6, .3, .4)
    A.put("dokme", SC[2][0] + .4, 1.2, .4)
    A.put("dokme", SC[3][0] + .2, .8, .5)
    for k in range(5): A.put("buz", SC[3][0] + 1.15 + k * .12, .2, .4)
    A.put("kapak", SC[3][0] + 1.9, .4, .5); A.put("calkalama", SC[3][0] + 2.2, 1.8, .6)
    A.put("dokme", SC[4][0] + .3, 1.4, .5)
    A.put("pop", SC[5][0] + .35, .3, .6); A.put("kadeh", SC[5][0] + 1.0, .4, .4)
    for i in range(4): A.put("pop", SC[5][0] + 1.6 + 1.6 * i, .2, .3)
    A.put("pop", SC[CT][0] + .3, .3, .5); A.put("pop", SC[CT][0] + 1.4, .3, .55)
    A.finish(f"{FR}/audio.wav", "muzik")
    encode(FR, f"{FR}/audio.wav", OUT)
    print("ok", OUT, N, "frames", round(TOTAL, 1), "s; durağan kare:", stillness(FR))
