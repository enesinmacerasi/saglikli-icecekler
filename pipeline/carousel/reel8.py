"""Reels 8 (TARİF): Hot Toddy – 'HOT TODDY İLAÇ DEĞİL!' Sürekli hareketli (reelfx). 1080x1920, 30 fps.
Bilgi: viski soğuk algınlığını iyileştirmez; rahatlatan sıcaklık, buhar ve bal (Healthline 2022, Global News 2017)."""
import sys
from reelfx import *
from bold import art_bottle, art_wheel
from reel_cta import cta_tarif

OUT = sys.argv[1] if len(sys.argv) > 1 else "reel_toddy.mp4"
ONLY = [float(a) for a in sys.argv[2:]]
FR = "reel8_frames"
BG = (22, 34, 56); ACC = (246, 196, 84); RED = (214, 34, 44)
TOD = (214, 132, 44); TOD_L = (240, 176, 84); HONEY = (236, 168, 40); WATER = (200, 226, 240)
LEM_R, LEM, LEM_L = (214, 160, 30), (250, 214, 70), (255, 238, 150)

WHISKY = down(art_bottle((196, 112, 40), glass=(214, 170, 110), label="VİSKİ", cap=(40, 30, 20), h=560))
LEMW = down(art_wheel(LEM_R, LEM, LEM_L, r=70, seg=10, seed=4))
LEMBIG = down(art_wheel(LEM_R, LEM, LEM_L, r=520, seg=12, seed=6))


def kettle():
    """gooseneck kettle; spout tip at the top centre (for bottle_pour)"""
    L = Image.new("RGBA", (300, 520), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.line([(150, 14), (150, 70), (120, 160), (110, 280)], fill=(200, 60, 50), width=22, joint="curve")
    d.ellipse((20, 250, 290, 500), fill=(214, 70, 56))
    d.rounded_rectangle((100, 230, 210, 270), 16, fill=(60, 40, 34))
    d.arc((170, 260, 300, 420), 280, 80, fill=(60, 40, 34), width=20)
    d.line((60, 330, 70, 450), fill=(255, 170, 150), width=12)
    return L


KETTLE = kettle()


def spoon_honey():
    L = Image.new("RGBA", (420, 140), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((150, 56, 410, 80), 12, fill=(190, 196, 202))
    d.ellipse((10, 20, 190, 120), fill=(190, 196, 202)); d.ellipse((30, 36, 170, 104), fill=HONEY)
    return L


SPOON = spoon_honey()


def clove(d, cx, cy, s=1.0):
    d.line((cx, cy, cx, cy + 26 * s), fill=(70, 36, 20), width=int(7 * s))
    d.ellipse((cx - 8 * s, cy - 8 * s, cx + 8 * s, cy + 8 * s), fill=(90, 46, 24))


def lemon_slice(r=80, cloves=True):
    L = LEMW.resize((2 * r, 2 * r)).copy(); d = ImageDraw.Draw(L)
    if cloves:
        for a in range(4):
            aa = a * math.pi / 2 + .5; clove(d, r + r * .62 * math.cos(aa), r + r * .62 * math.sin(aa) - 10, r / 80)
    return L


def cinnamon(d, cx, cy, Ln, ang):
    dx, dy = Ln / 2 * math.cos(ang), Ln / 2 * math.sin(ang)
    d.line((cx - dx, cy - dy, cx + dx, cy + dy), fill=(120, 66, 34), width=30)
    d.line((cx - dx, cy - dy, cx + dx, cy + dy), fill=(160, 96, 52), width=14)
    for k in (-1, 1): d.ellipse((cx + k * dx - 15, cy + k * dy - 15, cx + k * dx + 15, cy + k * dy + 15), fill=(90, 48, 24))


def mug(level=0.0, col=TOD, t=0.0, steam=0.0, lemon=False, cinn=False, scale=2.0, slosh=0.0):
    """heatproof glass mug with handle; level 0..1; steam 0..1; slosh = surface wobble"""
    L = Image.new("RGBA", (380, 440), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    x0, x1, top, bot = 40, 290, 110, 420
    H_ = bot - 14 - (top + 20)
    if steam > 0:
        for j in range(3):
            pts = [(110 + j * 60 + 14 * math.sin(k / 2 + t * 4 + j), top - 10 - k * 10) for k in range(10)]
            d.line(pts, fill=(255, 255, 255, int(150 * steam)), width=9, joint="curve")
    if cinn: cinnamon(d, 220, top + 10, 210, -1.15)
    if level > .01:
        lt = bot - 14 - H_ * level
        wob = [lt + slosh * 10 * math.sin(t * 14 + k) for k in range(2)]
        d.polygon([(x0 + 10, wob[0]), (x1 - 10, wob[1]), (x1 - 10, bot - 14), (x0 + 10, bot - 14)], fill=col)
        d.line([(x0 + 10, wob[0]), (x1 - 10, wob[1])], fill=tuple(min(255, c + 40) for c in col), width=12)
    if lemon:
        ls = lemon_slice(62)
        L.alpha_composite(ls.rotate(20 * math.sin(t * 2), expand=True), (70, int(bot - 14 - H_ * max(level, .3)) - 70))
        d = ImageDraw.Draw(L)
    d.arc((x1 - 40, 170, x1 + 80, 340), 280, 80, fill=CREAM, width=22)
    d.line([(x0, top), (x0 + 6, bot), (x1 - 6, bot), (x1, top)], fill=CREAM, width=10)
    d.rectangle((x0 + 6, bot - 16, x1 - 6, bot), fill=CREAM)
    d.ellipse((x0, top - 12, x1, top + 12), outline=CREAM, width=6)
    d.line((x0 + 32, top + 50, x0 + 42, bot - 60), fill=(255, 255, 255, 140), width=10)
    return L.resize((int(L.width * scale), int(L.height * scale)), Image.LANCZOS)


rs = random.Random(5)
SNOW = [(rs.uniform(0, RW), rs.uniform(0, RH), rs.uniform(3, 8), rs.randint(60, 170), rs.uniform(40, 120)) for _ in range(110)]


def background(t):
    img = Image.new("RGBA", (RW, RH), BG + (255,)); d = ImageDraw.Draw(img)
    ob = LEMBIG.rotate(-t * 8, resample=Image.BICUBIC)
    img.alpha_composite(ob, (int(RW - ob.width * .38), int(1760 - ob.height / 2)))
    d = ImageDraw.Draw(img)
    for (x, y, r, a, sp) in SNOW:  # yağan kar
        yy = (y + t * sp) % RH; xx = x + 20 * math.sin(t + y)
        d.ellipse((xx - r, yy - r, xx + r, yy + r), fill=(255, 255, 255, a))
    return img


SC = [(0, 1.8), (1.8, 3.6), (3.6, 5.4), (5.4, 7.4), (7.4, 9.4), (9.4, 10.8), (10.8, 14.6), (14.6, 18.2)]
CT = 7
TOTAL = SC[-1][1]; N = int(TOTAL * FPS)
PX = RW / 2; GX, GY = PX - 60, 1180
RIM = (GX + 30, 840)
LV = dict(h=.12, l=.2, w=.38, s=.78)  # bal, limon, viski, su sonrası seviye


def frame(fi):
    t = fi / FPS
    img = background(t)
    sc, lt = scene_of(SC, t)
    bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        g = mug(LV["s"], TOD, t, steam=1, lemon=True, cinn=True, scale=2.2 * (1 + .02 * math.sin(t * 4)))
        paste_c(img, g.rotate(2 * math.sin(t * 2.5), expand=True, resample=Image.BICUBIC), PX, 1200 + bob)
        d = ImageDraw.Draw(img)
        f = fit("HOT TODDY", B(200)); d.text((RW / 2 - d.textlength("HOT TODDY", font=f) / 2, 160), "HOT TODDY", font=f, fill=CREAM)
        hook_box(img, 400, "İLAÇ DEĞİL!", t)
        return img
    if sc == 1:
        slide(img, 180, "1. KUPAYA", B(120), CREAM, lt, 0, -1)
        slide(img, 310, "1 YEMEK KAŞIĞI BAL.", B(150), ACC, lt, .2, 1)
        lvl = LV["h"] * ease((lt - .6) / .9)
        paste_c(img, mug(lvl, HONEY, t), GX, GY + bob * .5)
        k = ease(lt / .4); sx = GX + 60 + (1 - k) * 700; sy = 760
        paste_c(img, SPOON.rotate(-8 + 4 * math.sin(t * 6), expand=True, resample=Image.BICUBIC), sx + 160, sy)
        d = ImageDraw.Draw(img)
        if .5 < lt < 1.6:  # bal ipliği, salınarak akar
            pts = [(sx + 60 + 10 * math.sin(t * 8 + j / 2), sy + 30 + j * 26) for j in range(12)]
            d.line(pts, fill=HONEY, width=16, joint="curve")
    elif sc == 2:
        slide(img, 180, "2. ÜSTÜNE", B(120), CREAM, lt, 0, 1)
        slide(img, 310, "YARIM LİMONUN SUYU.", B(150), ACC, lt, .2, -1)
        paste_c(img, mug(LV["h"] + (LV["l"] - LV["h"]) * ease((lt - .5) / .9), (230, 180, 60), t), GX, GY + bob * .5)
        # yarım limon gelir, sıkıldıkça yassılaşır, damlalar düşer
        k = ease(lt / .35); sq = .5 + .5 * abs(math.sin(lt * 7)) if lt > .4 else 1
        lw_, lh_ = 240, int(130 * sq)
        lm = Image.new("RGBA", (lw_, 140), (0, 0, 0, 0)); ld = ImageDraw.Draw(lm)
        ld.chord((0, 140 - 2 * lh_, lw_, 140), 0, 180, fill=LEM_R); ld.chord((12, 140 - 2 * lh_ + 12, lw_ - 12, 128), 0, 180, fill=LEM)
        paste_c(img, lm, GX + 40 + (1 - k) * 800, 760)
        d = ImageDraw.Draw(img)
        if lt > .4:
            rr = random.Random(int(t * 30))
            for _ in range(6):
                x = GX + 40 + rr.uniform(-60, 60); y = 840 + ((t * 600 + rr.uniform(0, 200)) % 220); r = rr.uniform(6, 11)
                d.ellipse((x - r, y - r, x + r, y + r), fill=LEM_L)
    elif sc == 3:
        slide(img, 180, "3. ÜSTÜNE", B(120), CREAM, lt, 0, -1)
        slide(img, 310, "1 SHOT VİSKİ.", B(170), ACC, lt, .2, 1)
        paste_c(img, mug(LV["l"] + (LV["w"] - LV["l"]) * ease((lt - .6) / 1.0), TOD_L, t, slosh=.6), GX, GY + bob * .5)
        bottle_pour(img, WHISKY, RIM, lt, t_in=.0, t_tilt=.3, t_back=1.6, t_out=1.85, stream=((GX + 10, GY - 140), (214, 140, 60)))
    elif sc == 4:
        slide(img, 180, "4. 1 ÇAY BARDAĞI", B(120), CREAM, lt, 0, 1)
        slide(img, 310, "SICAK SU.", B(180), ACC, lt, .2, -1)
        u = ease((lt - .6) / 1.1)
        paste_c(img, mug(LV["w"] + (LV["s"] - LV["w"]) * u, TOD, t, steam=u, slosh=.8), GX, GY + bob * .5)
        bottle_pour(img, KETTLE, RIM, lt, t_in=.0, t_tilt=.3, t_back=1.7, t_out=1.95, ang_max=110, stream=((GX + 10, GY - 140), WATER))
        pop(img, 1650, "KAYNAR DEĞİL, SICAK", B(70), INK, lt, .8, box=CREAM)
    elif sc == 5:
        slide(img, 180, "5. TARÇIN VE", B(120), CREAM, lt, 0, -1)
        slide(img, 310, "KARANFİLLİ LİMON.", B(160), ACC, lt, .2, 1)
        dropped = lt > .7
        paste_c(img, mug(LV["s"], TOD, t, steam=1, lemon=dropped, cinn=lt > .45, slosh=1 if lt < 1.0 else .2).rotate(2 * math.sin(t * 10), expand=True, resample=Image.BICUBIC), GX, GY + bob * .5)
        if not dropped:
            y = 600 + 260 * (lt / .7) ** 2
            paste_c(img, lemon_slice(70).rotate(lt * 400, expand=True), GX - 30, y)
        d = ImageDraw.Draw(img)
        if .7 < lt < 1.1:  # sıçrama
            rr = random.Random(int(t * 30))
            for _ in range(8):
                x = GX - 30 + rr.uniform(-120, 120); y = 860 - rr.uniform(0, 120) * (1.1 - lt) * 2; r = rr.uniform(5, 10)
                d.ellipse((x - r, y - r, x + r, y + r), fill=TOD_L)
    elif sc == 6:
        slide(img, 170, "PEKİ GERÇEKTEN İYİ GELİR Mİ?", B(110), CREAM, lt, 0, -1)
        pop(img, 400, "VİSKİ İYİLEŞTİRMEZ.", B(150), ACC, lt, .35, rot=-2, pulse=.02)
        g = mug(LV["s"], TOD, t, steam=1, lemon=True, cinn=True, scale=1.3).rotate(4 * math.sin(t * 2), expand=True, resample=Image.BICUBIC)
        paste_c(img, g, PX, 880 + bob)
        pop(img, 1290, "RAHATLATAN: SICAKLIK, BUHAR VE BAL", B(66), INK, lt, .9, box=ACC)
        if lt > 1.3:
            pn = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); ImageDraw.Draw(pn).rounded_rectangle((30, 1365, RW - 30, 1590), 30, fill=BG + (int(230 * ease((lt - 1.3) / .3)),)); img.alpha_composite(pn)
        fade_lines(img, 1380, ["Alkol vücudun suyunu azaltabilir,", "burun tıkanıklığını da artırabilir.", "Hastaysan viskiyi koyma, bitki çayıyla yap."], lt, 1.4)
    else:
        cta_tarif(img, lt)
        g = mug(LV["s"], TOD, t, steam=1, lemon=True, scale=.55)
        for i in range(3):
            x = (lt * 220 + i * 420) % (RW + 300) - 150
            paste_c(img, g.rotate(10 * math.sin(t * 3 + i), expand=True, resample=Image.BICUBIC), x, 1560 + 20 * math.sin(t * 4 + i))
    return punch(img, lt)


if render(frame, N, FR, OUT, None, ONLY):
    A = Audio(TOTAL)
    A.put("kadeh", .1, .4, .4); A.put("pop", .9, .3, .5)
    for a, _ in SC[1:]: A.put("vuus", a, .4, .5)
    for a, _ in SC[1:6]: A.put("pop", a + .25, .25, .4)
    A.put("dokme", SC[1][0] + .5, 1.0, .5)
    for k in range(4): A.put("plop", SC[2][0] + .45 + k * .45, .25, .4)
    A.put("dokme", SC[3][0] + .5, 1.1, .9)
    A.put("dokme", SC[4][0] + .5, 1.2, .8); A.put("fokur", SC[4][0] + .2, 1.4, .35); A.put("pop", SC[4][0] + .8, .25, .45)
    A.put("plop", SC[5][0] + .45, .4, .6); A.put("plop", SC[5][0] + .7, .4, .7)
    A.put("pop", SC[6][0] + .35, .3, .6); A.put("pop", SC[6][0] + .9, .3, .5)
    for i in range(3): A.put("pop", SC[6][0] + 1.4 + .5 * i, .2, .3)
    A.put("pop", SC[CT][0] + 1.6, .3, .55)
    A.finish(f"{FR}/audio.wav", "muzik_kis")
    encode(FR, f"{FR}/audio.wav", OUT)
    print("ok", OUT, N, "frames", round(TOTAL, 1), "s; durağan kare:", stillness(FR))
