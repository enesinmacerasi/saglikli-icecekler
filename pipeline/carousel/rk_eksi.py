"""SIRALAMA #31 (TARİF, 9 Aralık 12:30): EKŞİ KOKTEYLLER: EN HAFİFTEN EN SERTE. Son: TARIF5_bordo.
Hesap: IBA tarifleri; votka/cin/rom/viski/tekila/konyak %40, triple sec (Cointreau) %40; çalkalanan +%27 su, Collins buzlu bardakta +%10."""
import os, shutil, random
import kk_kisa as K; K.setup("tarif")
import kk
from kk_formats import *
from bold import art_coupe
from kk4 import art_collins
from kk5 import art_sour
from kk7 import art_margarita
from sc_art import art_sidecar
OUT = "/home/claude/kk-gorseller/eksiler-hafiften-serte/v1/"
kk.TOTAL = 5


def art_clover():
    L = art_coupe((214, 74, 104))
    d = ImageDraw.Draw(L); cx = L.width / 2; top = 120 * S
    d.ellipse((cx - 300 * S, top - 30 * S, cx + 300 * S, top + 30 * S), fill=(246, 214, 220))  # ince köpük
    rr = random.Random(2)
    for (x, y) in [(cx + 210 * S, top - 70 * S), (cx + 290 * S, top - 60 * S)]:  # ahududu
        d.ellipse((x - 42 * S, y - 46 * S, x + 42 * S, y + 46 * S), fill=(190, 30, 64))
        for _ in range(14):
            px = x + rr.uniform(-30, 30) * S; py = y + rr.uniform(-34, 34) * S
            d.ellipse((px - 9 * S, py - 9 * S, px + 9 * S, py + 9 * S), fill=(226, 70, 96))
    return L


g = [art_collins(), art_sour(), art_clover(), art_coupe((236, 232, 180)), art_sidecar(), art_margarita()]
names = ["TOM COLLINS", "WHISKEY SOUR", "CLOVER CLUB", "DAIQUIRI", "SIDECAR", "MARGARITA"]
if __name__ == "__main__":
    rank_cover("EKŞİ KOKTEYLLER:", "EN HAFİFTEN EN SERTE", "limonlu ve lime'lı klasikler: bardakta ne kadar alkol var?",
               "WHISKEY SOUR, DAIQUIRI'DEN HAFİF.", g, names, OUT + "01.jpg", series=31, extra_w=60)
    M = 30.0
    rows = [(1, g[0], "TOM COLLINS", "YAKLAŞIK %11 ALKOL", 10.9 / M, "1,5 ölçü cine 1 ölçü limon, yarım ölçü şurup ve 2 ölçü soda. Uzun bardak, buz, soda: alkol seyrek."),
            (2, g[1], "WHISKEY SOUR", "YAKLAŞIK %16 ALKOL", 15.7 / M, "Viski sert bilinir ama tarifte sadece 4,5 cl var; üstüne limon, şurup ve buzun suyu geliyor."),
            (3, g[2], "CLOVER CLUB", "YAKLAŞIK %18 ALKOL", 17.7 / M, "Cin, ahududu şurubu ve limon. Pembe ve masum görünür ama Whiskey Sour'dan sert."),
            (4, g[3], "DAIQUIRI", "YAKLAŞIK %21 ALKOL", 21.0 / M, "6 cl rom, az lime ve az şeker. Meyveli sanılır ama Whiskey Sour'dan daha çok alkol var."),
            (5, g[4], "SIDECAR", "YAKLAŞIK %24 ALKOL", 24.5 / M, "Konyağın yanına bi de ~%40'lık portakal likörü giriyor. Ekşi ailesinin sert kolu."),
            (6, g[5], "MARGARITA", "YAKLAŞIK %26 ALKOL", 25.9 / M, "Tekila ve portakal likörü, biraz da lime. Ferah içilir ama listenin en serti.")]
    rank_page(2, rows[0:2], OUT + "02.jpg")
    rank_page(3, rows[2:4], OUT + "03.jpg")
    rank_page(4, rows[4:6], OUT + "04.jpg")
    os.chdir(OUT); K.finish("bordo", "tarif", "RK"); shutil.move("RK_05.jpg", "05.jpg")
    print("ok")
