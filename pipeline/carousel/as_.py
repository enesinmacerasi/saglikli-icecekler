"""Aperol Spritz (komur, #10): cover + pages 2-8."""
from kk4 import *
P = PALETTES["komur"]
SPR = (244, 110, 30)
# ---- cover ----
img = bg(P, 81)
backdrop_wheel(img, ORANGE_D, (255, 236, 200), ORANGE, ORANGE_L, cx=850, cy=1000, R=410, n=10)
g = art_wineglass(SPR, k=.66)
sh = Image.new("RGBA", g.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 160), (0, 0), g); sh = sh.filter(ImageFilter.GaussianBlur(16 * S))
gx, gy = 200 * S, 540 * S
img.alpha_composite(sh, (gx + 16 * S, gy + 22 * S)); img.alpha_composite(g, (gx, gy))
rimx, rimy = 200 + 360 * .66, 540 + 120 * .66
# siphon (flipped, tilted toward the glass) spraying soda into it
A = 14; K = .6
sp0 = art_siphon(jet=False).transpose(Image.FLIP_LEFT_RIGHT)
w0, h0 = sp0.size
sp = sp0.rotate(A, expand=True, resample=Image.BICUBIC)
sp = sp.resize((int(sp.width * K), int(sp.height * K)), Image.LANCZOS)
spx, spy = 560 * S, 620 * S
ssh = Image.new("RGBA", sp.size, (0, 0, 0, 0)); ssh.paste((0, 0, 0, 150), (0, 0), sp); ssh = ssh.filter(ImageFilter.GaussianBlur(14 * S))
img.alpha_composite(ssh, (spx + 14 * S, spy + 18 * S)); img.alpha_composite(sp, (spx, spy))
# spout tip position after flip+rotate+scale
px, py = (900 - 568) * S, 170 * S
a = math.radians(A); cx0, cy0 = w0 / 2, h0 / 2
rx = (px - cx0) * math.cos(a) + (py - cy0) * math.sin(a); ry = -(px - cx0) * math.sin(a) + (py - cy0) * math.cos(a)
tipx = spx / S + (sp.width / K / 2 + rx) * K / S; tipy = spy / S + (sp.height / K / 2 + ry) * K / S
d = ImageDraw.Draw(img)
mx_, my_ = (tipx + rimx) / 2, min(tipy, rimy) - 15
pts = [((1 - t) ** 2 * tipx + 2 * (1 - t) * t * mx_ + t * t * (rimx + 40), (1 - t) ** 2 * tipy + 2 * (1 - t) * t * my_ + t * t * (rimy + 10)) for t in [i / 20 for i in range(21)]]
d.line([(x * S, y * S) for x, y in pts], fill=(220, 240, 255), width=24 * S, joint="curve")
d.line([(x * S, y * S) for x, y in pts], fill=(255, 255, 255), width=9 * S, joint="curve")
rr = random.Random(5)
for _ in range(16):
    x = rimx + rr.uniform(-40, 120); y = rimy + rr.uniform(-70, 10); r = rr.uniform(5, 11)
    d.ellipse(((x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S), fill=(220, 240, 255))
bubble(img, "BEN APEROL SPRITZ.", "İTALYAN'IM AMA", "ADIM ALMANCA.", (176, 64, 52), (96, 140, 32), tilt=-2)
d = ImageDraw.Draw(img)
motion(d, int(tipx) + 10, int(tipy) - 50, P["emph_text"], angs=(-1.9, -1.4, -0.9))
cover_footer(img, P, 10, "APEROL SPRITZ")
save_cover(img, "AS_01.jpg")
# ---- pages 2-6 ----
CREAMD = (236, 226, 200); CORAL = (242, 140, 110); LIMEC = (150, 196, 70)
pages = [
    (2, "PARÇA 1/3 · PROSECCO", ["İLK PARÇAM:", "PROSECCO."], art_bubbly("PROSECCO", h=640), (540, 715), -8, (690, 715), CORAL,
     [("Kuzey İtalya'nın köpüklü beyaz şarabı.", 0), ("Bulamazsan herhangi bi kuru köpüklü şarap iş görür.", 1)]),
    (3, "PARÇA 2/3 · APEROL", ["İKİNCİ PARÇAM:", "APEROL."], art_bottle(SPR, glass=(250, 200, 150), label="APEROL", cap=(30, 60, 110), h=620), (540, 715), 6, (660, 715), CREAMD,
     [("1919'da Padova'da doğdu.", 0), ("Turuncu ve hafif acı; alkolü sadece %11 civarı.", 1)]),
    (4, "PARÇA 3/3 · SODA", ["ÜÇÜNCÜ PARÇAM:", "SODA."], art_siphon(jet=False), (560, 715), 0, (690, 715), LIMEC,
     [("En son bi fışkırtma soda.", 0), ("Sade maden suyu da olur; beni hafif ve ferah tutar.", 1)]),
    (5, None, ["1800'LER,", "VENEDİK."], art_soldier_cap(), (540, 720), 0, (700, 715), CORAL,
     [("Venedik ve çevresi o zaman Avusturya'nın elindeydi.", 0), ("Askerler yerel şarabı sert buldu, içine biraz su sıktırdı.", 1)]),
    (6, None, ["SPRITZEN:", "FIŞKIRTMAK."], art_siphon(jet=True), (560, 715), -6, (690, 715), CREAMD,
     [("Almancada spritzen 'fışkırtmak' demek; adım oradan geldi.", 0), ("Sonra İtalyanlar bana Aperol ve köpüklü şarap ekledi.", 1)]),
]
run_pages(P, "AS", pages)
recipe_page(P, "komur", "APEROL SPRITZ", ["Prosecco", "Aperol", "Soda", "Bol buz", "Portakal dilimi (süs)"],
            "Kadehi buzla doldur: önce prosecco, sonra Aperol,", "en son soda. Bi kez hafifçe karıştır, çalkalama.", "AS_07.jpg", "AS_08.jpg")
print("ok")
