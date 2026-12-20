"""Reels 21 (TARİF, 12 Aralık 15:30): Mimosa – 'MIMOSA YAPARKEN ÖNCE PORTAKAL SUYUNU DÖKME!'
Püf: önce soğuk köpüklü (kadeh eğik, yavaş), portakal suyu üstüne, karıştırma.
Kaynak: foodrepublic.com 'You might be pouring a mimosa in the wrong order' (önce şampanya; suyu önce koyarsan fazla köpürüp taşar;
karıştırma gazı söndürür); masterclass.com 'How to make the best mimosa' (önce köpüklü, yavaş ve eğik; yoksa taşar ve
'losing half of the fizz'; 'Don't stir'). Ölçü yok; tek CTA. v2 (Enes, 12 Aralık yeni düzen): kapanış cta_kitaplar (e-kitaplar + %20), ses r21b (tek parça, atempo 1.07)."""
import sys, os, json
from reelfx import *
from bold import art_bottle, art_wheel
from reel_cta import cta_kitaplar

OUT = sys.argv[1] if len(sys.argv) > 1 else "reel_mimosa.mp4"
ONLY = [float(a) for a in sys.argv[2:]]
FR = "reel21_frames"
BG = (30, 46, 72); ACC = (255, 186, 80); RED = (214, 34, 44); GREEN = (120, 200, 110)
OJ = (248, 156, 40); SPK = (246, 228, 150); MIM = (250, 184, 70)
O_R, O_F, O_FL = (230, 110, 20), (250, 160, 40), (255, 205, 110)
SPB = down(art_bottle((40, 80, 60), glass=(60, 110, 80), label="KÖPÜKLÜ", cap=(240, 200, 90), h=600))
OJB = down(art_bottle(OJ, glass=(250, 200, 140), label="PORTAKAL", cap=(80, 150, 60), h=420, round_=True))
OBIG = down(art_wheel(O_R, O_F, O_FL, r=520, seg=12, seed=6))
OW = down(art_wheel(O_R, O_F, O_FL, r=90, seg=10, seed=4))

rs = random.Random(5)
BUB = [(rs.uniform(0, RW), rs.uniform(0, RH), rs.uniform(3, 9), rs.randint(60, 170), rs.uniform(50, 140)) for _ in range(110)]


def flute(oj=0.0, sp=0.0, t=0.0, bubbles=False, foam=0.0, scale=1.6, mixed=True, over=0.0):
    """uzun kadeh; oj: portakal suyu, sp: köpüklü (0..1); foam köpük; over: taşan köpük"""
    L = Image.new("RGBA", (300, 640), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    cx, top, bot = 150, 60, 430
    hw = lambda y: 70 - 18 * (y - top) / (bot - top)
    d.polygon([(cx - 70, top), (cx + 70, top), (cx + 52, bot), (cx - 52, bot)], fill=(236, 244, 246, 50))
    lev = lambda f: bot - 10 - (bot - top - 30) * f
    tot = min(1, oj + sp)
    if tot > .01:
        y = lev(tot); w = 3 * math.sin(t * 7)
        col = MIM if (oj > .05 and sp > .05 and mixed) else (OJ if oj >= sp else SPK)
        d.polygon([(cx - hw(y) + 8, y + w), (cx + hw(y) - 8, y - w), (cx + 46, bot - 8), (cx - 46, bot - 8)], fill=col)
        if foam > .01:
            fh = 70 * foam
            d.rounded_rectangle((cx - hw(y - fh) + 6, y - fh, cx + hw(y - fh) - 6, y + 6), 20, fill=(255, 248, 236))
        if bubbles:
            rr = random.Random(int(t * 14))
            for _ in range(12):
                x = cx + rr.uniform(-40, 40); yy = rr.uniform(y + 10, bot - 20); r = rr.uniform(2, 5)
                d.ellipse((x - r, yy - r, x + r, yy + r), outline=(255, 250, 230), width=2)
    if over > .01:  # kadehten taşan köpük
        d.rounded_rectangle((cx - 82, top - 46 * over, cx + 82, top + 26), 30, fill=(255, 248, 236))
        for s in (-1, 1):
            d.rounded_rectangle((cx + s * 70 - 14, top, cx + s * 70 + 14, top + 150 * over), 14, fill=(255, 248, 236))
    d.line([(cx - 70, top), (cx - 52, bot), (cx + 52, bot), (cx + 70, top)], fill=CREAM, width=8)
    d.ellipse((cx - 70, top - 10, cx + 70, top + 10), outline=CREAM, width=6)
    d.rectangle((cx - 7, bot, cx + 7, 600), fill=CREAM)
    d.ellipse((cx - 80, 590, cx + 80, 618), fill=CREAM)
    d.line((cx - 50, top + 30, cx - 38, bot - 60), fill=(255, 255, 255, 150), width=8)
    return L.resize((int(L.width * scale), int(L.height * scale)), Image.LANCZOS)


def background(t):
    img = Image.new("RGBA", (RW, RH), BG + (255,))
    ob = OBIG.rotate(-t * 8, resample=Image.BICUBIC)
    img.alpha_composite(ob, (int(RW - ob.width * .42), int(1760 - ob.height / 2)))
    d = ImageDraw.Draw(img)
    for (x, y, r, a, sp) in BUB:
        yy = (y - t * sp) % RH; xx = x + 18 * math.sin(t + y)
        d.ellipse((xx - r, yy - r, xx + r, yy + r), outline=(255, 236, 200, a), width=2)
    return img


SC = [(0, 3.53), (3.53, 7.82), (7.82, 12.02), (12.02, 15.17), (15.17, 27.45), (27.45, 32.54)]
CT = 5
if os.environ.get("REEL_SC"):
    SC = [tuple(x) for x in json.load(open(os.environ["REEL_SC"]))]
TOTAL = SC[-1][1]; N = int(TOTAL * FPS)
PX = RW / 2; GX, GY = PX, 1150


def steps(img, lt, l1, l2, s=1, big=150):
    slide(img, 180, l1, B(120), CREAM, lt, 0, s)
    slide(img, 310, l2, B(big), ACC, lt, .2, -s)


def xmark(d, cx, cy, r):
    d.line((cx - r, cy - r, cx + r, cy + r), fill=RED, width=24); d.line((cx - r, cy + r, cx + r, cy - r), fill=RED, width=24)


def tick(d, cx, cy):
    d.line((cx - 70, cy, cx - 10, cy + 70), fill=GREEN, width=24); d.line((cx - 10, cy + 70, cx + 100, cy - 90), fill=GREEN, width=24)


def frame(fi):
    t = fi / FPS
    img = background(t)
    sc, lt = scene_of(SC, t)
    bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        o = .5 + .5 * math.sin(t * 2.2)
        g = flute(.45, .45, t, bubbles=True, scale=1.7, mixed=False, over=.4 + .5 * o)
        paste_c(img, g.rotate(2 * math.sin(t * 2.5), expand=True, resample=Image.BICUBIC), PX, 1260 + bob)
        d = ImageDraw.Draw(img)
        f = fit("MIMOSA YAPARKEN", B(160)); d.text((RW / 2 - d.textlength("MIMOSA YAPARKEN", font=f) / 2, 150), "MIMOSA YAPARKEN", font=f, fill=CREAM)
        hook_box(img, 340, "ÖNCE PORTAKAL", t, size=160)
        slide(img, 560, "SUYUNU DÖKME!", B(170), ACC, t, .25, 1)
        if t > 1.2:
            xmark(ImageDraw.Draw(img), PX, 1180, 170 * ease((t - 1.2) / .25))
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. KADEHİ EĞ, ÖNCE SOĞUK", "KÖPÜKLÜ ŞARAP.", -1, 150)
        u = ease((lt - .5) / 2.2)
        ang = 28 if lt < 2.9 else 28 * (1 - ease((lt - 2.9) / .3))
        g = flute(0, .55 * u, t, bubbles=True, foam=.1 * u).rotate(ang, expand=True, resample=Image.BICUBIC)
        paste_c(img, g, GX, GY + bob * .5)
        bottle_pour(img, SPB, (GX + 120, 760), lt, t_in=.0, t_tilt=.35, t_back=2.7, t_out=3.0, ang_max=110, stream=((GX + 40, 880), SPK))
        pop(img, 1640, "YAVAŞ, KENARINDAN", B(76), INK, lt, .9, box=CREAM)
    elif sc == 2:
        steps(img, lt, "2. SONRA TAZE SIKILMIŞ", "PORTAKAL SUYU.", 1, 160)
        u = ease((lt - .5) / 2.0)
        g = flute(.33 * u, .55, t, bubbles=True, foam=.12, mixed=u > .3)
        paste_c(img, g, GX, GY + bob * .5)
        bottle_pour(img, OJB, (GX + 40, 800), lt, t_in=.0, t_tilt=.3, t_back=2.6, t_out=2.9, stream=((GX + 10, GY - 200), OJ))
        pop(img, 1640, "SOĞUK OLSUN", B(76), INK, lt, 1.0, box=CREAM)
    elif sc == 3:
        steps(img, lt, "3. VE", "KARIŞTIRMA!", -1, 190)
        paste_c(img, flute(.33, .55, t * 2, bubbles=True, foam=.1), GX, GY + bob * .5)
        d = ImageDraw.Draw(img)
        a = lt * 5; sx = GX + 240 + 20 * math.cos(a)
        d.line((sx, 600, sx - 6, 1100), fill=(200, 200, 205), width=14)
        if lt > .7: xmark(d, sx - 3, 850, 110 * ease((lt - .7) / .25))
        pop(img, 1640, "DÖKERKEN KENDİ KARIŞIR", B(72), INK, lt, .9, box=CREAM)
    elif sc == 4:
        slide(img, 170, "NEDEN?", B(160), CREAM, lt, 0, -1)
        pop(img, 400, "SUYUN ÜSTÜNE ŞARAP = TAŞMA!", B(104), ACC, lt, .35, rot=-2, pulse=.02)
        o = .5 + .5 * math.sin(t * 4)
        gl = flute(.4, .4, t, bubbles=True, scale=1.0, mixed=False, over=.5 + .4 * o)
        gr = flute(.33, .55, t, bubbles=True, foam=.1, scale=1.0)
        paste_c(img, gl, PX - 230, 880 + bob); paste_c(img, gr, PX + 230, 880 - bob)
        d = ImageDraw.Draw(img)
        if lt > .8: xmark(d, PX - 230, 700, 100 * ease((lt - .8) / .25))
        if lt > 1.1: tick(d, PX + 230, 700)
        if lt > 1.6:
            pn = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); ImageDraw.Draw(pn).rounded_rectangle((30, 1220, RW - 30, 1640), 30, fill=BG + (int(240 * ease((lt - 1.6) / .3)),)); img.alpha_composite(pn)
        fade_lines(img, 1250, ["Portakal suyu önce dökülürse, şarap", "üstüne çarpınca birden köpürür,", "kadehten taşar, gazın yarısı kaçar.",
                               "Kaşıkla karıştırırsan da kalan", "kabarcıkları öldürürsün."], lt, 1.7, step=1.6, size=50)
    else:
        cta_kitaplar(img, lt)
        g = flute(.33, .55, t, bubbles=True, scale=.42)
        for i in range(4):
            x = (lt * 220 + i * 320) % (RW + 300) - 150
            paste_c(img, g.rotate(10 * math.sin(t * 3 + i), expand=True, resample=Image.BICUBIC), x, 1800 + 14 * math.sin(t * 4 + i))
    return punch(img, lt)


if render(frame, N, FR, OUT, None, ONLY):
    A = Audio(TOTAL)
    A.put("kadeh", .1, .4, .4); A.put("pop", .35, .3, .5); A.put("pop", .6, .3, .5)
    for a, _ in SC[1:]: A.put("vuus", a, .4, .5)
    for a, _ in SC[1:5]: A.put("pop", a + .25, .25, .4)
    A.put("dokme", SC[1][0] + .5, 2.0, .7); A.put("dokme", SC[2][0] + .5, 1.8, .7)
    A.put("pop", SC[3][0] + .8, .25, .4)
    A.put("pop", SC[4][0] + .35, .3, .6); A.put("pop", SC[4][0] + .8, .3, .5)
    for i in range(5): A.put("pop", SC[4][0] + 1.7 + 1.6 * i, .2, .3)
    A.put("pop", SC[CT][0] + .3, .3, .5); A.put("pop", SC[CT][0] + 1.6, .3, .55)
    A.finish(f"{FR}/audio.wav", "muzik")
    encode(FR, f"{FR}/audio.wav", OUT)
    print("ok", OUT, N, "frames", round(TOTAL, 1), "s; durağan kare:", stillness(FR))
