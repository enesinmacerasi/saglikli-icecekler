"""Reels 46 (KİTAP, 19 Aralık 15:30, e-kitaplar + %20): 'VOTKA LİMONATAYA TOZ ŞEKER ATMA! DİBE ÇÖKER.'
Yapılış (ölçüsüz): limonu kes, sık; şekeri sıcak suda erit (şurup), soğut; buz, votka, şurup, soda. Kaynak: tastingtable.com/1220307
('Cold drinks are far less likely to dissolve sugar'; 'may fall to the bottom'), tastingtable.com/1274277 ('sink to the bottom of the pitcher';
'dissolves much better in hot water'). Elle hazırlık: limon kesme, sıkma, şeker eritme. Ses r46 (atempo 1.12). Render: REEL_DATE=2026-12-19."""
from reel_base import *
from bold import art_bottle, art_wheel
from reel_glass import glass, ice, spoon_layer
from reel_party import cut_scene, squeeze_scene, LEMON
OUT = sys.argv[1] if len(sys.argv) > 1 else "reel46.mp4"; ONLY = [float(a) for a in sys.argv[2:]]
BG = (14, 34, 84); DISC = (26, 58, 124); ACC = (255, 222, 70)
LEM = (250, 238, 150); CLEAR = (226, 236, 240)
VODKA = down(art_bottle((232, 242, 246), glass=(196, 222, 232), label="VOTKA", cap=(170, 50, 50), h=420))
SODA = down(art_bottle((214, 236, 246), glass=(150, 200, 214), label="SODA", cap=(40, 110, 170), h=440))
WHEEL = down(art_wheel(*LEMON, r=90, seg=10, seed=4)); FL = floaters(46)
SC = load_sc([(0, 3.2), (3.2, 5.3), (5.3, 7.2), (7.2, 12.6), (12.6, 17), (17, 24.6), (24.6, 34.5)])


def tall(level=0.0, n=0, t=0.0, scale=1.2, wheel=False, sugar=0.0, bub=False, col=LEM):
    L = glass(level, col, n, t, wedge=WHEEL if wheel else None, scale=1.0, bubbles=bub, tall=True)
    if sugar > .01:  # dibe çökmüş toz şeker
        d = ImageDraw.Draw(L); h = 120 * sugar
        d.polygon([(112, 644), (118, 644 - h * .5), (170, 644 - h * .85), (236, 644 - h), (300, 644 - h * .8), (342, 644 - h * .45), (348, 644)], fill=(255, 255, 255))
        rr = random.Random(5)
        for _ in range(70): x = rr.uniform(124, 336); y = 640 - rr.uniform(0, h * .7); d.rectangle((x, y, x + 5, y + 5), fill=(206, 212, 226))
    return L.resize((int(L.width * scale), int(L.height * scale)), Image.LANCZOS)


def grains(img, cx, y0, y1, t, n=40, w=60):
    d = ImageDraw.Draw(img); rr = random.Random(9)
    for i in range(n):
        p = (t * 1.5 + rr.random()) % 1; x = cx + rr.uniform(-w, w) * (.4 + .6 * p); y = y0 + (y1 - y0) * p * p
        d.rectangle((x - 4, y - 4, x + 4, y + 4), fill=(255, 255, 255))


def spoon_sugar(t):
    L = Image.new("RGBA", (520, 150), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.line((190, 92, 510, 40), fill=(206, 212, 220), width=20); d.ellipse((10, 50, 210, 130), fill=(206, 212, 220)); d.ellipse((24, 24, 196, 100), fill=(255, 255, 255))
    return L


def frame(fi):
    t = fi / FPS; sc, lt = scene_of(SC, t); img = backdrop(t, BG, DISC, FL, [WHEEL]); bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        paste_c(img, rot(tall(.82, 4, t, 1.0, True, min(1, .6 + t * .2)), 2 * math.sin(t * 2.5)), PX + 60, 1110 + bob)
        paste_c(img, rot(spoon_sugar(t), 20 + 6 * math.sin(t * 5)), PX + 250, 850); grains(img, PX + 90, 890, 1370, t, 46, 80)
        title(img, "VOTKA LİMONATAYA"); hook_box(img, 350, "TOZ ŞEKER ATMA!", t, size=160); slide(img, 590, "DİBE ÇÖKER.", B(140), ACC, t, .4, 1)
        book_badges(img, t, SC, "kitaplar"); return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. TAZE LİMONU", "İKİYE KES.", ACC, -1, 200); cut_scene(img, lt, PX, 1150, LEMON, paste_c, t_cut=.5)
    elif sc == 2:
        steps(img, lt, "2. SUYUNU", "BARDAĞA SIK.", ACC, 1, 190)
        paste_c(img, tall(.1 * ease(lt / 1.5), 0, t, 1.0), PX, 1400); squeeze_scene(img, lt, PX, 740, LEMON, paste_c, target_y=1640)
    elif sc == 3:
        steps(img, lt, "3. ŞEKERİ SICAK SUDA", "KARIŞTIRIP ERİT.", ACC, -1, 180)
        k = ease((lt - 1.2) / 2.4); sug = min(1, lt / 1.0) * (1 - k)
        G = glass(.62, tuple(int(a + (b - a) * k) for a, b in zip((214, 232, 244), (250, 238, 206))), 0, t, scale=1.0); d = ImageDraw.Draw(G)
        if sug > .02:
            h = 80 * sug; d.polygon([(92, 502), (150, 502 - h * .8), (230, 502 - h), (310, 502 - h * .8), (368, 502)], fill=(255, 255, 255))
        rr = random.Random(3)
        for i in range(int(50 * (1 - k))):  # dönen, azalan taneler
            a = lt * 7 + i; R = rr.uniform(30, 130); d.rectangle((230 + R * math.cos(a), 330 + (i * 37) % 150, 238 + R * math.cos(a), 338 + (i * 37) % 150), fill=(255, 255, 255))
        G = G.resize((int(G.width * 1.6), int(G.height * 1.6)), Image.LANCZOS)
        if lt > 1.2: paste_c(img, rot(spoon_layer(0).resize((130, 800)), 12 * math.sin(lt * 8)), PX + 70 * math.sin(lt * 8), 1090, shadow=False)
        paste_c(img, G, PX, 1240, shadow=False)
        if lt < 1.3: paste_c(img, rot(spoon_sugar(t), 24), PX + 160, 760 - 400 * ease((lt - 1.0) / .3)); grains(img, PX, 800, 1380, lt, 46, 70)
        for j in range(3):  # buhar
            ph = (t * .8 + j * .33) % 1; S_ = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(S_).line([(PX - 120 + j * 120 + 22 * math.sin(ph * 8 + q * .6 + j), 880 - ph * 190 - q * 16) for q in range(9)], fill=(255, 255, 255, int(170 * (1 - ph))), width=13, joint="curve"); img.alpha_composite(S_)
        pop(img, 1745, "ŞURUBUN HAZIR, SOĞUMAYA BIRAK", B(76), INK, lt, 3.4, box=CREAM)
    elif sc == 4:
        steps(img, lt, "4. BUZ, VOTKA, ŞURUP,", "ÜSTÜNE SODA.", ACC, 1, 185)
        n = min(6, int(max(0, lt) / .15)); v = .2 * ease((lt - 1.1) / .7) + .12 * ease((lt - 2.0) / .5); j = ease((lt - 2.9) / 1.0)
        paste_c(img, tall(.1 + v + .42 * j, n, t, 1.25, lt > 3.5, 0, lt > 3.0), PX, 1230 + bob * .4)
        if n < 6:
            u = (lt % .15) / .15; ice(ImageDraw.Draw(img), PX + 40 * math.sin(n * 2), 620 + 500 * u * u, 56, lt * 7)
        bottle_pour(img, VODKA, (PX + 20, 800), lt - .8, t_in=0, t_tilt=.15, t_back=.95, t_out=1.1, stream=((PX, 960), CLEAR))
        if 1.9 < lt < 2.75:
            g = rot(glass(.4, (250, 238, 206), 0, t, scale=.7), 100); paste_c(img, g, PX + 190, 800); ImageDraw.Draw(img).line([(PX + 50, 800), (PX, 1180)], fill=(250, 238, 206), width=16)
        bottle_pour(img, SODA, (PX + 20, 800), lt - 2.6, t_in=0, t_tilt=.15, t_back=1.3, t_out=1.5, stream=((PX, 960), CLEAR))
    elif sc == 5:
        slide(img, 170, "NEDEN?", B(160), CREAM, lt, 0, -1); pop(img, 425, "HER YUDUM AYNI OLSUN!", B(116), ACC, lt, .35, rot=-2, pulse=.02)
        paste_c(img, tall(.82, 3, t, .85, False, 1), PX - 230, 830 + bob); paste_c(img, tall(.82, 4, t + 1, .85, True, 0, True), PX + 230, 830 - bob)
        d = ImageDraw.Draw(img)
        if lt > .8: xmark(d, PX - 230, 830, 110 * ease((lt - .8) / .25))
        if lt > 1.1: check(d, PX + 230, 850, 110)
        label(img, PX - 230, 1130, "TOZ ŞEKER"); label(img, PX + 230, 1130, "ŞURUP"); panel(img, lt, 1225, 1650, BG)
        fade_lines(img, 1270, ["Toz şeker soğuk içkide zor erir:", "ilk yudum ekşi, son yudum şeker.", "Şurup soğukta da karışır,", "her yuduma eşit dağılır."], lt, 1.6, step=1.4, size=58, gap=84)
    else:
        cta_kitaplar(img, lt, ai=False); parade(img, lt, t, tall(.82, 4, t, .34, True)); return punch(img, lt)
    book_badges(img, t, SC, "kitaplar"); return punch(img, lt)


go(frame, SC, "reel46_frames", OUT, ONLY, [("buz", 0, .2, .4, .5), ("kadeh", 1, .55, .3, .4), ("dokme", 2, .4, 1.2, .4), ("kadeh", 3, 1.4, .4, .4), ("kadeh", 3, 2.4, .4, .4), ("kadeh", 3, 3.2, .4, .35)]
   + [("buz", 4, .1 + k * .15, .2, .5) for k in range(6)] + [("dokme", 4, 1.0, .7, .5), ("dokme", 4, 2.0, .6, .4), ("kopuk_dokme", 4, 2.9, 1.1, .6), ("kadeh", 5, 1.0, .4, .4)])
