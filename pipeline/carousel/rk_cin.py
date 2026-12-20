"""SIRALAMA #35 (TARİF, 11 Aralık 12:30): CİNLİ KOKTEYLLER: EN HAFİFTEN EN SERTE. Son: TARIF5_bordo.
Hesap (posted.json rankings kaydında da): cin %40, Campari %25, tatlı vermut %16, kuru vermut %18, köpüklü şarap %12;
buzlu bardakta hazırlanan +%10 su, çalkalanan +%27, karıştırılan +%20.
Cin tonik 50 cin + 150 tonik (1:3); Tom Collins IBA 45/30/15/60 soda; French 75 IBA 30/15/15 + 60 köpüklü;
Gimlet 60 cin + 22,5 lime + 22,5 şurup (VinePair; lime cordial'lı eşit oranlı klasik ~%17, sıra aynı); Negroni IBA 30/30/30; Martini IBA 60/10."""
import os, shutil
import kk_kisa as K; K.setup("tarif")
import kk
from kk_formats import *
from bold import art_coupe, art_rocks
from kk3 import art_flute
from kk4 import art_collins
from kk5 import art_martini
from rk_votka import art_tall
OUT = "/home/claude/kk-gorseller/cinliler-hafiften-serte/v1/"
os.makedirs(OUT, exist_ok=True)
kk.TOTAL = 5

g = [art_tall((222, 236, 226), "lime"), art_collins(), art_flute((240, 220, 140), twist=True),
     art_coupe((214, 230, 170)), art_rocks((196, 40, 36), peel=True), art_martini((226, 232, 206), spoon=False, olives=True)]
names = ["CİN TONİK", "TOM COLLINS", "FRENCH 75", "GIMLET", "NEGRONI", "MARTINI"]
if __name__ == "__main__":
    rank_cover("CİNLİ KOKTEYLLER:", "EN HAFİFTEN EN SERTE", "ardıç kokulu klasikler: bardakta ne kadar alkol var?",
               "MARTINI, CİN TONİKTEN 3 KAT SERT.", g, names, OUT + "01.jpg", series=35, extra_w=60)
    M = 32.0
    rows = [(1, g[0], "CİN TONİK", "YAKLAŞIK %9 ALKOL", 9.1 / M, "Bardağın çoğu tonik; cin iyice seyrelir. Listenin en hafifi."),
            (2, g[1], "TOM COLLINS", "YAKLAŞIK %11 ALKOL", 10.9 / M, "Cin, limon, şeker ve soda. Uzun bardakta soda iyice seyreltir."),
            (3, g[2], "FRENCH 75", "YAKLAŞIK %14 ALKOL", 14.1 / M, "Köpüklü şarap hafif gösterir ama altında cin var."),
            (4, g[3], "GIMLET", "YAKLAŞIK %18 ALKOL", 18.0 / M, "Cine sadece lime ve şeker girer. Soda yok, sadece buzla çalkalanır."),
            (5, g[4], "NEGRONI", "YAKLAŞIK %22 ALKOL", 22.5 / M, "Cin, Campari, vermut: üçü de alkollü. İçinde meyve suyu yok."),
            (6, g[5], "MARTINI", "YAKLAŞIK %31 ALKOL", 30.7 / M, "Neredeyse sadece cin, biraz da kuru vermut. Cin tonikten 3 kat sert.")]
    rank_page(2, rows[0:2], OUT + "02.jpg")
    rank_page(3, rows[2:4], OUT + "03.jpg")
    rank_page(4, rows[4:6], OUT + "04.jpg")
    os.chdir(OUT); K.finish("bordo", "tarif", "RK"); shutil.move("RK_05.jpg", "05.jpg")
    print("ok")
