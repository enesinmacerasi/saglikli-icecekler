"""Espresso Martini (komur, #8): cover + pages 2-8."""
from kk3 import *
P = PALETTES["komur"]
COF = (70, 40, 24); FOAM = (214, 168, 112)
# ---- cover ----
img = bg(P, 63)
lw = Image.new("RGBA", img.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lw)
coffee_bean(ld, 840 * S, 1000 * S, 860 * S, 580 * S, -1.1, col=(150, 95, 55), crease=(70, 40, 22), hi=(186, 128, 80))
img.alpha_composite(lw)
# small scattered beans
d = ImageDraw.Draw(img)
for (x, y, a) in [(120, 1040, .4), (960, 1090, 2.2)]:
    pass
g = art_vglass(COF, FOAM, k=1.0)
g = g.resize((int(g.width * .66), int(g.height * .66)), Image.LANCZOS)
sh = Image.new("RGBA", g.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 160), (0, 0), g); sh = sh.filter(ImageFilter.GaussianBlur(16 * S))
gx, gy = 150 * S, 610 * S
img.alpha_composite(sh, (gx + 16 * S, gy + 22 * S)); img.alpha_composite(g, (gx, gy))
d = ImageDraw.Draw(img)
bubble(img, "BEN ESPRESSO MARTINI.", "ADIMDA MARTINI VAR,", "İÇİMDE YOK.", (176, 64, 52), (96, 140, 32), tilt=-2)
ROT, CAPX, CAPY = 100, 735, 700
# shaker mid-pour (top right) with foamy coffee stream + droplets
shk = Image.new("RGBA", (360 * S, 520 * S), (0, 0, 0, 0)); sd = ImageDraw.Draw(shk)
sd.rounded_rectangle((60 * S, 150 * S, 300 * S, 500 * S), 40 * S, fill=(200, 205, 210))
sd.polygon([(80 * S, 150 * S), (120 * S, 60 * S), (240 * S, 60 * S), (280 * S, 150 * S)], fill=(175, 180, 186))
sd.rounded_rectangle((130 * S, 10 * S, 230 * S, 70 * S), 16 * S, fill=(150, 155, 160))
sd.rectangle((60 * S, 280 * S, 300 * S, 300 * S), fill=(150, 155, 160))
sd.line((110 * S, 180 * S, 110 * S, 470 * S), fill=(240, 242, 245), width=14 * S)
shk = shk.rotate(ROT, expand=True, resample=Image.BICUBIC)
ang = math.radians(ROT); cx0, cy0 = 180 * S, 40 * S  # cap point in unrotated shaker
wc, hc = 360 * S / 2, 520 * S / 2
rx = (cx0 - wc) * math.cos(ang) + (cy0 - hc) * math.sin(ang); ry = -(cx0 - wc) * math.sin(ang) + (cy0 - hc) * math.cos(ang)
capx, capy = shk.width / 2 + rx, shk.height / 2 + ry
img.alpha_composite(shk, (int(CAPX * S - capx), int(CAPY * S - capy)))
d = ImageDraw.Draw(img)
d.line([(720 * S, 700 * S), (660 * S, 700 * S), (610 * S, 712 * S), (570 * S, 740 * S)], fill=(150, 96, 56), width=26 * S, joint="curve")
d.line([(716 * S, 694 * S), (660 * S, 694 * S), (614 * S, 705 * S)], fill=FOAM, width=9 * S, joint="curve")
for (x, y, r) in [(560, 690, 12), (620, 670, 9), (520, 676, 8), (650, 650, 7), (590, 640, 6), (480, 690, 7)]:
    d.ellipse(((x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S), fill=FOAM)
motion(d, 1000, 760, P["emph_text"], angs=(-0.6, -0.1, 0.4))
cover_footer(img, P, 8, "ESPRESSO MARTINI")
save_cover(img, "EM_01.jpg")
# ---- pages 2-6 ----
LIMEC = (150, 196, 70); CREAMD = (236, 226, 200); CORAL = (242, 140, 110)
pages = [
    (2, "PARÇA 1/3 · VOTKA", ["İLK PARÇAM:", "VOTKA."], art_bottle((236, 240, 236), glass=(205, 216, 222), label="VODKA", cap=(170, 40, 40)), (540, 715), -8, (690, 715), CORAL,
     [("Martini cin ve vermutla yapılır, bende ikisi de yok.", 0), ("Benim temelim votka.", 1)]),
    (3, "PARÇA 2/3 · ESPRESSO", ["İKİNCİ PARÇAM:", "ESPRESSO."], art_espresso(), (540, 715), 0, (650, 715), CREAMD,
     [("Taze ve sıcak olmalı.", 0), ("Buzla sertçe çalkalanınca üstümde o krem köpük oluşur.", 1)]),
    (4, "PARÇA 3/3 · KAHVE LİKÖRÜ", ["ÜÇÜNCÜ PARÇAM:", "KAHVE LİKÖRÜ."], art_bottle((60, 34, 20), glass=(120, 80, 50), label="LİKÖR", cap=(214, 168, 112), round_=True, h=560), (540, 715), 6, (690, 715), LIMEC,
     [("İlk hâlimde yoktu, sonradan katıldı.", 0), ("Tatlılığım ve derinliğim artık ondan.", 1)]),
    (5, None, ["80'LER,", "LONDRA."], art_model80s(), (540, 720), 0, (700, 715), CORAL,
     [("Rivayete göre Soho'da bi manken, barmen Dick Bradsell'den onu hem ayıltacak hem bayıltacak bi içki istedi.", 0), ("Bradsell votkayı espressoyla çalkaladı.", 1)]),
    (6, None, ["BENİM İLK İSMİM:", "VODKA ESPRESSO."], art_vglass(COF, FOAM), (540, 715), -3, (690, 715), CREAMD,
     [("90'larda V biçimli kadehte gelen her votkalı içkiye Martini dendi.", 0), ("Benim adım da öyle değişti.", 1)]),
]
run_pages(P, "EM", pages)
recipe_page(P, "komur", "ESPRESSO MARTINI", ["Votka", "Taze espresso", "Kahve likörü", "Şeker şurubu", "Kahve çekirdeği (süs)"],
            "Espressoyu soğumaya bırakma; sıcakken buzla", "sertçe çalkala. Köpük böyle oluşur.", "EM_07.jpg", "EM_08.jpg")
print("ok")
