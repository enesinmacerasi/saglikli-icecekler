"""Reels 43 (KİTAP, 18 Aralık 15:30, e-kitaplar + %20, geri sayım): 'VOTKA VİŞNEYİ LİMONSUZ YAPMA! ŞURUP GİBİ OLUR.'
Yapılış (ölçüsüz): limonu kes, bardağa sık; ağzına kadar buz; votka; soğuk vişne suyu. Kaynak: migros.com.tr Dimes / Cappy / Tropicana
vişne nektarı içindekiler (eklenmiş şeker, meyve en az %35); chowhound.com/1697843/balance-sweet-drinks-lemon-juice; mixthatdrink.com/
how-to-balance-sweet-and-sour-in-cocktails. Elle hazırlık: limon kesme, limon sıkma, buz atma. Ses r43. Render: REEL_DATE=2026-12-18."""
import sys, os, json
from reelfx import *
from bold import art_bottle, art_wheel
from reel_cta import cta_kitaplar, book_badges
from reel_glass import glass, ice
from reel_bar import xmark, check
from reel_party import cut_scene, squeeze_scene, LEMON

OUT = sys.argv[1] if len(sys.argv) > 1 else "reel43.mp4"
ONLY = [float(a) for a in sys.argv[2:]]
FR = "reel43_frames"
BG = (58, 10, 24); ACC = (255, 214, 90); RED = (214, 34, 44)
VIS = (168, 18, 44); CLEAR = (226, 236, 240)

VODKA = down(art_bottle((232, 242, 246), glass=(196, 222, 232), label="VOTKA", cap=(170, 50, 50), h=420))
JUICE = down(art_bottle(VIS, glass=(150, 30, 50), label="VİŞNE SUYU", cap=(60, 130, 60), h=440))
WHEEL = down(art_wheel(*LEMON, r=90, seg=10, seed=4))


def cherries(r=46):
    """sapları birleşik iki vişne + yaprak"""
    L = Image.new("RGBA", (r * 5, r * 5), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    a, b, top = (r * 1.4, r * 3.6), (r * 3.5, r * 3.8), (r * 2.8, r * .6)
    for p in (a, b): d.line((p[0], p[1] - r * .8, top[0], top[1]), fill=(110, 150, 60), width=max(3, r // 8))
    d.polygon([top, (top[0] + r * 1.2, top[1] - r * .3), (top[0] + r * 1.9, top[1] + r * .4), (top[0] + r, top[1] + r * .6)], fill=(90, 150, 60))
    for x, y in (a, b):
        d.ellipse((x - r, y - r, x + r, y + r), fill=(200, 24, 50)); d.ellipse((x - r * .55, y - r * .6, x - r * .15, y - r * .15), fill=(250, 170, 180))
    return L


CH = cherries(46); BIGC = cherries(210)
rs = random.Random(43)
SL = [(rs.uniform(0, RW), rs.uniform(0, RH), rs.uniform(.35, .75), rs.uniform(90, 180), rs.uniform(0, 6.28)) for _ in range(15)]


def background(t):
    img = Image.new("RGBA", (RW, RH), BG + (255,))
    d = ImageDraw.Draw(img); r = 640 + 24 * math.sin(t * 2)
    d.ellipse((PX - r, 1130 - r, PX + r, 1130 + r), fill=(84, 16, 34))
    for (x, y, s, sp, a) in SL:
        w = CH.resize((int(CH.width * s), int(CH.height * s))).rotate(math.degrees(a) * .2 + 24 * math.sin(t * 1.4 + a), resample=Image.BICUBIC)
        yy_ = (y + t * sp) % (RH + 160) - 80
        if yy_ < 470: continue
        if yy_ < 640: w.putalpha(w.split()[3].point(lambda v, k=(yy_ - 470) / 170: int(v * k)))
        img.alpha_composite(w, (int(x + 30 * math.sin(t + a)) % RW, int(yy_)))
    return img


def tall(level=0.0, n_ice=0, t=0.0, scale=1.2, wheel=False, col=VIS):
    return glass(level, col, n_ice, t, wedge=WHEEL if wheel else None, scale=scale, tall=True)


SC = [(0.0, 3.53), (3.53, 5.95), (5.95, 8.11), (8.11, 10.45), (10.45, 14.25), (14.25, 23.41), (23.41, 34.47)]
CT = 6
if os.environ.get("REEL_SC"):
    SC = [tuple(x) for x in json.load(open(os.environ["REEL_SC"]))]
TOTAL = SC[-1][1]; N = int(TOTAL * FPS)
PX = RW / 2


def steps(img, lt, l1, l2, s=1, big=150):
    slide(img, 180, l1, B(116), CREAM, lt, 0, s)
    slide(img, 310, l2, B(big), ACC, lt, .2, -s)


def title(img, t, y=140, size=190):
    d = ImageDraw.Draw(img); f = fit(t, B(size)); d.text((RW / 2 - d.textlength(t, font=f) / 2, y), t, font=f, fill=CREAM)


def panel(img, lt, y0, y1, d0=1.5):
    if lt > d0:
        pn = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); ImageDraw.Draw(pn).rounded_rectangle((30, y0, RW - 30, y1), 30, fill=BG + (int(240 * ease((lt - d0) / .3)),)); img.alpha_composite(pn)


def parade(img, lt, t, g):
    for i in range(3):
        x = (lt * 200 + i * 420) % (RW + 300) - 150
        paste_c(img, g.rotate(10 * math.sin(t * 3 + i), expand=True, resample=Image.BICUBIC), x, 1810 + 14 * math.sin(t * 4 + i))


def frame(fi):
    t = fi / FPS
    sc, lt = scene_of(SC, t)
    img = background(t)
    bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        paste_c(img, JUICE.rotate(7 * math.sin(t * 3), expand=True, resample=Image.BICUBIC), PX - 270, 1130 + bob)
        paste_c(img, tall(.85, 5, t, 1.15, t > 1.2).rotate(2 * math.sin(t * 2.5), expand=True, resample=Image.BICUBIC), PX + 190, 1080 - bob)
        title(img, "VOTKA VİŞNEYİ")
        hook_box(img, 350, "LİMONSUZ YAPMA!", t, size=150)
        slide(img, 590, "ŞURUP GİBİ OLUR.", B(130), ACC, t, .4, 1)
        book_badges(img, t, SC, "kitaplar")
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. TAZE LİMONU", "İKİYE KES.", -1, 200)
        cut_scene(img, lt, PX, 1150, LEMON, paste_c, t_cut=.55)
    elif sc == 2:
        steps(img, lt, "2. SUYUNU", "BARDAĞA SIK.", 1, 190)
        paste_c(img, tall(.1 * ease(lt / 1.6), 0, t, 1.0, col=(250, 236, 150)), PX, 1400)
        squeeze_scene(img, lt, PX, 740, LEMON, paste_c, target_y=1640)
    elif sc == 3:
        steps(img, lt, "3. AĞZINA KADAR", "BUZ DOLDUR.", -1, 200)
        n = min(6, int(max(0, lt - .2) / .24))
        paste_c(img, tall(.1, n, t, 1.25, col=(250, 236, 150)), PX, 1230 + bob * .4)
        if n < 6 and lt > .2:
            u = ((lt - .2) % .24) / .24
            ice(ImageDraw.Draw(img), PX + 40 * math.sin(n * 2), 600 + (960 - n * 70 - 400) * u ** 2 + 60 * u, 56, lt * 7)
    elif sc == 4:
        steps(img, lt, "4. ÖNCE VOTKA, SONRA", "SOĞUK VİŞNE SUYU.", 1, 170)
        v = .2 * ease((lt - .3) / .9); j = ease((lt - 1.7) / 1.4)
        c = tuple(int(a + (b - a) * min(1, j * 2.2)) for a, b in zip((240, 236, 200), VIS))
        paste_c(img, tall(.1 + v + .55 * j, 6, t, 1.25, lt > 3.1, c), PX, 1230 + bob * .4)
        bottle_pour(img, VODKA, (PX + 20, 800), lt, t_in=0, t_tilt=.2, t_back=1.1, t_out=1.3, stream=((PX, 960), CLEAR))
        bottle_pour(img, JUICE, (PX + 20, 800), lt - 1.4, t_in=0, t_tilt=.2, t_back=1.6, t_out=1.85, stream=((PX, 960), VIS))
    elif sc == 5:
        slide(img, 170, "NEDEN?", B(160), CREAM, lt, 0, -1)
        pop(img, 425, "EKŞİ, TATLIYI DENGELER!", B(116), ACC, lt, .35, rot=-2, pulse=.02)
        paste_c(img, tall(.85, 4, t, .85), PX - 230, 830 + bob); paste_c(img, tall(.85, 4, t + 1, .85, True), PX + 230, 830 - bob)
        d = ImageDraw.Draw(img)
        if lt > .8: xmark(d, PX - 230, 850, 120 * ease((lt - .8) / .25))
        if lt > 1.1: check(d, PX + 230, 850, 110)
        for x, lab in ((PX - 230, "LİMONSUZ"), (PX + 230, "LİMONLU")):
            f = B(70); d.text((x - d.textlength(lab, font=f) / 2, 1130), lab, font=f, fill=CREAM)
        panel(img, lt, 1225, 1650)
        fade_lines(img, 1270, ["Paketteki vişne nektarında", "eklenmiş şeker var, votka onu kesmez.", "Limonun ekşisi tatlıyı dengeler,", "içki ferahlar."], lt, 1.6, step=1.5, size=56, gap=84)
    else:
        cta_kitaplar(img, lt, ai=False)
        parade(img, lt, t, tall(.85, 4, t, .34, True))
        return punch(img, lt)
    book_badges(img, t, SC, "kitaplar")
    return punch(img, lt)


if render(frame, N, FR, OUT, None, ONLY):
    A = Audio(TOTAL)
    for a, _ in SC[1:]: A.put("vuus", a, .4, .5)
    for a, _ in SC[1:6]: A.put("pop", a + .25, .25, .4)
    A.put("kapak", .2, .4, .5); A.put("kadeh", 1.2, .4, .4)
    A.put("kadeh", SC[1][0] + .6, .3, .4); A.put("dokme", SC[2][0] + .4, 1.2, .4)
    for k in range(6): A.put("buz", SC[3][0] + .4 + k * .24, .25, .5)
    A.put("dokme", SC[4][0] + .4, .7, .5); A.put("dokme", SC[4][0] + 1.8, 1.2, .6)
    A.put("kadeh", SC[5][0] + 1.0, .4, .4)
    for i in range(3): A.put("pop", SC[5][0] + 1.6 + 1.6 * i, .2, .3)
    A.put("pop", SC[CT][0] + .3, .3, .5); A.put("pop", SC[CT][0] + 1.4, .3, .55)
    A.finish(f"{FR}/audio.wav", "muzik")
    encode(FR, f"{FR}/audio.wav", OUT)
    print("ok", OUT, N, "frames", round(TOTAL, 1), "s; durağan kare:", stillness(FR))
