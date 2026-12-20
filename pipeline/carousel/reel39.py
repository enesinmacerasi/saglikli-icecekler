"""Reels 39 (KİTAP, 16 Aralık 18:30, e-kitaplar + %20, yapay zeka/barmen notu): 'ESPRESSO MARTINI'YE HAZIR KAHVE KOYMA! KÖPÜK YAPMAZ.'
Taze espresso; votka + kahve likörü + espresso bol buzla sert çalkalanır (shaker yoksa kapaklı kavanoz); buzsuz soğuk kadehe süzülür,
üstüne kahve çekirdeği. Neden: köpüğü espressonun kreması (yağlar) ve çalkalarken giren hava yapar. Kaynak: vinepair.com dos-donts-espresso-
martini-recipe (crema 'contains fatty oils that give the cocktail its head'; espresso yoksa 'without the foam'); vinepair.com best-frothy-
espresso-martini-trick ('A lot of ice cubes ... positive effect on the amount of foam'); chowhound.com/1852850 ('use fresh espresso',
'A strong shake ... whipping in enough air'). Sıcak/soğuk espresso tartışmalı olduğu için söylenmedi. Ölçü yok.
Kapanış cta_kitaplar(ai=True) + book_badges("kitaplar"); ses r39 (tek parça, atempo 1.03)."""
import sys, os, json
from reelfx import *
from reelfx import _D
from reel_cta import cta_kitaplar, book_badges
from reel_glass import ice
from reel_bar import jar, xmark, check

OUT = sys.argv[1] if len(sys.argv) > 1 else "reel_espresso_martini.mp4"
ONLY = [float(a) for a in sys.argv[2:]]
FR = "reel39_frames"
BG = (30, 20, 16); ACC = (232, 186, 120); RED = (214, 34, 44)
COF = (70, 36, 20); FOAM = (214, 170, 120)

rs = random.Random(39)
BEANS = [(rs.uniform(0, RW), rs.uniform(0, RH), rs.uniform(14, 24), rs.uniform(130, 230), rs.uniform(0, 6.28)) for _ in range(50)]


def bean(d, x, y, r, a, col=(130, 78, 44, 190)):
    d.ellipse((x - r, y - r * .7, x + r, y + r * .7), fill=col)
    d.arc((x - r * .6, y - r * .5, x + r * .6, y + r * .5), 200 + math.degrees(a) % 40, 340, fill=(60, 30, 16, 200), width=3)


def background(t):
    img = Image.new("RGBA", (RW, RH), BG + (255,))
    lay = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for (x, y, r, sp, a) in BEANS:  # düşen kahve çekirdekleri
        bean(d, x + 30 * math.sin(t + a), (y + t * sp) % (RH + 60) - 30, r, a + t)
    img.alpha_composite(lay)
    return img


def mglass(level=0.0, foam=0.0, t=0.0, scale=1.3, beans=0):
    """martini kadehi: koyu kahve + krem köpük + çekirdekler"""
    L = Image.new("RGBA", (480, 640), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    cx, top, bot = 240, 60, 330
    hw = lambda y: 210 * (bot - y) / (bot - top)
    d.polygon([(cx - 210, top), (cx + 210, top), (cx, bot)], fill=(236, 244, 246, 50))
    if level > .01:
        y = bot - (bot - top) * level; w = 3 * math.sin(t * 6)
        d.polygon([(cx - hw(y) + 8, y + w), (cx + hw(y) - 8, y - w), (cx, bot - 10)], fill=COF)
        if foam > .01:
            fh = 36 * foam
            d.polygon([(cx - hw(y - fh) + 8, y - fh), (cx + hw(y - fh) - 8, y - fh), (cx + hw(y) - 8, y), (cx - hw(y) + 8, y)], fill=FOAM)
            rb = random.Random(int(t * 6))
            for _ in range(int(16 * foam)):
                x = cx + rb.uniform(-hw(y) + 30, hw(y) - 30); yy = y - rb.uniform(4, fh - 4); r = rb.uniform(2, 5)
                d.ellipse((x - r, yy - r, x + r, yy + r), outline=(240, 214, 180), width=2)
            for k in range(beans):
                x = cx - 40 + 40 * k; d.ellipse((x - 16, y - fh - 10, x + 16, y - fh + 12), fill=(90, 50, 26)); d.line((x - 8, y - fh, x + 8, y - fh + 2), fill=(50, 26, 14), width=3)
    d.line([(cx - 210, top), (cx, bot), (cx + 210, top)], fill=CREAM, width=8)
    d.line((cx - 210, top, cx + 210, top), fill=CREAM, width=6)
    d.rectangle((cx - 7, bot, cx + 7, 590), fill=CREAM); d.ellipse((cx - 100, 580, cx + 100, 612), fill=CREAM)
    d.line((cx - 160, top + 30, cx - 40, bot - 60), fill=(255, 255, 255, 140), width=8)
    return L.resize((int(L.width * scale), int(L.height * scale)), Image.LANCZOS)


def cup(t, scale=1.0, crema=True):
    L = Image.new("RGBA", (420, 360), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((60, 90, 300, 300), 50, fill=(246, 240, 232))
    d.arc((270, 140, 370, 240), -90, 90, fill=(246, 240, 232), width=22)
    d.ellipse((70, 70, 290, 120), fill=(196, 140, 80) if crema else (60, 32, 18))
    d.ellipse((20, 290, 340, 340), fill=(230, 224, 214))
    for k in range(3):  # buhar
        x = 120 + 60 * k; pts = [(x + 14 * math.sin(t * 5 + j * .7 + k), 60 - j * 14) for j in range(5)]
        d.line(pts, fill=(255, 255, 255, 170), width=6, joint="curve")
    return L.resize((int(L.width * scale), int(L.height * scale)), Image.LANCZOS)


def instant(scale=1.0):
    L = Image.new("RGBA", (300, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((30, 90, 270, 410), 30, fill=(110, 64, 34))
    d.rounded_rectangle((40, 40, 260, 100), 16, fill=(214, 60, 50))
    d.rounded_rectangle((50, 190, 250, 320), 14, fill=(246, 234, 214))
    f = B(56); d.text((150 - _D.textlength("HAZIR", font=f) / 2, 200), "HAZIR", font=f, fill=(120, 40, 30))
    d.text((150 - _D.textlength("KAHVE", font=f) / 2, 254), "KAHVE", font=f, fill=(120, 40, 30))
    return L.resize((int(L.width * scale), int(L.height * scale)), Image.LANCZOS)


SC = [(0, 3.62), (3.62, 5.72), (5.72, 13.86), (13.86, 17.89), (17.89, 25.95), (25.95, 34.66)]
CT = 5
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
        paste_c(img, instant(.9).rotate(6 * math.sin(t * 3), expand=True, resample=Image.BICUBIC), PX - 250, 1100 + bob)
        paste_c(img, mglass(.8, 0, t, 1.0), PX + 180, 1150 - bob)
        d = ImageDraw.Draw(img)
        f = fit("ESPRESSO MARTINI'YE", B(180)); d.text((RW / 2 - d.textlength("ESPRESSO MARTINI'YE", font=f) / 2, 140), "ESPRESSO MARTINI'YE", font=f, fill=CREAM)
        hook_box(img, 360, "HAZIR KAHVE KOYMA!", t, size=130)
        slide(img, 600, "KÖPÜK YAPMAZ.", B(140), ACC, t, .4, 1)
        if t > 1.6: xmark(ImageDraw.Draw(img), PX - 250, 1100, 170 * ease((t - 1.6) / .25))
        book_badges(img, t, SC, "kitaplar")
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. TAZE BİR ESPRESSO", "HAZIRLA.", -1, 220)
        paste_c(img, cup(t, 1.6).rotate(3 * math.sin(t * 3), expand=True, resample=Image.BICUBIC), PX, 1150 + bob)
        pop(img, 1720, "ÜSTÜNDEKİ KREMA ÖNEMLİ", B(80), INK, lt, .7, box=CREAM)
    elif sc == 2:
        steps(img, lt, "2. BARMEN NOTU:", "BOL BUZLA SERT ÇALKALA.", 1, 140)
        pop(img, 500, "VOTKA + KAHVE LİKÖRÜ + ESPRESSO", B(70), CREAM, lt, .4)
        shake = lt > 1.4
        a = 22 * math.sin(lt * 24) if shake else 0
        j = jar(.55, COF, n_ice=6, lid=lt > 1.2, t=t * (4 if shake else 1), scale=1.5, lidcol=(60, 60, 64))
        paste_c(img, j.rotate(a, expand=True, resample=Image.BICUBIC), PX + 30 * math.sin(lt * 24) * shake, 1130 + (0 if shake else bob))
        if shake:
            d = ImageDraw.Draw(img)
            for k in range(4):  # hareket çizgileri
                y = 900 + k * 100; d.line((PX - 330, y, PX - 250, y + 10 * math.sin(lt * 30 + k)), fill=ACC, width=10)
                d.line((PX + 250, y, PX + 330, y + 10 * math.sin(lt * 30 + k)), fill=ACC, width=10)
        pop(img, 1760, "SHAKER YOKSA KAPAKLI KAVANOZ", B(76), INK, lt, 2.2, box=CREAM)
    elif sc == 3:
        steps(img, lt, "3. SOĞUK KADEHE SÜZ,", "ÜSTÜNE ÇEKİRDEK.", -1, 180)
        u = ease((lt - .2) / 1.5)
        paste_c(img, mglass(.8 * u, u, t, 1.4, beans=3 if lt > 2.4 else 0), PX, 1180 + bob * .4)
        if lt < 1.8:
            j = jar(.5 * (1 - u), COF, 0, True, t, 1.0, (60, 60, 64)).rotate(120, expand=True, resample=Image.BICUBIC)
            paste_c(img, j, PX + 230, 720)
            ImageDraw.Draw(img).line([(PX + 120, 800), (PX + 30, 980)], fill=COF, width=16)
        elif lt < 2.4:
            d = ImageDraw.Draw(img)
            for k in range(3):
                y = 700 + 600 * ease((lt - 1.8) / .6); bean(d, PX - 40 + 40 * k, y, 18, k, (90, 50, 26, 255))
    elif sc == 4:
        slide(img, 170, "NEDEN?", B(160), CREAM, lt, 0, -1)
        pop(img, 390, "KÖPÜĞÜ KREMA YAPAR!", B(120), ACC, lt, .35, rot=-2, pulse=.02)
        paste_c(img, mglass(.8, 0, t, .8), PX - 230, 860 + bob)
        paste_c(img, mglass(.8, 1.0, t, .8, beans=3), PX + 230, 860 - bob)
        d = ImageDraw.Draw(img)
        if lt > .8: xmark(d, PX - 230, 860, 120 * ease((lt - .8) / .25))
        if lt > 1.1: check(d, PX + 230, 860, 110)
        if lt > 1.5:
            pn = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); ImageDraw.Draw(pn).rounded_rectangle((30, 1220, RW - 30, 1660), 30, fill=BG + (int(240 * ease((lt - 1.5) / .3)),)); img.alpha_composite(pn)
        fade_lines(img, 1255, ["Köpüğü espressonun kreması yapar:", "içindeki yağlar ve sert çalkalarken", "giren hava. Hazır kahvede",
                               "bu krema yok."], lt, 1.6, step=1.4, size=56)
    else:
        cta_kitaplar(img, lt, ai=True)
        g = mglass(.8, 1.0, t, .3, beans=3)
        for i in range(3):
            x = (lt * 200 + i * 420) % (RW + 300) - 150
            paste_c(img, g.rotate(10 * math.sin(t * 3 + i), expand=True, resample=Image.BICUBIC), x, 1820 + 14 * math.sin(t * 4 + i))
        return punch(img, lt)
    book_badges(img, t, SC, "kitaplar")
    return punch(img, lt)


if render(frame, N, FR, OUT, None, ONLY):
    A = Audio(TOTAL)
    A.put("kapak", .2, .4, .5); A.put("pop", 1.6, .3, .5)
    for a, _ in SC[1:]: A.put("vuus", a, .4, .5)
    for a, _ in SC[1:5]: A.put("pop", a + .25, .25, .4)
    for k in range(4): A.put("buz", SC[2][0] + .5 + k * .15, .2, .4)
    A.put("kapak", SC[2][0] + 1.2, .4, .5); A.put("calkalama", SC[2][0] + 1.4, 3.5, .6)
    A.put("dokme", SC[3][0] + .2, 1.4, .5)
    A.put("pop", SC[4][0] + .35, .3, .6); A.put("kadeh", SC[4][0] + 1.0, .4, .4)
    for i in range(4): A.put("pop", SC[4][0] + 1.6 + 1.4 * i, .2, .3)
    A.put("pop", SC[CT][0] + .3, .3, .5); A.put("pop", SC[CT][0] + 1.4, .3, .55)
    A.finish(f"{FR}/audio.wav", "muzik")
    encode(FR, f"{FR}/audio.wav", OUT)
    print("ok", OUT, N, "frames", round(TOTAL, 1), "s; durağan kare:", stillness(FR))
