"""SIRALAMA #43 (TARİF, 17 Aralık 12:30): LIME'LI KOKTEYLLER: EN HAFİFTEN EN SERTE. Son: TARIF5_bordo.
Hepsinde taze lime var. Hesap önceki SIRALAMA kayıtlarıyla aynı (posted.json rankings):
Moscow Mule IBA 45/120/10 x1.10 -> %9.4 (#33) · Paloma IBA 50 tekila + 5 lime + tuz + 100 pembe greyfurt gazozu, buzlu bardak x1.10
-> 20/170.5 = %11.7 (yeni; iba-world.com/iba-cocktail/paloma, distilleryway.com/recipe/paloma) · Cosmopolitan %17.3 (#33)
Mai Tai %18.5 (#39; curaçao %30 ile %17.6, sıra aynı) · Daiquiri %21.0 (#28) · Margarita %25.9 (#28).
Kanca: 25.9/9.4 = 2.76 -> 'neredeyse 3 katı'. Paylaşımda ölçü YOK."""
import os, shutil
import numpy as np
import kk_kisa as K; K.setup("tarif")
import kk
from kk_formats import *
from bold import art_coupe
from kk3 import art_maitai
from kk5 import art_martini
from kk7 import art_margarita, art_paloma
import mule
OUT = "/home/claude/kk-gorseller/limelilar-hafiften-serte/v1/"
os.makedirs(OUT, exist_ok=True)
kk.TOTAL = 5


def art_mule():
    L = Image.new("RGBA", (int(560 * S), int(520 * S)), (0, 0, 0, 0))
    mule.mug(L, int(250 * S), int(150 * S), S)
    a = np.asarray(L).copy(); m = (a[..., 0] == 8) & (a[..., 1] == 5) & (a[..., 2] == 4); a[m] = 0
    return Image.fromarray(a).crop(Image.fromarray(a).getbbox())


g = [art_mule(), art_paloma(), art_martini((232, 70, 110), spoon=False, olives=False), art_maitai(),
     art_coupe((236, 232, 180)), art_margarita()]
names = ["MOSCOW MULE", "PALOMA", "COSMOPOLITAN", "MAI TAI", "DAIQUIRI", "MARGARITA"]

if __name__ == "__main__":
    rank_cover("LIME'LI KOKTEYLLER:", "EN HAFİFTEN EN SERTE", "hepsinde taze lime var: bardakta ne kadar alkol var?",
               "MARGARITA, MOSCOW MULE'ÜN NEREDEYSE 3 KATI SERT.", g, names, OUT + "01.jpg", series=43, extra_w=60)
    M = 30.0
    rows = [(1, g[0], "MOSCOW MULE", "YAKLAŞIK %9 ALKOL", 9.4 / M, "Votka, taze lime ve zencefilli gazoz; bol buzlu bardakta. Gazoz bardağı doldurur, alkol seyrek."),
            (2, g[1], "PALOMA", "YAKLAŞIK %12 ALKOL", 11.7 / M, "Tekila, taze lime, tuz ve greyfurtlu gazoz; buzlu uzun bardakta, shaker'sız."),
            (3, g[2], "COSMOPOLITAN", "YAKLAŞIK %17 ALKOL", 17.3 / M, "Limonlu votka, portakal likörü, lime ve kızılcık suyu; çalkalanır, kadehe süzülür."),
            (4, g[3], "MAI TAI", "YAKLAŞIK %18 ALKOL", 18.5 / M, "İki çeşit rom, portakal likörü, badem şurubu ve lime. Tatil havası var ama sert."),
            (5, g[4], "DAIQUIRI", "YAKLAŞIK %21 ALKOL", 21.0 / M, "Beyaz rom, taze lime ve şeker; çalkalanır, buzsuz kadehe süzülür. Meyve suyu yok."),
            (6, g[5], "MARGARITA", "YAKLAŞIK %26 ALKOL", 25.9 / M, "Tekila, portakal likörü ve lime. Moscow Mule'ün neredeyse 3 katı sert.")]
    rank_page(2, rows[0:2], OUT + "02.jpg")
    rank_page(3, rows[2:4], OUT + "03.jpg")
    rank_page(4, rows[4:6], OUT + "04.jpg")
    os.chdir(OUT); K.finish("bordo", "tarif", "RK"); shutil.move("RK_05.jpg", "05.jpg")
    print("ok")
