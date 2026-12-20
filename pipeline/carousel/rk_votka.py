"""SIRALAMA #33 (TARİF, 10 Aralık 12:30): VOTKALI KOKTEYLLER: EN HAFİFTEN EN SERTE. Son: TARIF5_bordo.
Hesap (posted.json rankings kaydında da): votka %40, Cointreau %40, kahve likörü %20 (Kahlúa bazı ülkelerde %16; sıra değişmiyor);
buzlu bardakta hazırlanan +%10 su, çalkalanan +%27, buz üstünde karıştırılan +%20.
Sea Breeze IBA 40/120 cranberry/30 greyfurt; Moscow Mule IBA 45/120 zencefilli gazoz/10 lime; Screwdriver 50/100 portakal;
Cosmopolitan IBA 40 limonlu votka/15 Cointreau/15 lime/30 cranberry; Black Russian IBA 50/20; White Russian = Black Russian + ~30 ml krema."""
import os, shutil, random, math
import kk_kisa as K; K.setup("tarif")
import kk
from kk_formats import *
from bold import art_rocks
from kk5 import art_martini
from mj_art import art_highball
from rk_klasik import art_mule
OUT = "/home/claude/kk-gorseller/votkalilar-hafiften-serte/v1/"
os.makedirs(OUT, exist_ok=True)
kk.TOTAL = 5


def art_tall(liquid, garnish="lime", straw=False):
    """mintsiz uzun bardak: buz, kabarcık, kenarda lime ya da portakal dilimi"""
    from bold import art_wheel
    s = S; L_ = Image.new("RGBA", (int(560 * s), int(900 * s)), (0, 0, 0, 0)); d = ImageDraw.Draw(L_)
    x0, x1, top, bot = 100 * s, 460 * s, 160 * s, 860 * s
    lt = top + 70 * s
    d.rectangle((x0 + 12 * s, lt, x1 - 12 * s, bot - 30 * s), fill=liquid)
    rr = random.Random(7)
    for (cx, cy) in [(200, 320), (340, 300), (260, 460), (370, 520), (190, 600), (320, 680)]:
        a = rr.uniform(-.4, .4); r = 62 * s
        pts = [(cx * s + r * math.cos(a + i * math.pi / 2), cy * s + r * math.sin(a + i * math.pi / 2)) for i in range(4)]
        d.polygon(pts, fill=tuple(min(255, c + 70) for c in liquid)); d.line(pts + [pts[0]], fill=(255, 255, 255), width=int(5 * s))
    if straw:
        d.line((330 * s, 20 * s, 290 * s, 700 * s), fill=(246, 234, 214), width=int(26 * s))
    if garnish == "lime":
        w = art_wheel((70, 110, 35), (150, 196, 70), (205, 228, 140), r=95, seg=8, seed=3)
    else:
        w = art_wheel((220, 110, 20), (250, 160, 40), (255, 205, 110), r=110, seg=10, seed=3)
    w = w.crop((0, 0, w.width, w.height // 2 + 4 * S))
    L_.alpha_composite(w.rotate(-20, expand=True), (int(330 * s), int(80 * s)))
    d = ImageDraw.Draw(L_)
    d.line([(x0, top), (x0 + 12 * s, bot), (x1 - 12 * s, bot), (x1, top)], fill=CREAM, width=int(11 * s))
    d.rectangle((x0 + 12 * s, bot - 34 * s, x1 - 12 * s, bot), fill=(240, 228, 210))
    d.ellipse((x0, top - 22 * s, x1, top + 22 * s), outline=CREAM, width=int(8 * s))
    d.line((x0 + 40 * s, top + 60 * s, x0 + 52 * s, bot - 120 * s), fill=(255, 255, 250), width=int(12 * s))
    return L_


def art_white_russian():
    L = art_rocks((60, 34, 22))
    d = ImageDraw.Draw(L); s = S
    x0, x1, top = 70 * s, 630 * s, 110 * s; lt = top + 130 * s
    d.polygon([(x0 + 14 * s, lt), (x0 + 20 * s, lt + 190 * s), (x1 - 20 * s, lt + 190 * s), (x1 - 14 * s, lt)], fill=(244, 234, 216))
    d.ellipse((x0 + 14 * s, lt - 24 * s, x1 - 14 * s, lt + 24 * s), fill=(252, 246, 234))
    for k in range(3):  # kremanın aşağı süzülen girdapları
        y = lt + 200 * s + k * 40 * s
        d.arc((x0 + 90 * s + k * 50 * s, y - 30 * s, x1 - 120 * s, y + 30 * s), 10, 170, fill=(230, 214, 190), width=10 * s)
    cb = [(250 * s, lt - 90 * s), (500 * s, lt - 110 * s), (530 * s, lt + 150 * s), (280 * s, lt + 170 * s)]
    d.polygon(cb, fill=(250, 244, 236)); d.line(cb + [cb[0]], fill=(255, 255, 255), width=6 * s)
    return L


g = [art_tall((214, 70, 96), "lime", straw=True), art_mule(), art_tall((246, 150, 36), "orange"),
     art_martini((232, 70, 110), spoon=False, olives=False), art_white_russian(), art_rocks((54, 30, 20))]
names = ["SEA BREEZE", "MOSCOW MULE", "SCREWDRIVER", "COSMOPOLITAN", "WHITE RUSSIAN", "BLACK RUSSIAN"]
if __name__ == "__main__":
    rank_cover("VOTKALI KOKTEYLLER:", "EN HAFİFTEN EN SERTE", "aynı votka, bambaşka sonuç: bardakta ne kadar alkol var?",
               "KREMALI WHITE RUSSIAN, COSMOPOLITAN'DAN SERT.", g, names, OUT + "01.jpg", series=33, extra_w=60)
    M = 30.0
    rows = [(1, g[0], "SEA BREEZE", "YAKLAŞIK %8 ALKOL", 7.7 / M, "4 cl votkaya 15 cl cranberry ve greyfurt suyu. Bardağın çoğu meyve suyu."),
            (2, g[1], "MOSCOW MULE", "YAKLAŞIK %9 ALKOL", 9.4 / M, "Zencefilli gazoz bardağı doldurur; 4,5 cl votka iyice seyrelir."),
            (3, g[2], "SCREWDRIVER", "YAKLAŞIK %12 ALKOL", 12.1 / M, "1 ölçü votkaya 2 ölçü portakal suyu. Kahvaltı içkisi gibi görünür ama Moscow Mule'den sert."),
            (4, g[3], "COSMOPOLITAN", "YAKLAŞIK %17 ALKOL", 17.3 / M, "Votkanın yanına bi de ~%40'lık portakal likörü girer. Pembe ama Screwdriver'dan sert."),
            (5, g[4], "WHITE RUSSIAN", "YAKLAŞIK %20 ALKOL", 20.0 / M, "Krema yumuşak gösterir ama içinde 5 cl votka ve kahve likörü var, meyve suyu yok."),
            (6, g[5], "BLACK RUSSIAN", "YAKLAŞIK %28 ALKOL", 28.3 / M, "Sadece votka, kahve likörü ve buz. Listenin en serti.")]
    rank_page(2, rows[0:2], OUT + "02.jpg")
    rank_page(3, rows[2:4], OUT + "03.jpg")
    rank_page(4, rows[4:6], OUT + "04.jpg")
    os.chdir(OUT); K.finish("bordo", "tarif", "RK"); shutil.move("RK_05.jpg", "05.jpg")
    print("ok")
