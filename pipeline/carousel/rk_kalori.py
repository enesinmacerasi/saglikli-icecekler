"""SIRALAMA #46 (TARİF, 20 Aralık 12:30): KOKTEYLLER: EN AZ KALORİLİDEN EN ÇOK KALORİLİYE. Son: TARIF5_komur.
Tek kaynak: MedlinePlus (ABD Ulusal Tıp Kütüphanesi) alkollü içecek kalori tablosu, medlineplus.gov/ency/patientinstructions/000886.htm
(standart bardak): votka 97 (soda 0) · kırmızı şarap 125 · Mojito 143 · Margarita 168 · votka tonik 189 · Piña Colada 380.
Kanca 380/97 = 3,9. Kontrol hesabı (etanol 7 kcal/g, IBA): votka ~110, Margarita ~178; sıra uçlarda aynı. Paylaşımda ölçü YOK."""
import os, shutil
import kk_kisa as K; K.setup("tarif")
import kk
from kk_formats import *
from kk4 import art_wineglass
from kk5 import art_hurricane
from kk7 import art_margarita
from mj_art import art_highball
from rk_votka import art_tall
OUT = "/home/claude/kk-gorseller/kalori-siralamasi/v1/"
os.makedirs(OUT, exist_ok=True)
kk.TOTAL = 5
g = [art_tall((226, 236, 240), "lime"), art_wineglass((140, 20, 44), orange=False, ice=False), art_highball(), art_margarita(),
     art_tall((236, 238, 214), "lime"), art_hurricane()]
names = ["VOTKA SODA", "KIRMIZI ŞARAP", "MOJITO", "MARGARITA", "VOTKA TONİK", "PIÑA COLADA"]
if __name__ == "__main__":
    rank_cover("KOKTEYLLER: EN AZ KALORİLİDEN", "EN ÇOK KALORİLİYE", "bir bardakta yaklaşık kaç kalori var?",
               "1 PIÑA COLADA, NEREDEYSE 4 VOTKA SODA EDER.", g, names, OUT + "01.jpg", series=46, extra_w=50)
    M = 400.0
    rows = [(1, g[0], "VOTKA SODA", "YAKLAŞIK 95 KALORİ", 97 / M, "Sodada kalori yok; hepsi votkanın alkolünden geliyor."),
            (2, g[1], "KIRMIZI ŞARAP", "YAKLAŞIK 125 KALORİ", 125 / M, "Bir kadeh. Sek şarapta şeker az, kalorinin çoğu yine alkol."),
            (3, g[2], "MOJITO", "YAKLAŞIK 145 KALORİ", 143 / M, "Rom, lime, nane, soda ve biraz şeker. Soda sayesinde hafif kalır."),
            (4, g[3], "MARGARITA", "YAKLAŞIK 170 KALORİ", 168 / M, "Tekilanın yanına portakal likörü de girer: hem alkol hem şeker."),
            (5, g[4], "VOTKA TONİK", "YAKLAŞIK 190 KALORİ", 189 / M, "Votka sodanın neredeyse 2 katı. Çünkü tonik acı gelir ama şekerlidir."),
            (6, g[5], "PIÑA COLADA", "YAKLAŞIK 380 KALORİ", 380 / M, "Şekerli hindistan cevizi kreması ve ananas: içki değil, neredeyse tatlı.")]
    rank_page(2, rows[0:2], OUT + "02.jpg"); rank_page(3, rows[2:4], OUT + "03.jpg"); rank_page(4, rows[4:6], OUT + "04.jpg")
    os.chdir(OUT); K.finish("komur", "tarif", "RK"); shutil.move("RK_05.jpg", "05.jpg")
    print("ok")
