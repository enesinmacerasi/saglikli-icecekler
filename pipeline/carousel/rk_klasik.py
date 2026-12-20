"""SIRALAMA #28 (KİTAP, 7 Aralık 18:30; Enes: ilk sıralama klasikler olsun): KLASİK KOKTEYLLER: EN HAFİFTEN EN SERTE. Son: YB5_komur."""
import os, shutil
import kk_kisa as K; K.setup("kitap")
import kk
from kk_formats import *
from bold import art_coupe, art_rocks
from kk4 import art_coupe_cherry
from kk5 import art_martini
from kk7 import art_margarita
import mule
OUT = "/home/claude/kk-gorseller/klasikler-hafiften-serte/v2/"
kk.TOTAL = 5


def art_mule():
    L = Image.new("RGBA", (int(560 * S), int(520 * S)), (0, 0, 0, 0))
    mule.mug(L, int(250 * S), int(150 * S), S)
    a = np.asarray(L).copy(); m = (a[..., 0] == 8) & (a[..., 1] == 5) & (a[..., 2] == 4); a[m] = 0
    return Image.fromarray(a).crop(Image.fromarray(a).getbbox())


import numpy as np
g = [art_mule(), art_coupe((236, 232, 180)), art_rocks((196, 40, 36), peel=True), art_margarita(),
     art_coupe_cherry((150, 56, 30)), art_martini(spoon=False)]
names = ["MOSCOW MULE", "DAIQUIRI", "NEGRONI", "MARGARITA", "MANHATTAN", "MARTINI"]
rank_cover("KLASİK KOKTEYLLER:", "EN HAFİFTEN EN SERTE", "bir bardakta ne kadar alkol var?",
           "MARGARITA, NEGRONI'DEN SERT.", g, names, OUT + "01.jpg", series=28, extra_w=95)
M = 32.0
rows = [(1, g[0], "MOSCOW MULE", "YAKLAŞIK %10 ALKOL", 10.3 / M, "1 ölçü votkaya neredeyse 3 ölçü zencefilli gazoz. Bardak uzun, alkol seyrek."),
        (2, g[1], "DAIQUIRI", "YAKLAŞIK %21 ALKOL", 21.0 / M, "Rom, lime ve şeker. Çalkalarken eriyen buz bolca su katıyor; düz romun yarısı kadar sert."),
        (3, g[2], "NEGRONI", "YAKLAŞIK %22 ALKOL", 22.5 / M, "Sert bilinir ama üçte ikisi hafif içkiler: Campari (~%25) ve tatlı vermut (~%16)."),
        (4, g[3], "MARGARITA", "YAKLAŞIK %26 ALKOL", 25.9 / M, "Tekilanın yanına bi de ~%40'lık portakal likörü giriyor. Ferah içiliyor ama Negroni'den sert."),
        (5, g[4], "MANHATTAN", "YAKLAŞIK %28 ALKOL", 27.6 / M, "5 ölçü viskiye 2 ölçü tatlı vermut. Karıştırıldığı için az sulanıyor."),
        (6, g[5], "MARTINI", "YAKLAŞIK %31 ALKOL", 30.7 / M, "6 ölçü cine 1 ölçü kuru vermut. Neredeyse saf cin; listenin en serti.")]
rank_page(2, rows[0:2], OUT + "02.jpg")
rank_page(3, rows[2:4], OUT + "03.jpg")
rank_page(4, rows[4:6], OUT + "04.jpg")
os.chdir(OUT); K.finish("komur", "kitap", "RK", ai=False); shutil.move("RK_05.jpg", "05.jpg")
print("ok")
