"""Dark 'n' Stormy (komur, #22): cover + pages 2-8."""
import sys
from kk8 import *
P = PALETTES["komur"]
# ---- cover ----
img = bg(P, 111)
backdrop_ginger(img, 860, 930, 300)
k = .6
g = art_dns(k=k)
gx, gy = 150, int(1125 - 880 * k)
put_cover_glass(img, g, gx, gy)
rimx, rimy = gx + 280 * k, gy + 180 * k
# rum bottle tipped over the glass, dark rum stream falling onto the ginger beer (the "storm" forming)
ANG = 100
src = art_bottle(RUM, glass=(70, 50, 36), label="ROM", cap=(30, 22, 18), h=440)
bt = src.rotate(ANG, expand=True, resample=Image.BICUBIC)
mx0, my0 = 0, 20 * S - src.height / 2
t = math.radians(ANG)
mxr = mx0 * math.cos(t) + my0 * math.sin(t); myr = -mx0 * math.sin(t) + my0 * math.cos(t)
bx, by = int(rimx + 30), int(rimy - 150)
mouth = (bx + (bt.width / 2 + mxr) / S, by + (bt.height / 2 + myr) / S)
d = ImageDraw.Draw(img)
d.line([(mouth[0] * S, mouth[1] * S), ((mouth[0] - 40) * S, (mouth[1] + 20) * S), ((rimx + 10) * S, (rimy + 10) * S)], fill=RUM_L, width=18 * S, joint="curve")
put_obj(img, bt, bx, by)
d = ImageDraw.Draw(img)
for (x, y, r) in [(rimx - 40, rimy - 26, 10), (rimx + 60, rimy - 36, 8), (rimx - 80, rimy - 6, 7), (rimx + 6, rimy - 58, 7), (rimx + 90, rimy - 8, 6)]:
    d.ellipse(((x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S), fill=RUM_L, outline=CREAM, width=2 * S)
motion(d, int(bx + bt.width / S + 6), int(by + bt.height / S / 2), P["emph_text"], angs=(-0.6, -0.1, 0.4))
bubble(img, "BEN DARK 'N' STORMY.", "ADIM TESCİLLİ", "BİR MARKA.", (176, 64, 52), (96, 140, 32), tilt=2)
cover_footer(img, P, 22, "DARK 'N' STORMY")
save_cover(img, "DNS_01.jpg")
if "cover" in sys.argv: sys.exit()
# ---- pages 2-6 ----
CREAMD = (236, 226, 200); CORAL = (242, 140, 110)
pages = [
    (2, "PARÇA 1/3 · KOYU ROM", ["İLK PARÇAM:", "KOYU ROM."], art_bottle(RUM, glass=(70, 50, 36), label="KOYU ROM", cap=(30, 22, 18), h=640), (540, 715), -8, (690, 715), CORAL,
     [("Melas kokulu, koyu renkli bi rom.", 0), ("Asıl tarifimde Bermuda'nın Gosling's Black Seal romu var.", 1)]),
    (3, "PARÇA 2/3 · ZENCEFİL BİRASI", ["İKİNCİ PARÇAM:", "ZENCEFİL BİRASI."], art_soda_bottle(GBEER, label="ZENCEFİL", cap=(196, 120, 40), glass=(214, 196, 150)), (540, 715), 6, (660, 715), CREAMD,
     [("Adı bira ama çoğu alkolsüz; acı-tatlı, gazlı bi zencefil içeceği.", 0), ("Bulamazsan ginger ale'e biraz taze zencefil rendele.", 1)]),
    (4, "PARÇA 3/3 · LIME", ["ÜÇÜNCÜ PARÇAM:", "LIME."], art_wheel(LIME_D, LIME, LIME_L, r=300, seg=10, seed=8), (540, 715), 0, (690, 715), CORAL,
     [("Bi dilim yeter; istersen biraz da sık.", 0), ("Zencefilin acısını ferahlatır.", 1)]),
    (5, None, ["BERMUDA,", "1806."], art_bermuda_ship(), (540, 720), -3, (700, 715), CREAMD,
     [("James Gosling 1806'da gemiyle Bermuda'ya geldi ve bi dükkân açtı.", 0), ("Kurduğu Gosling's şirketi sonradan rom yaptı; ben o romla doğdum.", 1)]),
    (6, None, ["ADIMIN", "SAHİBİ VAR."], art_certificate(), (540, 715), 3, (690, 715), LIME,
     [("Gosling's adımı 1991'de ABD'de marka olarak tescilletti.", 0), ("Beni başka romla yapıp bu adla satan, başını derde sokabilir.", 1)]),
]
run_pages(P, "DNS", pages)
recipe_page(P, "komur", "DARK 'N' STORMY", ["Koyu rom", "Zencefil birası", "Buz", "Lime dilimi (süs)"],
            "Buzlu bardağa önce zencefil birasını koy,", "romu en son yavaşça üstüne dök; bulut gibi süzülsün.", "DNS_07.jpg", "DNS_08.jpg")
print("ok")
