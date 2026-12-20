"""Reels 29 (KİTAP, 14 Aralık 21:00, Kalabalığa Kokteyl): Moscow Mule – 'MOSCOW MULE RUS DEĞİL! LOS ANGELES'TA DOĞDU.'
Bilgi: vinepair.com/articles/moscow-mule-history ('wasn't actually Russian'; 'a fairly modern joint marketing effort';
'L.A. restaurant Cock'n Bull'); thedailymeal.com why-moscow-mules-served-copper-mugs ('this distinctively American drink';
Sunset Strip'teki Cock 'n Bull; soğutma yaygınlaşınca bakır bardak 'no longer as necessary'); tastingtable.com how-the-moscow-
mule-may-have-gotten-its-special-mug (Los Angeles'taki Cock'n Bull; bakır bardak hikâyesi tartışmalı -> videoda söylenmedi);
copper.org ('three seemingly hopeless endeavors': satılmayan votka, zencefilli gazoz, bakır bardak).
Yapılış (ölçüsüz): buz, votka, taze lime, zencefilli gazoz (yoksa zencefil şurubu + soda); partide votka+lime sürahide,
gazoz bardağa en son. Bakır bardak mule.mug'dan. Kapanış cta_yilbasi; ses r29 (tek parça, atempo 1.04)."""
import sys, os, json
from reelfx import *
from bold import art_bottle, art_wheel
from reel_cta import cta_yilbasi
from reel_glass import glass, ice, jug
import mule

OUT = sys.argv[1] if len(sys.argv) > 1 else "reel_mule.mp4"
ONLY = [float(a) for a in sys.argv[2:]]
FR = "reel29_frames"
BG = (40, 24, 18); ACC = (255, 196, 120); RED = (214, 34, 44); GREEN = (150, 196, 70)
GB = (236, 206, 140); VOD = (236, 240, 244)
VODB = down(art_bottle((236, 240, 244), glass=(206, 220, 230), label="VOTKA", cap=(180, 40, 40), h=420))
GAZ = down(art_bottle((230, 196, 120), glass=(220, 190, 130), label="ZENCEFİL", cap=(60, 120, 60), h=420, round_=True))
LW = down(art_wheel((70, 110, 35), (150, 196, 70), (205, 228, 140), r=90, seg=10, seed=3))
LIMEBIG = down(art_wheel((70, 110, 35), (150, 196, 70), (205, 228, 140), r=300, seg=10, seed=8))

MUG = Image.new("RGBA", (720, 720), (0, 0, 0, 0))
mule.mug(MUG, 330, 250, 1.3)

rs = random.Random(29)
BUB = [(rs.uniform(0, RW), rs.uniform(0, RH), rs.uniform(5, 14), rs.randint(90, 190), rs.uniform(100, 210)) for _ in range(120)]


def background(t):
    img = Image.new("RGBA", (RW, RH), BG + (255,))
    ob = LIMEBIG.rotate(t * 10, resample=Image.BICUBIC)
    img.alpha_composite(ob, (int(RW - ob.width * .38), int(1780 - ob.height / 2)))
    d = ImageDraw.Draw(img)
    for (x, y, r, a, sp) in BUB:
        yy = (y - t * sp) % RH; xx = x + 18 * math.sin(t * 1.5 + y)
        d.ellipse((xx - r, yy - r, xx + r, yy + r), outline=(255, 210, 150, a), width=3)
    return img


SC = [(0, 4.8), (4.8, 7.05), (7.05, 9.22), (9.22, 13.15), (13.15, 15.91), (15.91, 25.52), (25.52, 34.34)]
CT = 6
if os.environ.get("REEL_SC"):
    SC = [tuple(x) for x in json.load(open(os.environ["REEL_SC"]))]
TOTAL = SC[-1][1]; N = int(TOTAL * FPS)
PX = RW / 2; GX, GY = PX - 30, 1130
RIM = (GX + 30, 760)


def steps(img, lt, l1, l2, s=1, big=150):
    slide(img, 180, l1, B(120), CREAM, lt, 0, s)
    slide(img, 310, l2, B(big), ACC, lt, .2, -s)


def check(d, cx, cy, r):
    d.line((cx - r, cy, cx - r * .3, cy + r * .6), fill=GREEN, width=26); d.line((cx - r * .3, cy + r * .6, cx + r, cy - r * .7), fill=GREEN, width=26)


def tg(level, col, n, t, scale=1.3, bubbles=False, wedge=None):
    return glass(level, col, n, t, tall=True, scale=scale, bubbles=bubbles, wedge=wedge)


def frame(fi):
    t = fi / FPS
    sc, lt = scene_of(SC, t)
    img = background(t)
    bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        m = MUG.resize((int(720 * 1.25), int(720 * 1.25)), Image.LANCZOS)
        paste_c(img, m.rotate(3 * math.sin(t * 2.5), expand=True, resample=Image.BICUBIC), PX - 30, 1330 + bob, shadow=False)
        d = ImageDraw.Draw(img)
        f = fit("MOSCOW MULE", B(190)); d.text((RW / 2 - d.textlength("MOSCOW MULE", font=f) / 2, 150), "MOSCOW MULE", font=f, fill=CREAM)
        hook_box(img, 380, "RUS DEĞİL!", t, size=200)
        slide(img, 660, "LOS ANGELES'TA DOĞDU.", B(120), ACC, t, .3, 1)
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. BARDAĞI AĞZINA", "KADAR BUZLA DOLDUR.", -1, 140)
        n = min(6, int(lt / .25))
        paste_c(img, tg(0, GB, n, t), GX, GY + bob * .5)
        d = ImageDraw.Draw(img)
        if n < 6:
            y = 560 + 420 * ((lt % .25) / .25) ** 2
            ice(d, GX + 60 * math.sin(n * 2), y, 46, lt * 6)
        pop(img, 1640, "BOL BUZ", B(76), INK, lt, .9, box=CREAM)
    elif sc == 2:
        steps(img, lt, "2. VOTKAYI DÖK,", "TAZE LIME SIK.", 1, 160)
        paste_c(img, tg(.3 * ease((lt - .2) / .8), VOD, 6, t), GX, GY + bob * .5)
        if lt < 1.3:
            bottle_pour(img, VODB, RIM, lt, t_in=.0, t_tilt=.2, t_back=.9, t_out=1.2, stream=((GX + 10, GY - 160), VOD))
        else:
            sq = .8 + .2 * math.sin(lt * 14)
            lw = LW.resize((int(200 * sq), 200)).crop((0, 0, int(200 * sq), 110)).rotate(180, expand=True)
            paste_c(img, lw, GX + 20, GY - 420)
            d = ImageDraw.Draw(img)
            for i in range(3):
                y = GY - 340 + ((lt * 500 + i * 90) % 260)
                d.ellipse((GX + 10 + 18 * i - 9, y - 12, GX + 10 + 18 * i + 9, y + 12), fill=(190, 230, 120))
    elif sc == 3:
        steps(img, lt, "3. ÜSTÜNE", "ZENCEFİLLİ GAZOZ", -1, 150)
        u = ease((lt - .4) / 1.6)
        paste_c(img, tg(.3 + .55 * u, GB, 6, t, bubbles=u > .2, wedge=LW if lt > 2.6 else None), GX, GY + bob * .5)
        bottle_pour(img, GAZ, RIM, lt, t_in=.0, t_tilt=.3, t_back=2.0, t_out=2.4, ang_max=110, stream=((GX + 110, GY - 160), GB))
        pop(img, 1600, "YOKSA: ZENCEFİL ŞURUBU + SODA", B(66), INK, lt, 1.4, box=CREAM)
    elif sc == 4:
        steps(img, lt, "BAKIR BARDAK", "ŞART DEĞİL!", 1, 190)
        m = MUG.resize((540, 540), Image.LANCZOS)
        paste_c(img, m.rotate(3 * math.sin(t * 3), expand=True, resample=Image.BICUBIC), PX - 230, 1020 + bob, shadow=False)
        paste_c(img, tg(.85, GB, 6, t, scale=.8, bubbles=True, wedge=LW), PX + 250, 960 - bob)
        d = ImageDraw.Draw(img)
        if lt > .6: check(d, PX - 230, 1340, 70 * ease((lt - .6) / .25) + 1)
        if lt > .9: check(d, PX + 250, 1340, 70 * ease((lt - .9) / .25) + 1)
        pop(img, 1600, "UZUN BARDAK DA OLUR", B(80), INK, lt, 1.1, box=CREAM)
    elif sc == 5:
        if lt < 4.6:
            slide(img, 170, "AMERİKAN İCADI", B(150), CREAM, lt, 0, -1)
            pop(img, 380, "SATILMAYAN VOTKA + GAZOZ", B(96), ACC, lt, .3, rot=-2, pulse=.02)
            m = MUG.resize((560, 560), Image.LANCZOS)
            paste_c(img, m.rotate(4 * math.sin(t * 3), expand=True, resample=Image.BICUBIC), PX, 900 + bob, shadow=False)
            if lt > .8:
                pn = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); ImageDraw.Draw(pn).rounded_rectangle((30, 1260, RW - 30, 1600), 30, fill=BG + (int(240 * ease((lt - .8) / .3)),)); img.alpha_composite(pn)
            fade_lines(img, 1295, ["Kırklı yıllarda bir votka satıcısıyla", "Los Angeles'taki barın sahibi,", "satamadıkları votkayla gazozu buluşturdu."], lt, .9, step=1.1, size=48, gap=86)
        else:
            u = lt - 4.6
            slide(img, 170, "PARTİDE", B(170), CREAM, u, 0, 1)
            pop(img, 380, "SÜRAHİDE HAZIRLA", B(120), ACC, u, .25, pulse=.02)
            paste_c(img, jug(.8, VOD, 3, t, 1.25, frost=.6).rotate(3 * math.sin(t * 3), expand=True, resample=Image.BICUBIC), PX - 200, 980 + bob)
            for i in range(3):
                if u > .5 + .25 * i:
                    k = ease((u - .5 - .25 * i) / .3)
                    paste_c(img, tg(.85, GB, 4, t + i, scale=.5, bubbles=True), 640 + i * 150, 1110 + (1 - k) * 300 - 10 * math.sin(t * 4 + i))
            if u > 1.0:
                pn = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); ImageDraw.Draw(pn).rounded_rectangle((30, 1380, RW - 30, 1640), 30, fill=BG + (int(240 * ease((u - 1.0) / .3)),)); img.alpha_composite(pn)
            fade_lines(img, 1410, ["Sürahiye: votka ve taze lime.", "Gazozu her bardağa en son ekle."], u, 1.1, step=1.4, size=54, gap=92)
    else:
        cta_yilbasi(img, lt, ai=False)
        g = tg(.85, GB, 3, t, scale=.34)
        for i in range(3):
            x = (lt * 200 + i * 420) % (RW + 300) - 150
            paste_c(img, g.rotate(10 * math.sin(t * 3 + i), expand=True, resample=Image.BICUBIC), x, 1790 + 14 * math.sin(t * 4 + i))
    return punch(img, lt)


if render(frame, N, FR, OUT, None, ONLY):
    A = Audio(TOTAL)
    A.put("kadeh", .1, .4, .4); A.put("pop", .35, .3, .5); A.put("pop", .9, .3, .5)
    for a, _ in SC[1:]: A.put("vuus", a, .4, .5)
    for a, _ in SC[1:6]: A.put("pop", a + .25, .25, .4)
    for k in range(6): A.put("buz", SC[1][0] + .1 + k * .25, .2, .45)
    A.put("dokme", SC[2][0] + .2, .8, .7); A.put("dokme", SC[3][0] + .4, 1.8, .6)
    A.put("pop", SC[5][0] + .3, .3, .6); A.put("vuus", SC[5][0] + 4.6, .4, .5); A.put("pop", SC[5][0] + 4.9, .3, .5)
    A.put("pop", SC[CT][0] + .3, .3, .5); A.put("pop", SC[CT][0] + 1.4, .3, .55)
    A.finish(f"{FR}/audio.wav", "muzik_yilbasi")
    encode(FR, f"{FR}/audio.wav", OUT)
    print("ok", OUT, N, "frames", round(TOTAL, 1), "s; durağan kare:", stillness(FR))
