"""Kir Royale (bordo, #25, TARİF karuseli): cover + pages 2-7 (+ 8 = TARIF_bordo_08.jpg)."""
import sys, shutil
from kk8 import *
from kk6 import grape
P = PALETTES["bordo"]
KIR = (222, 64, 108); KIR_L = (246, 128, 158)
CAS = (52, 20, 56); CAS_H = (150, 104, 170); CAS_D = (28, 8, 30)


def backdrop_cassis(img, cx, cy, R):
    """giant blackcurrant sprig: dark berries on a stem with leaves"""
    lw = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lw)
    cx, cy, R = cx * S, cy * S, R * S
    from mj_art import draw_leaf
    draw_leaf(d, cx + R * .35, cy - R * 1.0, R * 1.0, R * .42, -0.6, col=(80, 136, 60), vein=(150, 190, 100))
    draw_leaf(d, cx - R * .45, cy - R * .95, R * .8, R * .34, -2.4, col=(96, 150, 70), vein=(160, 200, 110))
    pts = [(cx - R * .05 + R * .5 * math.sin(j / 9 * 1.4), cy - R * 1.05 + R * 2.0 * j / 9) for j in range(10)]
    d.line(pts, fill=(110, 80, 50), width=20 * S, joint="curve")
    r = R * .2
    for j, (dx, dy) in enumerate([(-.55, -.55), (.0, -.6), (.5, -.45), (-.75, -.1), (-.25, -.15), (.25, -.05), (.72, .02),
                                  (-.5, .32), (0, .35), (.48, .42), (-.2, .74), (.28, .8)]):
        bx, by = cx + dx * R * 1.05, cy + dy * R * 1.1
        d.line((bx, by, pts[min(9, int((dy + 1) * 4.5))][0], pts[min(9, int((dy + 1) * 4.5))][1]), fill=(110, 80, 50), width=8 * S)
        grape(d, bx, by, r * (1 - .06 * (j % 3)), col=CAS, hi=CAS_H, dark=CAS_D)
        d.ellipse((bx - r * .16, by + r * .72, bx + r * .16, by + r * .98), fill=(90, 60, 40))  # dried flower tip
    img.alpha_composite(lw)


def art_bucket():
    """ice bucket with a champagne bottle"""
    L = Image.new("RGBA", (700 * S, 900 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    bt = art_champagne(h=640)
    bt = bt.rotate(-12, expand=True, resample=Image.BICUBIC)
    L.alpha_composite(bt, (int(330 * S - bt.width / 2), 0))
    d = ImageDraw.Draw(L)
    top, bot = 430 * S, 860 * S
    d.polygon([(90 * S, top), (610 * S, top), (550 * S, bot), (150 * S, bot)], fill=STEEL)
    d.rounded_rectangle((70 * S, top - 30 * S, 630 * S, top + 30 * S), 24 * S, fill=STEEL_L)
    for x in (55, 645):
        d.ellipse(((x - 34) * S, (top + 50) * S, (x + 34) * S, (top + 118) * S), outline=STEEL_D, width=12 * S)
    d.line((170 * S, top + 70 * S, 210 * S, bot - 40 * S), fill=(250, 252, 255), width=16 * S)
    rr = random.Random(4)
    for (x, y, a) in [(150, 395, .3), (250, 380, 1.0), (440, 385, .5), (540, 400, 1.3), (200, 410, .8), (500, 412, .1)]:
        ice_cube(d, x * S, y * S, 52 * S, a)
    return L


def art_menu():
    """chalk board: BLANC-CASSIS struck through, KIR below"""
    L = Image.new("RGBA", (820 * S, 760 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((30 * S, 30 * S, 790 * S, 730 * S), 30 * S, fill=(150, 104, 62))
    d.rounded_rectangle((70 * S, 70 * S, 750 * S, 690 * S), 16 * S, fill=(40, 52, 46))
    f = F(BEBAS, 120); t = "BLANC-CASSIS"; tw = d.textlength(t, font=f)
    d.text((410 * S - tw / 2, 120 * S), t, font=f, fill=(230, 230, 220))
    d.line((410 * S - tw / 2 - 20 * S, 205 * S, 410 * S + tw / 2 + 20 * S, 185 * S), fill=(236, 70, 70), width=16 * S)
    d.polygon([(380 * S, 300 * S), (440 * S, 300 * S), (410 * S, 350 * S)], fill=(246, 196, 84))
    f2 = F(BEBAS, 250); t2 = "KIR"; tw = d.textlength(t2, font=f2)
    d.text((410 * S - tw / 2, 360 * S), t2, font=f2, fill=(246, 196, 84))
    return L


# ---- cover ----
img = bg(P, 131)
backdrop_cassis(img, 880, 930, 380)
k = .68
g = art_flute(KIR, k=k, twist=False)
gx, gy = 370, int(720 - 120 * k)
put_cover_glass(img, g, gx, gy)
cx_, rimy = gx + 230 * k, gy + 120 * k
hw = 110 * k
d = ImageDraw.Draw(img)
# champagne bottle tipped, pouring into the flute (mid-pour); pink foam rising over the rim
ANG = 112
src = art_champagne(h=560)
bt = src.rotate(ANG, expand=True, resample=Image.BICUBIC)
mx0, my0 = 0, 20 * S - src.height / 2
t_ = math.radians(ANG)
mxr = mx0 * math.cos(t_) + my0 * math.sin(t_); myr = -mx0 * math.sin(t_) + my0 * math.cos(t_)
bx = int(cx_ + 130 - (bt.width / 2 + mxr) / S); by = int(rimy - 135 - (bt.height / 2 + myr) / S)
mouth = (bx + (bt.width / 2 + mxr) / S, by + (bt.height / 2 + myr) / S)
FOAM_P = (252, 214, 222)
d.line([(mouth[0] * S, mouth[1] * S), ((mouth[0] - 40) * S, (mouth[1] + 20) * S), ((cx_ + 20) * S, (rimy - 50) * S)], fill=(250, 236, 180), width=18 * S, joint="curve")
# foam dome + drips over the rim
d.chord(((cx_ - hw - 14) * S, (rimy - 80) * S, (cx_ + hw + 14) * S, (rimy + 30) * S), 180, 360, fill=FOAM_P)
for (x0, ln) in [(cx_ - hw - 4, 120), (cx_ + hw + 2, 170)]:
    pts = [(x0 + (j / 10) * (-6 if x0 < cx_ else 6), rimy - 12 + ln * j / 10) for j in range(11)]
    d.line([(p[0] * S, p[1] * S) for p in pts], fill=FOAM_P, width=20 * S, joint="curve")
    ex, ey = pts[-1]; d.ellipse(((ex - 15) * S, (ey - 10) * S, (ex + 15) * S, (ey + 18) * S), fill=FOAM_P)
rr = random.Random(9)
for _ in range(14):
    x = cx_ + rr.uniform(-hw - 40, hw + 40); y = rimy - rr.uniform(70, 150); r = rr.uniform(5, 11)
    d.ellipse(((x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S), fill=(255, 240, 244), outline=INK, width=2 * S)
put_obj(img, bt, bx, by)
d = ImageDraw.Draw(img)
motion(d, int(cx_ - hw - 40), int(rimy - 40), P["emph_text"], angs=(2.7, 3.2, 3.7))
bubble_s(img, "BEN KIR ROYALE.", "ADIMI BİR", "RAHİPTEN ALDIM.", (176, 64, 52), (170, 50, 50), tilt=2)
cover_footer(img, P, 25, "KIR ROYALE")
save_cover(img, "KR_01.jpg")
if "cover" in sys.argv: sys.exit()
# ---- pages 2-6 ----
CREAMD = (236, 226, 200); CORAL = P["emph_text"]; GOLDY = (246, 196, 84)
pages = [
    (2, "PARÇA 1/3 · FRENK ÜZÜMÜ LİKÖRÜ", ["İLK PARÇAM:", "FRENK ÜZÜMÜ LİKÖRÜ."], art_bottle(CAS, glass=(80, 40, 84), label="CASSIS", cap=(200, 160, 80), h=640), (540, 715), -8, (690, 715), CORAL,
     [("Fransızca adı crème de cassis: koyu, tatlı bi likör.", 0), ("Bulamazsan böğürtlen ya da ahududu likörü kullan.", 1)]),
    (3, "PARÇA 2/3 · ŞAMPANYA", ["İKİNCİ PARÇAM:", "ŞAMPANYA."], art_champagne(h=700), (540, 715), 6, (660, 715), CREAMD,
     [("Kuru, yani brüt bi şampanya.", 0), ("Bütçen yetmezse kuru bi köpüklü şarap da olur.", 1)]),
    (4, "PARÇA 3/3 · SOĞUK", ["ÜÇÜNCÜ PARÇAM:", "BUZ GİBİ SOĞUK."], art_bucket(), (540, 715), 0, (690, 715), GOLDY,
     [("Kadehime buz girmez.", 0), ("O yüzden şişeyi buzlu kovada ya da buzdolabında iyice soğut.", 1)]),
    (5, None, ["HEM RAHİP,", "HEM BELEDİYE BAŞKANI."], two_bottles((236, 222, 150), "ALIGOTÉ", CAS, "CASSIS"), (540, 720), -3, (700, 715), CREAMD,
     [("Félix Kir Katolik bi rahipti; 1945'te Dijon'un belediye başkanı oldu.", 0), ("Davetlerde bölgenin iki ürününü ikram etti: beyaz şarap ve frenk üzümü likörü.", 1)]),
    (6, None, ["ESKİ ADIM:", "BLANC-CASSIS."], art_menu(), (540, 715), 3, (690, 715), CORAL,
     [("Zamanla bu içki onun adıyla anıldı: Kir.", 0), ("Beyaz şarap yerine şampanya koyunca ben doğdum: Kir Royale.", 1)]),
]
run_pages(P, "KR", pages)
TP = "/home/claude/kk-gorseller/kalabaliga-kokteyl/tarif/TARIF_bordo_08.jpg"
shutil.copy(TP, "KK_bordo_08.jpg")  # recipe_page 8. sayfayı buradan kopyalar
recipe_page(P, "bordo", "KIR ROYALE", ["Frenk üzümü likörü", "Soğuk şampanya", "(ya da kuru köpüklü şarap)", "Soğutulmuş flüt kadeh"],
            "Önce likörü koy, köpüklüyü yavaşça üstüne dök;", "karıştırma, yoksa köpüğü kaçar.", "KR_07.jpg", "KR_08.jpg")
import os; os.remove("KK_bordo_08.jpg")
print("ok")
