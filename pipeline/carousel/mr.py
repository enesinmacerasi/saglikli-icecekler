"""Martini (komur, #14): cover + pages 2-8."""
from kk5 import *
P = PALETTES["komur"]
# ---- cover ----
img = bg(P, 93)
backdrop_olive(img, 900, 1010, 400)
k = .8
g = art_martini(k=k)
sh = Image.new("RGBA", g.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 170), (0, 0), g); sh = sh.filter(ImageFilter.GaussianBlur(16 * S))
gx, gy = 170, 560
img.alpha_composite(sh, ((gx + 16) * S, (gy + 22) * S)); img.alpha_composite(g, (gx * S, gy * S))
d = ImageDraw.Draw(img)
# stirring: swirl arrows around the spoon + drops
sx, sy = gx + 650 * k, gy + 90 * k
for i, r in enumerate((60, 90)):
    d.arc(((sx - r) * S, (sy - r * .45) * S, (sx + r) * S, (sy + r * .45) * S), 20, 160, fill=P["emph_text"], width=7 * S)
motion(d, int(gx + 760 * k), int(gy + 170 * k), P["emph_text"], angs=(-0.5, 0.0, 0.5))
for (x, y, r) in [(gx + 560 * k, gy + 150 * k, 10), (gx + 610 * k, gy + 120 * k, 7), (gx + 520 * k, gy + 120 * k, 6)]:
    d.ellipse(((x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S), fill=(236, 240, 220))
bubble(img, "BEN MARTINI.", "JAMES BOND BENİ", "YANLIŞ SİPARİŞ ETTİ.", (176, 64, 52), (96, 140, 32), tilt=-2)
cover_footer(img, P, 14, "MARTINI")
save_cover(img, "MR_01.jpg")
# ---- pages 2-6 ----
CREAMD = (236, 226, 200); CORAL = (242, 140, 110); LIMEC = (150, 196, 70)
pages = [
    (2, "PARÇA 1/3 · CİN", ["İLK PARÇAM:", "CİN."], art_bottle((228, 238, 240), glass=(190, 216, 224), label="GIN", cap=(170, 50, 50)), (540, 715), -8, (690, 715), CORAL,
     [("Neredeyse tamamen ondan oluşurum.", 0), ("O yüzden sevdiğin, ardıç kokulu kuru bi cin seç.", 1)]),
    (3, "PARÇA 2/3 · KURU VERMUT", ["İKİNCİ PARÇAM:", "KURU VERMUT."], art_bottle((232, 214, 140), glass=(200, 210, 170), label="VERMUT", cap=(60, 90, 50), h=640), (540, 715), 6, (660, 715), CREAMD,
     [("Bitkilerle tatlandırılmış beyaz bi şarap.", 0), ("Az konur; ne kadar azsa ben o kadar 'dry' olurum.", 1)]),
    (4, "PARÇA 3/3 · ZEYTİN", ["ÜÇÜNCÜ PARÇAM:", "YEŞİL ZEYTİN."], art_olive_pick(), (540, 715), 0, (690, 715), CORAL,
     [("Kürdana takılı bi yeşil zeytin.", 0), ("Sevmezsen limon kabuğunun yağını üstüme sık.", 1)]),
    (5, None, ["İLK TARİFLERİM", "TATLIYDI."], art_book("1888", "MARTINI"), (540, 720), -3, (700, 715), CREAMD,
     [("1888 tarihli bi barmen kitabında Old Tom cin ve tatlı vermutla yapılıyordum.", 0), ("Zamanla kurulaştım.", 1)]),
    (6, None, ["BOND ÇALKALATTI,", "BEN KARIŞTIRILIRIM."], art_mixing_vs_shaker(), (540, 715), 0, (690, 715), LIMEC,
     [("Bond'un ünlü repliği: 'Çalkalansın, karıştırılmasın.'", 0), ("Ama berrak kokteyl buzla karıştırılır; çalkalanınca bulanıklaşırım.", 1)]),
]
run_pages(P, "MR", pages)
recipe_page(P, "komur", "MARTINI", ["Cin", "Kuru vermut", "Zeytin ya da limon kabuğu"],
            "Kadehi önceden soğut; cini ve vermutu", "buzla karıştır, sonra süzerek dök.", "MR_07.jpg", "MR_08.jpg")
print("ok")
