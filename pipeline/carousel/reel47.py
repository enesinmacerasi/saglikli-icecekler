"""Reels 47 (KİTAP, 19 Aralık 18:30, e-kitaplar + %20, barmen notu): 'PIÑA COLADA'YA ÇOK BUZ KOYMA! SULANIR.'
Yapılış (ölçüsüz): ananası doğra, küpleri dondur; blender: donmuş ananas, rom, hindistan cevizi kreması; bardağa dök. Kaynak:
thedailymeal.com/2188300 ('DO NOT over-ice drinks in a blender', 'will dilute as it melts', donmuş ananas 'without the additional water'),
smittenkitchen.com/2020/03/pina-colada (buz 'waters down the flavor of the fruit'; sadece donmuş ananas), vinepair dos-donts (donmuş ananas
daha köpüklü doku). Elle hazırlık: ananas kesme/doğrama, buzluğa koyma, blender. Ses r47 (atempo 1.08). Render: REEL_DATE=2026-12-19."""
from reel_base import *
from bold import art_bottle
from kk3 import art_pineapple
from kk5 import art_hurricane, hurricane_profile, art_can
from reel_glass import ice
from reel_party import board, knife, freezer, _drops
OUT = sys.argv[1] if len(sys.argv) > 1 else "reel47.mp4"; ONLY = [float(a) for a in sys.argv[2:]]
BG = (58, 18, 84); DISC = (88, 34, 120); ACC = (255, 212, 60)
PINA = (252, 238, 176); YEL = (250, 206, 70); CLEAR = (240, 232, 210)
PINE = down(art_pineapple()); PINE = PINE.crop(PINE.getbbox())
HUR = down(art_hurricane()); HUR = HUR.crop(HUR.getbbox())
RUM = down(art_bottle((240, 230, 200), glass=(214, 224, 220), label="ROM", cap=(120, 70, 30), h=420))
CAN = down(art_bottle((255, 252, 244), glass=(236, 236, 232), label="H. CEVİZİ", label_col=(120, 200, 160), cap=(110, 70, 40), h=420)); FL = floaters(47, 15, .3, .6)


def cube(s=110, frost=0.0):
    """ananas küpü: üç yüz; frost -> buzlanmış"""
    m = lambda c: tuple(int(a + (b - a) * .45 * frost) for a, b in zip(c, (240, 248, 255)))
    L = Image.new("RGBA", (160, 160), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.polygon([(14, 50), (64, 20), (146, 34), (100, 66)], fill=m((255, 232, 130))); d.polygon([(14, 50), (100, 66), (100, 148), (20, 126)], fill=m((250, 206, 70))); d.polygon([(100, 66), (146, 34), (142, 112), (100, 148)], fill=m((222, 168, 40)))
    for k in range(3): d.line((30 + k * 24, 66 + k * 4, 34 + k * 22, 122 + k * 5), fill=m((236, 184, 50)), width=5)
    if frost > .3:
        rr = random.Random(2)
        for _ in range(int(26 * frost)): x, y = rr.uniform(24, 136), rr.uniform(40, 130); d.ellipse((x - 4, y - 4, x + 4, y + 4), fill=(255, 255, 255))
    return L.resize((s, s), Image.LANCZOS)


CUBE = cube(130); FCUBE = cube(130, 1.0)
SC = load_sc([(0, 2.8), (2.8, 5.6), (5.6, 10.3), (10.3, 14.5), (14.5, 17.2), (17.2, 24.1), (24.1, 34.4)])


def ring(w=120, h=300):
    """yandan ananas dilimi (kabuklu disk)"""
    L = Image.new("RGBA", (w + 60, h + 10), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.ellipse((0, 4, 60, h), fill=(196, 124, 34)); d.rectangle((30, 4, w, h), fill=(232, 168, 46)); d.ellipse((w - 30, 4, w + 30, h), fill=(196, 124, 34)); d.ellipse((w - 20, 16, w + 20, h - 12), fill=YEL); d.ellipse((w - 8, h / 2 - 34, w + 8, h / 2 + 34), fill=(255, 236, 150))
    for k in range(4): d.line((34, 40 + k * 66, w - 24, 20 + k * 66), fill=(186, 116, 30), width=5)
    return L


RING = ring()


def blender(level=0.0, n=0, t=0.0, spin=0.0, scale=1.0, lid=True, base=True):
    L = Image.new("RGBA", (560, 1000), (0, 0, 0, 0)); d = ImageDraw.Draw(L); x0, x1, top, bot = 110, 430, 120, 690
    ed = lambda y: 46 * (y - top) / (bot - top)
    d.polygon([(x0, top), (x0 + 46, bot), (x1 - 46, bot), (x1, top)], fill=(236, 244, 250, 70))
    for i in range(n):  # donmuş küpler
        x = 170 + (i % 3) * 78 + (12 if (i // 3) % 2 else 0); y = 600 - (i // 3) * 96 + 4 * math.sin(t * 6 + i); c = FCUBE.resize((118, 118)).rotate(i * 37, resample=Image.BICUBIC); L.alpha_composite(c, (int(x - 40), int(y - 40)))
    d = ImageDraw.Draw(L)
    if level > .01:
        y = bot - (bot - top - 60) * level; w = (30 * math.sin(t * 20)) * spin
        lay = Image.new("RGBA", L.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        pts = [(x0 + ed(y) + 6, y + w), ((x0 + x1) / 2, y - 40 * spin - w * .3), (x1 - ed(y) - 6, y - w)]
        ld.polygon(pts + [(x1 - 52, bot - 4), (x0 + 52, bot - 4)], fill=PINA + (255 if spin or n == 0 else 190,))
        if spin:
            for k in range(6):
                yy = y + 60 + k * 70
                if yy < bot - 20: ld.arc((x0 + 60, yy - 30, x1 - 60, yy + 30), (t * 900 + k * 60) % 360, (t * 900 + k * 60) % 360 + 150, fill=(255, 250, 220), width=10)
        L.alpha_composite(lay); d = ImageDraw.Draw(L)
    d.line([(x0, top), (x0 + 46, bot), (x1 - 46, bot), (x1, top), (x0, top)], fill=CREAM, width=10, joint="curve"); d.arc((x1 - 60, 220, x1 + 90, 520), -80, 100, fill=CREAM, width=24)
    d.line((x0 + 44, top + 50, x0 + 74, bot - 80), fill=(255, 255, 255, 150), width=10)
    if lid: d.rounded_rectangle((x0 - 14, 78, x1 + 14, 126), 16, fill=(214, 60, 70)); d.rounded_rectangle((220, 46, 320, 84), 12, fill=(214, 60, 70))
    if base:
        d.polygon([(150, 690), (390, 690), (440, 960), (100, 960)], fill=(214, 60, 70)); d.ellipse((232, 790, 308, 866), fill=CREAM); a = t * 3; d.line((270, 828, 270 + 30 * math.cos(a), 828 + 30 * math.sin(a)), fill=(70, 20, 30), width=9)
    return L.resize((int(560 * scale), int(1000 * scale)), Image.LANCZOS)


def hur(level, t, scale=1.0):
    """dolan hurricane bardağı"""
    L = Image.new("RGBA", (460, 860), (0, 0, 0, 0)); d = ImageDraw.Draw(L); cx, top, hg = 230, 60, 620
    P = [(i / 40, hurricane_profile(i / 40)) for i in range(41)]
    d.polygon([(cx - p, top + hg * q) for q, p in P] + [(cx + p, top + hg * q) for q, p in P][::-1], fill=(236, 244, 246, 60))
    Q = [(q, p) for q, p in P if q >= 1 - level]
    if len(Q) > 1: d.polygon([(cx - p + 12, top + hg * q) for q, p in Q] + [(cx + p - 12, top + hg * q) for q, p in Q][::-1], fill=PINA)
    for s in (-1, 1): d.line([(cx + s * p, top + hg * q) for q, p in P], fill=CREAM, width=10)
    d.ellipse((cx - P[0][1], top - 18, cx + P[0][1], top + 18), outline=CREAM, width=7); d.line((cx, top + hg, cx, 800), fill=CREAM, width=30); d.ellipse((cx - 150, 780, cx + 150, 830), fill=CREAM)
    return L.resize((int(460 * scale), int(860 * scale)), Image.LANCZOS)


def frame(fi):
    t = fi / FPS; sc, lt = scene_of(SC, t); img = backdrop(t, BG, DISC, FL, [CUBE]); bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        paste_c(img, rot(PINE.resize((int(PINE.width * .8), int(PINE.height * .8))), -10 + 4 * math.sin(t * 3)), PX - 300, 1080 - bob)
        paste_c(img, rot(HUR.resize((int(HUR.width * .88), int(HUR.height * .88))), 2 * math.sin(t * 2.5)), PX + 170, 1200 + bob); d = ImageDraw.Draw(img)
        for i in range(4):
            u = (t * .9 + i * .25) % 1; ice(d, PX + 60 + i * 110, 800 + 260 * u * u, 46 * (1 - u * .6), t * 5 + i, 235)
        title(img, "PIÑA COLADA'YA"); hook_box(img, 350, "ÇOK BUZ KOYMA!", t, size=170); slide(img, 590, "SULANIR.", B(150), ACC, t, .4, 1)
        book_badges(img, t, SC, "kitaplar"); return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. ANANASI DİLİMLE,", "KÜP KÜP DOĞRA.", ACC, -1, 180)
        paste_c(img, board(1.3), PX, 1310); T = 1.45
        if lt < T:  # yatık ananas, bıçak üç kez iner
            nc = min(3, int(lt / .45)); body = rot(PINE, 90).resize((820, 400)); cut = 820 - 130 * nc
            paste_c(img, body.crop((0, 0, cut, 400)), PX - 410 + cut / 2, 1150)
            for k in range(nc): paste_c(img, rot(RING, -6 * (k + 1)), PX + 410 - 130 * k - 40 + 24 * (nc - k), 1150 + 6 * math.sin(t * 8 + k))
            u = (lt % .45) / .45; paste_c(img, rot(knife(1.1), 90), PX - 410 + cut - 130 + 20, 900 + (170 * (u / .7) if u < .7 else 170 * (1 - (u - .7) / .3)))
            _drops(ImageDraw.Draw(img), PX + 100, 1100, u * .5, YEL + (255,), n=8, spread=300, seed=nc)
        else:
            for i in range(9):
                k = ease((lt - T - i * .05) / .25)
                if k > 0: paste_c(img, rot(cube(170), 8 * math.sin(t * 3 + i)), PX + ((i % 5) - 2 + (.5 if i > 4 else 0)) * 165 * k, (1190 if i < 5 else 1040) - 60 * math.sin(math.pi * k))
            u = min(1, (lt - T) / .5); paste_c(img, rot(knife(1.1), 90), PX - 200 + 400 * u, 800 + 60 * abs(math.sin(lt * 18)))
    elif sc == 2:
        steps(img, lt, "2. BARMEN NOTU:", "KÜPLERİ DONDUR.", ACC, 1, 180)
        paste_c(img, freezer(t, 1.5), PX, 1160); fr = ease((lt - 1.5) / 1.6)
        for i in range(8):
            k = ease((lt - .2 - i * .13) / .4)
            if k > 0: paste_c(img, rot(cube(190, fr), 6 * math.sin(t * 3 + i) * (1 - fr * .6)), PX + ((i % 4) - 1.5) * 190, (1290 if i < 4 else 1080) - 700 * (1 - k), shadow=k > .95)
        d = ImageDraw.Draw(img); rr = random.Random(4)
        for i in range(26):  # buğu
            y = 820 + (rr.uniform(0, 680) + t * 90) % 680; x = PX - 400 + rr.uniform(0, 800); r = rr.uniform(3, 8); d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255))
        pop(img, 1735, "BUZUN İŞİNİ ANANAS YAPACAK", B(84), INK, lt, 2.6, box=CREAM)
    elif sc == 3:
        steps(img, lt, "3. DONMUŞ ANANAS, ROM,", "HİNDİSTAN CEVİZİ KREMASI.", ACC, -1, 150)
        n = min(9, int(lt / .13)); a, b = ease((lt - 1.7) / .8), ease((lt - 3.0) / .8)
        paste_c(img, blender(.14 * a + .2 * b, n, t, 0, 1.0, lid=False), PX - 20, 1200 + bob * .3)
        if n < 9:
            u = (lt % .13) / .13; paste_c(img, rot(FCUBE, lt * 400), PX - 20 + 60 * math.sin(n * 2), 560 + 400 * u * u, shadow=False)
        bottle_pour(img, RUM, (PX + 30, 740), lt - 1.3, t_in=0, t_tilt=.2, t_back=1.05, t_out=1.25, stream=((PX - 20, 1000), CLEAR))
        bottle_pour(img, CAN, (PX + 30, 740), lt - 2.6, t_in=0, t_tilt=.2, t_back=1.2, t_out=1.4, stream=((PX - 20, 1000), (255, 252, 244)), width=30)
    elif sc == 4:
        steps(img, lt, "4. PÜRÜZSÜZ ÇEK,", "BARDAĞA DÖK.", ACC, 1, 190)
        if lt < 1.35: paste_c(img, blender(.7, 0, t, 1.0, 1.0), PX - 20 + 9 * math.sin(lt * 70), 1200 + 5 * math.sin(lt * 90))
        else:
            u = ease((lt - 1.5) / 1.0); paste_c(img, hur(.95 * u, t, .95), PX - 120, 1330)
            if lt < 2.6: ImageDraw.Draw(img).line([(PX + 20, 830), (PX - 90, 900), (PX - 120, 1200)], fill=PINA, width=30, joint="curve")
            paste_c(img, rot(blender(.6 * (1 - u), 0, t, 0, .8, lid=False, base=False), 100), PX + 300, 800)
    elif sc == 5:
        slide(img, 170, "NEDEN?", B(160), CREAM, lt, 0, -1); pop(img, 425, "ANANAS SULANDIRMAZ!", B(124), ACC, lt, .35, rot=-2, pulse=.02); d = ImageDraw.Draw(img)
        for k in range(3): ice(d, PX - 310 + k * 80, 860 - (k % 2) * 110 + bob, 72 - 14 * ease(lt / 5), .3 + k + .1 * math.sin(t * 2))
        d.ellipse((PX - 400, 960, PX - 60, 1040), fill=(150, 200, 236))
        for k in range(3): yy = 900 + ((t * 160 + k * 50) % 110); d.ellipse((PX - 300 + k * 70, yy, PX - 286 + k * 70, yy + 20), fill=(190, 226, 250))
        for k in range(3): paste_c(img, rot(cube(170, .7), 8 * math.sin(t * 2 + k)), PX + 130 + k * 110, 910 - (k % 2) * 120 - bob)
        if lt > .8: xmark(d, PX - 230, 850, 110 * ease((lt - .8) / .25))
        if lt > 1.1: check(d, PX + 240, 850, 110)
        label(img, PX - 230, 1100, "BOL BUZ"); label(img, PX + 240, 1100, "DONMUŞ ANANAS"); panel(img, lt, 1225, 1650, BG)
        fade_lines(img, 1270, ["Buz eridikçe içkiye su katar,", "ananasın tadı kaybolur.", "Donmuş ananas eridikçe", "yine ananas tadı verir."], lt, 1.6, step=1.3, size=60, gap=84)
    else:
        cta_kitaplar(img, lt, ai=True); parade(img, lt, t, HUR.resize((int(HUR.width * .26), int(HUR.height * .26)))); return punch(img, lt)
    book_badges(img, t, SC, "kitaplar"); return punch(img, lt)


go(frame, SC, "reel47_frames", OUT, ONLY, [("buz", 0, .2, .5, .6)] + [("kadeh", 1, .3 + k * .45, .25, .4) for k in range(3)] + [("buz", 2, .4 + k * .26, .2, .5) for k in range(4)] + [("buz", 3, .1 + k * .26, .2, .5) for k in range(4)]
   + [("dokme", 3, 1.7, .8, .5), ("dokme", 3, 3.0, .9, .5), ("calkalama", 4, .05, 1.25, .5), ("dokme", 4, 1.5, 1.0, .6), ("kadeh", 5, 1.0, .4, .4)])
