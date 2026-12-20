"""Tequila Sunrise (komur, #34, KİTAP karuseli, YAPAY ZEKA günü, VS formatı) – barmen notu: grenadini en son dök, karıştırma.
Kaynak: Wikipedia 'Tequila sunrise' (IBA 45 tekila, 90 portakal suyu, 15 grenadin; 'do not stir'); vinepair.com (grenadin dibe çöker,
karıştırma); talesofthecocktail.org (Trident, Sausalito, 1972 Rolling Stones). 5 sayfa: vs_cover, malzemeler, neden, tarif kartı, KK5AI."""
import os, sys, random, math
import kk_kisa as K; K.setup("kitap")
import kk
from kk_formats import *
from kk7 import ice_cube
from bold import art_bottle, art_wheel
OUT = "/home/claude/kk-gorseller/tequila-sunrise/v1/"
P = PALETTES["komur"]
TOP = (252, 186, 40); MID = (246, 120, 40); BOT_ = (196, 24, 52); STIR = (236, 96, 62)
OR_R, OR_F, OR_L = (220, 110, 20), (250, 160, 40), (255, 205, 110)


def lerp(a, b, k): return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))


def art_ts(stirred=False, k=1.0, arrows=False):
    s = S * k; L_ = Image.new("RGBA", (int(560 * s), int(900 * s)), (0, 0, 0, 0)); d = ImageDraw.Draw(L_)
    x0, x1, top, bot = 100 * s, 460 * s, 160 * s, 860 * s
    lt = top + 70 * s; lb = bot - 30 * s
    for yy in range(int(lt), int(lb)):
        u = (yy - lt) / (lb - lt)
        if stirred: c = STIR
        elif u < .45: c = TOP
        elif u < .7: c = lerp(TOP, MID, (u - .45) / .25)
        else: c = lerp(MID, BOT_, min(1, (u - .7) / .22))
        d.line((x0 + 12 * s, yy, x1 - 12 * s, yy), fill=c)
    rr = random.Random(5)
    for (cx, cy) in [(190, 280), (340, 270), (260, 400), (380, 420), (180, 520)]:
        ice_cube(d, cx * s, cy * s, 60 * s, rr.uniform(-.4, .4), fill=(250, 236, 214), edge=(255, 255, 255))
    if arrows:
        for (ax, ay) in [(170, 610), (390, 600)]:
            d.line((ax * s, ay * s, ax * s, (ay + 150) * s), fill=CREAM, width=int(12 * s))
            d.polygon([((ax - 26) * s, (ay + 140) * s), ((ax + 26) * s, (ay + 140) * s), (ax * s, (ay + 185) * s)], fill=CREAM)
    w = art_wheel(OR_R, OR_F, OR_L, r=int(90 * k), seg=10, seed=3)
    w = w.crop((0, 0, w.width, w.height // 2 + 4 * S))
    L_.alpha_composite(w.rotate(-20, expand=True), (int(350 * s), int(85 * s)))
    d = ImageDraw.Draw(L_)
    d.line([(x0, top), (x0 + 12 * s, bot), (x1 - 12 * s, bot), (x1, top)], fill=CREAM, width=int(11 * s))
    d.rectangle((x0 + 12 * s, bot - 34 * s, x1 - 12 * s, bot), fill=(240, 228, 210))
    d.ellipse((x0, top - 22 * s, x1, top + 22 * s), outline=CREAM, width=int(8 * s))
    d.line((x0 + 40 * s, top + 60 * s, x0 + 52 * s, bot - 120 * s), fill=(255, 255, 250), width=int(12 * s))
    return L_


def art_oj():
    L_ = Image.new("RGBA", (700 * S, 600 * S), (0, 0, 0, 0))
    b = art_bottle((250, 160, 40), glass=(250, 200, 120), label="PORTAKAL", cap=(220, 110, 20), h=520, round_=True)
    L_.alpha_composite(b, (60 * S, 40 * S))
    w = art_wheel(OR_R, OR_F, OR_L, r=150, seg=10, seed=5)
    L_.alpha_composite(w, (360 * S, 260 * S))
    return L_


if __name__ == "__main__":
    os.chdir(OUT)
    vs_cover(P, "TEQUILA SUNRISE:", "SAKIN KARIŞTIRMA.", art_ts(True), art_ts(False), "KARIŞTIRILMIŞ", "KARIŞTIRILMAMIŞ",
             "gün doğumu kaybolur", "kırmızı dipte, sarı üstte", "01.jpg", series=34)
    if "cover" in sys.argv: sys.exit()
    K.parts_page(P, [(art_bottle((240, 232, 200), glass=(220, 210, 170), label="TEKİLA", cap=(60, 120, 60), h=640), "TEKİLA", "Beyaz (blanco) tekila; renkli olanı da olur."),
                     (art_oj(), "PORTAKAL SUYU", "Taze sıkılmışı en iyisi; hazır alacaksan şekersiz, yüzde yüz olanı."),
                     (art_bottle((196, 24, 52), glass=(220, 120, 130), label="GRENADİN", cap=(40, 40, 40), h=600), "GRENADİN", "Kırmızı, tatlı nar şurubu. Bulamazsan ev yapımı nar şurubu; nar ekşisi olmaz.")], "02.jpg",
                 title=("İÇİMDE", "ÜÇ ŞEY VAR."))
    K.story_page(P, ["ŞURUP AĞIRDIR,", "DİBE ÇÖKER."], art_ts(False, arrows=True),
                 [("Grenadin koyu, şekerli bi şurup; portakal suyundan ağır, bardağın dibine iner.", 0), ("Karıştırmazsan dip kırmızı, üst sarı kalır: gün doğumu budur.", 1)],
                 "03.jpg", disc_col=(250, 200, 120))
    recipe_page(P, "komur", "TEQUILA SUNRISE", ["Tekila", "Portakal suyu", "Grenadin", "Bol buz", "Portakal dilimi"],
                "Grenadini en son, bardağın kenarından dök;", "karıştırma, dibe çöküp gün doğumu yapsın.", "04.jpg", idx=4)
    K.finish("komur", "kitap", "TS", ai=True); os.replace("TS_05.jpg", "05.jpg")
    print("ok")
