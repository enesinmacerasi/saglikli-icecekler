"""Eggnog (komur, #32, KİTAP karuseli, DERGİ KAPAĞI, YILBAŞI sonu) – 5 sayfa: kapak, malzemeler, hikâye (1826 West Point 'Eggnog İsyanı'), tarif, YB5.
Kaynak: army.mil 'The Eggnog Riot' (19 öğrenci + 1 asker yargılandı, 11'i atıldı); history.com 'When Eggnog Sparked a Riot at West Point';
Wikipedia 'Eggnog riot' (24-25 Aralık 1826, ~70 öğrenci karıştı, viski + rom gizlice sokuldu, Thayer'in içki yasağı)."""
import sys
import kk_kisa as K; K.setup("kitap")
from kk8 import *
from kk_formats import mag_cover
P = PALETTES["komur"]
NOG = (244, 222, 160); NOG_L = (252, 240, 200); NUT = (150, 96, 50); CIN = (150, 80, 40); CIN_D = (110, 56, 28)
PRE = sys.argv[1] if len(sys.argv) > 1 else "EG"


def nutmeg_dust(d, cx, y, w, s, n=40, seed=2):
    rr = random.Random(seed)
    for _ in range(n):
        x = cx + rr.uniform(-w, w) * s; yy = y + rr.uniform(-12, 12) * s; r = rr.uniform(3, 6) * s
        d.ellipse((x - r, yy - r, x + r, yy + r), fill=NUT)


def cin_stick(d, x, y, l, s, ang=-1.1):
    dx, dy = math.cos(ang) * l * s, math.sin(ang) * l * s
    d.line((x, y, x + dx, y + dy), fill=CIN, width=int(34 * s))
    d.line((x + 6 * s, y, x + dx + 6 * s, y + dy), fill=CIN_D, width=int(8 * s))


def art_eggnog(k=1.0, cin=True):
    """sapı kısa punch bardağı: kremsi sarı eggnog, köpük, muskat, tarçın çubuğu"""
    s = S * k; L = Image.new("RGBA", (int(720 * s), int(820 * s)), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    cx, top, bot = 360 * s, 220 * s, 640 * s
    if cin: cin_stick(d, cx + 80 * s, top + 120 * s, 330, s)
    d.chord((cx - 250 * s, top - 160 * s, cx + 250 * s, bot), 0, 180, fill=NOG)
    d.rectangle((cx - 250 * s, top - 10 * s, cx + 250 * s, (top - 160 * s + bot) / 2 + 4 * s), fill=NOG)
    d.ellipse((cx - 250 * s, top - 40 * s, cx + 250 * s, top + 40 * s), fill=NOG_L)
    nutmeg_dust(d, cx, top, 170, s)
    d.arc((cx - 250 * s, top - 160 * s, cx + 250 * s, bot), 0, 180, fill=CREAM, width=int(11 * s))
    d.line((cx - 250 * s, top - 40 * s, cx - 250 * s, top + 245 * s), fill=CREAM, width=int(11 * s))
    d.line((cx + 250 * s, top - 40 * s, cx + 250 * s, top + 245 * s), fill=CREAM, width=int(11 * s))
    d.ellipse((cx - 250 * s, top - 40 * s, cx + 250 * s, top + 40 * s), outline=CREAM, width=int(8 * s))
    d.rectangle((cx - 18 * s, bot - 10 * s, cx + 18 * s, bot + 90 * s), fill=CREAM)
    d.ellipse((cx - 150 * s, bot + 80 * s, cx + 150 * s, bot + 120 * s), fill=CREAM)
    d.arc((cx + 210 * s, top + 40 * s, cx + 330 * s, top + 220 * s), -80, 80, fill=CREAM, width=int(20 * s))  # kulp
    d.line((cx - 200 * s, top + 70 * s, cx - 170 * s, top + 240 * s), fill=(255, 252, 236), width=int(14 * s))
    return L


def art_shako(k=1.0):
    """19. yy. Amerikan askeri öğrenci şapkası (shako) + yanında eggnog kasesi"""
    s = S * k; L = Image.new("RGBA", (int(1000 * s), int(760 * s)), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.polygon([(120 * s, 150 * s), (440 * s, 120 * s), (470 * s, 560 * s), (100 * s, 590 * s)], fill=(44, 48, 66))
    d.polygon([(120 * s, 150 * s), (440 * s, 120 * s), (444 * s, 180 * s), (118 * s, 210 * s)], fill=(20, 22, 30))
    d.polygon([(100 * s, 520 * s), (470 * s, 495 * s), (470 * s, 560 * s), (100 * s, 590 * s)], fill=(20, 22, 30))
    d.chord((50 * s, 520 * s, 350 * s, 700 * s), 0, 180, fill=(14, 14, 18))
    d.polygon([(280 * s, 250 * s), (330 * s, 330 * s), (280 * s, 410 * s), (230 * s, 330 * s)], fill=(230, 180, 60))
    d.ellipse((255 * s, 305 * s, 305 * s, 355 * s), fill=(200, 140, 40))
    d.rounded_rectangle((262 * s, 30 * s, 302 * s, 130 * s), 18 * s, fill=(246, 234, 214))
    # eggnog kasesi
    cx, top = 740 * s, 430 * s
    d.chord((cx - 230 * s, top - 150 * s, cx + 230 * s, top + 230 * s), 0, 180, fill=NOG)
    d.ellipse((cx - 230 * s, top - 30 * s, cx + 230 * s, top + 30 * s), fill=NOG_L)
    nutmeg_dust(d, cx, top, 150, s, 30, 5)
    d.arc((cx - 230 * s, top - 150 * s, cx + 230 * s, top + 230 * s), 0, 180, fill=CREAM, width=int(10 * s))
    d.ellipse((cx - 230 * s, top - 30 * s, cx + 230 * s, top + 30 * s), outline=CREAM, width=int(8 * s))
    d.rectangle((cx - 70 * s, top + 225 * s, cx + 70 * s, top + 260 * s), fill=CREAM)
    cin_stick(d, cx - 160 * s, top - 10 * s, 200, s, -2.0)
    return L


def art_whisk_eggs():
    """yumurta + çırpılmış kremsi kase"""
    L = Image.new("RGBA", (700 * S, 600 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for (x, y) in [(170, 200), (330, 160)]:
        d.ellipse(((x - 95) * S, (y - 125) * S, (x + 95) * S, (y + 125) * S), fill=(248, 240, 226), outline=(222, 206, 180), width=6 * S)
        d.ellipse(((x - 60) * S, (y - 90) * S, (x - 20) * S, (y - 30) * S), fill=(255, 252, 244))
    d.chord((260 * S, 250 * S, 680 * S, 590 * S), 0, 180, fill=(236, 226, 200))
    d.ellipse((260 * S, 390 * S, 680 * S, 450 * S), fill=(250, 220, 120))
    return L


def art_milk():
    L = Image.new("RGBA", (700 * S, 700 * S), (0, 0, 0, 0))
    b = art_bottle((250, 248, 240), glass=(230, 236, 236), label="SÜT", h=560, cap=(60, 120, 200))
    L.alpha_composite(b, (0, 40 * S))
    c = art_can(k=.8, label="KREMA")
    L.alpha_composite(c, (300 * S, 220 * S))
    return L


def art_booze():
    L = Image.new("RGBA", (760 * S, 700 * S), (0, 0, 0, 0))
    L.alpha_composite(art_bottle((150, 80, 30), glass=(200, 150, 100), label="BURBON", h=600, cap=(30, 30, 30)), (0, 20 * S))
    L.alpha_composite(art_bottle((120, 56, 26), glass=(180, 120, 80), label="KONYAK", h=560, cap=(200, 170, 60), round_=True), (330 * S, 60 * S))
    return L


def backdrop_snow(img):
    d = ImageDraw.Draw(img, "RGBA")
    d.ellipse((380 * S, 420 * S, 1400 * S, 1440 * S), fill=(90, 80, 70, 120))
    rr = random.Random(11)
    for _ in range(160):
        x = rr.uniform(0, W); y = rr.uniform(260 * S, 1180 * S); r = rr.uniform(4, 11) * S
        if x < 640 * S and y < 640 * S: continue
        d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, rr.randint(70, 190)))


mag_cover(P, "32", "ARALIK 2026", "ÖZEL DOSYA", "Eggnog", "Askerî okulda", "isyan çıkardım.",
          art_eggnog(1.0), backdrop_snow, "Çiğ yumurta istemezsen ne yapmalı?", f"{PRE}_01.jpg")

K.parts_page(P, [(art_whisk_eggs(), "YUMURTA + ŞEKER", "Krem gibi olana dek çırp. Çiğ istemezsen sütle kısık ateşte koyulaştır, kaynatma."),
                 (art_milk(), "SÜT + KREMA", "Kremsi dokuyu bu ikisi verir; yağlı süt seç."),
                 (art_booze(), "BURBON YA DA KONYAK", "Rom da olur. Muskatı en son, taze rendele.")],
             f"{PRE}_02.jpg", title=("İÇİMDE", "ÜÇ PARÇA VAR."))

K.story_page(P, ["1826 NOELİ,", "WEST POINT."], art_shako(),
             [("Askerî okulda içki yasaktı. Öğrenciler Noel eggnog'u için gizlice viski soktu. ", 0),
              ("Gece isyana döndü: 19 öğrenci ve 1 asker yargılandı, 11'i okuldan atıldı.", 1)],
             f"{PRE}_03.jpg", disc_col=(246, 196, 84))

recipe_page(P, "komur", "EGGNOG", ["Yumurta", "Toz şeker", "Süt ve krema", "Burbon ya da konyak", "Taze muskat"],
            "Muskatı servisten hemen önce rendele;", "kokusu en çok o an çıkar.", f"{PRE}_04.jpg", idx=4)

K.finish("komur", "kitap", PRE, ai=False)
print("ok")
