"""Gimlet (bordo, #23): cover + pages 2-8."""
import sys
from kk8 import *
P = PALETTES["bordo"]
# ---- cover ----
img = bg(P, 117)
backdrop_wheel(img, LIME_D, (232, 238, 200), LIME, LIME_L, cx=870, cy=990, R=400)
k = .66
g = art_coupe(GIMLET, k=k)
gx, gy = 20, int(1135 - 700 * k)
put_cover_glass(img, g, gx, gy)
cx_, rimy = gx + 380 * k, gy + 120 * k
# old lime-cordial bottle tipped, pouring a pale green stream into the coupe (mid-pour) with flying drops
ANG = 100
src = art_bottle((170, 200, 90), glass=(110, 150, 90), label="LIME CORDIAL", cap=(196, 160, 80), h=430)
bt = src.rotate(ANG, expand=True, resample=Image.BICUBIC)
mx0, my0 = 0, 20 * S - src.height / 2
t = math.radians(ANG)
mxr = mx0 * math.cos(t) + my0 * math.sin(t); myr = -mx0 * math.sin(t) + my0 * math.cos(t)
bx = int(cx_ + 250 - (bt.width / 2 + mxr) / S); by = int(rimy - 60 - (bt.height / 2 + myr) / S)
mouth = (bx + (bt.width / 2 + mxr) / S, by + (bt.height / 2 + myr) / S)
d = ImageDraw.Draw(img)
d.line([(mouth[0] * S, mouth[1] * S), ((mouth[0] - 50) * S, (mouth[1] - 6) * S), ((mouth[0] - 95) * S, (mouth[1] + 14) * S), ((cx_ + 110) * S, (rimy + 4) * S)], fill=(226, 240, 160), width=18 * S, joint="curve")
put_obj(img, bt, bx, by)
d = ImageDraw.Draw(img)
for (x, y, r) in [(cx_ + 60, rimy - 30, 10), (cx_ + 150, rimy - 34, 8), (cx_ + 20, rimy - 10, 7), (cx_ + 110, rimy - 60, 7), (cx_ + 170, rimy - 12, 6), (cx_ + 80, rimy - 52, 5)]:
    d.ellipse(((x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S), fill=GIMLET_L, outline=INK, width=2 * S)
motion(d, int(bx + bt.width / S * .62), int(by + bt.height / S - 10), INK, angs=(0.7, 1.2, 1.7))
bubble(img, "BEN GIMLET.", "İLK TARİFİMDE", "TAZE LIME YOKTU.", (150, 90, 30), (170, 50, 50), tilt=2)
cover_footer(img, P, 23, "GIMLET")
save_cover(img, "GM_01.jpg")
if "cover" in sys.argv: sys.exit()
# ---- pages 2-6 ----
CREAMD = (236, 226, 200); CORAL = P["emph_text"]
pages = [
    (2, "PARÇA 1/3 · CİN", ["İLK PARÇAM:", "CİN."], art_bottle((236, 242, 240), glass=(196, 222, 226), label="CİN", cap=(40, 70, 110), h=640), (540, 715), -8, (690, 715), CORAL,
     [("Kuru, ardıç kokulu bi cin.", 0), ("İlk tariflerimde Plymouth cini yazıyordu.", 1)]),
    (3, "PARÇA 2/3 · LIME", ["İKİNCİ PARÇAM:", "LIME."], art_wheel(LIME_D, LIME, LIME_L, r=300, seg=10, seed=11), (540, 715), 0, (660, 715), CREAMD,
     [("Bugün çoğu bar beni taze sıkılmış lime'la yapıyor.", 0), ("Ama her zaman böyle değildi.", 1)]),
    (4, "PARÇA 3/3 · ŞEKER ŞURUBU", ["ÜÇÜNCÜ PARÇAM:", "ŞEKER ŞURUBU."], art_syrup(), (540, 715), -5, (690, 715), LIME,
     [("Lime'ın ekşisini dengeler.", 0), ("Eşit ölçüde şekerle sıcak suyu karıştır; eriyince hazır.", 1)]),
    (5, None, ["1867.", "BİR PATENT."], art_cordial(), (540, 720), -3, (700, 715), CREAMD,
     [("Denizciler iskorbüt olmasın diye gemilere lime suyu konuyordu.", 0), ("Lauchlan Rose 1867'de lime suyunu şekerle saklamanın patentini aldı.", 1)]),
    (6, None, ["YARI CİN,", "YARI ŞURUP."], art_savoy(), (540, 715), 3, (690, 715), CORAL,
     [("1930'daki ünlü Savoy kokteyl kitabında tarifim: yarı cin, yarı Rose's lime şurubu.", 0), ("Taze lime'a sonradan geçtim.", 1)]),
]
run_pages(P, "GM", pages)
recipe_page(P, "bordo", "GIMLET", ["Cin", "Taze lime suyu", "Şeker şurubu", "Buz", "Lime dilimi (süs)"],
            "Buzla sert çalkala, soğutulmuş kadehe süz;", "şurubu lime'ın ekşisine göre azalt ya da artır.", "GM_07.jpg", "GM_08.jpg")
print("ok")
