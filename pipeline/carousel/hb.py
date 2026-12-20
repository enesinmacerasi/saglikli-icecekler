"""Viski Soda / Highball (komur, #38, KİTAP karuseli, YAPAY ZEKA günü, VS formatı) – barmen notu: sodadan sonra kaşıkla bir kez, çok karıştırma.
Kaynak: whiskyadvocate.com 'Build your best highball' (viskiyi buzla karıştır, sodayı yavaşça ekle, 1-2 kez nazikçe karıştır:
'doesn't agitate the ingredients and lose bubbles'; soğutulmuş soda daha iyi); punchdrink.com 'Understanding Japanese-style bartending'
(gazı korumanın yolu sodayı buza çarptırmadan dökmek; viski ve su önceden soğuk); talesofthecocktail.org (Japon highball geleneği, soğuk bardak).
5 sayfa: vs_cover, malzemeler, neden, tarif kartı, KK5AI (e-kitaplar + %20)."""
import os, sys, random, math
import kk_kisa as K; K.setup("kitap")
import kk
from kk_formats import *
from kk7 import ice_cube, art_soda_bottle
from bold import art_bottle, art_wheel
OUT = "/home/claude/kk-gorseller/viski-soda/v1/"
os.makedirs(OUT, exist_ok=True)
P = PALETTES["komur"]
HB = (232, 190, 112); HB_FLAT = (206, 170, 110)
LEM_R, LEM_F, LEM_L = (220, 190, 30), (246, 226, 80), (255, 244, 170)


def art_hb(fizzy=True, k=1.0, swirl=False, spoon=False):
    s = S * k; L_ = Image.new("RGBA", (int(560 * s), int(900 * s)), (0, 0, 0, 0)); d = ImageDraw.Draw(L_)
    x0, x1, top, bot = 100 * s, 460 * s, 160 * s, 860 * s
    lt = top + 70 * s
    d.rectangle((x0 + 12 * s, lt, x1 - 12 * s, bot - 30 * s), fill=HB if fizzy else HB_FLAT)
    rr = random.Random(5)
    cubes = [(180, 260), (330, 250), (250, 370), (390, 380), (170, 480), (320, 500), (240, 610), (390, 620), (170, 720), (320, 740)]
    for (cx, cy) in cubes:
        ice_cube(d, cx * s, cy * s, 62 * s, rr.uniform(-.4, .4), fill=(250, 238, 214), edge=(255, 255, 255))
    for _ in range(90 if fizzy else 6):
        x = rr.uniform(x0 + 30 * s, x1 - 30 * s); y = rr.uniform(lt + 20 * s, bot - 50 * s); rb = rr.uniform(3, 8) * s
        d.ellipse((x - rb, y - rb, x + rb, y + rb), outline=(255, 255, 255), width=int(2 * s))
    if swirl:  # uzun uzun karıştırma: dönen oklar
        for j in range(3):
            yy = (330 + j * 170) * s
            d.arc((150 * s, yy - 50 * s, 410 * s, yy + 50 * s), 20, 330, fill=CREAM, width=int(10 * s))
            d.polygon([(400 * s, yy - 40 * s), (430 * s, yy - 10 * s), (390 * s, yy), ], fill=CREAM)
    if spoon or swirl:
        d.line((300 * s, 0, 280 * s, 760 * s), fill=(214, 218, 224), width=int(14 * s))
        d.ellipse((262 * s, 730 * s, 300 * s, 790 * s), fill=(214, 218, 224))
    if spoon:  # tek tur: alttan yukarı tek ok
        d.line((380 * s, 720 * s, 380 * s, 520 * s), fill=CREAM, width=int(12 * s))
        d.polygon([(354 * s, 530 * s), (406 * s, 530 * s), (380 * s, 485 * s)], fill=CREAM)
    w = art_wheel(LEM_R, LEM_F, LEM_L, r=int(80 * k), seg=8, seed=3)
    w = w.crop((0, 0, w.width, w.height // 2 + 4 * S))
    L_.alpha_composite(w.rotate(-20, expand=True), (int(370 * s), int(95 * s)))
    d = ImageDraw.Draw(L_)
    d.line([(x0, top), (x0 + 12 * s, bot), (x1 - 12 * s, bot), (x1, top)], fill=CREAM, width=int(11 * s))
    d.rectangle((x0 + 12 * s, bot - 34 * s, x1 - 12 * s, bot), fill=(240, 228, 210))
    d.ellipse((x0, top - 22 * s, x1, top + 22 * s), outline=CREAM, width=int(8 * s))
    d.line((x0 + 40 * s, top + 60 * s, x0 + 52 * s, bot - 120 * s), fill=(255, 255, 250), width=int(12 * s))
    return L_


def art_icepile():
    L_ = Image.new("RGBA", (760 * S, 560 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L_)
    rr = random.Random(9)
    for (x, y, r) in [(150, 440, 100), (330, 460, 110), (520, 450, 100), (650, 470, 80), (240, 300, 100), (430, 310, 105), (590, 330, 85), (340, 160, 95), (500, 180, 80)]:
        ice_cube(d, x * S, y * S, r * S, rr.uniform(-.5, .5), fill=(214, 236, 244))
    return L_


os.chdir(OUT)
vs_cover(P, "VİSKİ SODAYI", "ÇOK KARIŞTIRMA.", art_hb(False, swirl=True), art_hb(True), "UZUN UZUN KARIŞTIRILMIŞ", "KAŞIKLA BİR KEZ",
         "gazı kaçar, yavanlaşır", "kabarcıklar yerinde", "01.jpg", series=38)
if "cover" in sys.argv: sys.exit()
K.parts_page(P, [(art_bottle((206, 132, 44), glass=(230, 190, 140), label="VİSKİ", cap=(30, 30, 30), h=640), "VİSKİ", "Harman (blended) İskoç viskisi de olur, Japon viskisi de."),
                 (art_soda_bottle((226, 236, 240), label="SODA", cap=(60, 120, 180)), "SODA", "Buzdolabında soğumuş, yeni açılmış şişe; gazı bol olsun."),
                 (art_icepile(), "BOL BUZ", "Uzun bardağı ağzına kadar dolduracak kadar buz.")], "02.jpg",
             title=("İÇİMDE", "ÜÇ ŞEY VAR."))
K.story_page(P, ["GAZ, KAŞIKLA", "KAÇAR."], art_hb(True, spoon=True),
             [("Her karıştırış sodayı çalkalar; kabarcıklar yüzeye çıkıp kaçar, içki yavanlaşır.", 0),
              ("Viskiyi önce buzla karıştırıp soğut; soğuk sodayı buza çarptırmadan yavaşça dök.", 1)],
             "03.jpg", disc_col=(250, 220, 160))
recipe_page(P, "komur", "VİSKİ SODA", ["Viski", "Soğuk soda", "Bol buz", "Limon kabuğu (isteğe göre)"],
            "Sodayı ekledikten sonra kaşıkla sadece", "bir kez, alttan yukarı karıştır.", "04.jpg", idx=4)
K.finish("komur", "kitap", "HB", ai=True); os.replace("HB_05.jpg", "05.jpg")
print("ok")
