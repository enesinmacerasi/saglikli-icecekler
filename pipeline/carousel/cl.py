"""Cuba Libre (komur, #18): cover + pages 2-8."""
from kk6 import *
P = PALETTES["komur"]
# ---- cover ----
img = bg(P, 99)
backdrop_cap(img, 900, 1000, 400)
k = .72
g = art_cola_glass(k=k)
sh = Image.new("RGBA", g.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 170), (0, 0), g); sh = sh.filter(ImageFilter.GaussianBlur(16 * S))
gx, gy = 150, int(1120 - 860 * k)
img.alpha_composite(sh, ((gx + 16) * S, (gy + 22) * S)); img.alpha_composite(g, (gx * S, gy * S))
rimx, rimy = gx + 280 * k, gy + 160 * k
# cola bottle tipped, pouring a stream into the glass with fizz splashes
ANG = 112
src = art_cola_bottle(.85, text=False)
bt = src.rotate(ANG, expand=True, resample=Image.BICUBIC)
# mouth position after rotation (mouth = top centre of the unrotated bottle)
mx0, my0 = src.width / 2 - src.width / 2, 20 * S * .85 - src.height / 2
t = math.radians(ANG)
mxr = mx0 * math.cos(t) + my0 * math.sin(t); myr = -mx0 * math.sin(t) + my0 * math.cos(t)
bx, by = int(rimx + 150), int(rimy - 150)
mouth = (bx + (bt.width / 2 + mxr) / S, by + (bt.height / 2 + myr) / S)
ol = Image.new("RGBA", bt.size, (0, 0, 0, 0)); ol.paste((246, 234, 214, 255), (0, 0), bt.split()[3].filter(ImageFilter.MaxFilter(13)))
shb = Image.new("RGBA", bt.size, (0, 0, 0, 0)); shb.paste((0, 0, 0, 150), (0, 0), bt); shb = shb.filter(ImageFilter.GaussianBlur(12 * S))
d = ImageDraw.Draw(img)
d.line([(mouth[0] * S, mouth[1] * S), ((mouth[0] - 50) * S, (mouth[1] + 10) * S), ((rimx + 20) * S, (rimy + 20) * S)], fill=(150, 80, 44), width=20 * S, joint="curve")
img.alpha_composite(shb, ((bx + 14) * S, (by + 18) * S)); img.alpha_composite(ol, (bx * S, by * S)); img.alpha_composite(bt, (bx * S, by * S))
d = ImageDraw.Draw(img)
for (x, y, r) in [(rimx - 30, rimy - 30, 10), (rimx + 70, rimy - 40, 8), (rimx - 70, rimy - 10, 7), (rimx + 10, rimy - 60, 7), (rimx - 50, rimy - 55, 6), (rimx + 90, rimy - 5, 6)]:
    d.ellipse(((x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S), fill=(232, 200, 170))
motion(d, int(bx + bt.width / S + 10), int(by + bt.height / S / 2), P["emph_text"], angs=(-0.6, -0.1, 0.4))
bubble(img, "BEN CUBA LIBRE.", "ADIM 'ÖZGÜR KÜBA',", "İÇİMDE AMERİKAN KOLASI.", (176, 64, 52), (96, 140, 32), tilt=2)
cover_footer(img, P, 18, "CUBA LIBRE")
save_cover(img, "CL_01.jpg")
# ---- pages 2-6 ----
CREAMD = (236, 226, 200); CORAL = (242, 140, 110)
pages = [
    (2, "PARÇA 1/3 · BEYAZ ROM", ["İLK PARÇAM:", "BEYAZ ROM."], art_bottle((236, 240, 238), glass=(200, 220, 224), label="ROM", cap=(196, 60, 50), round_=True, h=600), (540, 715), -8, (690, 715), CORAL,
     [("Küba usulü hafif bi rom.", 0), ("Bulamazsan altın rom da olur; biraz daha yumuşak olurum.", 1)]),
    (3, "PARÇA 2/3 · KOLA", ["İKİNCİ PARÇAM:", "KOLA."], art_cola_bottle(), (540, 715), 6, (660, 715), CREAMD,
     [("1900'de Amerika'dan Küba'ya yeni gelmişti.", 0), ("Buz gibi soğuk ve gazı kaçmamış olsun.", 1)]),
    (4, "PARÇA 3/3 · LIME", ["ÜÇÜNCÜ PARÇAM:", "LIME."], art_wheel(LIME_D, LIME, LIME_L, r=300, seg=10, seed=7), (540, 715), 0, (690, 715), CORAL,
     [("Beni sıradan bi rom-koladan ayıran o.", 0), ("Taze sık, bi dilimini de bardağa at.", 1)]),
    (5, None, ["1900,", "HAVANA."], art_tiki_sign("AMERICAN BAR", "HAVANA", "1900"), (540, 720), -3, (700, 715), CREAMD,
     [("Rivayete göre Amerikan askerleri bu barda Küba romunu Coca-Cola'yla karıştırdı.", 0), ("Bi yüzbaşı kadeh kaldırdı: \"¡Por Cuba Libre!\"", 1)]),
    (6, None, ["ÖZGÜR KÜBA", "ŞEREFİNE."], art_cuba_flag(), (540, 715), 3, (690, 715), LIME,
     [("\"Cuba Libre\", yani \"Özgür Küba\", bağımsızlık hareketinin sloganıydı.", 0), ("Adımı o kadehten aldım.", 1)]),
]
run_pages(P, "CL", pages)
recipe_page(P, "komur", "CUBA LIBRE", ["Beyaz rom", "Kola", "Taze lime suyu", "Buz", "Lime dilimi (süs)"],
            "Rom ve lime'ı buzlu bardağa koy, kolayı en son", "yavaşça ekle; tek tur karıştır, gazı kaçmasın.", "CL_07.jpg", "CL_08.jpg")
print("ok")
