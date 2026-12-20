"""Bloody Mary (komur, #20; 3 Aralık: iştah açıcı parça sayfaları): cover + pages 2-8."""
from kk7 import *
P = PALETTES["komur"]
# ---- cover ----
img = bg(P, 98)
backdrop_tomato(img, 900, 1000, 400)
k = .7
g = art_bm(k=k)
sh = Image.new("RGBA", g.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 170), (0, 0), g); sh = sh.filter(ImageFilter.GaussianBlur(16 * S))
gx, gy = 150, int(1120 - 940 * k)
img.alpha_composite(sh, ((gx + 16) * S, (gy + 22) * S)); img.alpha_composite(g, (gx * S, gy * S))
rimx, rimy = gx + 280 * k, gy + 240 * k
# hot sauce bottle tipped over the glass, drops falling in
hs = art_hotsauce(.8).rotate(128, expand=True, resample=Image.BICUBIC)
hx, hy = int(rimx + 110), int(rimy - 60)
shh = Image.new("RGBA", hs.size, (0, 0, 0, 0)); shh.paste((0, 0, 0, 150), (0, 0), hs); shh = shh.filter(ImageFilter.GaussianBlur(12 * S))
ol = Image.new("RGBA", hs.size, (0, 0, 0, 0)); ol.paste((246, 234, 214, 255), (0, 0), hs.split()[3].filter(ImageFilter.MaxFilter(13)))
img.alpha_composite(shh, ((hx + 14) * S, (hy + 18) * S)); img.alpha_composite(ol, (hx * S, hy * S)); img.alpha_composite(hs, (hx * S, hy * S))
d = ImageDraw.Draw(img)
for (x, y, r) in [(rimx + 95, rimy + 10, 13), (rimx + 70, rimy - 30, 10), (rimx + 120, rimy - 50, 8), (rimx + 40, rimy + 0, 9), (rimx + 60, rimy + 40, 7)]:
    d.ellipse(((x - r) * S, (y - r * 1.4) * S, (x + r) * S, (y + r) * S), fill=(230, 50, 36))
motion(d, int(hx + 230), int(hy + 40), P["emph_text"], angs=(-0.6, -0.1, 0.4))
bubble(img, "BEN BLOODY MARY.", "PARİS'TE DOĞDUM,", "NEW YORK BAR'DA.", (176, 64, 52), (96, 140, 32), tilt=2)
cover_footer(img, P, 20, "BLOODY MARY")
save_cover(img, "BM_01.jpg")
# ---- pages 2-6 ----
CREAMD = (236, 226, 200); CORAL = (242, 140, 110); LIMEC = (150, 196, 70)
pages = [
    (2, "PARÇA 1/3 · VOTKA", ["İLK PARÇAM:", "VOTKA."], art_vodka_ice(), (540, 720), 0, (690, 715), CORAL,
     [("Kokusu da tadı da belli belirsiz; domatesin önüne geçmez.", 0), ("Bana sadece gücümü verir.", 1)]),
    (3, "PARÇA 2/3 · DOMATES SUYU", ["İKİNCİ PARÇAM:", "DOMATES SUYU."], art_tomato_juice(), (540, 720), 0, (660, 715), CREAMD,
     [("Asıl gövdem o.", 0), ("Koyu kıvamlı, tuzsuz bi domates suyu seç; tuzunu sen ayarla.", 1)]),
    (4, "PARÇA 3/3 · BAHARATLAR", ["ÜÇÜNCÜ PARÇAM:", "BAHARATLAR."], art_spices(), (540, 720), 0, (690, 715), LIMEC,
     [("Worcestershire sos, acı sos, kereviz tuzu ve karabiber.", 0), ("Kereviz tuzu bulamazsan normal tuz ve bi kereviz sapı yeter.", 1)]),
    (5, None, ["PARİS'TE BİR", "NEW YORK BAR."], art_paris_bar(), (540, 720), -3, (700, 715), CREAMD,
     [("Rivayete göre 1921'de bu barda Fernand Petiot beni votka ve domates suyuyla yaptı.", 0), ("Bar Paris'teydi.", 1)]),
    (6, None, ["NEW YORK'TA", "BAHARATLANDIM."], art_bm(), (540, 715), 3, (690, 715), CORAL,
     [("Petiot 1934'te New York'ta, St. Regis'te bana baharat ekledi.", 0), ("Aktör George Jessel ise beni kendisinin icat ettiğini söyler.", 1)]),
]
run_pages(P, "BM", pages)
recipe_page(P, "komur", "BLOODY MARY", ["Votka", "Domates suyu", "Limon suyu", "Worcestershire sos, acı sos", "Kereviz tuzu, karabiber"],
            "Çalkalama, domates suyu köpürür;", "buzla iki bardak arasında aktararak karıştır.", "BM_07.jpg", "BM_08.jpg")
print("ok")
