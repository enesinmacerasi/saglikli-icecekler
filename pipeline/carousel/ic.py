"""Irish Coffee (komur, #24): cover + pages 2-8."""
import sys
from kk8 import *
P = PALETTES["komur"]
# ---- cover ----
img = bg(P, 123)
backdrop_bean(img, 860, 960, 330)
k = .7
g = art_irish(k=k)
gx, gy = 110, int(1140 - 850 * k)
put_cover_glass(img, g, gx, gy)
cx_, rimy = gx + 300 * k, gy + 120 * k
# cream collar overflowing: thick cream rolling over the rim and down the glass (mid-spill), drops falling
d = ImageDraw.Draw(img)
rt = 190 * k; top = gy + 120 * k
for (x0, ln, w) in [(cx_ + rt - 4, 210, 34), (cx_ - rt + 10, 140, 30), (cx_ + 60, 70, 24)]:
    # drip running down the outside of the bowl
    pts = [(x0 + (j / 10) * (-12 if x0 < cx_ else 8), top - 10 + ln * j / 10) for j in range(11)]
    d.line([(p[0] * S, p[1] * S) for p in pts], fill=CREAMY, width=int(w * S), joint="curve")
    ex, ey = pts[-1]
    d.ellipse(((ex - w * .75) * S, (ey - w * .6) * S, (ex + w * .75) * S, (ey + w * .9) * S), fill=CREAMY)
for (x, y, r) in [(cx_ + rt + 10, top + 260, 14), (cx_ + rt + 4, top + 320, 10), (cx_ - rt - 4, top + 190, 12), (cx_ + rt + 16, top + 380, 7)]:
    d.ellipse(((x - r) * S, (y - r * 1.2) * S, (x + r) * S, (y + r) * S), fill=CREAMY)
# dome of cream bulging above the rim
d.chord(((cx_ - rt + 4) * S, (top - 70) * S, (cx_ + rt - 4) * S, (top + 50) * S), 180, 360, fill=CREAMY)
d.ellipse(((cx_ - 80) * S, (top - 56) * S, (cx_ + 20) * S, (top - 30) * S), fill=(255, 252, 244))
motion(d, int(cx_ - rt - 30), int(top + 30), P["emph_text"], angs=(2.7, 3.2, 3.7))
bubble_s(img, "BEN IRISH COFFEE.", "BİR BARDA DEĞİL,", "HAVALİMANINDA DOĞDUM.", (176, 64, 52), (96, 140, 32), tilt=2)
cover_footer(img, P, 24, "IRISH COFFEE")
save_cover(img, "IC_01.jpg")
if "cover" in sys.argv: sys.exit()
# ---- pages 2-6 ----
CREAMD = (236, 226, 200); CORAL = (242, 140, 110)
pages = [
    (2, "PARÇA 1/3 · İRLANDA VİSKİSİ", ["İLK PARÇAM:", "İRLANDA VİSKİSİ."], art_bottle((214, 150, 60), glass=(226, 214, 190), label="VİSKİ", cap=(40, 90, 60), h=640), (540, 715), -8, (690, 715), CORAL,
     [("Yumuşak, hafif meyvemsi bi viski.", 0), ("Sıcak kahvede kokusu daha da açılır.", 1)]),
    (3, "PARÇA 2/3 · SICAK KAHVE", ["İKİNCİ PARÇAM:", "SICAK KAHVE."], art_carafe(), (540, 715), 0, (660, 715), CREAMD,
     [("Taze demlenmiş, sütsüz bi filtre kahve.", 0), ("Şekeri kahve sıcakken içinde erit.", 1)]),
    (4, "PARÇA 3/3 · KREMA", ["ÜÇÜNCÜ PARÇAM:", "KREMA."], art_cream_bowl(), (540, 715), 0, (690, 715), LIME,
     [("Hafifçe çırpılmış, hâlâ akışkan bi krema.", 0), ("Kaşığın sırtından dökersen kahvenin üstünde yüzer.", 1)]),
    (5, None, ["1943,", "FOYNES."], art_flying_boat(), (540, 720), 0, (700, 715), CREAMD,
     [("İrlanda'da, deniz uçaklarının kalkıp indiği bi terminal.", 0), ("New York'a giden uçak kötü hava yüzünden geri döndü.", 1)]),
    (6, None, ["BREZİLYA", "KAHVESİ Mİ?"], art_irish(), (540, 715), 3, (690, 715), CORAL,
     [("Şef Joe Sheridan üşüyen yolculara viskili, kremalı kahve yaptı.", 0), ("Bi yolcu böyle sordu; cevap: \"Hayır, İrlanda kahvesi.\"", 1)]),
]
run_pages(P, "IC", pages)
recipe_page(P, "komur", "IRISH COFFEE", ["İrlanda viskisi", "Sıcak filtre kahve", "Esmer şeker", "Hafif çırpılmış krema"],
            "Kremayı kaşığın sırtından yavaşça dök;", "karıştırma, kahveyi kremanın arasından iç.", "IC_07.jpg", "IC_08.jpg")
print("ok")
