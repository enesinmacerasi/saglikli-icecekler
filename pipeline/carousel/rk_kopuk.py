"""SIRALAMA #29 (TARİF, 8 Aralık 12:30): YILBAŞI KÖPÜKLÜLERİ: EN HAFİFTEN EN SERTE. Son: TARIF5_bordo."""
import os, shutil
import kk_kisa as K; K.setup("tarif")
import kk
from kk_formats import *
from kk3 import art_flute
from kk4 import art_wineglass, art_coupe_cherry
OUT = "/home/claude/kk-gorseller/kopukluler-hafiften-serte/v2/"
kk.TOTAL = 5
g = [art_flute((248, 168, 60), twist=False),        # Mimosa
     art_flute((250, 196, 150), twist=False),       # Bellini
     art_wineglass((244, 110, 30), orange=True, ice=True),  # Aperol Spritz
     art_flute((176, 40, 70), twist=False),         # Kir Royale
     art_flute((240, 226, 160), twist=True),        # French 75
     art_coupe_cherry((222, 170, 80))]              # Şampanya Kokteyli
names = ["MIMOSA", "BELLINI", "SPRITZ", "KIR ROYALE", "FRENCH 75", "ŞAMPANYA KOKTEYLİ"]
rank_cover("YILBAŞI KÖPÜKLÜLERİ:", "EN HAFİFTEN EN SERTE", "bir kadehte ne kadar alkol var?",
           "FRENCH 75, DÜZ ŞAMPANYADAN SERT.", g, names, OUT + "01.jpg", series=29)
M = 16.0
rows = [(1, g[0], "MIMOSA", "YAKLAŞIK %6 ALKOL", 6.0 / M, "Yarısı portakal suyu. Şampanyanın alkolü ikiye bölünüyor, listenin en hafifi bu."),
        (2, g[1], "BELLINI", "YAKLAŞIK %8 ALKOL", 8.0 / M, "Üçte biri şeftali püresi. Buz yok, sulanmıyor; o yüzden Mimosa'dan bi tık sert."),
        (3, g[2], "APEROL SPRITZ", "YAKLAŞIK %9 ALKOL", 8.8 / M, "Aperol'ün kendisi yaklaşık %11. Üstüne soda ve buz gelince bi kadeh şaraptan hafif kalıyor."),
        (4, g[3], "KIR ROYALE", "YAKLAŞIK %12 ALKOL", 12.4 / M, "9 ölçü şampanyaya 1 ölçü frenk üzümü likörü. Neredeyse düz şampanya kadar sert."),
        (5, g[4], "FRENCH 75", "YAKLAŞIK %14 ALKOL", 14.1 / M, "Limona ve şekere aldanma: içinde 3 cl cin var. Düz şampanyadan (%12) sert."),
        (6, g[5], "ŞAMPANYA KOKTEYLİ", "YAKLAŞIK %15 ALKOL", 14.8 / M, "Şeker küpü, bitter, 1 ölçü konyak, 9 ölçü şampanya. Hiç sulanmıyor; listenin en serti.")]
rank_page(2, rows[0:2], OUT + "02.jpg")
rank_page(3, rows[2:4], OUT + "03.jpg")
rank_page(4, rows[4:6], OUT + "04.jpg")
os.chdir(OUT); K.finish("bordo", "tarif", "RK"); shutil.move("RK_05.jpg", "05.jpg")
print("ok")
