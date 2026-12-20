"""Paloma (bordo, #19): cover + pages 2-8."""
from kk7 import *
P = PALETTES["bordo"]
# ---- cover ----
img = bg(P, 101)
backdrop_wheel(img, GF_RIND, GF_PITH, GF, GF_L, cx=860, cy=1000, R=410)
k = .64
g = art_paloma(k=k)
gx, gy = 290, 665
put_cover_glass(img, g, gx, gy)
rimx, rimy = gx + 280 * k, gy + 180 * k
# salt shaker tipped over the rim, salt falling (mid-action)
sk = .62
src = art_salt_shaker(sk)
ANG = 120
sh_ = src.rotate(ANG, expand=True, resample=Image.BICUBIC)
cx_, cy_ = rimx + 200, rimy - 100
put_obj(img, sh_, int(cx_ - sh_.width / S / 2), int(cy_ - sh_.height / S / 2))
d = ImageDraw.Draw(img)
t = math.radians(ANG); L_ = 200 * sk
capx, capy = cx_ - L_ * math.sin(t), cy_ - L_ * math.cos(t)
rr = random.Random(5)
for i in range(26):
    f_ = rr.uniform(0, 1)
    x = capx + (rimx + rr.uniform(-60, 60) - capx) * f_ + rr.uniform(-10, 10)
    y = capy + (rimy - 10 - capy) * f_ + rr.uniform(-8, 8)
    r = rr.uniform(4, 7)
    d.rectangle(((x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S), fill=SALT, outline=INK, width=2 * S)
motion(d, int(cx_ + 125), int(cy_ + 25), INK, angs=(-0.2, 0.3, 0.8))
bubble(img, "BEN PALOMA.", "MEKSİKA'NIN GÖZDESİ", "MARGARITA DEĞİL, BENİM.", (150, 90, 30), (170, 50, 50), tilt=2)
cover_footer(img, P, 19, "PALOMA")
save_cover(img, "PL_01.jpg")
# ---- pages 2-6 ----
CREAMD = (236, 226, 200); CORAL = P["emph_text"]; LIMEC = (150, 196, 70)
pages = [
    (2, "PARÇA 1/3 · TEKİLA", ["İLK PARÇAM:", "TEKİLA."], art_bottle((246, 238, 214), glass=(206, 226, 222), label="TEKİLA", cap=(60, 40, 30), h=640), (540, 715), -8, (690, 715), LIMEC,
     [("Agavdan gelen o otsu tat benim temelim.", 0), ("Blanco da olur, reposado da.", 1)]),
    (3, "PARÇA 2/3 · GREYFURT SODASI", ["İKİNCİ PARÇAM:", "GREYFURT SODASI."], art_grapefruit_soda(), (540, 720), 0, (660, 715), CREAMD,
     [("Ekşi, hafif acı ve bol gazlı.", 0), ("Bulamazsan taze greyfurt suyuna soda ve bi tutam şeker ekle.", 1)]),
    (4, "PARÇA 3/3 · LIME VE TUZ", ["ÜÇÜNCÜ PARÇAM:", "LIME VE TUZ."], art_lime_salt(), (540, 720), 0, (690, 715), CORAL,
     [("Lime greyfurdu canlandırır.", 0), ("Bardağın kenarındaki tuz ise acılığı yumuşatır.", 1)]),
    (5, None, ["HERKES", "MARGARITA'YI BİLİR."], art_margarita(), (540, 720), -4, (700, 715), CREAMD,
     [("Meksika dışında sorsan ilk o akla gelir.", 0), ("Ama Meksika'da çoğu kişi tekilasını benimle içer.", 1)]),
    (6, None, ["ADIM", "\"GÜVERCİN\"."], art_dove(), (540, 715), 0, (690, 715), CORAL,
     [("Paloma, İspanyolcada güvercin demek. Kimin icat ettiği bilinmiyor.", 0), ("Tarifim kolay; evde iki dakikada yaparsın.", 1)]),
]
run_pages(P, "PL", pages)
recipe_page(P, "bordo", "PALOMA", ["Tekila", "Greyfurt sodası", "Taze lime suyu", "Tuz (bardak kenarına)", "Buz"],
            "Tuzu bardak kenarının sadece yarısına sür;", "her yudumda tuzlu mu tuzsuz mu, sen seç.", "PL_07.jpg", "PL_08.jpg")
print("ok")
