"""SIRALAMA #36 (KİTAP, 11 Aralık 18:30, yılbaşı sonu): KAHVELİ KOKTEYLLER: EN HAFİFTEN EN SERTE. Son: YB5_komur.
Hesap (posted.json rankings kaydında da; paylaşımda ölçü YOK): viski/votka %40, kahve likörü %20 (Kahlúa bazı ülkelerde %16; sıra aynı),
Baileys %17, Grand Marnier %40, Licor 43 %31; çalkalanan +%27 su, buz üstünde karıştırılan +%20, buzlu bardağa dökülen +%10.
Irish Coffee IBA 50 viski + 120 kahve + 50 krema -> %9,1 · Carajillo Difford's 45 Licor 43 + 45 espresso, buzlu -> %14,1 (Difford's %14,09)
Espresso Martini IBA 50 votka + 30 kahve likörü + 30 espresso, x1.27 -> %18,6 (Kahlúa %16: %17,8) · White Russian %20,0 (rk_votka)
B-52 IBA 20 kahve likörü + 20 Baileys + 20 Grand Marnier, katmanlı shot, su yok -> %25,7 (%24,3) · Black Russian IBA 50/20 x1.20 -> %28,6."""
import os, shutil
import kk_kisa as K; K.setup("kitap")
import kk
from kk import *
from kk_formats import *
from bold import art_rocks
from kk3 import art_vglass
from kk8 import art_irish
from rk_votka import art_white_russian
OUT = "/home/claude/kk-gorseller/kahveliler-hafiften-serte/v1/"
os.makedirs(OUT, exist_ok=True)
kk.TOTAL = 5


def art_b52():
    """katmanlı shot bardağı: kahve likörü / krema likörü / portakal likörü"""
    s = S; L = Image.new("RGBA", (int(520 * s), int(700 * s)), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    x0, x1, top, bot = 70 * s, 450 * s, 90 * s, 660 * s
    def xl(y):  # yan duvar (hafif konik)
        f = (y - top) / (bot - top); return x0 + 40 * s * f, x1 - 40 * s * f
    layers = [((70, 38, 20), 0.0, .36), ((226, 200, 160), .36, .68), ((234, 140, 40), .68, .93)]
    for col, a, b in layers:
        yb = bot - 60 * s - (bot - top - 80 * s) * a; yt = bot - 60 * s - (bot - top - 80 * s) * b
        l0, r0 = xl(yb); l1, r1 = xl(yt)
        d.polygon([(l1 + 10 * s, yt), (r1 - 10 * s, yt), (r0 - 10 * s, yb), (l0 + 10 * s, yb)], fill=col)
    yt = bot - 60 * s - (bot - top - 80 * s) * .93; l1, r1 = xl(yt)
    d.ellipse((l1 + 10 * s, yt - 18 * s, r1 - 10 * s, yt + 18 * s), fill=(248, 170, 70))
    d.rectangle((x0 + 40 * s, bot - 60 * s, x1 - 40 * s, bot), fill=(240, 228, 210))
    d.line([(x0, top), (x0 + 40 * s, bot), (x1 - 40 * s, bot), (x1, top)], fill=(246, 234, 214), width=int(11 * s))
    d.ellipse((x0, top - 24 * s, x1, top + 24 * s), outline=(246, 234, 214), width=int(9 * s))
    d.line((x0 + 50 * s, top + 60 * s, x0 + 70 * s, bot - 120 * s), fill=(255, 250, 240), width=int(12 * s))
    return L


g = [art_irish(), art_rocks((150, 86, 36)), art_vglass(), art_white_russian(), art_b52(), art_rocks((40, 22, 14))]
names = ["IRISH COFFEE", "CARAJILLO", "ESPRESSO MARTINI", "WHITE RUSSIAN", "B-52", "BLACK RUSSIAN"]
if __name__ == "__main__":
    rank_cover("KAHVELİ KOKTEYLLER:", "EN HAFİFTEN EN SERTE", "yılbaşı gecesi uykuyu kaçıranlar: bardakta ne kadar alkol var?",
               "ESPRESSO MARTINI, IRISH COFFEE'NİN 2 KATI SERT.", g, names, OUT + "01.jpg", series=36, extra_w=60)
    M = 30.0
    rows = [(1, g[0], "IRISH COFFEE", "YAKLAŞIK %9 ALKOL", 9.1 / M, "Viskili ama bardağın çoğu sıcak kahve ve krema. Listenin en hafifi."),
            (2, g[1], "CARAJILLO", "YAKLAŞIK %14 ALKOL", 14.1 / M, "İspanyol usulü: vanilyalı Licor 43 ve espresso, buzun üstünde. Likör votkadan hafif."),
            (3, g[2], "ESPRESSO MARTINI", "YAKLAŞIK %18 ALKOL", 18.2 / M, "Votka, kahve likörü, espresso; buzla sert çalkalanır. Irish Coffee'nin 2 katı."),
            (4, g[3], "WHITE RUSSIAN", "YAKLAŞIK %20 ALKOL", 20.0 / M, "Krema yumuşak gösterir ama altında votka ve kahve likörü var."),
            (5, g[4], "B-52", "YAKLAŞIK %25 ALKOL", 25.0 / M, "Üç likör kat kat: kahve, kremalı likör, portakal likörü. Buz yok, su yok."),
            (6, g[5], "BLACK RUSSIAN", "YAKLAŞIK %28 ALKOL", 28.6 / M, "Sadece votka ve kahve likörü, buzun üstünde. Listenin en serti.")]
    rank_page(2, rows[0:2], OUT + "02.jpg")
    rank_page(3, rows[2:4], OUT + "03.jpg")
    rank_page(4, rows[4:6], OUT + "04.jpg")
    os.chdir(OUT); K.finish("komur", "kitap", "RK", ai=False); shutil.move("RK_05.jpg", "05.jpg")
    print("ok")
