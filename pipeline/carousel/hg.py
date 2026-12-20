"""Hugo (komur, #26, KİTAP karuseli, YAPAY ZEKA günü) – KISA DÜZEN v3 (5 sayfa): kapak, malzemeler, barmen notu, tarif, KK5AI (e-kitaplar + %20; Kalabalığa Kokteyl bu postta yok)."""
import sys, shutil, os
import kk_kisa as K; K.setup("kitap")
from kk8 import *
from mj_art import draw_leaf, art_mint, MINT, MINT_L
P = PALETTES["komur"]
HUGO = (236, 234, 168); HUGO_L = (248, 246, 206)
LIME_R = (70, 110, 35); LIME_F = (150, 196, 70); LIME_FL = (205, 228, 140)
DARKLEAF = (52, 60, 34); DARKLEAF_V = (80, 84, 50)
A = "/home/claude/kk-gorseller/kalabaliga-kokteyl/sayfa9/"


def art_hugo(k=1.0, mint=True):
    """balloon wine glass: pale hugo, ice, mint leaves, lime wheel"""
    g = kk4_wine(k)
    s = S * k; d = ImageDraw.Draw(g)
    cx, top = 360 * s, 120 * s
    for (x, y, a) in [(-130, 200, .3), (40, 170, -.4), (150, 290, .5), (-40, 330, -.2), (-170, 340, .7), (90, 400, .2)]:
        ice_cube(d, cx + x * s, top + y * s, 60 * s, a, fill=(244, 246, 214), edge=(255, 255, 240))
    if mint:
        for (x, y, l, a) in [(-90, 140, 150, 2.4), (-20, 250, 130, .6), (110, 200, 140, -.3), (-150, 260, 120, 1.9), (40, 330, 120, 2.9)]:
            draw_leaf(d, cx + x * s, top + y * s, l * s, l * .42 * s, a)
    w = art_wheel(LIME_R, LIME_F, LIME_FL, r=int(120 * k), seg=8, seed=5).rotate(14, expand=True)
    g.alpha_composite(w, (int(cx + 40 * s), int(top + 220 * s)))
    return g


def kk4_wine(k):
    from kk4 import art_wineglass
    return art_wineglass(HUGO, k=k, orange=False, ice=False)


def art_elder():
    """mürver çiçeği şurubu şişesi + çiçek salkımı"""
    L = Image.new("RGBA", (900 * S, 720 * S), (0, 0, 0, 0))
    b = art_bottle((250, 236, 170), glass=(220, 232, 214), label="MÜRVER", h=600, cap=(110, 150, 70), round_=True)
    L.alpha_composite(b, (40 * S, 40 * S))
    d = ImageDraw.Draw(L)
    cx, cy = 650 * S, 330 * S
    # stems
    rr = random.Random(7)
    heads = []
    for j in range(9):
        a = math.radians(-160 + j * 17.5)
        hx, hy = cx + 190 * S * math.cos(a), cy + 120 * S * math.sin(a) - 40 * S
        heads.append((hx, hy))
        d.line((cx, cy + 300 * S, hx, hy), fill=(110, 140, 70), width=8 * S)
    d.line((cx, cy + 300 * S, cx, cy + 380 * S), fill=(110, 140, 70), width=14 * S)
    for (hx, hy) in heads:
        for _ in range(16):
            x = hx + rr.uniform(-60, 60) * S; y = hy + rr.uniform(-46, 40) * S; r = rr.uniform(13, 19) * S
            d.ellipse((x - r, y - r, x + r, y + r), fill=(252, 246, 222), outline=(226, 214, 170), width=2 * S)
            d.ellipse((x - r * .3, y - r * .3, x + r * .3, y + r * .3), fill=(240, 210, 90))
    draw_leaf(d, cx - 200 * S, cy + 300 * S, 200 * S, 80 * S, 2.7, col=(96, 150, 70), vein=(160, 200, 110))
    return L


def art_muddled():
    """rocks glass: dark, torn mint at the bottom, muddler pushing down"""
    L = Image.new("RGBA", (760 * S, 900 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    x0, x1, top, bot = 150 * S, 610 * S, 330 * S, 820 * S
    d.polygon([(x0, top), (x1, top), (x1 - 30 * S, bot), (x0 + 30 * S, bot)], fill=(214, 228, 226))
    rr = random.Random(3)
    for j in range(16):  # crushed, darkened leaves
        x = rr.uniform(220, 540) * S; y = rr.uniform(650, 780) * S
        draw_leaf(d, x, y, rr.uniform(70, 120) * S, rr.uniform(26, 40) * S, rr.uniform(0, 6.28), col=DARKLEAF, vein=DARKLEAF_V)
    for j in range(10):  # torn bits
        x = rr.uniform(220, 540) * S; y = rr.uniform(600, 780) * S; r = rr.uniform(8, 16) * S
        d.polygon([(x, y - r), (x + r, y + r * .4), (x - r * .7, y + r)], fill=(70, 86, 40))
    d.rectangle((x0 + 40 * S, bot - 30 * S, x1 - 40 * S, bot), fill=(196, 214, 212))
    d.line((x0, top, x0 + 30 * S, bot), fill=CREAM, width=10 * S); d.line((x1, top, x1 - 30 * S, bot), fill=CREAM, width=10 * S)
    d.line((x0 + 30 * S, bot, x1 - 30 * S, bot), fill=CREAM, width=12 * S)
    # muddler (wooden pestle) pressing down
    d.rounded_rectangle((330 * S, 20 * S, 430 * S, 640 * S), 40 * S, fill=(196, 140, 82))
    d.rounded_rectangle((310 * S, 560 * S, 450 * S, 680 * S), 30 * S, fill=(176, 120, 66))
    d.line((350 * S, 60 * S, 350 * S, 520 * S), fill=(226, 180, 120), width=12 * S)
    for (x, y) in [(250, 560), (510, 560), (230, 600), (530, 610)]:  # pressure lines
        d.line((x * S, y * S, (x + (-40 if x < 380 else 40)) * S, (y - 30) * S), fill=(242, 140, 110), width=8 * S)
    return L


def art_slap():
    """mint sprig with a ŞAP! burst"""
    L = Image.new("RGBA", (1100 * S, 800 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    cx, cy = 270 * S, 280 * S
    pts = []
    for i in range(24):
        r = (250 if i % 2 == 0 else 160) * S; a = i * math.pi / 12
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(pts, fill=(250, 214, 90))
    f = F(BEBAS, 150); t = "ŞAP!"; tw = d.textlength(t, font=f)
    d.text((cx - tw / 2, cy - 92 * S), t, font=f, fill=INK)
    m = art_mint(5).rotate(-28, expand=True, resample=Image.BICUBIC)
    m = m.resize((int(m.width * .7), int(m.height * .7)), Image.LANCZOS)
    L.alpha_composite(m, (L.width - m.width, L.height - m.height))
    d = ImageDraw.Draw(L)
    # scent swirls
    for j, (x, y) in enumerate([(760, 150), (880, 90), (990, 170)]):
        d.arc(((x - 40) * S, (y - 40) * S, (x + 40) * S, (y + 40) * S), 200, 520, fill=(205, 228, 140), width=9 * S)
    return L


# ---- cover ----
img = bg(P, 141)
backdrop_wheel(img, LIME_R, (232, 240, 200), LIME_F, LIME_FL, cx=880, cy=930, R=390, n=9)
k = .74
g = art_hugo(k=k, mint=True)
gx, gy = 70, int(1170 - 940 * k)
put_cover_glass(img, g, gx, gy)
cx_, rimy = gx + 360 * k, gy + 120 * k
# mid-action: a mint sprig flying down into the glass, a couple of loose leaves
m = art_mint(5).rotate(38, expand=True, resample=Image.BICUBIC)
m = m.resize((int(m.width * .42), int(m.height * .42)), Image.LANCZOS)
mx, my = int(cx_ + 150), int(rimy - 40)
put_obj(img, m, mx, my)
d = ImageDraw.Draw(img)
draw_leaf(d, (cx_ + 470) * S, (rimy + 10) * S, 64 * S, 26 * S, .8, col=(120, 200, 110), vein=(190, 236, 170))
draw_leaf(d, (cx_ + 190) * S, (rimy - 10) * S, 56 * S, 22 * S, 2.2, col=(120, 200, 110), vein=(190, 236, 170))
motion(d, int(cx_ + 500), int(rimy + 110), (34, 24, 20), angs=(-1.0, -0.55, -0.1))
bubble_s(img, "BEN HUGO.", "NANEMİ", "SAKIN EZME.", (176, 64, 52), (96, 140, 32), tilt=-2)
cover_footer(img, P, 26, "HUGO")
save_cover(img, "HG_01.jpg")
if "cover" in sys.argv: sys.exit()
# ---- 2 malzemeler, 3 barmen notu, 4 tarif, 5-6 kapanış ----
def art_both():
    a = art_muddled(); b = art_slap()
    b = b.resize((int(b.width * .8), int(b.height * .8)), Image.LANCZOS)
    L = Image.new("RGBA", (a.width + b.width - 60 * S, 900 * S), (0, 0, 0, 0))
    L.alpha_composite(a, (0, 0))
    L.alpha_composite(b, (a.width - 60 * S, 130 * S))
    d = ImageDraw.Draw(L)  # kırmızı çarpı: ezme
    d.line((120 * S, 230 * S, 640 * S, 860 * S), fill=(220, 60, 50), width=34 * S)
    d.line((640 * S, 230 * S, 120 * S, 860 * S), fill=(220, 60, 50), width=34 * S)
    return L


K.parts_page(P, [(art_bubbly(label="PROSECCO", h=700), "PROSECCO", "Kuru olanı seç; bulamazsan herhangi bi kuru köpüklü şarap."),
                 (art_elder(), "MÜRVER ÇİÇEĞİ ŞURUBU", "Çiçekli, tatlı bi koku verir. Bulamazsan mürver çiçeği likörü kullan."),
                 (art_mint(5), "TAZE NANE", "Bi avuç yaprak; yanında soda, lime ve bol buz.")], "HG_02.jpg")
K.story_page(P, ["EZERSEN ACILAŞIRIM,", "ŞAPLAK AT."], art_both(),
             [("Sert ezilen nane yırtılır, kararır; kokusu yerine acı, ot gibi bi tat bırakır.", 0), ("Avucuna koy, öbür elinle bi kez vur: kokusu açılır.", 1)], "HG_03.jpg", disc_col=(242, 140, 110))
recipe_page(P, "komur", "HUGO", ["Prosecco", "Mürver çiçeği şurubu", "Soda", "Taze nane, lime dilimi", "Bol buz"],
            "Naneyi ezme; avucunda bi şaplak at,", "kokusu açılsın, acılaşmasın.", "HG_04.jpg", idx=4)
K.finish("komur", "kitap", "HG", ai=True)
print("ok")
