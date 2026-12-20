"""Reels 28 (KİTAP, 14 Aralık 18:30, %20 + yapay zeka/barmen notu): Mojito – 'MOJITODA NANEYİ EZME! ACILAŞIR.'
Barmen notu: naneyi ezme, sadece hafifçe bastır ve çevir; parçalanan yaprak klorofil salar, acı ve ot gibi tat verir.
Kaynak: masterclass.com Ryan Chetiyawardana ('smashed too hard, chlorophyll is released ... bitter aftertaste');
chowhound.com dont-muddle-mint-mojito-myth (klorofil 'very bitter and grass-like'; yaprağı lapa etmeden bastır);
tastingtable.com why-avoid-muddling-mojitos ('gently press down and twist slightly'); vinepair.com mojito (yaprakları
kırmadan hafifçe bastır). Ölçü yok. Kapanış cta_kitaplar(ai=True); ses r28 (tek parça, atempo 1.08)."""
import sys, os, json
from reelfx import *
from bold import art_bottle, art_wheel
from reel_cta import cta_kitaplar
from reel_glass import glass, ice, spoon_layer
from mj_art import draw_leaf, MINT, MINT_L, MINT_D

OUT = sys.argv[1] if len(sys.argv) > 1 else "reel_mojito.mp4"
ONLY = [float(a) for a in sys.argv[2:]]
FR = "reel28_frames"
BG = (18, 40, 30); ACC = (190, 236, 150); RED = (214, 34, 44); GREEN = (150, 196, 70)
MJ = (214, 236, 196); RUM = (236, 228, 206); DARK = (60, 82, 40)
RUMB = down(art_bottle((240, 232, 214), glass=(220, 216, 200), label="ROM", cap=(160, 40, 40), h=420))
SODA = down(art_bottle((226, 236, 240), glass=(190, 214, 226), label="SODA", cap=(60, 120, 180), h=420, round_=True))
LW = down(art_wheel((70, 110, 35), (150, 196, 70), (205, 228, 140), r=90, seg=10, seed=3))
SC_S = 1.3

rs = random.Random(28)
LEAVES = [(rs.uniform(0, RW), rs.uniform(0, RH), rs.uniform(60, 110), rs.uniform(0, 6.28), rs.uniform(110, 200), rs.uniform(-1.5, 1.5)) for _ in range(34)]


def background(t):
    img = Image.new("RGBA", (RW, RH), BG + (255,))
    lay = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for (x, y, L, a, sp, w) in LEAVES:  # süzülen nane yaprakları
        yy = (y + t * sp) % (RH + 200) - 100; xx = x + 40 * math.sin(t * .8 + y)
        draw_leaf(d, xx, yy, L, L * .22, a + t * w, col=(70, 140, 80, 170), vein=(110, 170, 110, 170))
    img.alpha_composite(lay)
    return img


def muddler(ang=0):
    L = Image.new("RGBA", (70, 560), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((18, 0, 52, 500), 16, fill=(196, 150, 96)); d.rounded_rectangle((10, 470, 60, 556), 14, fill=(170, 124, 74))
    d.line((26, 20, 26, 460), fill=(220, 180, 130), width=5)
    return L.rotate(ang, expand=True, resample=Image.BICUBIC)


def mglass(level=0.0, col=MJ, t=0.0, leaves=0, torn=False, crushed=0, bubbles=False, lime=False, scale=SC_S, wedge=None):
    """uzun bardak + dipte nane yaprakları (torn: parçalanmış koyu kırıntı) + kırık buz"""
    g = glass(level, col, 0, t, tall=True, scale=scale, bubbles=bubbles, wedge=wedge)
    d = ImageDraw.Draw(g); k = scale / 1.3
    cx, by = 299 * k, 800 * k
    rr = random.Random(5)
    if torn:
        for i in range(40):
            x = cx + rr.uniform(-130, 130) * k; y = by - rr.uniform(0, 120) * k; r = rr.uniform(6, 14) * k
            d.polygon([(x - r, y), (x, y - r * .7), (x + r, y + r * .3), (x - r * .2, y + r)], fill=DARK)
    else:
        for i in range(leaves):
            x = cx + (-100 + 50 * i) * k; y = by - (20 + 30 * (i % 2)) * k + 3 * math.sin(t * 4 + i)
            draw_leaf(d, x, y, 120 * k, 26 * k, -.4 + .35 * i + .1 * math.sin(t * 2 + i))
    if lime:
        for i in range(2):
            x = cx + (-60 + 120 * i) * k; y = by - 60 * k
            d.pieslice((x - 50 * k, y - 50 * k, x + 50 * k, y + 50 * k), 180, 360, fill=(150, 196, 70)); d.pieslice((x - 40 * k, y - 40 * k, x + 40 * k, y + 40 * k), 180, 360, fill=(205, 228, 140))
    for i in range(crushed):
        x = cx + rr.uniform(-120, 120) * k; y = by - 140 * k - (i / max(1, crushed)) * 420 * k + 3 * math.sin(t * 5 + i)
        ice(d, x, y, rr.uniform(18, 28) * k, rr.uniform(0, 3), 200)
    return g


SC = [(0, 4.68), (4.68, 7.98), (7.98, 12.12), (12.12, 14.83), (14.83, 18.27), (18.27, 27.33), (27.33, 34.79)]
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


def check(d, cx, cy, r):
    d.line((cx - r, cy, cx - r * .3, cy + r * .6), fill=GREEN, width=26); d.line((cx - r * .3, cy + r * .6, cx + r, cy - r * .7), fill=GREEN, width=26)


def frame(fi):
    t = fi / FPS
    sc, lt = scene_of(SC, t)
    img = background(t)
    bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        g = mglass(.85, MJ, t, torn=True, crushed=14, bubbles=True, scale=1.35)
        paste_c(img, g.rotate(2 * math.sin(t * 2.5), expand=True, resample=Image.BICUBIC), PX, 1280 + bob)
        hit = abs(math.sin(t * 7))  # hızlı hızlı ezen tokmak
        paste_c(img, muddler(4 * math.sin(t * 7)), PX + 20, 1060 - 120 * hit, shadow=False)
        d = ImageDraw.Draw(img)
        f = fit("MOJITODA", B(200)); d.text((RW / 2 - d.textlength("MOJITODA", font=f) / 2, 150), "MOJITODA", font=f, fill=CREAM)
        hook_box(img, 380, "NANEYİ EZME!", t, size=180)
        slide(img, 650, "ACILAŞIR.", B(150), ACC, t, .3, 1)
        if t > 1.4: xmark(ImageDraw.Draw(img), PX, 1250, 200 * ease((t - 1.4) / .25))
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. NANE, ŞEKER VE", "TAZE LIME", -1, 170)
        n = min(4, int(lt / .4))
        paste_c(img, mglass(0, t=t, leaves=n, lime=lt > 1.9), GX, GY + bob * .5)
        d = ImageDraw.Draw(img)
        if n < 4:
            y = 560 + 420 * ((lt % .4) / .4) ** 2
            draw_leaf(d, GX + 60 * math.sin(n * 2), y, 140, 30, lt * 5)
        if 1.6 < lt < 2.4:  # şeker taneleri
            rr = random.Random(int(lt * 30))
            for _ in range(30):
                x = GX + rr.uniform(-60, 60); y = 600 + (lt - 1.6) * 600 + rr.uniform(0, 200); d.rectangle((x - 4, y - 4, x + 4, y + 4), fill=(255, 255, 250))
        pop(img, 1640, "HEPSİ BARDAĞA", B(76), INK, lt, 1.0, box=CREAM)
    elif sc == 2:
        steps(img, lt, "2. NANEYİ EZME,", "HAFİFÇE BASTIR.", 1, 160)
        paste_c(img, mglass(0, t=t, leaves=4, lime=True), GX, GY + bob * .5)
        press = .5 + .5 * math.sin(lt * 4)
        paste_c(img, muddler(14 * math.sin(lt * 4)), GX + 10, GY - 360 + 50 * press, shadow=False)
        pop(img, 1640, "BASTIR VE ÇEVİR, PARÇALAMA", B(68), INK, lt, .9, box=CREAM)
    elif sc == 3:
        steps(img, lt, "3. ROMU DÖK,", "KIRIK BUZLA DOLDUR.", -1, 140)
        u = ease((lt - .3) / .8); n = int(14 * ease((lt - 1.2) / 1.2))
        paste_c(img, mglass(.3 * u, RUM, t, leaves=4, lime=True, crushed=n), GX, GY + bob * .5)
        bottle_pour(img, RUMB, RIM, lt, t_in=.0, t_tilt=.25, t_back=1.0, t_out=1.3, stream=((GX + 10, GY - 160), RUM))
        if lt > 1.2:
            d = ImageDraw.Draw(img)
            for k in range(5):
                y = 560 + ((lt * 900 + k * 120) % 420); ice(d, GX + 70 * math.sin(k * 1.7), y, 24, lt * 5 + k)
    elif sc == 4:
        steps(img, lt, "4. ÜSTÜNE SODA,", "BİR KEZ KARIŞTIR.", 1, 150)
        u = ease((lt - .4) / 1.4)
        paste_c(img, mglass(.3 + .55 * u, MJ, t, leaves=4, lime=True, crushed=14, bubbles=u > .2, wedge=LW if lt > 2.4 else None), GX, GY + bob * .5)
        if lt < 2.0:
            bottle_pour(img, SODA, RIM, lt, t_in=.0, t_tilt=.3, t_back=1.6, t_out=1.95, ang_max=105, stream=((GX + 110, GY - 160), (226, 236, 240)))
        else:
            paste_c(img, spoon_layer(4 * math.sin(t * 3)), GX + 60, GY - 180 - 200 * ease((lt - 2.0) / .8), shadow=False)
        pop(img, 1640, "ALTTAN YUKARI", B(76), INK, lt, 1.0, box=CREAM)
    elif sc == 5:
        slide(img, 170, "NEDEN?", B(160), CREAM, lt, 0, -1)
        pop(img, 400, "EZİLEN NANE ACI YAPAR!", B(110), ACC, lt, .35, rot=-2, pulse=.02)
        gl = mglass(.85, MJ, t, torn=True, crushed=10, scale=.8)
        gr = mglass(.85, MJ, t, leaves=4, crushed=10, bubbles=True, scale=.8)
        paste_c(img, gl, PX - 230, 870 + bob); paste_c(img, gr, PX + 230, 870 - bob)
        d = ImageDraw.Draw(img)
        if lt > .8: xmark(d, PX - 230, 870, 120 * ease((lt - .8) / .25))
        if lt > 1.1: check(d, PX + 230, 870, 110)
        if lt > 1.5:
            pn = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); ImageDraw.Draw(pn).rounded_rectangle((30, 1220, RW - 30, 1660), 30, fill=BG + (int(240 * ease((lt - 1.5) / .3)),)); img.alpha_composite(pn)
        fade_lines(img, 1255, ["Yaprak parçalanınca klorofil çıkar:", "acı, ot gibi bir tat verir.", "Hafifçe bastırınca sadece",
                               "mis gibi nane yağı çıkar."], lt, 1.6, step=1.6, size=54)
    else:
        cta_kitaplar(img, lt, ai=True)
        g = mglass(.85, MJ, t, leaves=3, crushed=6, scale=.34)
        for i in range(3):
            x = (lt * 200 + i * 420) % (RW + 300) - 150
            paste_c(img, g.rotate(10 * math.sin(t * 3 + i), expand=True, resample=Image.BICUBIC), x, 1840 + 14 * math.sin(t * 4 + i))
    return punch(img, lt)


if render(frame, N, FR, OUT, None, ONLY):
    A = Audio(TOTAL)
    A.put("kadeh", .1, .4, .4); A.put("pop", .35, .3, .5); A.put("pop", .6, .3, .5)
    for a, _ in SC[1:]: A.put("vuus", a, .4, .5)
    for a, _ in SC[1:6]: A.put("pop", a + .25, .25, .4)
    A.put("dokme", SC[3][0] + .3, .8, .7)
    for k in range(6): A.put("buz", SC[3][0] + 1.3 + k * .2, .2, .45)
    A.put("dokme", SC[4][0] + .4, 1.4, .6)
    A.put("pop", SC[5][0] + .35, .3, .6)
    for i in range(4): A.put("pop", SC[5][0] + 1.6 + 1.6 * i, .2, .3)
    A.put("pop", SC[CT][0] + .3, .3, .5); A.put("pop", SC[CT][0] + 1.4, .3, .55)
    A.finish(f"{FR}/audio.wav", "muzik")
    encode(FR, f"{FR}/audio.wav", OUT)
    print("ok", OUT, N, "frames", round(TOTAL, 1), "s; durağan kare:", stillness(FR))
