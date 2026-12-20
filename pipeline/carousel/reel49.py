"""Reels 49 (20 Aralık 15:30, e-kitaplar %20): 'VOTKA ELMAYA BİRAZ TARÇIN EKLE! AROMALAR ORTAYA ÇIKSIN.' (v2, Enes'in düzeltmesi)
Kaynak: saveur.com Szarlotka ('Szarlotka is Polish for apple pie'), electricbluefood.com/szarlotka-apple-juice-vodka-cocktail (tarçın;
Polonya'da otlu votka żubrówka ile), girlmeetsfood.com/szarlotka-cocktail (üstüne tarçın, kenarda elma dilimi). Ölçü YOK. Ses r49b (atempo 1.07)."""
from reel_base import *
from bold import art_bottle
from reel_glass import glass, ice, spoon_layer
from reel_pot import cinnamon
from reel_party import cut_scene, board
OUT = sys.argv[1] if len(sys.argv) > 1 else "reel49.mp4"; ONLY = [float(a) for a in sys.argv[2:]]
BG = (96, 26, 30); DISC = (134, 42, 40); ACC = (255, 208, 96)
JUICE = (236, 178, 70); CLEAR = (226, 236, 240); CIN = (150, 84, 40)
APPLE = ((200, 40, 44), (250, 238, 200), (255, 248, 224))
VODKA = down(art_bottle((232, 242, 246), glass=(196, 222, 232), label="VOTKA", cap=(170, 50, 50), h=420))
ELMA = down(art_bottle(JUICE, glass=(240, 214, 150), label="ELMA SUYU", cap=(70, 140, 60), h=440))


def apple(s=1.0):
    L = Image.new("RGBA", (260, 280), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.ellipse((14, 60, 150, 250), fill=APPLE[0]); d.ellipse((110, 60, 246, 250), fill=APPLE[0]); d.ellipse((50, 90, 210, 268), fill=APPLE[0])
    d.line((130, 84, 144, 20), fill=(96, 58, 34), width=11); d.ellipse((146, 18, 220, 56), fill=(96, 160, 60)); d.arc((34, 84, 130, 220), 160, 240, fill=(255, 170, 160), width=12)
    return L.resize((int(260 * s), int(280 * s)), Image.LANCZOS)


def slice_(s=1.0):
    """ince elma dilimi: kırmızı kabuk, krem iç, çekirdek yuvası"""
    L = Image.new("RGBA", (240, 250), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for o, c in ((0, APPLE[0]), (11, APPLE[1])):
        d.ellipse((10 + o, 14 + o, 134 - o * .2, 200 - o), fill=c); d.ellipse((106 + o * .2, 14 + o, 230 - o, 200 - o), fill=c); d.ellipse((40 + o, 50 + o, 200 - o, 236 - o), fill=c)
    for k in (-1, 1): d.ellipse((120 + k * 24 - 12, 92, 120 + k * 24 + 12, 138), fill=(228, 204, 140)); d.ellipse((120 + k * 24 - 6, 102, 120 + k * 24 + 6, 128), fill=(96, 54, 28))
    return L.resize((int(240 * s), int(250 * s)), Image.LANCZOS)


AP, SL = apple(), slice_()
STK = Image.new("RGBA", (220, 120), (0, 0, 0, 0)); cinnamon(ImageDraw.Draw(STK), 110, 60, 170, .25)
FL = floaters(49, 14, .4, .7)
SC = load_sc([(0, 3.1), (3.1, 6.47), (6.47, 10.67), (10.67, 13.84), (13.84, 16.1), (16.1, 25.92), (25.92, 34.3)])


def tall(level=0.0, n=0, t=0.0, scale=1.2, sl=False, cin=0.0, col=JUICE):
    G = glass(level, col, n, t, scale=1.0, tall=True); L = Image.new("RGBA", (560, 800), (0, 0, 0, 0))
    if sl:
        pass
    L.alpha_composite(G, (40, 100))
    for k in range(int(sl)):  # dilimler bardağın içinde yüzer
        L.alpha_composite(rot(SL.resize((118, 123)), (-18, 24, -40)[k] + 5 * math.sin(t * 2 + k)), ((146, 268, 196)[k], int((318, 336, 452)[k] + 5 * math.sin(t * 3 + k))))
    d = ImageDraw.Draw(L)
    if cin > 0 and level > .3:
        y = 100 + 640 - (700 - 30 - 110 - 50) * level; rr = random.Random(4)
        for _ in range(int(130 * cin)):
            x = rr.uniform(146, 394); yy = y + abs(rr.gauss(0, 13)) - 6; r = rr.uniform(2.5, 5.5); d.ellipse((x - r, yy - r, x + r, yy + r), fill=CIN)
    return L.resize((int(560 * scale), int(800 * scale)), Image.LANCZOS)


def sprinkle(img, cx, y0, y1, t, n=70, w=110):
    d = ImageDraw.Draw(img); rr = random.Random(9)
    for i in range(n):
        p = (t * 1.1 + rr.random()) % 1; x = cx + rr.uniform(-w, w) * (.45 + .55 * p) + 8 * math.sin(t * 5 + i); y = y0 + (y1 - y0) * p; r = rr.uniform(3, 6)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(196, 120, 62))


def shaker_(t):
    """tarçınlık (ters, sallanır)"""
    L = Image.new("RGBA", (220, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((40, 10, 180, 220), 24, fill=(246, 234, 214)); d.rectangle((40, 90, 180, 170), fill=CIN)
    f = fit("TARÇIN", B(50), 126); tx = Image.new("RGBA", (140, 60), (0, 0, 0, 0)); ImageDraw.Draw(tx).text((70 - f.getlength("TARÇIN") / 2, 4), "TARÇIN", font=f, fill=CREAM); L.alpha_composite(tx, (40, 100))
    d.rounded_rectangle((32, 210, 188, 272), 16, fill=(190, 198, 208))
    for k in range(4): d.ellipse((58 + k * 30, 254, 70 + k * 30, 266), fill=(90, 96, 104))
    return rot(L, 16 + 8 * math.sin(t * 16))


def frame(fi):
    t = fi / FPS; sc, lt = scene_of(SC, t); img = backdrop(t, BG, DISC, FL, [AP, STK]); bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        paste_c(img, rot(tall(.8, 5, t, 1.35, 3, min(1, .3 + t * .4)), 2 * math.sin(t * 2.5)), PX, 1250 + bob)
        sprinkle(img, PX, 900, 1010, t, 60); paste_c(img, shaker_(t), PX + 50, 770)
        paste_c(img, rot(AP, 8 * math.sin(t * 3)), PX - 360, 1560 - bob); paste_c(img, rot(STK.resize((300, 164)), 10 * math.sin(t * 3)), PX + 370, 1610 + bob)
        title(img, "VOTKA ELMAYA"); hook_box(img, 345, "BİRAZ TARÇIN EKLE!", t, size=150); slide(img, 1715, "AROMALAR ORTAYA ÇIKSIN.", B(140), INK, t, .05, 1, box=ACC); return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. BARDAĞI BUZLA DOLDUR,", "VOTKAYI DÖK.", ACC, -1, 200)
        n = min(6, int(lt / .3)); paste_c(img, tall(.2 * ease((lt - 2.3) / .8), n, t, 1.45, col=CLEAR), PX, 1260 + bob * .3)
        if n < 6: u = (lt % .3) / .3; ice(ImageDraw.Draw(img), PX + 40 * math.sin(n * 2), 620 + 560 * u * u, 62, lt * 7)
        bottle_pour(img, VODKA, (PX + 10, 800), lt - 1.75, t_in=0, t_tilt=.25, t_back=1.3, t_out=1.5, stream=((PX - 10, 1100), CLEAR))
    elif sc == 2:
        steps(img, lt, "2. SOĞUK ELMA SUYU EKLE,", "HAFİFÇE KARIŞTIR.", ACC, 1, 180); u = ease((lt - .5) / 1.5)
        if lt > 2.4: paste_c(img, rot(spoon_layer(0).resize((90, 800)), 9 * math.sin(lt * 7)), PX + 60 * math.sin(lt * 7), 1010, shadow=False)
        paste_c(img, tall(.2 + .6 * u, 6, t, 1.45, col=tuple(int(a + (b - a) * u) for a, b in zip(CLEAR, JUICE))), PX, 1260 + bob * .3)
        bottle_pour(img, ELMA, (PX + 10, 800), lt, t_in=0, t_tilt=.25, t_back=1.95, t_out=2.2, stream=((PX - 10, 1060), JUICE))
    elif sc == 3:
        steps(img, lt, "3. ELMAYI DİLİMLE,", "BARDAĞA AT.", ACC, -1, 210)
        if lt < 1.75:
            paste_c(img, board(1.15), PX, 1290); from_ = min(5, int(max(0, lt - .25) / .28))
            if from_ < 5: paste_c(img, rot(AP, 0), PX - 190, 1140)
            for i in range(from_): paste_c(img, SL.resize((200, 208)), PX - 20 + i * 80, 1160 - 8 * math.sin(t * 5 + i), shadow=False)
            from reel_party import knife
            paste_c(img, rot(knife(1.0), 78), PX - 70, 960 + 130 * abs(math.sin(lt * math.pi / .28)))
        else:
            n = min(3, int((lt - 1.75) / .4)); paste_c(img, tall(.8, 6, t, 1.45, n), PX, 1260 + bob * .3)
            if n < 3: u = ((lt - 1.75) % .4) / .4; paste_c(img, rot(SL.resize((171, 178)), lt * 300), PX - 40 + 40 * n, 640 + 480 * u * u, shadow=False)
    elif sc == 4:
        steps(img, lt, "4. ÜSTÜNE BİRAZ", "TARÇIN SERP.", ACC, 1, 230)
        paste_c(img, tall(.8, 6, t, 1.45, 3, min(1, lt / 1.6)), PX, 1280 + bob * .3); sprinkle(img, PX, 880, 1000, t, 80); paste_c(img, shaker_(t), PX + 50, 760)
    elif sc == 5:
        slide(img, 170, "NEDEN TARÇIN?", B(160), CREAM, lt, 0, -1); pop(img, 425, "DAHA FARKLI BİR LEZZET!", B(120), ACC, lt, .5, rot=-2, pulse=.02)
        paste_c(img, tall(.8, 6, t, .8), PX - 240, 830 + bob); paste_c(img, tall(.8, 6, t + 1, .8, 3, 1), PX + 240, 830 - bob); sprinkle(img, PX + 240, 560, 680, t, 40, 60)
        label(img, PX - 240, 1150, "SADE"); label(img, PX + 240, 1150, "TARÇINLI")
        panel(img, lt, 1270, 1700, BG)
        fade_lines(img, 1310, ["Tarçın, elmanın aromasını", "öne çıkarır: daha sıcak bir lezzet.", "Polonya'da da votka elmayı", "tarçınla içerler."], lt, 1.6, step=1.9, size=58, gap=86)
    else:
        cta_kitaplar(img, lt, ai=False); parade(img, lt, t, tall(.8, 6, t, .36, 3, 1))
    return punch(img, lt)


go(frame, SC, "reel49_frames", OUT, ONLY, [("buz", 0, .2, .4, .5), ("kapak", 0, 1.0, .3, .4)] + [("buz", 1, .1 + k * .3, .25, .5) for k in range(6)] + [("dokme", 1, 2.2, .9, .6), ("dokme", 2, .4, 1.5, .65), ("kadeh", 2, 2.6, .3, .4), ("kadeh", 2, 3.3, .3, .35)]
   + [("pop", 3, .35 + k * .28, .12, .45) for k in range(5)] + [("plop", 3, 2.1, .2, .5), ("plop", 3, 2.5, .2, .5), ("plop", 3, 2.9, .2, .5), ("kapak", 4, .2, .3, .45), ("kapak", 4, .9, .3, .4), ("serefe", 5, 1.6, .8, .5)])
