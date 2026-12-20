"""Sazerac (bordo, #17): cover + pages 2-8."""
from kk6 import *
P = PALETTES["bordo"]
# ---- cover ----
img = bg(P, 97)
backdrop_grapes(img, 870, 1000, 380)
k = .8
g = art_sazerac(k=k, peel=False)
sh = Image.new("RGBA", g.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 160), (0, 0), g); sh = sh.filter(ImageFilter.GaussianBlur(16 * S))
gx, gy = 120, int(1118 - 600 * k)
img.alpha_composite(sh, ((gx + 16) * S, (gy + 22) * S)); img.alpha_composite(g, (gx * S, gy * S))
rimx, rimy = gx + 350 * k, gy + 140 * k
# lemon peel being squeezed (folded) over the glass, oil mist spraying down
pl = Image.new("RGBA", (320 * S, 200 * S), (0, 0, 0, 0)); pd = ImageDraw.Draw(pl)
pd.arc((20 * S, 20 * S, 300 * S, 380 * S), 200, 340, fill=(214, 170, 30), width=70 * S)
pd.arc((26 * S, 26 * S, 294 * S, 374 * S), 202, 338, fill=(250, 214, 60), width=58 * S)
pd.arc((80 * S, 84 * S, 240 * S, 320 * S), 205, 335, fill=(255, 246, 214), width=12 * S)
rr0 = random.Random(2)
for _ in range(40):
    a_ = math.radians(rr0.uniform(210, 330)); rad = rr0.uniform(125, 165)
    x = 160 + rad * math.cos(a_) * 1.0; y = 200 + rad * math.sin(a_) * 1.25
    pd.ellipse(((x - 4) * S, (y - 4) * S, (x + 4) * S, (y + 4) * S), fill=(230, 186, 40))
pl = pl.rotate(-20, expand=True, resample=Image.BICUBIC)
px, py = int(rimx + 190), int(rimy - 60)
shp = Image.new("RGBA", pl.size, (0, 0, 0, 0)); shp.paste((0, 0, 0, 140), (0, 0), pl); shp = shp.filter(ImageFilter.GaussianBlur(10 * S))
img.alpha_composite(shp, ((px + 12) * S, (py + 16) * S)); img.alpha_composite(pl, (px * S, py * S))
d = ImageDraw.Draw(img)
rr = random.Random(5)
for _ in range(34):
    t = rr.uniform(0, 1); x = px + 40 - t * 200 + rr.uniform(-30, 30); y = py + 120 + t * 60 + rr.uniform(-20, 20); r = rr.uniform(4, 9)
    d.ellipse(((x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S), fill=(255, 226, 110))
motion(d, px + 330, py + 120, P["emph_text"], angs=(-0.5, 0.0, 0.5))
bubble(img, "BEN SAZERAC.", "ADIMI BİR KONYAKTAN ALDIM,", "İÇİMDE VİSKİ VAR.", (150, 90, 30), (170, 50, 50), tilt=-2)
cover_footer(img, P, 17, "SAZERAC")
save_cover(img, "SZ_01.jpg")
# ---- pages 2-6 ----
CREAMD = (240, 226, 200); CORAL = (242, 160, 130); GOLD = (230, 180, 90)
pages = [
    (2, "PARÇA 1/3 · ÇAVDAR VİSKİSİ", ["İLK PARÇAM:", "ÇAVDAR VİSKİSİ."], art_bottle((190, 110, 40), glass=(214, 170, 110), label="RYE", cap=(30, 30, 30), h=640), (540, 715), -8, (690, 715), GOLD,
     [("Rye denen baharatlı Amerikan viskisi.", 0), ("Bulamazsan bourbon da olur; biraz daha tatlı olurum.", 1)]),
    (3, "PARÇA 2/3 · ABSENT", ["İKİNCİ PARÇAM:", "ABSENT."], art_bottle((120, 190, 90), glass=(170, 210, 150), label="ABSENT", cap=(40, 60, 30), h=640), (540, 715), 6, (660, 715), CREAMD,
     [("Birkaç damlası yeter; sadece bardağı çalkalamak için.", 0), ("Bulamazsan pastis ya da rakı gibi anasonlu bi içki kullan.", 1)]),
    (4, "PARÇA 3/3 · PEYCHAUD'S", ["ÜÇÜNCÜ PARÇAM:", "PEYCHAUD'S."], art_bottle((200, 40, 40), glass=(220, 120, 110), label="BITTERS", cap=(240, 220, 180), h=600), (540, 715), -6, (690, 715), CORAL,
     [("Anason kokulu kırmızı bi bitter; New Orleans'lı eczacı Antoine Peychaud yaptı.", 0), ("Bulamazsan Angostura kullan.", 1)]),
    (5, None, ["ADIMI BİR", "KONYAKTAN ALDIM."], art_cognac(), (540, 720), -3, (700, 715), GOLD,
     [("New Orleans'ta beni önce Sazerac de Forge et Fils adlı Fransız konyağıyla yaptılar.", 0), ("Adım oradan.", 1)]),
    (6, None, ["BAĞLAR KURUDU,", "VİSKİ GELDİ."], art_dead_vine(), (540, 715), 0, (690, 715), CREAMD,
     [("1800'lerin sonunda filoksera böceği Fransız bağlarını kuruttu.", 0), ("Konyak bulunamayınca içime çavdar viskisi girdi.", 1)]),
]
run_pages(P, "SZ", pages)
recipe_page(P, "bordo", "SAZERAC", ["Çavdar viskisi (rye)", "Şeker (küp ya da şurup)", "Peychaud's bitter", "Absent (bardağı çalkalamak için)", "Limon kabuğu"],
            "Bardağı absentle çalkala, fazlasını dök;", "buzla karıştır, buzsuz servis et.", "SZ_07.jpg", "SZ_08.jpg")
print("ok")
