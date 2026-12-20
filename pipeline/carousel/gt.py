"""Cin Tonik (komur, #30, KİTAP karuseli, YAPAY ZEKA günü, VS formatı) – barmen notu: bardağı buzla doldur (az buz daha çok sulandırır).
5 sayfa: vs_cover, malzemeler, neden, tarif kartı, KK5AI (e-kitaplar + %20)."""
import os, sys, random, math
import kk_kisa as K; K.setup("kitap")
import kk
from kk_formats import *
from kk7 import ice_cube, art_soda_bottle
from bold import art_bottle, art_wheel
OUT = "/home/claude/kk-gorseller/cin-tonik/v1/"
P = PALETTES["komur"]
TONIC = (222, 236, 226); TONIC_W = (200, 220, 214)
LIME_R = (70, 110, 35); LIME_F = (150, 196, 70); LIME_FL = (205, 228, 140)


def art_gt(full=True, k=1.0):
    s = S * k; L_ = Image.new("RGBA", (int(560 * s), int(900 * s)), (0, 0, 0, 0)); d = ImageDraw.Draw(L_)
    x0, x1, top, bot = 100 * s, 460 * s, 160 * s, 860 * s
    lt = top + (70 if full else 150) * s
    d.rectangle((x0 + 12 * s, lt, x1 - 12 * s, bot - 30 * s), fill=TONIC)
    rr = random.Random(5)
    if full:
        cubes = [(180, 260), (330, 250), (250, 370), (390, 380), (170, 480), (320, 500), (240, 610), (390, 620), (170, 720), (320, 740)]
        r = 66
    else:  # az buz: 2 küçük, yarı erimiş küp yüzüyor; alt tarafı sulanmış daha soluk
        d.rectangle((x0 + 12 * s, lt + 10 * s, x1 - 12 * s, lt + 120 * s), fill=TONIC_W)
        cubes = [(210, 300), (340, 320)]
        r = 44
    for (cx, cy) in cubes:
        ice_cube(d, cx * s, cy * s, r * s, rr.uniform(-.4, .4), fill=(240, 248, 246), edge=(255, 255, 255))
    for _ in range(60 if full else 18):
        x = rr.uniform(x0 + 30 * s, x1 - 30 * s); y = rr.uniform(lt + 20 * s, bot - 50 * s); rb = rr.uniform(3, 7) * s
        d.ellipse((x - rb, y - rb, x + rb, y + rb), outline=(255, 255, 255), width=int(2 * s))
    if not full:  # erime damlaları
        for (x, y) in [(200, 360), (350, 385)]:
            d.ellipse(((x - 8) * s, y * s, (x + 8) * s, (y + 22) * s), fill=(170, 200, 210))
    w = art_wheel(LIME_R, LIME_F, LIME_FL, r=int(80 * k), seg=8, seed=3)
    w = w.crop((0, 0, w.width, w.height // 2 + 4 * S))
    L_.alpha_composite(w.rotate(-20, expand=True), (int(370 * s), int(95 * s)))
    d = ImageDraw.Draw(L_)
    d.line([(x0, top), (x0 + 12 * s, bot), (x1 - 12 * s, bot), (x1, top)], fill=CREAM, width=int(11 * s))
    d.rectangle((x0 + 12 * s, bot - 34 * s, x1 - 12 * s, bot), fill=(240, 228, 210))
    d.ellipse((x0, top - 22 * s, x1, top + 22 * s), outline=CREAM, width=int(8 * s))
    d.line((x0 + 40 * s, top + 60 * s, x0 + 52 * s, bot - 120 * s), fill=(255, 255, 250), width=int(12 * s))
    return L_


def art_icepile():
    L_ = Image.new("RGBA", (760 * S, 560 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L_)
    rr = random.Random(9)
    for (x, y, r) in [(150, 440, 100), (330, 460, 110), (520, 450, 100), (650, 470, 80), (240, 300, 100), (430, 310, 105), (590, 330, 85), (340, 160, 95), (500, 180, 80)]:
        ice_cube(d, x * S, y * S, r * S, rr.uniform(-.5, .5), fill=(214, 236, 244))
    w = art_wheel(LIME_R, LIME_F, LIME_FL, r=110, seg=8, seed=4).rotate(20, expand=True)
    L_.alpha_composite(w, (20 * S, 40 * S))
    return L_


def art_thermo():
    """iki bardak yan yana: solda az buz (damlalar, 'ILIK'), sağda dolu (kar taneleri)"""
    a = art_gt(False, .8); b = art_gt(True, .8)
    L_ = Image.new("RGBA", (a.width + b.width + 80 * S, a.height + 40 * S), (0, 0, 0, 0))
    L_.alpha_composite(a, (0, 40 * S)); L_.alpha_composite(b, (a.width + 80 * S, 40 * S))
    d = ImageDraw.Draw(L_)
    for (x, y) in [(110, 40), (360, 20)]:  # ısı dalgaları solda
        for j in range(3):
            d.arc(((x - 30 + j * 0) * S, (y + j * 10) * S, (x + 30) * S, (y + 60 + j * 10) * S), 200, 340, fill=(242, 140, 110), width=7 * S)
    cx = a.width / S + 80 + 280
    for (x, y) in [(cx - 160, 60), (cx + 150, 40)]:  # kar taneleri sağda
        for t in range(3):
            an = t * math.pi / 3
            d.line(((x - 26 * math.cos(an)) * S, (y - 26 * math.sin(an)) * S, (x + 26 * math.cos(an)) * S, (y + 26 * math.sin(an)) * S), fill=(190, 226, 246), width=7 * S)
    return L_


os.chdir(OUT)
vs_cover(P, "CİN TONİKTE AZ BUZ", "DAHA ÇOK SULANDIRIR.", art_gt(False), art_gt(True), "2-3 KÜP BUZ", "AĞZINA KADAR BUZ",
         "çabuk erir, içki sulanır", "yavaş erir, soğuk kalır", "01.jpg", series=30)
if "cover" in sys.argv: sys.exit()
K.parts_page(P, [(art_bottle((236, 240, 236), glass=(200, 222, 214), label="CİN", cap=(40, 70, 60), h=640), "CİN", "Klasik kuru (London Dry) cin; ardıç kokusu tonikle iyi gider."),
                 (art_soda_bottle((226, 238, 230), label="TONİK", cap=(200, 170, 60)), "TONİK", "Buzdolabında soğumuş, yeni açılmış şişe; gazı kaçmasın."),
                 (art_icepile(), "BOL BUZ + LİME", "Bardağı dolduracak kadar buz; yanında bi lime ya da limon dilimi.")], "02.jpg",
             title=("İÇİMDE", "ÜÇ ŞEY VAR."))
K.story_page(P, ["AZ BUZ ÇABUK ERİR,", "BOL BUZ SOĞUK TUTAR."], art_thermo(),
             [("2-3 küp buz tonikte hızla erir; içki hem ılınır hem sulanır.", 0), ("Bardak buzla doluysa her şey buz gibi kalır, buzlar da yavaş erir.", 1)],
             "03.jpg", disc_col=(190, 226, 246))
recipe_page(P, "komur", "CİN TONİK", ["Cin", "Soğuk tonik", "Bol buz", "Lime ya da limon dilimi"],
            "Bardağı ağzına kadar buzla doldur;", "az buz çabuk erir, içkini sulandırır.", "04.jpg", idx=4)
K.finish("komur", "kitap", "GT", ai=True); os.replace("GT_05.jpg", "05.jpg")
print("ok")
