"""Manhattan (bordo, #11): cover + pages 2-8."""
from kk4 import *
P = PALETTES["bordo"]
MAN = (176, 72, 30)
BCH = (228, 50, 62); BCH_D = (150, 16, 34)
# ---- cover ----
img = bg(P, 83)
lw = Image.new("RGBA", img.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lw)
# giant cherries (backdrop, right-middle, bleeding off the right edge)
for (cx, cy, r) in [(900, 1010, 300), (690, 1180, 220)]:
    ld.ellipse(((cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S), fill=BCH_D)
    ld.ellipse(((cx - r + 18) * S, (cy - r + 10) * S, (cx + r - 10) * S, (cy + r - 18) * S), fill=BCH)
    ld.ellipse(((cx - r * .55) * S, (cy - r * .62) * S, (cx - r * .15) * S, (cy - r * .28) * S), fill=(255, 150, 150))
ld.line([(900 * S, 720 * S), (930 * S, 560 * S), (1000 * S, 470 * S)], fill=(90, 120, 40), width=22 * S, joint="curve")
ld.line([(700 * S, 965 * S), (800 * S, 640 * S), (1000 * S, 470 * S)], fill=(90, 120, 40), width=18 * S, joint="curve")
img.alpha_composite(lw)
g = art_coupe(MAN, k=.82)
sh = Image.new("RGBA", g.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 160), (0, 0), g); sh = sh.filter(ImageFilter.GaussianBlur(16 * S))
gx, gy = 150 * S, 640 * S
img.alpha_composite(sh, (gx + 16 * S, gy + 22 * S)); img.alpha_composite(g, (gx, gy))
rimx, rimy = 150 + 380 * .82, 640 + 120 * .82
d = ImageDraw.Draw(img)
# cherry dropping into the coupe + splash
cherry(d, (rimx + 40) * S, (rimy - 70) * S, 46 * S)
for (dx, dy, r) in [(-60, -30, 12), (-100, -10, 9), (90, -40, 11), (130, -20, 8), (-20, -60, 7), (60, -80, 7), (-140, -40, 6)]:
    d.ellipse(((rimx + dx - r) * S, (rimy + dy - r) * S, (rimx + dx + r) * S, (rimy + dy + r) * S), fill=(214, 110, 60))
d.chord(((rimx - 80) * S, (rimy - 30) * S, (rimx + 140) * S, (rimy + 30) * S), 180, 360, fill=(214, 110, 60))
motion(d, int(rimx + 100), int(rimy - 80), P["emph_text"], angs=(-0.9, -0.4, 0.1))
bubble(img, "BEN MANHATTAN.", "MUCİDİM SANILAN KADIN", "O GECE İNGİLTERE'DEYDİ.", (150, 90, 30), (170, 50, 50), tilt=2)
cover_footer(img, P, 11, "MANHATTAN")
save_cover(img, "MN_01.jpg")
# ---- pages 2-6 ----
CREAMD = (240, 226, 200); CORAL = (242, 160, 130); GOLD = (230, 180, 90)
ang = art_bottle((60, 30, 18), glass=(110, 70, 40), label="BITTER", label_col=(250, 240, 220), h=600, cap=(220, 200, 60))
pages = [
    (2, "PARÇA 1/3 · RYE VİSKİ", ["İLK PARÇAM:", "RYE VİSKİ."], art_bottle((190, 110, 40), glass=(214, 170, 110), label="RYE", cap=(30, 30, 30), round_=True, h=600), (540, 715), -8, (690, 715), CREAMD,
     [("Çavdarla yapılan Amerikan viskisi.", 0), ("Bana baharatlı bi sertlik verir; bulamazsan bourbon da olur.", 1)]),
    (3, "PARÇA 2/3 · TATLI VERMUT", ["İKİNCİ PARÇAM:", "TATLI VERMUT."], art_bottle((120, 20, 30), glass=(160, 70, 70), label="VERMUT", cap=(200, 160, 60), h=640), (540, 715), 6, (660, 715), GOLD,
     [("Bitki ve baharatlarla tatlandırılmış kırmızı bi şarap.", 0), ("Viskiyi yumuşatır; açınca buzdolabında sakla.", 1)]),
    (4, "PARÇA 3/3 · ANGOSTURA", ["ÜÇÜNCÜ PARÇAM:", "ANGOSTURA."], ang, (540, 715), -6, (690, 715), CORAL,
     [("İki üç damlası yeter.", 0), ("Viskiyle vermutu birbirine bağlayan baharatlı bi bitter.", 1)]),
    (5, None, ["1874,", "MANHATTAN KULÜBÜ."], art_invite(), (540, 720), -3, (700, 715), CREAMD,
     [("Rivayete göre New York'taki bu kulüpte bi ziyafet verildi.", 0), ("Beni de orada Jennie Jerome icat etti.", 1)]),
    (6, None, ["O GÜNLERDE", "İNGİLTERE'DEYDİ."], art_calendar(), (540, 715), 4, (690, 715), GOLD,
     [("Jennie 30 Kasım 1874'te oğlu Winston Churchill'i doğurmuştu.", 0), ("Asıl mucidim hâlâ bilinmiyor.", 1)]),
]
run_pages(P, "MN", pages)
recipe_page(P, "bordo", "MANHATTAN", ["Rye viski", "Tatlı kırmızı vermut", "Angostura bitter", "Kokteyl kirazı (süs)"],
            "Çalkalama, buzla karıştır: berrak ve ipeksi", "kalırım. Kadehi önceden soğut.", "MN_07.jpg", "MN_08.jpg")
print("ok")
