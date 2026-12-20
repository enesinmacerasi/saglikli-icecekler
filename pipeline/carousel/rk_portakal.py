"""SIRALAMA #42 (TARİF, 16 Aralık 12:30): PORTAKALLI KOKTEYLLER: EN HAFİFTEN EN SERTE. Son: TARIF5_komur.
Portakal suyu, portakal likörü ya da acı portakallı Aperol'lü 6 kokteyl. Hesap önceki SIRALAMA kayıtlarıyla aynı (posted.json rankings):
Mimosa IBA 75+75 buzsuz -> %6.0 (#29) · Aperol Spritz IBA 90 prosecco + 60 Aperol + ~30 soda x1.10 -> %8.8 (#29)
Tequila Sunrise IBA 45 tekila + 90 portakal + 15 grenadin, buzlu bardak x1.10 -> 18/165 = %10.9 (yeni; IBA ölçüleri ts.py kaydında)
Screwdriver 50 votka + 100 portakal x1.10 -> %12.1 (#33) · Cosmopolitan IBA 40/15/15/30 x1.27 -> %17.3 (#33)
Margarita IBA 50/20/15 x1.27 -> %25.9 (#28). Kanca: Sunrise %10.9 < Screwdriver %12.1 (tekila sert sanılır; votka portakalda
oran daha yüksek). Paylaşımda ölçü YOK."""
import os, shutil
import kk_kisa as K; K.setup("tarif")
import kk
from kk_formats import *
from kk3 import art_flute
from kk4 import art_wineglass
from kk5 import art_martini
from kk7 import art_margarita
from rk_votka import art_tall
from ts import art_ts
OUT = "/home/claude/kk-gorseller/portakallilar-hafiften-serte/v1/"
os.makedirs(OUT, exist_ok=True)
kk.TOTAL = 5

g = [art_flute((248, 168, 60), twist=False), art_wineglass((244, 110, 30), orange=True, ice=True), art_ts(False),
     art_tall((246, 150, 36), "orange"), art_martini((232, 70, 110), spoon=False, olives=False), art_margarita()]
names = ["MIMOSA", "APEROL SPRITZ", "TEQUILA SUNRISE", "SCREWDRIVER", "COSMOPOLITAN", "MARGARITA"]

if __name__ == "__main__":
    rank_cover("PORTAKALLI KOKTEYLLER:", "EN HAFİFTEN EN SERTE", "portakal suyu, portakal likörü ya da Aperol",
               "TEQUILA SUNRISE, VOTKA PORTAKALDAN HAFİF.", g, names, OUT + "01.jpg", series=42, extra_w=60)
    M = 30.0
    rows = [(1, g[0], "MIMOSA", "YAKLAŞIK %6 ALKOL", 6.0 / M, "Köpüklü şarap ve portakal suyu, buzsuz kadehte. Önce köpüklü, sonra portakal suyu."),
            (2, g[1], "APEROL SPRITZ", "YAKLAŞIK %9 ALKOL", 8.8 / M, "Prosecco, acı portakallı Aperol ve soda; bol buzlu kadehte, portakal dilimiyle."),
            (3, g[2], "TEQUILA SUNRISE", "YAKLAŞIK %11 ALKOL", 10.9 / M, "Tekila, portakal suyu, en son grenadin. Adı sert ama bardak meyve suyuyla dolu."),
            (4, g[3], "SCREWDRIVER", "YAKLAŞIK %12 ALKOL", 12.1 / M, "Bizim votka portakal: votka ve portakal suyu, buzlu bardakta. Sunrise'tan biraz sert."),
            (5, g[4], "COSMOPOLITAN", "YAKLAŞIK %17 ALKOL", 17.3 / M, "Limonlu votka, portakal likörü, lime ve kızılcık; çalkalanır, kadehe süzülür."),
            (6, g[5], "MARGARITA", "YAKLAŞIK %26 ALKOL", 25.9 / M, "Tekila, portakal likörü ve lime. Meyve suyu yok, listenin en serti.")]
    rank_page(2, rows[0:2], OUT + "02.jpg")
    rank_page(3, rows[2:4], OUT + "03.jpg")
    rank_page(4, rows[4:6], OUT + "04.jpg")
    os.chdir(OUT); K.finish("komur", "tarif", "RK"); shutil.move("RK_05.jpg", "05.jpg")
    print("ok")
