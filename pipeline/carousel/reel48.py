"""Reels 48 (KİTAP Kalabalığa Kokteyl, 19 Aralık 21:00): 'İSVEÇLİLER ŞARABA BADEM KATAR!' (glögg; 'X ülkesi şaraba Y katar' kalıbı)
Yapılış (ölçüsüz): portakal dilimle; tencerede kırmızı şarap, portakal, şeker, tarçın, karanfil, kakule; kısık ateş, kaynatma; bardağın dibine
kuru üzüm + badem, üstüne sıcak şarap, yanında kaşık. Kaynak: thelocal.se/20141121 ('a few raisins and almonds at the bottom of each glass';
'don't let it boil'), saveur.com Glogg-Spiced-Wine (kakule, karanfil, tarçın, portakal; badem + kuru üzüm), true-north-kitchen.com/swedish-glogg
(alkol uçar; dibe çöker, kaşıkla yenir; tatil dönemi partileri). Ses r48 (atempo 1.10)."""
from reel_base import *
from bold import art_bottle
from reel_pot import pot, almond, raisin, hotglass, cinnamon, clove, ORW, WINE
from reel_glass import spoon_layer
from reel_party import cut_scene, board
OUT = sys.argv[1] if len(sys.argv) > 1 else "reel48.mp4"; ONLY = [float(a) for a in sys.argv[2:]]
BG = (12, 52, 40); DISC = (24, 78, 60); ACC = (255, 204, 100); RW_ = (150, 24, 44)
ORG = ((240, 140, 30), (250, 170, 60), (255, 214, 140))
WB = down(art_bottle(WINE, glass=(60, 26, 32), label="KIRMIZI ŞARAP", cap=(150, 30, 40), h=460))
AL, RA = almond(1.0), raisin(1.0); FL = floaters(48, 16, .45, .8)
rs = random.Random(48); SNOW = [(rs.uniform(0, RW), rs.uniform(0, RH), rs.uniform(3, 8), rs.uniform(90, 200)) for _ in range(70)]
SC = load_sc([(0, 5.3), (5.3, 6.8), (6.8, 12.1), (12.1, 15.3), (15.3, 19.2), (19.2, 26.2), (26.2, 35)])


def spice(kind, t):
    L = Image.new("RGBA", (240, 240), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    if kind == "t": cinnamon(d, 120, 120, 190, .5)
    elif kind == "k": clove(d, 80, 90, 1.8); clove(d, 150, 110, 1.8)
    elif kind == "c":
        for x, y in ((80, 100), (140, 130), (110, 60)): d.ellipse((x - 18, y - 28, x + 18, y + 28), fill=(150, 176, 96)); d.line((x, y - 24, x, y + 24), fill=(104, 130, 60), width=5)
    elif kind == "s":
        rr = random.Random(3)
        for _ in range(60): x, y = rr.uniform(50, 190), rr.uniform(50, 190); d.rectangle((x, y, x + 8, y + 8), fill=(255, 255, 255))
    else: L.alpha_composite(ORW.resize((180, 180)), (30, 30))
    return L


def frame(fi):
    t = fi / FPS; sc, lt = scene_of(SC, t); img = backdrop(t, BG, DISC, FL, [AL, RA]); d = ImageDraw.Draw(img); bob = 8 * math.sin(t * 3.2)
    for x, y, r, sp in SNOW:
        yy = (y + t * sp) % RH
        if yy > 620: d.ellipse((x - r, yy - r, x + r, yy + r), fill=(226, 236, 232))
    if sc == 0:
        paste_c(img, rot(hotglass(.72, 9, t, 1.45), 2 * math.sin(t * 2.5)), PX + 40, 1080 + bob)
        for i in range(4):
            u = (t * .8 + i * .25) % 1; paste_c(img, rot((AL if i % 2 else RA), t * 200 + i * 90), PX - 90 + i * 60, 800 + 260 * u * u, shadow=False)
        title(img, "İSVEÇLİLER ŞARABA"); hook_box(img, 350, "BADEM KATAR!", t, size=185); slide(img, 610, "BİR DE KURU ÜZÜM.", B(120), ACC, t, .4, 1)
        if t > 3.1: pop(img, 1735, "ADI: GLÖGG", B(120), INK, t, 3.1, box=ACC)
        book_badges(img, t, SC, "yilbasi"); return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. PORTAKALI", "DİLİMLE.", ACC, -1, 210); cut_scene(img, lt, PX, 1150, ORG, paste_c, t_cut=.35)
    elif sc == 2:
        steps(img, lt, "2. ŞARABI TENCEREYE DÖK,", "BAHARATI AT.", ACC, 1, 190)
        u = ease((lt - .3) / 1.3); c = 0 if lt < 2.2 else 1 if lt < 3.2 else 2 if lt < 3.9 else 4
        paste_c(img, pot(u, t, steam=False, contents=c), PX, 1150)
        bottle_pour(img, WB, (PX + 20, 900), lt, t_in=0, t_tilt=.2, t_back=1.4, t_out=1.65, stream=((PX, 1130), RW_))
        for k, (s, nm, t0) in enumerate((("o", "PORTAKAL", 1.8), ("s", "ŞEKER", 2.4), ("t", "TARÇIN", 2.95), ("k", "KARANFİL", 3.5), ("c", "KAKULE", 4.15))):
            v = (lt - t0) / .55
            if 0 < v < 1: paste_c(img, rot(spice(s, t), v * 160).resize((260, 260)), PX, 700 + 400 * v * v, shadow=False)
            if lt > t0: _chip(img, nm, k, ease((lt - t0) / .25))
    elif sc == 3:
        steps(img, lt, "3. KISIK ATEŞTE ISIT,", "KAYNATMA!", ACC, -1, 220)
        paste_c(img, pot(1, t, True, True), PX, 1150); paste_c(img, rot(spoon_layer(0).resize((110, 620)), 14 * math.sin(lt * 4)), PX + 90 * math.sin(lt * 4), 860, shadow=False)
        pop(img, 1735, "KAYNARSA ALKOLÜ UÇAR", B(92), CREAM, lt, 1.2, box=(214, 34, 44))
    elif sc == 4:
        steps(img, lt, "4. DİBE ÜZÜM VE BADEM,", "ÜSTÜNE SICAK ŞARAP.", ACC, 1, 165)
        n = min(9, int(lt / .18)); u = ease((lt - 2.0) / 1.3); paste_c(img, hotglass(.72 * u, n, t, 1.5), PX + 20, 1150 + bob * .3)
        if n < 9: v = (lt % .18) / .18; paste_c(img, rot(AL if n % 2 == 0 else RA, lt * 400), PX - 40 + 60 * math.sin(n * 2), 620 + 560 * v * v, shadow=False)
        if 1.7 < lt < 3.4:  # kepçe
            k = ease((lt - 1.7) / .25) - ease((lt - 3.15) / .25); lad = Image.new("RGBA", (520, 560), (0, 0, 0, 0)); ld = ImageDraw.Draw(lad)
            ld.line((330, 400, 430, 170), fill=(196, 202, 212), width=24); ld.pieslice((90, 250, 350, 510), 0, 180, fill=(196, 202, 212)); ld.ellipse((90, 355, 350, 405), fill=RW_)
            paste_c(img, rot(lad, 22 * k), PX + 110 + 600 * (1 - k), 640)
            if 1.95 < lt < 3.15: ImageDraw.Draw(img).line([(PX - 4, 796), (PX - 36, 850), (PX - 46, 1260)], fill=RW_, width=24, joint="curve")
    elif sc == 5:
        slide(img, 170, "KAŞIĞI UNUTMA!", B(150), CREAM, lt, 0, -1); pop(img, 425, "EN GÜZELİ DİPTE KALIR", B(120), ACC, lt, .35, rot=-2, pulse=.02)
        paste_c(img, pot(1, t, True, False).resize((574, 630)), PX - 240, 800)
        paste_c(img, hotglass(.72 - .6 * ease((lt - .8) / 2.6), 9, t, .95), PX + 270, 850 + bob * .5)
        paste_c(img, rot(spoon_layer(0).resize((100, 520)), -12 + 8 * math.sin(t * 5)), PX + 250, 840 + 14 * math.sin(t * 5), shadow=False)
        panel(img, lt, 1225, 1650, BG)
        fade_lines(img, 1270, ["Şarabı içersin, dipte kalan üzümle", "bademi kaşıkla yersin.", "10 kişiye tek tencere yeter:", "kısık ateşte sıcak bekler."], lt, 1.4, step=1.3, size=58, gap=84)
    else:
        cta_yilbasi(img, lt, ai=False); parade(img, lt, t, hotglass(.72, 9, t, .4)); return punch(img, lt)
    book_badges(img, t, SC, "yilbasi"); return punch(img, lt)


def _chip(img, nm, k, e):
    """alttaki malzeme etiketleri (sırayla belirir)"""
    f = B(66); xs = (PX - 320, PX, PX + 300, PX - 190, PX + 190); y = 1692 if k < 3 else 1798; w = f.getlength(nm); d = ImageDraw.Draw(img); x = xs[k]; y += (1 - e) * 120
    d.rounded_rectangle((x - w / 2 - 28, y - 8, x + w / 2 + 28, y + 76), 26, fill=ACC); d.text((x - w / 2, y), nm, font=f, fill=INK)


go(frame, SC, "reel48_frames", OUT, ONLY, [("kadeh", 0, .2, .4, .5), ("pop", 0, 3.1, .3, .5), ("kadeh", 1, .4, .3, .4), ("dokme", 2, .4, 1.1, .6)] + [("plop", 2, x, .3, .5) for x in (2.3, 2.9, 3.45, 4.0, 4.65)]
   + [("fokur", 3, .1, 2.8, .4)] + [("plop", 4, .2 + k * .36, .2, .35) for k in range(4)] + [("dokme", 4, 2.0, 1.2, .6), ("serefe", 5, .6, .8, .5)], "muzik_kis")
