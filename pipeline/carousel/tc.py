"""Tom Collins (komur, #12): cover + pages 2-8."""
from kk4 import *
P = PALETTES["komur"]
# ---- cover ----
img = bg(P, 87)
backdrop_wheel(img, LEMON_D, (250, 244, 214), LEMON, LEMON_L, cx=920, cy=1030, R=400, n=9)
g = art_collins(k=.7)
sh = Image.new("RGBA", g.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 160), (0, 0), g); sh = sh.filter(ImageFilter.GaussianBlur(16 * S))
gx, gy = 340 * S, 560 * S
img.alpha_composite(sh, (gx + 16 * S, gy + 22 * S)); img.alpha_composite(g, (gx, gy))
rimx, rimy = 340 + 280 * .7, 560 + 180 * .7
d = ImageDraw.Draw(img)
# lemon half being squeezed over the glass: juice stream + drops
lx, ly = 200, 790
lyr = Image.new("RGBA", img.size, (0, 0, 0, 0)); ldd = ImageDraw.Draw(lyr)
lemon_half(ldd, lx * S, ly * S, 120 * S)
lyr = lyr.rotate(35, center=(lx * S, ly * S), resample=Image.BICUBIC)
shl = Image.new("RGBA", img.size, (0, 0, 0, 0)); shl.paste((0, 0, 0, 150), (0, 0), lyr); shl = shl.filter(ImageFilter.GaussianBlur(12 * S))
img.alpha_composite(shl, (14 * S, 18 * S)); img.alpha_composite(lyr)
d = ImageDraw.Draw(img)
JU = (255, 236, 120)
d.line([((lx + 60) * S, (ly - 40) * S), ((lx + 130) * S, (ly - 70) * S), ((rimx - 90) * S, (rimy - 10) * S)], fill=JU, width=14 * S, joint="curve")
for (x, y, r) in [(lx + 120, ly - 110, 11), (lx + 160, ly - 90, 9), (lx + 95, ly - 130, 8), (lx + 190, ly - 120, 7), (lx + 140, ly - 40, 7)]:
    d.ellipse(((x - r) * S, (y - r * 1.3) * S, (x + r) * S, (y + r) * S), fill=JU)
motion(d, lx - 40, ly + 40, P["emph_text"], angs=(2.0, 2.5, 3.0))
bubble(img, "BEN TOM COLLINS.", "VAR OLMAYAN BİR ADAMIN", "ADINI TAŞIYORUM.", (176, 64, 52), (96, 140, 32), tilt=-2)
cover_footer(img, P, 12, "TOM COLLINS")
save_cover(img, "TC_01.jpg")
# ---- pages 2-6 ----
CREAMD = (236, 226, 200); CORAL = (242, 140, 110); LIMEC = (150, 196, 70)
pages = [
    (2, "PARÇA 1/3 · CİN", ["İLK PARÇAM:", "CİN."], art_bottle((232, 240, 240), glass=(196, 220, 226), label="GIN", cap=(40, 70, 110)), (540, 715), -8, (690, 715), CORAL,
     [("Ardıçla tatlanan bi içki.", 0), ("Eski tariflerimde daha tatlı bi cin vardı: Old Tom. Bugün London dry da olur.", 1)]),
    (3, "PARÇA 2/3 · LİMON", ["İKİNCİ PARÇAM:", "LİMON."], art_wheel(LEMON_D, LEMON, LEMON_L, pith=(250, 244, 214), seg=9), (560, 715), 10, (660, 715), LIMEC,
     [("Taze sıkılmış olsun.", 0), ("Hazır limon suyu beni düz ve yavan yapar.", 1)]),
    (4, "PARÇA 3/3 · ŞEKER ŞURUBU", ["ÜÇÜNCÜ PARÇAM:", "ŞEKER ŞURUBU."], art_syrup(), (540, 715), 0, (690, 715), CREAMD,
     [("Limonun ekşisini dengeler.", 0), ("Evde yapması kolay: eşit miktarda şeker ve sıcak su.", 1)]),
    (5, None, ["1874,", "NEW YORK."], art_paper("THE DAILY", "1874", "TOM COLLINS?"), (540, 720), -4, (700, 715), CORAL,
     [("Bi şaka yayıldı: 'Tom Collins köşedeki barda senin arkandan konuşuyor.'", 0), ("Kızan koştu, ama orada kimse yoktu.", 1)]),
    (6, None, ["TOM COLLINS", "HİÇ YAŞAMADI."], art_wanted(), (540, 715), 3, (690, 715), LIMEC,
     [("Gazeteler bile sahte haberler yazdı.", 0), ("Rivayete göre bi barmen bu şakadan beni yarattı; adım da oradan.", 1)]),
]
run_pages(P, "TC", pages)
recipe_page(P, "komur", "TOM COLLINS", ["Cin", "Taze limon suyu", "Şeker şurubu", "Soda", "Limon dilimi ve kiraz (süs)"],
            "Cin, limon ve şurubu buzla çalkala;", "sodayı en son bardağa ekle, onu çalkalama.", "TC_07.jpg", "TC_08.jpg")
print("ok")
