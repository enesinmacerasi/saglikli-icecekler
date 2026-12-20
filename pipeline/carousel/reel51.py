"""Reels 51 (20 Aralık 21:00, Kalabalığa Kokteyl): 'ALMANLAR BİRAYA GAZOZ KATAR!' (Radler; 'X ülkesi Y katar' kalıbı; v3, Enes'in düzeltmeleri: limon dilimi ve 'karıştırma, gazı kaçmasın' yok; hafif bira seçimi: germangirlinamerica 'Pilsner or lager')
Kaynak: en.wikipedia.org/wiki/Shandy (radler = bisikletçi; bira + limonlu gazoz), vinepair.com/articles/radler-beer-unsung-oktoberfest-hero
(1922, Kugler, 'as the story goes'), germangirlinamerica.com/what-is-a-radler (gazoz önce -> köpüklü; 13.000 bisikletçi, efsane). Karışım
Kugler'den eskidir -> 'rivayete göre'. Ölçü YOK. Ses r51c."""
from reel_base import *
from bold import art_bottle, art_wheel
from reel_glass import spoon_layer
from reel_party import pint, bucket, LEMON, BEER
OUT = sys.argv[1] if len(sys.argv) > 1 else "reel51.mp4"; ONLY = [float(a) for a in sys.argv[2:]]
BG = (22, 48, 104); DISC = (38, 72, 142); ACC = (255, 214, 70); GAZ = (226, 240, 236)
BEERB = down(art_bottle(BEER, glass=(150, 100, 40), label="BİRA", cap=(214, 180, 60), h=440)); GB = down(art_bottle(GAZ, glass=(130, 196, 130), label="GAZOZ", cap=(250, 210, 40), h=440))
WHEEL = down(art_wheel(*LEMON, r=90, seg=10, seed=4)); FL = floaters(51, 14, .4, .7)
SC = load_sc([(0, 3.26), (3.26, 6.05), (6.05, 7.75), (7.75, 10.98), (10.98, 13.31), (13.31, 25.01), (25.01, 33.9)])
RAD = (246, 196, 84)


def mix(level, foam, t, scale=1.2, col=RAD, wheel=False):
    """reel_party.pint, renk değiştirilmiş (BEER -> col) + limon dilimi"""
    import reel_party as rp
    old = rp.BEER; rp.BEER = col; G = pint(level, foam, t, 1.0); rp.BEER = old
    L = Image.new("RGBA", (460, 700), (0, 0, 0, 0)); L.alpha_composite(G, (40, 60))
    if wheel: L.alpha_composite(rot(WHEEL.resize((150, 150)), 10 + 6 * math.sin(t * 2)), (270, 34))
    return L.resize((int(460 * scale), int(700 * scale)), Image.LANCZOS)


def bike(t, scale=1.0, shirt=(214, 34, 44)):
    """bisikletçi: dönen tekerlekler, pedal çeviren bacak"""
    L = Image.new("RGBA", (460, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(L); a = t * 9
    for cx in (100, 350):
        d.ellipse((cx - 82, 236, cx + 82, 400), outline=(20, 18, 24), width=13)
        for k in range(4): an = a + k * math.pi / 4; d.line((cx - 72 * math.cos(an), 318 - 72 * math.sin(an), cx + 72 * math.cos(an), 318 + 72 * math.sin(an)), fill=(200, 208, 218), width=4)
    for p in ([(100, 318), (170, 214), (310, 214), (212, 318), (100, 318)], [(170, 214), (212, 318)], [(350, 318), (300, 180), (340, 168)]): d.line(p, fill=ACC, width=13, joint="curve")
    d.line((140, 206, 200, 206), fill=(40, 30, 30), width=18); fx, fy = 212 + 30 * math.cos(a), 318 + 30 * math.sin(a)
    for s, c in ((math.pi, (40, 44, 70)), (0, (54, 60, 96))):
        fx, fy = 212 + 30 * math.cos(a + s), 318 + 30 * math.sin(a + s); kx, ky = (176 + fx) / 2 + 50, (196 + fy) / 2 - 16; d.line([(176, 196), (kx, ky), (fx, fy)], fill=c, width=28, joint="curve"); d.ellipse((fx - 16, fy - 10, fx + 24, fy + 12), fill=(20, 18, 24))
    d.line((178, 190, 246, 96), fill=shirt, width=58); d.line([(246, 110), (292, 160), (334, 168)], fill=(232, 180, 140), width=20, joint="curve")
    d.ellipse((232, 18, 304, 92), fill=(232, 180, 140)); d.pieslice((224, 4, 308, 88), 180, 360, fill=(120, 80, 50)); d.line((288, 46, 326, 48), fill=(120, 80, 50), width=10)
    return L.resize((int(460 * scale), int(420 * scale)), Image.LANCZOS)


def frame(fi):
    t = fi / FPS; sc, lt = scene_of(SC, t); img = backdrop(t, BG, DISC, FL, [WHEEL]); bob = 8 * math.sin(t * 3.2); d = ImageDraw.Draw(img)
    if sc == 0:
        paste_c(img, rot(mix(.84, 1, t, 1.5, wheel=False), 2 * math.sin(t * 2.5)), PX, 1190 + bob)
        paste_c(img, rot(BEERB, 14 + 6 * math.sin(t * 3)), PX - 370, 1130 - bob); paste_c(img, rot(GB, -14 - 6 * math.sin(t * 3)), PX + 370, 1130 + bob)
        title(img, "ALMANLAR BİRAYA"); hook_box(img, 350, "GAZOZ KATAR!", t, size=190)
        if t > 1.8: pop(img, 1760, "ADI: RADLER", B(130), INK, t, 1.8, box=ACC)
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. HAFİF İÇİMLİ", "BİR BİRA SEÇ.", ACC, -1, 220)
        for x, c, nm, d0 in ((PX - 235, (236, 168, 50), "LAGER", .1), (PX + 235, (250, 212, 104), "PİLSEN", .5)):
            k = ease((lt - d0) / .4); paste_c(img, rot(mix(.84, 1, t + d0, 1.15, c), 3 * math.sin(t * 3 + d0)), x, 1150 + 700 * (1 - k) + bob)
            if k > .5: label(img, x, 1580, nm, 96)
    elif sc == 2:
        steps(img, lt, "2. BİRAYI DA GAZOZU DA", "İYİCE SOĞUT.", ACC, -1, 190); k = ease((lt - .2) / .5); k2 = ease((lt - .6) / .5)
        b1, b2 = [x.resize((int(x.width * 1.25), int(x.height * 1.25))) for x in (BEERB, GB)]
        paste_c(img, b1, PX - 130, 560 + 560 * k + bob); paste_c(img, b2, PX + 130, 560 + 560 * k2 - bob); paste_c(img, bucket(t, 1.35), PX, 1190)
        rr = random.Random(2)
        for i in range(26): x = rr.uniform(140, 940); y = (rr.uniform(0, 900) + t * 170) % 900 + 700; r = rr.uniform(4, 9); ImageDraw.Draw(img).ellipse((x - r, y - r, x + r, y + r), fill=(226, 240, 255))
    elif sc == 3:
        steps(img, lt, "3. ÖNCE", "GAZOZU DÖK.", ACC, 1, 230); paste_c(img, mix(.42 * ease((lt - .3) / 1.1), 0, t, 1.6, GAZ), PX, 1260)
        bottle_pour(img, GB, (PX + 20, 800), lt, t_in=0, t_tilt=.1, t_back=1.3, t_out=1.5, stream=((PX, 1180), GAZ))
    elif sc == 4:
        steps(img, lt, "4. BİRAYI YAVAŞÇA", "ÜSTÜNE EKLE.", ACC, -1, 220); u = ease((lt - .4) / 1.6); c = tuple(int(a + (b - a) * min(1, u * 1.4)) for a, b in zip(GAZ, RAD))
        paste_c(img, mix(.42 + .42 * u, u, t, 1.6, c), PX, 1260); bottle_pour(img, BEERB, (PX + 20, 800), lt, t_in=0, t_tilt=.2, t_back=2.1, t_out=2.35, stream=((PX, 1040), BEER))
        if lt > 1.8: pop(img, 1790, "KÖPÜĞÜ ÜSTTE KALSIN", B(90), INK, lt, 1.8, box=CREAM)
    elif sc == 5:
        if lt < 2.0:
            slide(img, 170, "BİRA HAFİFLER,", B(160), CREAM, lt, 0, -1); pop(img, 425, "İÇİMİ FERAH OLUR.", B(150), ACC, lt, .3, pulse=.02)
            paste_c(img, rot(mix(.84, 1, t, 1.6), 3 * math.sin(t * 3)), PX, 1230 + bob); return punch(img, lt)
        slide(img, 170, "RADLER = BİSİKLETÇİ", B(150), CREAM, lt, 2.0, -1); pop(img, 425, "MÜNİH YAKINI, 1922", B(120), ACC, lt, 5.3, rot=-2, pulse=.02)
        d = ImageDraw.Draw(img); d.rectangle((0, 1120, RW, 1136), fill=(16, 20, 40))
        for i in range(4):  # yol çizgileri
            x = (i * 320 - t * 420) % 1280 - 160; d.rectangle((x, 1150, x + 150, 1160), fill=CREAM)
        n = 1 if lt < 6.5 else 5; cols = [(214, 34, 44), (60, 150, 90), (240, 140, 30), (90, 90, 200), (200, 60, 140)]
        for i in range(n):
            x = PX + 10 * math.sin(t * 2) if n == 1 else (i * 290 + lt * 200) % 1460 - 190
            paste_c(img, bike(t + i * .3, 1.25 if n == 1 else .85, cols[i]), x, (880 if n == 1 else 962) + 5 * math.sin(t * 9 + i))
        if lt > 11.0: pop(img, 680, "BİRA + GAZOZ!", B(130), INK, lt, 11.0, box=ACC)
        panel(img, lt, 1215, 1650, BG, 4.3)
        fade_lines(img, 1260, ["Rivayete göre bir birahaneye", "binlerce bisikletçi gelmiş.", "Bira yetmeyince sahibi", "gazozla çoğaltmış."], lt, 4.5, step=1.9, size=62, gap=86)
    else:
        cta_yilbasi(img, lt, ai=False); parade(img, lt, t, mix(.84, 1, t, .42, wheel=False))
    return punch(img, lt)


go(frame, SC, "reel51_frames", OUT, ONLY, [("kadeh", 0, .2, .4, .5), ("pop", 0, 1.8, .3, .5), ("kadeh", 1, .2, .3, .5), ("kadeh", 1, .6, .3, .5), ("buz", 2, .35, .5, .6), ("buz", 2, .8, .5, .6), ("kopuk_dokme", 3, .3, 1.1, .65), ("kopuk_dokme", 4, .4, 1.7, .65),
   ("kadeh", 5, .3, .3, .4), ("serefe", 5, 11.0, .8, .5)], "muzik_yilbasi")
