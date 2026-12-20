"""SIRALAMA #41 (TARİF, 15 Aralık 12:30): SHAKER'SIZ KOKTEYLLER: EN HAFİFTEN EN SERTE. Son: TARIF5_bordo.
Hepsi bardakta yapılır (shaker yok; 'ekipmanım yok' itirazı). Hesap önceki SIRALAMA kayıtlarıyla aynı (posted.json rankings):
Mimosa IBA 75+75, buzsuz -> %6.0 (#29) · Cin Tonik 50 cin + 150 tonik x1.10 -> %9.1 (#35) · Screwdriver 50 votka + 100 portakal x1.10
-> %12.1 (#33) · Dark 'n' Stormy IBA 60 rom + 100 zencefilli gazoz x1.10 -> %13.6 (#39) · Negroni IBA 30/30/30 buz üstünde karıştırılır
x1.20 -> %22.5 (#28) · Black Russian IBA 50 votka + 20 kahve likörü x1.20 -> %28.6 (Kahlúa %16: %27.6) (#33).
Kanca: Negroni / Screwdriver = 22.5/12.1 = 1.86 -> 'neredeyse 2 katı'. Paylaşımda ölçü YOK."""
import os, shutil
import kk_kisa as K; K.setup("tarif")
import kk
from kk_formats import *
from bold import art_rocks
from kk3 import art_flute
from kk8 import art_dns
from rk_votka import art_tall
OUT = "/home/claude/kk-gorseller/shakersiz-hafiften-serte/v1/"
os.makedirs(OUT, exist_ok=True)
kk.TOTAL = 5

g = [art_flute((248, 168, 60), twist=False), art_tall((222, 236, 226), "lime"), art_tall((246, 150, 36), "orange"), art_dns(),
     art_rocks((196, 40, 36), peel=True), art_rocks((54, 30, 20))]
names = ["MIMOSA", "CİN TONİK", "SCREWDRIVER", "DARK 'N' STORMY", "NEGRONI", "BLACK RUSSIAN"]

if __name__ == "__main__":
    rank_cover("SHAKER'SIZ KOKTEYLLER:", "EN HAFİFTEN EN SERTE", "hepsi bardakta yapılır, shaker gerekmez",
               "NEGRONI, VOTKA PORTAKALIN NEREDEYSE 2 KATI SERT.", g, names, OUT + "01.jpg", series=41, extra_w=60)
    M = 32.0
    rows = [(1, g[0], "MIMOSA", "YAKLAŞIK %6 ALKOL", 6.0 / M, "Köpüklü şarap ve portakal suyu, buzsuz kadehte. Önce köpüklü, sonra portakal suyu."),
            (2, g[1], "CİN TONİK", "YAKLAŞIK %9 ALKOL", 9.1 / M, "Cin ve tonik, ağzına kadar buzlu bardakta. Az buz daha çok sulandırır."),
            (3, g[2], "SCREWDRIVER", "YAKLAŞIK %12 ALKOL", 12.1 / M, "Bizim votka portakal: votka ve portakal suyu, buzlu bardakta."),
            (4, g[3], "DARK 'N' STORMY", "YAKLAŞIK %14 ALKOL", 13.6 / M, "Zencefilli gazoz ve koyu rom; rom en üste dökülür, bulut gibi süzülür."),
            (5, g[4], "NEGRONI", "YAKLAŞIK %22 ALKOL", 22.5 / M, "Cin, Campari, tatlı vermut; buzlu bardakta kaşıkla karıştır. Meyve suyu yok."),
            (6, g[5], "BLACK RUSSIAN", "YAKLAŞIK %29 ALKOL", 28.6 / M, "Votka ve kahve likörü, buzun üstünde karıştırılır. Tatlı ama listenin en serti.")]
    rank_page(2, rows[0:2], OUT + "02.jpg")
    rank_page(3, rows[2:4], OUT + "03.jpg")
    rank_page(4, rows[4:6], OUT + "04.jpg")
    os.chdir(OUT); K.finish("bordo", "tarif", "RK"); shutil.move("RK_05.jpg", "05.jpg")
    print("ok")
