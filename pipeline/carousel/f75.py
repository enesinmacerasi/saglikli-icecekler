"""French 75 (bordo, #9): cover + pages 2-8."""
from kk3 import *
P = PALETTES["bordo"]
LEM = (250, 214, 70); LEM_L = (255, 238, 150); LEM_D = (214, 160, 30)
CH = (240, 214, 130)
# ---- cover ----
img = bg(P, 65)
backdrop_wheel(img, LEM_D, (250, 244, 214), LEM, LEM_L, cx=840, cy=1010, R=400, n=9)
g = art_flute(CH, k=1.0, twist=False)
g = g.resize((int(g.width * .72), int(g.height * .72)), Image.LANCZOS)
sh = Image.new("RGBA", g.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 150), (0, 0), g); sh = sh.filter(ImageFilter.GaussianBlur(16 * S))
gx, gy = 380 * S, 560 * S
img.alpha_composite(sh, (gx + 16 * S, gy + 22 * S)); img.alpha_composite(g, (gx, gy))
d = ImageDraw.Draw(img)
rimx, rimy = 380 + 166, 560 + 86
# foam overflowing the rim and running down
FO = (255, 250, 232)
rr = random.Random(11)
for _ in range(46):
    x = rimx + rr.uniform(-85, 85); y = rimy + rr.uniform(-55, 6); r = rr.uniform(16, 30)
    d.ellipse(((x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S), fill=FO)
for (x0, ln) in [(rimx - 76, 110), (rimx + 74, 170), (rimx + 30, 70)]:
    d.line(((x0) * S, (rimy) * S, (x0 + (4 if x0 > rimx else -4)) * S, (rimy + ln) * S), fill=FO, width=16 * S)
    d.ellipse(((x0 - 11) * S, (rimy + ln - 8) * S, (x0 + 13) * S, (rimy + ln + 16) * S), fill=FO)
# bubbles popping above the glass
for (x, y, r) in [(rimx + 120, rimy - 40, 10), (rimx + 150, rimy - 90, 7), (rimx + 100, rimy - 110, 6), (rimx + 170, rimy - 20, 8), (rimx + 130, rimy + 30, 5)]:
    d.ellipse(((x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S), outline=FO, width=3 * S)
bubble(img, "BEN FRENCH 75.", "ŞAMPANYALIYIM AMA", "ADIM BİR SAVAŞ TOPU.", (150, 90, 30), (170, 50, 50), tilt=2)
d = ImageDraw.Draw(img)
motion(d, 780, 700, P["emph_text"], angs=(-0.3, 0.2, 0.7))
cover_footer(img, P, 9, "FRENCH 75")
save_cover(img, "F75_01.jpg")
# ---- pages 2-6 ----
CREAMD = (240, 226, 200); CORAL = (242, 160, 130)
pages = [
    (2, "PARÇA 1/3 · CİN", ["İLK PARÇAM:", "CİN."], art_bottle((232, 240, 240), glass=(196, 220, 226), label="GIN", cap=(40, 70, 110)), (540, 715), -8, (690, 715), CREAMD,
     [("Bugünkü tarifimin temeli cin.", 0), ("İlk tariflerimde elma brendisi bile vardı.", 1)]),
    (3, "PARÇA 2/3 · LİMON", ["İKİNCİ PARÇAM:", "LİMON."], art_wheel(LEM_D, LEM, LEM_L, pith=(250, 244, 214), seg=9), (560, 715), 10, (660, 715), CORAL,
     [("Taze limon suyu ve biraz şekerle dengelenirim.", 0), ("Ekşi, tatlı ve ferah.", 1)]),
    (4, "PARÇA 3/3 · ŞAMPANYA", ["ÜÇÜNCÜ PARÇAM:", "ŞAMPANYA."], art_champagne(h=640), (540, 715), -6, (690, 715), CREAMD,
     [("Kadehi en son şampanya doldurur.", 0), ("Bulamazsan kuru bi köpüklü şarap da olur.", 1)]),
    (5, None, ["BİR SAVAŞ,", "BİR TOP."], art_cannon(), (540, 715), -3, (700, 715), CORAL,
     [("Birinci Dünya Savaşı'nda Fransızların 75 milimetrelik bi sahra topu vardı.", 0), ("Dakikada 15 atış yapabiliyordu.", 1)]),
    (6, None, ["İKİMİZ DE", "YERE SERERİZ."], art_flute(CH), (560, 715), 4, (690, 715), CREAMD,
     [("Rivayete göre beni içenler o topa benzetti: ikisi de insanı yere serer.", 0), ("Adım oradan: French 75.", 1)]),
]
run_pages(P, "F75", pages)
recipe_page(P, "bordo", "FRENCH 75", ["Cin", "Taze limon suyu", "Şeker şurubu", "Şampanya", "Limon kabuğu (süs)"],
            "Şampanyayı asla çalkalama. Gerisini çalkala,", "kadehe süz, şampanyayı en son ekle.", "F75_07.jpg", "F75_08.jpg")
print("ok")
