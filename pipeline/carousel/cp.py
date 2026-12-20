"""Caipirinha (komur, #16): cover + pages 2-8."""
from kk6 import *
P = PALETTES["komur"]
# ---- cover ----
img = bg(P, 96)
backdrop_wheel(img, LIME_D, (236, 240, 214), LIME, LIME_L, cx=900, cy=1000, R=410, n=10)
k = .86
g = art_caipi(k=k)
sh = Image.new("RGBA", g.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 170), (0, 0), g); sh = sh.filter(ImageFilter.GaussianBlur(16 * S))
gx, gy = 150, int(1118 - 640 * k)
img.alpha_composite(sh, ((gx + 16) * S, (gy + 22) * S)); img.alpha_composite(g, (gx * S, gy * S))
rimx, rimy = gx + 350 * k, gy + 150 * k
d = ImageDraw.Draw(img)
# garlic clove being flicked out of the glass, splash drops
gcx, gcy = rimx + 330, rimy + 60
gl = Image.new("RGBA", img.size, (0, 0, 0, 0)); gd = ImageDraw.Draw(gl)
bl = Image.new("RGBA", (400 * S, 420 * S), (0, 0, 0, 0)); garlic_bulb(ImageDraw.Draw(bl), 200 * S, 240 * S, 120 * S)
bl = bl.rotate(-24, expand=True, resample=Image.BICUBIC); gl.alpha_composite(bl, (int((gcx - 200) * S), int((gcy - 230) * S)))
shg = Image.new("RGBA", img.size, (0, 0, 0, 0)); shg.paste((0, 0, 0, 170), (0, 0), gl); shg = shg.filter(ImageFilter.GaussianBlur(12 * S))
img.alpha_composite(shg, (14 * S, 18 * S)); img.alpha_composite(gl); d = ImageDraw.Draw(img)
for (x, y, r) in [(rimx + 120, rimy - 30, 12), (rimx + 170, rimy - 70, 9), (rimx + 70, rimy - 60, 8), (rimx + 210, rimy - 10, 7), (rimx + 30, rimy - 30, 7)]:
    d.ellipse(((x - r) * S, (y - r * 1.3) * S, (x + r) * S, (y + r) * S), fill=(220, 236, 180))
d.line([((rimx + 40) * S, (rimy - 10) * S), ((rimx + 150) * S, (rimy - 90) * S), ((gcx - 120) * S, (gcy - 10) * S)], fill=P["emph_text"], width=6 * S, joint="curve")
motion(d, int(gcx + 110), int(gcy - 60), P["emph_text"], angs=(-1.1, -0.6, -0.1))
bubble(img, "BEN CAIPIRINHA.", "İLK TARİFİMDE", "SARIMSAK VARDI.", (176, 64, 52), (96, 140, 32), tilt=2)
cover_footer(img, P, 16, "CAIPIRINHA")
save_cover(img, "CP_01.jpg")
# ---- pages 2-6 ----
CREAMD = (236, 226, 200); CORAL = (242, 140, 110)
pages = [
    (2, "PARÇA 1/3 · CACHAÇA", ["İLK PARÇAM:", "CACHAÇA."], art_bottle((240, 240, 232), glass=(200, 220, 214), label="CACHAÇA", cap=(140, 90, 50), h=640), (540, 715), -8, (690, 715), CORAL,
     [("Taze şeker kamışı suyundan yapılan Brezilya içkisi.", 0), ("Bulamazsan beyaz rom kullan; tadım biraz değişir.", 1)]),
    (3, "PARÇA 2/3 · LIME", ["İKİNCİ PARÇAM:", "LIME."], art_wheel(LIME_D, LIME, LIME_L, r=300, seg=10, seed=2), (540, 715), 0, (660, 715), CREAMD,
     [("Kabuğuyla dilimlenip bardağın içinde ezilir.", 0), ("Kabuktaki yağlar bana kokumu verir.", 1)]),
    (4, "PARÇA 3/3 · TOZ ŞEKER", ["ÜÇÜNCÜ PARÇAM:", "TOZ ŞEKER."], art_sugar(3, 200), (540, 715), 0, (690, 715), CORAL,
     [("Lime'ın ekşisini yumuşatır.", 0), ("Toz şeker kullan; ezerken lime suyunda erir.", 1)]),
    (5, None, ["1918,", "İSPANYOL GRİBİ."], art_remedy(), (540, 720), -3, (700, 715), CREAMD,
     [("Rivayete göre São Paulo'da beni ilaç diye yaptılar:", 0), ("lime, sarımsak, bal ve cachaça.", 1)]),
    (6, None, ["SARIMSAK GİTTİ,", "BUZ GELDİ."], art_caipi(), (540, 715), 3, (690, 715), LIME,
     [("Zamanla sarımsakla bal çıktı, yerine şeker ve buz girdi.", 0), ("İlaçtan Brezilya'nın ulusal kokteyline döndüm.", 1)]),
]
run_pages(P, "CP", pages)
recipe_page(P, "komur", "CAIPIRINHA", ["Cachaça", "Lime (kabuğuyla, dilimlenmiş)", "Beyaz toz şeker", "Kırık buz"],
            "Lime'ı şekerle bardakta ez, kırık buzu", "doldur, cachaça'yı ekleyip karıştır.", "CP_07.jpg", "CP_08.jpg")
print("ok")
