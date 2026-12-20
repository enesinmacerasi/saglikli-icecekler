"""SIRALAMA #45 (TARİF, 19 Aralık 12:30): HERKESİN BİLDİĞİ İÇKİLER: EN HAFİFTEN EN SERTE. Son: TARIF5_bordo.
Hesap (posted.json rankings; paylaşımda ölçü YOK): Bira ~%5 (standart lager) · Cin Tonik %9.1 (#35) · Votka Portakal %12.1 (#33) ·
Kırmızı Şarap ~%13 · Sulu Rakı: rakı %45 (karekod.org/blog/raki-alkol-oranlari), bardağın 1/3'ü ya da 1/2'si rakı, gerisi su/buz
(turkeytravelplanner.com/details/Food/raki-drinking.html), buz suyu +%10 -> %13.6-20.5 · Sek Viski ~%40.
Kanca: en sulu hâliyle bile (%13.6) şarap (%13) altına inmiyor."""
import os, shutil
import kk_kisa as K; K.setup("tarif")
import kk
from kk_formats import *
from bold import art_rocks
from kk4 import art_wineglass
from rk_votka import art_tall
from reel_party import pint
OUT = "/home/claude/kk-gorseller/bilinen-ickiler-hafiften-serte/v1/"
os.makedirs(OUT, exist_ok=True)
kk.TOTAL = 5


def art_raki():
    """ince uzun rakı bardağı: süt beyazı, iki buz"""
    s = S; L = Image.new("RGBA", (int(420 * s), int(900 * s)), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    x0, x1, top, bot = 70 * s, 350 * s, 60 * s, 860 * s; lt = top + 110 * s
    d.rectangle((x0 + 8 * s, lt, x1 - 8 * s, bot - 34 * s), fill=(224, 230, 232))
    d.ellipse((x0 + 8 * s, lt - 18 * s, x1 - 8 * s, lt + 18 * s), fill=(242, 246, 246))
    for cx, cy, a in ((150, 270, .2), (262, 330, -.35)):
        r = 62 * s; p = [(cx * s + r * math.cos(a + i * math.pi / 2), cy * s + r * math.sin(a + i * math.pi / 2)) for i in range(4)]
        d.polygon(p, fill=(250, 252, 252)); d.line(p + [p[0]], fill=(196, 208, 214), width=int(6 * s))
    d.line([(x0, top), (x0, bot), (x1, bot), (x1, top)], fill=CREAM, width=int(11 * s))
    d.rectangle((x0, bot - 34 * s, x1, bot), fill=(240, 228, 210))
    d.ellipse((x0, top - 18 * s, x1, top + 18 * s), outline=CREAM, width=int(8 * s))
    d.line((x0 + 34 * s, top + 160 * s, x0 + 34 * s, bot - 120 * s), fill=(255, 255, 255), width=int(12 * s))
    return L


g = [pint(.8, .8, .3, 3.0), art_tall((222, 236, 226), "lime"), art_tall((246, 150, 36), "orange"),
     art_wineglass((140, 20, 44), orange=False, ice=False), art_raki(), art_rocks((206, 126, 44), cube=False)]
names = ["BİRA", "CİN TONİK", "VOTKA PORTAKAL", "KIRMIZI ŞARAP", "SULU RAKI", "SEK VİSKİ"]

if __name__ == "__main__":
    rank_cover("HERKESİN BİLDİĞİ İÇKİLER:", "EN HAFİFTEN EN SERTE", "bardaktaki hâliyle: yudumda ne kadar alkol var?",
               "SULU RAKI, ŞARAPTAN SERT.", g, names, OUT + "01.jpg", series=45, extra_w=50)
    M = 42.0
    rows = [(1, g[0], "BİRA", "YAKLAŞIK %5 ALKOL", 5 / M, "Listenin en hafifi. Ama bardağı büyük: hızlı içersen o da çarpar."),
            (2, g[1], "CİN TONİK", "YAKLAŞIK %9 ALKOL", 9.1 / M, "Cin ve tonik, ağzına kadar buzlu bardakta. Tonik cini epey seyreltir."),
            (3, g[2], "VOTKA PORTAKAL", "YAKLAŞIK %12 ALKOL", 12.1 / M, "Votka ve portakal suyu, buzlu bardakta. Tatlı gelir ama şaraba çok yakın."),
            (4, g[3], "KIRMIZI ŞARAP", "YAKLAŞIK %13 ALKOL", 13 / M, "Kadehe olduğu gibi girer, sulandıran bir şey yok."),
            (5, g[4], "SULU RAKI", "YAKLAŞIK %14-20 ALKOL", 17 / M, "Şişede yaklaşık %45. Alışıldık su ve buzla şarabın altına inmez; az suyla %20'yi bulur."),
            (6, g[5], "SEK VİSKİ", "YAKLAŞIK %40 ALKOL", 40 / M, "Su yok, buz yok: şişede neyse bardakta da o. Yavaş yudumla.")]
    rank_page(2, rows[0:2], OUT + "02.jpg")
    rank_page(3, rows[2:4], OUT + "03.jpg")
    rank_page(4, rows[4:6], OUT + "04.jpg")
    os.chdir(OUT); K.finish("bordo", "tarif", "RK"); shutil.move("RK_05.jpg", "05.jpg")
    print("ok")
