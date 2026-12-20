"""Mai Tai (bordo, #7): cover + pages 2-8."""
from kk3 import *
P = PALETTES["bordo"]
LIME = (150, 196, 70); LIME_L = (205, 228, 140); LIME_D = (70, 110, 35)
# ---- cover ----
img = bg(P, 61); d = ImageDraw.Draw(img)
backdrop_wheel(img, LIME_D, (236, 236, 206), LIME, LIME_L, cx=830, cy=990, R=410)
g = art_maitai(k=1.0)
g = g.resize((int(g.width * .8), int(g.height * .8)), Image.LANCZOS)
sh = Image.new("RGBA", g.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 140), (0, 0), g); sh = sh.filter(ImageFilter.GaussianBlur(16 * S))
gx, gy = 40 * S, 520 * S
img.alpha_composite(sh, (gx + 16 * S, gy + 22 * S)); img.alpha_composite(g, (gx, gy))
d = ImageDraw.Draw(img)
# lime half being squeezed above glass (mid-action), outlined so it reads over the backdrop
lh = Image.new("RGBA", (320 * S, 200 * S), (0, 0, 0, 0)); ld = ImageDraw.Draw(lh)
ld.chord((10 * S, -130 * S, 310 * S, 170 * S), 0, 180, fill=(34, 24, 20))
ld.chord((20 * S, -120 * S, 300 * S, 160 * S), 0, 180, fill=LIME_D)
ld.chord((34 * S, -104 * S, 286 * S, 146 * S), 0, 180, fill=(246, 234, 214))
ld.chord((44 * S, -94 * S, 276 * S, 136 * S), 0, 180, fill=LIME)
ld.rectangle((10 * S, 14 * S, 310 * S, 24 * S), fill=(34, 24, 20))
for i in range(7):
    a_ = i * math.pi / 6
    ld.line((160 * S, 22 * S, 160 * S + 112 * S * math.cos(a_), 22 * S + 112 * S * math.sin(a_)), fill=LIME_L, width=6 * S)
lh = lh.rotate(150, expand=True, resample=Image.BICUBIC)
img.alpha_composite(lh, (int(640 * S), int(560 * S)))
d = ImageDraw.Draw(img)
for (x, y, r) in [(650, 700, 13), (620, 720, 10), (600, 690, 8), (580, 715, 9), (635, 745, 7), (560, 740, 7)]:
    d.ellipse(((x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S), fill=(230, 245, 170), outline=(34, 24, 20), width=3 * S)
motion(d, 960, 640, P["emph_text"], angs=(-0.9, -0.4, 0.1))
bubble(img, "BEN MAI TAI.", "HAVAİLİ SANILIRIM,", "KALİFORNİYA'DA DOĞDUM.", (150, 90, 30), (170, 50, 50), tilt=2)
cover_footer(img, P, 7, "MAI TAI")
save_cover(img, "MT_01.jpg")
# ---- pages 2-6 ----
CREAMD = (240, 226, 200); CORAL = (242, 160, 130)
pages = [
    (2, "PARÇA 1/3 · ROM", ["İLK PARÇAM:", "ROM."], two_bottles((196, 112, 40), "RUM", (150, 80, 30), "RHUM"), (540, 715), -6, (690, 715), CREAMD,
     [("Trader Vic beni 17 yıllık bi Jamaika romuyla yaptı.", 0), ("Bugün iki romla yapılırım: Jamaika ve Martinik.", 1)]),
    (3, "PARÇA 2/3 · LIME", ["İKİNCİ PARÇAM:", "LIME."], art_wheel(LIME_D, LIME, LIME_L), (560, 715), 10, (660, 715), CORAL,
     [("Bütün bi lime'ın suyu bende.", 0), ("Sıkılan kabuğun yarısı da bardağa girer.", 1)]),
    (4, "PARÇA 3/3 · BADEM ŞURUBU", ["ÜÇÜNCÜ PARÇAM:", "BADEM ŞURUBU."], art_orgeat(), (540, 715), -4, (690, 715), CREAMD,
     [("Fransızlar orgeat der. Portakal likörüyle bana o yumuşak tadı verir.", 0), ("Ananas mı? Orijinalimde yok.", 1)]),
    (5, None, ["1944,", "OAKLAND."], art_tiki_sign(), (540, 715), -3, (720, 715), CORAL,
     [("Trader Vic beni Kaliforniya'daki barında Tahitili dostlarına ikram etti.", 0), ("İlk yudumda \"Maita'i roa ae!\" dediler: harika!", 1)]),
    (6, None, ["ADAYA", "SONRA GİTTİM."], art_pineapple(), (560, 715), 6, (680, 715), CREAMD,
     [("1953'te Havai'deki oteller tarifimi istedi, orada bana ananas eklediler.", 0), ("Ünüm adadan, doğum yerim Kaliforniya.", 1)]),
]
run_pages(P, "MT", pages)
recipe_page(P, "bordo", "MAI TAI", ["Jamaika ve Martinik romu", "Portakal likörü (curaçao)", "Badem şurubu (orgeat)", "Taze lime suyu", "Şeker şurubu"],
            "Sıktığın lime'ın yarım kabuğunu ve bi dal", "naneyi buzun üstüne koy: Trader Vic'in süsü.", "MT_07.jpg", "MT_08.jpg")
print("ok")
