"""Pina Colada (bordo, #15): cover + pages 2-8."""
from kk5 import *
P = PALETTES["bordo"]
# ---- cover ----
img = bg(P, 95)
backdrop_pineapple(img, 900, 1000, 410)
k = .72
g = art_hurricane(k=k)
sh = Image.new("RGBA", g.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 160), (0, 0), g); sh = sh.filter(ImageFilter.GaussianBlur(16 * S))
gx, gy = 250, 590
img.alpha_composite(sh, ((gx + 16) * S, (gy + 22) * S)); img.alpha_composite(g, (gx * S, gy * S))
rimx, rimy = gx + 300 * k, gy + 170 * k
# coconut cream can tipping from the right, pouring a thick stream
can = art_can(.62).rotate(118, expand=True, resample=Image.BICUBIC)
cx0, cy0 = 640, 610
shc = Image.new("RGBA", can.size, (0, 0, 0, 0)); shc.paste((0, 0, 0, 150), (0, 0), can); shc = shc.filter(ImageFilter.GaussianBlur(12 * S))
img.alpha_composite(shc, ((cx0 + 14) * S, (cy0 + 18) * S)); img.alpha_composite(can, (cx0 * S, cy0 * S))
d = ImageDraw.Draw(img)
mx, my = cx0 + 40, cy0 + 150
WH = (252, 248, 236)
d.line([(mx * S, my * S), ((mx - 60) * S, (my + 0) * S), ((rimx + 40) * S, (rimy - 60) * S), ((rimx + 20) * S, (rimy - 10) * S)], fill=WH, width=22 * S, joint="curve")
for (x, y, r) in [(mx - 30, my + 40, 11), (mx - 80, my + 50, 8), (rimx + 80, rimy - 40, 9), (rimx - 40, rimy - 50, 8)]:
    d.ellipse(((x - r) * S, (y - r * 1.3) * S, (x + r) * S, (y + r) * S), fill=WH)
motion(d, mx + 30, my + 70, P["emph_text"], angs=(0.4, 0.9, 1.4))
bubble(img, "BEN PIÑA COLADA.", "İKİ MUCİDİM VAR,", "İKİSİNİN DE ADI RAMÓN.", (150, 90, 30), (170, 50, 50), tilt=2)
cover_footer(img, P, 15, "PIÑA COLADA")
save_cover(img, "PC_01.jpg")
# ---- pages 2-6 ----
CREAMD = (240, 226, 200); CORAL = (242, 160, 130); GOLD = (230, 180, 90)
pages = [
    (2, "PARÇA 1/3 · BEYAZ ROM", ["İLK PARÇAM:", "BEYAZ ROM."], art_bottle((236, 240, 238), glass=(200, 220, 224), label="ROM", cap=(196, 60, 50), round_=True, h=600), (540, 715), -8, (690, 715), GOLD,
     [("Şeker kamışından yapılan hafif bi rom.", 0), ("Ananası ve hindistan cevizini öne çıkarır, kendi geride durur.", 1)]),
    (3, "PARÇA 2/3 · HİNDİSTAN CEVİZİ KREMASI", ["İKİNCİ PARÇAM:", "HİNDİSTAN CEVİZİ."], art_coconut(), (540, 715), 0, (660, 715), CREAMD,
     [("Tatlı ve koyu hindistan cevizi kreması.", 0), ("Bulamazsan hindistan cevizi sütüne biraz şeker ekle.", 1)]),
    (4, "PARÇA 3/3 · ANANAS SUYU", ["ÜÇÜNCÜ PARÇAM:", "ANANAS SUYU."], art_pineapple(), (540, 715), 6, (690, 715), CORAL,
     [("Adım İspanyolcada 'süzülmüş ananas' demek.", 0), ("Taze ananası sıkıp süzersen tam yerinde olur.", 1)]),
    (5, None, ["1954,", "CARIBE HILTON."], art_tiki_sign("CARIBE HILTON", "SAN JUAN", "1954"), (540, 720), -3, (700, 715), GOLD,
     [("Porto Riko'daki bu otel, beni barmeni Ramón 'Monchito' Marrero'nun yarattığını söyler.", 0), ("Hikâyenin ilk Ramón'u o.", 1)]),
    (6, None, ["1963,", "BİR BAŞKA RAMÓN."], art_plaque(), (540, 715), 3, (690, 715), CREAMD,
     [("Eski San Juan'daki Barrachina'nın levhasına göre beni Ramón Portas Mingot yarattı.", 0), ("Kim haklı, hâlâ tartışılıyor.", 1)]),
]
run_pages(P, "PC", pages)
recipe_page(P, "bordo", "PIÑA COLADA", ["Beyaz rom", "Hindistan cevizi kreması", "Ananas suyu", "Kırık buz", "Ananas dilimi ve kiraz (süs)"],
            "Kırık buzla blender'da pürüzsüz olana kadar çek;", "blender yoksa buzla sertçe çalkala.", "PC_07.jpg", "PC_08.jpg")
print("ok")
