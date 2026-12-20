"""Sidecar (bordo, #27, TARİF karuseli) – KISA DÜZEN v2 (5 sayfa): kapak, malzemeler, hikâye, tarif, TARIF5."""
import sys, shutil, os
import kk_kisa as K; K.setup("tarif")
from kk8 import *
from kk4 import lemon_half, LEMON, LEMON_L, LEMON_D, art_wheel
from kk7 import art_peel, OR_RIND, OR_PITH, ORANGE, ORANGE_L
P = PALETTES["bordo"]
SIDE = (222, 140, 50); SIDE_L = (244, 176, 90)
SUGAR = (255, 253, 246)


def art_sidecar(k=1.0, peel=True):
    """coupe, amber sidecar, sugar on the OUTER rim only"""
    g = art_coupe(SIDE, k=k)
    s = S * k; d = ImageDraw.Draw(g)
    cx, top, rim = g.width / 2, 120 * s, 330 * s
    rr = random.Random(5)
    # sugar band on the outside of the rim
    for _ in range(420):
        a = rr.uniform(0, math.pi); x = cx + rim * math.cos(a) * rr.uniform(.97, 1.01)
        y = top + 36 * s * math.sin(a) + rr.uniform(0, 34) * s
        r = rr.uniform(3, 6) * s
        d.rectangle((x - r, y - r, x + r, y + r), fill=SUGAR)
    if peel:
        p = art_peel(k * .55).rotate(-20, expand=True, resample=Image.BICUBIC)
        g.alpha_composite(p, (int(cx + rim - p.width * .7), int(top - p.height * .55)))
    return g


def art_moto():
    """flat motorcycle with a sidecar"""
    L = Image.new("RGBA", (1000 * S, 640 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    TYRE = (34, 30, 28); RIM = (200, 200, 196); BODY = (70, 96, 70); BODY_L = (110, 140, 100); SC = (120, 70, 40)

    def wheel(x, y, r):
        d.ellipse(((x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S), fill=TYRE)
        d.ellipse(((x - r * .62) * S, (y - r * .62) * S, (x + r * .62) * S, (y + r * .62) * S), fill=RIM)
        d.ellipse(((x - r * .5) * S, (y - r * .5) * S, (x + r * .5) * S, (y + r * .5) * S), fill=(90, 86, 80))
        for i in range(8):
            a = i * math.pi / 4
            d.line((x * S, y * S, (x + r * .5 * math.cos(a)) * S, (y + r * .5 * math.sin(a)) * S), fill=RIM, width=4 * S)
        d.ellipse(((x - 14) * S, (y - 14) * S, (x + 14) * S, (y + 14) * S), fill=RIM)

    # sidecar (behind): wheel + tub
    wheel(560, 520, 92)
    d.rounded_rectangle((420 * S, 300 * S, 960 * S, 470 * S), 85 * S, fill=SC)
    d.polygon([(860 * S, 300 * S), (980 * S, 360 * S), (960 * S, 470 * S), (880 * S, 470 * S)], fill=SC)
    d.rounded_rectangle((500 * S, 270 * S, 800 * S, 320 * S), 24 * S, fill=(70, 40, 24))
    d.line((460 * S, 340 * S, 930 * S, 340 * S), fill=(170, 110, 64), width=10 * S)
    # motorcycle (front)
    wheel(170, 500, 120); wheel(720, 500, 120)
    d.polygon([(230 * S, 360 * S), (660 * S, 330 * S), (700 * S, 470 * S), (300 * S, 480 * S)], fill=BODY)
    d.rounded_rectangle((300 * S, 270 * S, 520 * S, 360 * S), 40 * S, fill=BODY_L)  # tank
    d.rounded_rectangle((520 * S, 290 * S, 700 * S, 340 * S), 20 * S, fill=(40, 30, 26))  # seat
    d.line((170 * S, 500 * S, 260 * S, 230 * S), fill=(150, 150, 146), width=18 * S)  # fork
    d.line((230 * S, 230 * S, 330 * S, 200 * S), fill=(40, 30, 26), width=16 * S)  # handlebar
    d.ellipse((150 * S, 270 * S, 230 * S, 330 * S), fill=(250, 236, 160))  # headlight
    d.arc((40 * S, 360 * S, 300 * S, 520 * S), 190, 300, fill=BODY, width=26 * S)  # front mudguard
    d.arc((590 * S, 360 * S, 850 * S, 520 * S), 220, 350, fill=BODY, width=26 * S)
    for (x, y) in [(830, 600), (900, 600), (960, 600)]:
        d.line((x * S, y * S, (x + 40) * S, y * S), fill=CREAM, width=8 * S)
    return L


def art_barbook2(year="1922", t1="HARRY'S ABC OF", t2="MIXING COCKTAILS", title="SIDECAR", recipe=("1/3 KONYAK", "1/3 COINTREAU", "1/3 LİMON")):
    L = Image.new("RGBA", (920 * S, 700 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.polygon([(40 * S, 120 * S), (460 * S, 160 * S), (880 * S, 120 * S), (880 * S, 660 * S), (460 * S, 690 * S), (40 * S, 660 * S)], fill=(30, 60, 90))
    d.polygon([(70 * S, 110 * S), (460 * S, 150 * S), (460 * S, 660 * S), (70 * S, 630 * S)], fill=(242, 232, 206))
    d.polygon([(460 * S, 150 * S), (850 * S, 110 * S), (850 * S, 630 * S), (460 * S, 660 * S)], fill=(236, 224, 196))
    d.line((460 * S, 150 * S, 460 * S, 660 * S), fill=(200, 180, 150), width=6 * S)
    f = F(BEBAS, 120); tw = d.textlength(year, font=f)
    d.text((265 * S - tw / 2, 190 * S), year, font=f, fill=(170, 50, 50))
    for i, t in enumerate((t1, t2)):
        f2 = F(BEBAS, 52 if i == 0 else 46)
        while d.textlength(t, font=f2) > 350 * S: f2 = F(BEBAS, f2.size // S - 2)
        tw = d.textlength(t, font=f2)
        d.text((265 * S - tw / 2, (345 + i * 62) * S), t, font=f2, fill=INK)
    for i in range(3):
        y = (500 + i * 40) * S
        d.line((120 * S, y, (410 if i % 2 else 360) * S, y), fill=(150, 136, 116), width=9 * S)
    f3 = F(BEBAS, 80); tw = d.textlength(title, font=f3)
    d.text((655 * S - tw / 2, 170 * S), title, font=f3, fill=INK)
    for i, t in enumerate(recipe):
        f4 = F(BEBAS, 48); tw = d.textlength(t, font=f4)
        d.rounded_rectangle((655 * S - tw / 2 - 16 * S, (280 + i * 82) * S, 655 * S + tw / 2 + 16 * S, (342 + i * 82) * S), 14 * S, fill=(255, 210, 110))
        d.text((655 * S - tw / 2, (285 + i * 82) * S), t, font=f4, fill=INK)
    for i in range(2):
        y = (550 + i * 40) * S
        d.line((520 * S, y, (800 if i % 2 else 760) * S, y), fill=(150, 136, 116), width=9 * S)
    return L


def art_lemons():
    L = Image.new("RGBA", (900 * S, 640 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    # whole lemon
    d.ellipse((60 * S, 200 * S, 470 * S, 520 * S), fill=LEMON_D)
    d.ellipse((76 * S, 210 * S, 456 * S, 500 * S), fill=LEMON)
    d.ellipse((30 * S, 330 * S, 90 * S, 390 * S), fill=LEMON_D); d.ellipse((440 * S, 330 * S, 500 * S, 390 * S), fill=LEMON_D)
    d.ellipse((150 * S, 250 * S, 260 * S, 300 * S), fill=LEMON_L)
    # half, cut face
    lemon_half(d, 620 * S, 330 * S, 230 * S)
    # juice drops
    for (x, y, r) in [(560, 560, 16), (620, 600, 12), (680, 570, 14)]:
        d.ellipse(((x - r) * S, (y - r * 1.3) * S, (x + r) * S, (y + r) * S), fill=(255, 238, 150))
    return L


# ---- cover ----
img = bg(P, 151)
backdrop_wheel(img, OR_RIND, OR_PITH, ORANGE, ORANGE_L, cx=900, cy=960, R=380, n=10)
k = .8
g = art_sidecar(k=k, peel=False)
gx, gy = 40, int(1135 - 670 * k)
put_cover_glass(img, g, gx, gy)
cx_, rimy = gx + 380 * k, gy + 120 * k
rim = 330 * k
# mid-action: shaker tipped over the coupe, the drink pouring in through the strainer
from kk5 import art_shaker
sh0 = art_shaker(.62)
sh0 = sh0.crop((0, int(80 * S * .62), sh0.width, sh0.height))
ANG = 100
bt = sh0.rotate(ANG, expand=True, resample=Image.BICUBIC)
mx0, my0 = 0, -sh0.height / 2 + 12 * S
t_ = math.radians(ANG)
mxr = mx0 * math.cos(t_) + my0 * math.sin(t_); myr = -mx0 * math.sin(t_) + my0 * math.cos(t_)
mouth_t = (cx_ + 70, rimy - 108)
bx = int(mouth_t[0] - (bt.width / 2 + mxr) / S); by = int(mouth_t[1] - (bt.height / 2 + myr) / S)
mouth = (bx + (bt.width / 2 + mxr) / S, by + (bt.height / 2 + myr) / S)
d = ImageDraw.Draw(img)
d.line([(mouth[0] * S, mouth[1] * S), ((mouth[0] - 14) * S, (mouth[1] + 30) * S), ((mouth[0] - 18) * S, (rimy + 8) * S)], fill=(255, 196, 96), width=26 * S, joint="curve")
rr = random.Random(4)
for _ in range(9):
    x = mouth[0] - 18 + rr.uniform(-60, 60); y = rimy - rr.uniform(4, 40); r = rr.uniform(5, 10)
    d.ellipse(((x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S), fill=SIDE_L)
put_obj(img, bt, bx, by)
d = ImageDraw.Draw(img)
motion(d, int(mouth[0] + 40), int(mouth[1] - 50), CREAM, angs=(-2.0, -1.6, -1.2))
bubble_s(img, "BEN SIDECAR.", "ADIM BİR", "MOTOSİKLET PARÇASI.", (176, 64, 52), (170, 50, 50), tilt=2, scale=.8, y=118)
cover_footer(img, P, 27, "SIDECAR")
save_cover(img, "SC_01.jpg")
if "cover" in sys.argv: sys.exit()
# ---- 2 malzemeler, 3 hikâye, 4 tarif, 5 TARİF çağrısı ----
K.parts_page(P, [(art_bottle((176, 96, 36), glass=(226, 214, 190), label="KONYAK", cap=(60, 40, 30), h=640), "KONYAK", "Fıçıda yıllanmış bi üzüm brendisi. Bütçen yetmezse iyi bi brendi de olur."),
                 (art_bottle((250, 236, 214), glass=(232, 160, 70), label="TRIPLE SEC", cap=(170, 60, 40), h=640), "PORTAKAL LİKÖRÜ", "Cointreau ya da herhangi bi triple sec."),
                 (art_lemons(), "TAZE LİMON", "Hazır değil, taze sıkılmış; likörün tatlılığını dengeler.")], "SC_02.jpg")
K.story_page(P, ["SIDECAR:", "MOTOSİKLET SEPETİ."], art_moto(),
             [("Rivayete göre 1. Dünya Savaşı'nda Paris'te bi Amerikalı yüzbaşı bara motosikletin sepetinde gelirdi.", 0), ("Bu içki onun için yapıldı, adını da o sepetten aldı.", 1)], "SC_03.jpg", disc_col=(246, 196, 84))
recipe_page(P, "bordo", "SIDECAR", ["Konyak (ya da brendi)", "Portakal likörü (triple sec)", "Taze limon suyu", "Buz", "Kenar için toz şeker"],
            "Şekeri kadehin sadece dış kenarına sür;", "içine düşerse içki fazla tatlanır.", "SC_04.jpg", idx=4)
K.finish("bordo", "tarif", "SC")
print("ok")
