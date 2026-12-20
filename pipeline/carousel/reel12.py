"""Reels 12 (TARİF): Cosmopolitan – 'COSMOPOLITAN, SEX AND THE CITY'DEN DAHA ESKİ!' Sürekli hareketli (reelfx). 1080x1920, 30 fps.
Bilgi: içki 1980'lerde vardı (Cheryl Cook, Miami, 1985-86 iddiası; Toby Cecchini, Odeon NY, 1988-89); dizi 1998'de başladı ve içkiyi ünlü yaptı
(Wikipedia 'Cosmopolitan (cocktail)', Punch 2019). Tarif IBA: 40 limonlu votka, 15 Cointreau, 15 lime, 30 cranberry; çalkala, süz."""
import sys
from reelfx import *
from bold import art_bottle, art_wheel
from reel_cta import cta_tarif

OUT = sys.argv[1] if len(sys.argv) > 1 else "reel_cosmo.mp4"
ONLY = [float(a) for a in sys.argv[2:]]
FR = "reel12_frames"
BG = (58, 18, 40); ACC = (255, 150, 186); RED = (214, 34, 44)
COSMO = (232, 70, 110); COSMO_L = (250, 130, 160); CRAN = (176, 20, 50); LIMEJ = (214, 232, 150)
LIM_R, LIM, LIM_L = (70, 110, 35), (150, 196, 70), (205, 228, 140)

VODKA = down(art_bottle((236, 240, 236), glass=(210, 226, 230), label="VOTKA", cap=(200, 170, 60), h=560))
TRIPLE = down(art_bottle((246, 170, 60), glass=(230, 190, 120), label="PORTAKAL L.", cap=(200, 60, 40), h=520, round_=True))
CRANB = down(art_bottle(CRAN, glass=(230, 120, 140), label="CRANBERRY", cap=(60, 120, 60), h=540))
LIMEW = down(art_wheel(LIM_R, LIM, LIM_L, r=70, seg=8, seed=4))
LIMEBIG = down(art_wheel(LIM_R, LIM, LIM_L, r=520, seg=10, seed=6))


def ice(d, cx, cy, r, a):
    pts = [(cx + r * math.cos(a + i * math.pi / 2), cy + r * math.sin(a + i * math.pi / 2)) for i in range(4)]
    d.polygon(pts, fill=(226, 240, 248)); d.line(pts + [pts[0]], fill=(255, 255, 255), width=5)


def jar(level=0.0, col=COSMO, n_ice=0, lid=False, t=0.0, scale=1.5):
    """cam kavanoz (shaker yerine): seviye 0..1, buz sayısı, kapak"""
    L = Image.new("RGBA", (300, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    x0, x1, top, bot = 40, 260, 70, 400
    d.rounded_rectangle((x0, top, x1, bot), 40, fill=(236, 244, 246, 70))
    if level > .01:
        lt = bot - 12 - (bot - top - 40) * level
        d.rounded_rectangle((x0 + 10, lt, x1 - 10, bot - 10), 30, fill=col)
    rr = random.Random(3)
    spots = [(100, 330), (190, 320), (140, 250), (210, 240), (95, 180), (180, 160)]
    for i in range(n_ice):
        cx, cy = spots[i]
        ice(d, cx, cy + 4 * math.sin(t * 6 + i), 38, rr.uniform(-.5, .5))
    d.rounded_rectangle((x0, top, x1, bot), 40, outline=CREAM, width=9)
    d.rectangle((x0 + 20, top - 30, x1 - 20, top + 4), fill=(236, 244, 246, 90), outline=CREAM, width=7)
    d.line((x0 + 26, top + 40, x0 + 30, bot - 60), fill=(255, 255, 255, 150), width=10)
    if lid:
        d.rounded_rectangle((x0 + 10, top - 50, x1 - 10, top - 6), 12, fill=(200, 60, 70))
        d.line((x0 + 30, top - 36, x1 - 30, top - 36), fill=(240, 120, 120), width=6)
    return L.resize((int(L.width * scale), int(L.height * scale)), Image.LANCZOS)


def mglass(level=1.0, t=0.0, garnish=True, scale=2.0):
    """martini (kokteyl) kadehi, pembe Cosmopolitan"""
    L = Image.new("RGBA", (460, 460), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    cx, top, tip = 230, 60, 250
    if level > .01:
        h = (tip - top) * level; y = tip - h; hw = 200 * level
        d.polygon([(cx - hw, y + 4 * math.sin(t * 7)), (cx + hw, y - 4 * math.sin(t * 7)), (cx, tip)], fill=COSMO)
        d.line([(cx - hw + 8, y + 4 * math.sin(t * 7)), (cx + hw - 8, y - 4 * math.sin(t * 7))], fill=COSMO_L, width=10)
    d.line([(cx - 200, top), (cx, tip), (cx + 200, top)], fill=CREAM, width=9)
    d.line((cx - 200, top, cx + 200, top), fill=CREAM, width=6)
    d.rectangle((cx - 7, tip, cx + 7, 420), fill=CREAM)
    d.ellipse((cx - 100, 410, cx + 100, 440), fill=CREAM)
    d.line((cx - 140, top + 30, cx - 70, top + 110), fill=(255, 255, 255, 160), width=10)
    if garnish:
        w = LIMEW.resize((110, 110))
        L.alpha_composite(w.crop((0, 0, 110, 60)).rotate(-25, expand=True), (cx + 140, top - 40))
    return L.resize((int(L.width * scale), int(L.height * scale)), Image.LANCZOS)


rs = random.Random(5)
SPARK = [(rs.uniform(0, RW), rs.uniform(0, RH), rs.uniform(3, 8), rs.randint(60, 170), rs.uniform(40, 120)) for _ in range(110)]


def background(t):
    img = Image.new("RGBA", (RW, RH), BG + (255,)); d = ImageDraw.Draw(img)
    ob = LIMEBIG.rotate(-t * 8, resample=Image.BICUBIC)
    img.alpha_composite(ob, (int(RW - ob.width * .38), int(1760 - ob.height / 2)))
    d = ImageDraw.Draw(img)
    for (x, y, r, a, sp) in SPARK:  # yağan kar / ışıltı
        yy = (y + t * sp) % RH; xx = x + 20 * math.sin(t + y)
        d.ellipse((xx - r, yy - r, xx + r, yy + r), fill=(255, 255, 255, a))
    return img


SC = [(0, 2.2), (2.2, 3.9), (3.9, 5.7), (5.7, 7.5), (7.5, 9.1), (9.1, 10.9), (10.9, 12.5), (12.5, 14.3), (14.3, 17.6), (17.6, 21.0)]
CT = 9
TOTAL = SC[-1][1]; N = int(TOTAL * FPS)
PX = RW / 2; GX, GY = PX - 40, 1190
RIM = (GX + 20, 905)
LV = dict(v=.25, t=.36, l=.47, c=.72)


def steps(img, lt, l1, l2, s=1, big=150):
    slide(img, 180, l1, B(120), CREAM, lt, 0, s)
    slide(img, 310, l2, B(big), ACC, lt, .2, -s)


def frame(fi):
    t = fi / FPS
    img = background(t)
    sc, lt = scene_of(SC, t)
    bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        g = mglass(1, t, scale=2.1 * (1 + .02 * math.sin(t * 4)))
        paste_c(img, g.rotate(2 * math.sin(t * 2.5), expand=True, resample=Image.BICUBIC), PX, 1250 + bob)
        d = ImageDraw.Draw(img)
        f = fit("COSMOPOLITAN", B(190)); d.text((RW / 2 - d.textlength("COSMOPOLITAN", font=f) / 2, 150), "COSMOPOLITAN", font=f, fill=CREAM)
        slide(img, 370, "SEX AND THE CITY'DEN", B(110), ACC, t, .15, 1)
        hook_box(img, 520, "DAHA ESKİ!", t, size=200)
        return img
    if sc == 1:
        steps(img, lt, "1. KAVANOZU", "BUZLA DOLDUR.", -1)
        n = min(6, int(lt / .18))
        paste_c(img, jar(0, n_ice=n, t=t), GX, GY + bob * .5)
        d = ImageDraw.Draw(img)
        if n < 6:  # düşen buz, zıplar
            y = 620 + 480 * ((lt % .18) / .18) ** 2
            ice(d, GX + 60 * math.sin(n * 2), y, 40, lt * 6)
    elif sc == 2:
        steps(img, lt, "2. ÜSTÜNE", "1 SHOT VOTKA.", 1, 170)
        paste_c(img, jar(LV["v"] * ease((lt - .6) / 1.0), (236, 240, 236), 6, t=t), GX, GY + bob * .5)
        bottle_pour(img, VODKA, RIM, lt, t_in=.0, t_tilt=.3, t_back=1.5, t_out=1.75, stream=((GX + 10, GY - 120), (236, 240, 236)))
        pop(img, 1580, "LİMONLU VOTKA OLURSA DAHA İYİ", B(64), INK, lt, .7, box=CREAM)
    elif sc == 3:
        steps(img, lt, "3. 1 YEMEK KAŞIĞI", "PORTAKAL LİKÖRÜ.", -1)
        paste_c(img, jar(LV["v"] + (LV["t"] - LV["v"]) * ease((lt - .6) / 1.0), (240, 220, 180), 6, t=t), GX, GY + bob * .5)
        bottle_pour(img, TRIPLE, RIM, lt, t_in=.0, t_tilt=.3, t_back=1.5, t_out=1.75, stream=((GX + 10, GY - 120), (246, 170, 60)))
        pop(img, 1580, "COINTREAU YA DA TRIPLE SEC", B(64), INK, lt, .7, box=CREAM)
    elif sc == 4:
        steps(img, lt, "4. 1 YEMEK KAŞIĞI", "LIME SUYU.", 1, 170)
        paste_c(img, jar(LV["t"] + (LV["l"] - LV["t"]) * ease((lt - .5) / .9), (230, 226, 170), 6, t=t), GX, GY + bob * .5)
        k = ease(lt / .35); sq = .5 + .5 * abs(math.sin(lt * 7)) if lt > .4 else 1
        lw_, lh_ = 220, int(120 * sq)
        lm = Image.new("RGBA", (lw_, 130), (0, 0, 0, 0)); ld = ImageDraw.Draw(lm)
        ld.chord((0, 130 - 2 * lh_, lw_, 130), 0, 180, fill=LIM_R); ld.chord((12, 130 - 2 * lh_ + 12, lw_ - 12, 118), 0, 180, fill=LIM)
        paste_c(img, lm, GX + 30 + (1 - k) * 800, 760)
        d = ImageDraw.Draw(img)
        if lt > .4:
            rr = random.Random(int(t * 30))
            for _ in range(6):
                x = GX + 30 + rr.uniform(-60, 60); y = 840 + ((t * 600 + rr.uniform(0, 200)) % 200); r = rr.uniform(6, 11)
                d.ellipse((x - r, y - r, x + r, y + r), fill=LIM_L)
        pop(img, 1580, "LIME YOKSA LİMON", B(64), INK, lt, .7, box=CREAM)
    elif sc == 5:
        steps(img, lt, "5. 2 YEMEK KAŞIĞI", "CRANBERRY SUYU.", -1)
        paste_c(img, jar(LV["l"] + (LV["c"] - LV["l"]) * ease((lt - .6) / 1.0), COSMO, 6, t=t), GX, GY + bob * .5)
        bottle_pour(img, CRANB, RIM, lt, t_in=.0, t_tilt=.3, t_back=1.5, t_out=1.75, stream=((GX + 10, GY - 120), CRAN))
        pop(img, 1580, "TURNA YEMİŞİ SUYU", B(64), INK, lt, .7, box=CREAM)
    elif sc == 6:
        steps(img, lt, "6. KAPAĞI KAPAT,", "SIKICA ÇALKALA.", 1)
        a = 18 * math.sin(lt * 26); dy = 40 * math.sin(lt * 26)
        paste_c(img, jar(LV["c"], COSMO, 6, lid=True, t=t * 3).rotate(a, expand=True, resample=Image.BICUBIC), GX, GY + dy)
        d = ImageDraw.Draw(img)
        for j in range(3):  # hareket çizgileri
            x = GX - 300 - j * 30; d.line((x, GY - 120 + j * 120, x - 60, GY - 100 + j * 120 + 20 * math.sin(t * 20)), fill=ACC, width=12)
            x = GX + 300 + j * 30; d.line((x, GY - 120 + j * 120, x + 60, GY - 100 + j * 120 + 20 * math.sin(t * 20)), fill=ACC, width=12)
        pop(img, 1580, "10-15 SANİYE", B(80), INK, lt, .5, box=CREAM)
    elif sc == 7:
        steps(img, lt, "7. BUZSUZ, SÜZEREK", "KADEHE DÖK.", -1, 170)
        u = ease((lt - .5) / 1.1)
        paste_c(img, mglass(u, t, garnish=lt > 1.4, scale=1.7), PX, 1350 + bob * .5)
        tilt = 120 if .3 < lt < 1.6 else 120 * ease(lt / .3) if lt <= .3 else 120 * (1 - ease((lt - 1.6) / .2))
        j = jar(LV["c"] * (1 - .8 * u), COSMO, 6, t=t, scale=1.3).rotate(tilt, expand=True, resample=Image.BICUBIC)
        paste_c(img, j, PX + 270, 830)
        d = ImageDraw.Draw(img)
        if .4 < lt < 1.6:
            d.line([(PX + 150, 880), (PX + 70 + 6 * math.sin(lt * 30), 960), (PX, 1150)], fill=COSMO, width=20, joint="curve")
    elif sc == 8:
        slide(img, 170, "PEKİ DİZİDEN Mİ ÇIKTI?", B(120), CREAM, lt, 0, -1)
        pop(img, 400, "HAYIR, 80'LERDEN!", B(160), ACC, lt, .35, rot=-2, pulse=.02)
        g = mglass(1, t, scale=1.3).rotate(4 * math.sin(t * 2), expand=True, resample=Image.BICUBIC)
        paste_c(img, g, PX, 860 + bob)
        pop(img, 1250, "DİZİ İCAT ETMEDİ, ÜNLÜ YAPTI", B(70), INK, lt, .9, box=ACC)
        if lt > 1.3:
            pn = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); ImageDraw.Draw(pn).rounded_rectangle((30, 1345, RW - 30, 1590), 30, fill=BG + (int(235 * ease((lt - 1.3) / .3)),)); img.alpha_composite(pn)
        fade_lines(img, 1365, ["İlk kim yaptı tartışmalı; bugünkü tarif", "80'lerin sonunda New York barlarında yayıldı.", "Sex and the City ise 1998'de başladı."], lt, 1.4)
    else:
        cta_tarif(img, lt)
        g = mglass(1, t, scale=.42)
        for i in range(3):
            x = (lt * 220 + i * 420) % (RW + 300) - 150
            paste_c(img, g.rotate(10 * math.sin(t * 3 + i), expand=True, resample=Image.BICUBIC), x, 1790 + 14 * math.sin(t * 4 + i))
    return punch(img, lt)


if render(frame, N, FR, OUT, None, ONLY):
    A = Audio(TOTAL)
    A.put("kadeh", .1, .4, .4); A.put("pop", .35, .3, .5); A.put("pop", .9, .3, .5)
    for a, _ in SC[1:]: A.put("vuus", a, .4, .5)
    for a, _ in SC[1:8]: A.put("pop", a + .25, .25, .4)
    for k in range(6): A.put("buz", SC[1][0] + .15 + k * .18, .25, .5)
    A.put("dokme", SC[2][0] + .5, 1.0, .7); A.put("pop", SC[2][0] + .7, .25, .4)
    A.put("dokme", SC[3][0] + .5, 1.0, .7); A.put("pop", SC[3][0] + .7, .25, .4)
    for k in range(3): A.put("plop", SC[4][0] + .45 + k * .4, .25, .4)
    A.put("dokme", SC[5][0] + .5, 1.0, .8); A.put("pop", SC[5][0] + .7, .25, .4)
    A.put("calkalama", SC[6][0] + .1, 1.5, .9)
    A.put("dokme", SC[7][0] + .4, 1.2, .8)
    A.put("pop", SC[8][0] + .35, .3, .6); A.put("pop", SC[8][0] + .9, .3, .5)
    for i in range(3): A.put("pop", SC[8][0] + 1.4 + .5 * i, .2, .3)
    A.put("pop", SC[CT][0] + 1.6, .3, .55)
    A.finish(f"{FR}/audio.wav", "muzik_kis")
    encode(FR, f"{FR}/audio.wav", OUT)
    print("ok", OUT, N, "frames", round(TOTAL, 1), "s; durağan kare:", stillness(FR))
