"""SIRALAMA #37 (TARİF, 12 Aralık 12:30): VİSKİLİ KOKTEYLLER: EN HAFİFTEN EN SERTE. Son: TARIF5_bordo.
Hesap (posted.json rankings kaydında da; paylaşımda ölçü YOK): viski %40, Islay malt %43, Campari %25, tatlı vermut %16, Drambuie %40;
buzlu bardakta hazırlanan +%10 su, çalkalanan +%27, karıştırılan +%20.
Viski kola 50 viski + 120 kola x1.10 -> %10,7 (1:2 %12,1, 1:3 %9,1) · Whiskey Sour IBA 45/25/20 yumurtasız x1.27 -> %15,7 (yumurta akılı %12,9)
Penicillin IBA 60 harman viski + 7,5 Islay + 22,5 limon + 22,5 bal-zencefil x1.27 -> %19,1 · Boulevardier IBA 45/30/30 x1.20 -> %24,0
Manhattan IBA 50/20 x1.20 -> %27,6 · Rusty Nail IBA 45 viski + 25 Drambuie x1.20 -> %33,3. Manhattan / viski kola = 2,3-3,0."""
import os, shutil
import kk_kisa as K; K.setup("tarif")
import kk
from kk_formats import *
from bold import art_rocks
from kk4 import art_coupe_cherry
from kk5 import art_sour
from kk6 import art_cola_glass
from kk7 import art_blv
OUT = "/home/claude/kk-gorseller/viskililer-hafiften-serte/v1/"
os.makedirs(OUT, exist_ok=True)
kk.TOTAL = 5

g = [art_cola_glass(), art_sour(), art_rocks((236, 196, 96), peel=True), art_blv(), art_coupe_cherry((150, 56, 30)), art_rocks((176, 96, 34))]
names = ["VİSKİ KOLA", "WHISKEY SOUR", "PENICILLIN", "BOULEVARDIER", "MANHATTAN", "RUSTY NAIL"]
if __name__ == "__main__":
    rank_cover("VİSKİLİ KOKTEYLLER:", "EN HAFİFTEN EN SERTE", "aynı viski, bambaşka sonuç: bardakta ne kadar alkol var?",
               "MANHATTAN, VİSKİ KOLANIN 2 KATINDAN SERT.", g, names, OUT + "01.jpg", series=37, extra_w=60)
    M = 35.0
    rows = [(1, g[0], "VİSKİ KOLA", "YAKLAŞIK %11 ALKOL", 10.7 / M, "Bardağın çoğu kola ve buz; viski iyice seyrelir. Listenin en hafifi."),
            (2, g[1], "WHISKEY SOUR", "YAKLAŞIK %16 ALKOL", 15.7 / M, "Viski, limon, şeker; buzla çalkalanır. Yumurta akısı katarsan biraz daha hafifler."),
            (3, g[2], "PENICILLIN", "YAKLAŞIK %19 ALKOL", 19.1 / M, "İskoç viskisi, limon, bal ve zencefil; üstüne birkaç damla isli viski."),
            (4, g[3], "BOULEVARDIER", "YAKLAŞIK %24 ALKOL", 24.0 / M, "Negroni'nin viskili kardeşi: viski, Campari, tatlı vermut. Meyve suyu yok."),
            (5, g[4], "MANHATTAN", "YAKLAŞIK %28 ALKOL", 27.6 / M, "Viski ve tatlı vermut, buzla karıştırılır. Viski kolanın 2 katından sert."),
            (6, g[5], "RUSTY NAIL", "YAKLAŞIK %33 ALKOL", 33.3 / M, "Viski ve ballı viski likörü Drambuie. İkisi de sert; listenin en serti.")]
    rank_page(2, rows[0:2], OUT + "02.jpg")
    rank_page(3, rows[2:4], OUT + "03.jpg")
    rank_page(4, rows[4:6], OUT + "04.jpg")
    os.chdir(OUT); K.finish("bordo", "tarif", "RK"); shutil.move("RK_05.jpg", "05.jpg")
    print("ok")
