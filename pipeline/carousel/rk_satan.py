"""SIRALAMA #40 (TARİF, 14 Aralık 12:30): EN ÇOK SATANLAR: EN HAFİFTEN EN SERTE. Son: TARIF5_komur.
Liste: Drinks International 'The bestselling classic cocktails at the world's best bars 2025' (23 Ekim 2025): 1 Negroni,
2 Old Fashioned, 3 Margarita, 4 Espresso Martini, 5 Daiquiri, 6 Whiskey Sour, 7 Dry Martini, 8 Aperol Spritz. İlk 8'den 6'sı
(Old Fashioned su miktarı belirsiz, Daiquiri 13 Aralık romlularda vardı). Hesap önceki SIRALAMA kayıtlarıyla aynı (IBA; posted.json
rankings #28/#29/#31/#36): Aperol Spritz 90 prosecco + 60 Aperol + ~30 soda x1.10 -> %8.8 · Whiskey Sour 45/25/20 yumurtasız x1.27 -> %15.7
(yumurtalı %12.9) · Espresso Martini 50 votka + 30 kahve likörü + 30 espresso x1.27 -> %18.6 (Kahlúa %16: %17.8) · Negroni 30/30/30 x1.20
-> %22.5 · Margarita 50/20/15 x1.27 -> %25.9 · Martini 60/10 x1.20 -> %30.7. Paylaşımda ölçü YOK."""
import os, shutil
import kk_kisa as K; K.setup("tarif")
import kk
from kk_formats import *
from kk4 import art_wineglass
from kk5 import art_sour, art_martini
from kk3 import art_vglass
from bold import art_rocks
from kk7 import art_margarita
OUT = "/home/claude/kk-gorseller/en-cok-satanlar-hafiften-serte/v1/"
os.makedirs(OUT, exist_ok=True)
kk.TOTAL = 5

g = [art_wineglass((244, 110, 30), orange=True, ice=True), art_sour(), art_vglass(), art_rocks((196, 40, 36), peel=True),
     art_margarita(), art_martini(spoon=False)]
names = ["SPRITZ", "WHISKEY SOUR", "ESPRESSO MARTINI", "NEGRONI", "MARGARITA", "MARTINI"]

if __name__ == "__main__":
    rank_cover("EN ÇOK SATANLAR:", "EN HAFİFTEN EN SERTE", "dünyanın en iyi barlarında en çok satan klasikler",
               "TATLI ESPRESSO MARTINI, WHISKEY SOUR'DAN SERT.", g, names, OUT + "01.jpg", series=40)
    M = 32.0
    rows = [(1, g[0], "APEROL SPRITZ", "YAKLAŞIK %9 ALKOL", 8.8 / M, "Prosecco, Aperol ve soda; buzlu kadehte. Listenin en hafifi."),
            (2, g[1], "WHISKEY SOUR", "YAKLAŞIK %16 ALKOL", 15.7 / M, "Burbon, limon suyu, şeker şurubu; istersen yumurta akı. Ekşisi sertliğini yumuşatır."),
            (3, g[2], "ESPRESSO MARTINI", "YAKLAŞIK %18 ALKOL", 18.6 / M, "Votka, kahve likörü ve taze espresso; buzla sertçe çalkalanır. Tatlı görünür, sert çıkar."),
            (4, g[3], "NEGRONI", "YAKLAŞIK %22 ALKOL", 22.5 / M, "Cin, Campari, tatlı vermut; buzla karıştırılır. Dünyada en çok satan klasik."),
            (5, g[4], "MARGARITA", "YAKLAŞIK %26 ALKOL", 25.9 / M, "Tekila, portakal likörü, lime; kenarı tuzlu. Meyveli ama güçlü."),
            (6, g[5], "MARTINI", "YAKLAŞIK %31 ALKOL", 30.7 / M, "Cin ve kuru vermut; buzla karıştırılır. Seyrelten meyve suyu yok, en sert yudum.")]
    rank_page(2, rows[0:2], OUT + "02.jpg")
    rank_page(3, rows[2:4], OUT + "03.jpg")
    rank_page(4, rows[4:6], OUT + "04.jpg")
    os.chdir(OUT); K.finish("komur", "tarif", "RK"); shutil.move("RK_05.jpg", "05.jpg")
    print("ok")
