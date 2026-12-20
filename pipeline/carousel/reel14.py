"""Reels 14 (KİTAP, yapay zeka günü / barmen notu): Bellini – 'PROSECCO'YU DÜZ DÖKME!' Barmen notu: bardağı eğ, kenarından dök.
Bilgi: Liger-Belair vd., Reims Üniversitesi, J. Agric. Food Chem. 2010 ('On the Losses of Dissolved CO2 during Champagne Serving'):
kenardan (eğik) dökülen şampanyada ortadan dökülene göre 2 katına kadar fazla CO2 kaldı; soğukluk da kaybı azaltır (ScienceDaily, EurekAlert/ACS, NBC).
Bellini: Giuseppe Cipriani, Harry's Bar, Venedik (1940'lar); IBA 100 ml Prosecco + 50 ml taze şeftali püresi, püre önce, hafifçe karıştır.
Kapanış cta_yilbasi(ai=True) ('10 YILLIK BAR ŞEFİNDEN')."""
import sys
from reelfx import *
from bold import art_bottle, art_wheel
from reel_cta import cta_yilbasi

OUT = sys.argv[1] if len(sys.argv) > 1 else "reel_bellini.mp4"
ONLY = [float(a) for a in sys.argv[2:]]
FR = "reel14_frames"
BG = (24, 52, 50); ACC = (255, 178, 130); RED = (214, 34, 44); GREEN = (120, 200, 110)
PEACH = (250, 176, 120); PEACH_L = (255, 212, 170); PROS = (246, 226, 150); BELL = (250, 196, 140); BELL_L = (255, 226, 186)
SK, SK_D = (240, 140, 90), (214, 90, 70)
PROSECCO = down(art_bottle((60, 110, 70), glass=(70, 120, 80), label="PROSECCO", cap=(240, 200, 90), h=600))


def peach(r=200):
    L = Image.new("RGBA", (r * 2 + 40, r * 2 + 80), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.ellipse((20, 60, 20 + 2 * r, 60 + 2 * r), fill=SK)
    d.chord((20, 60, 20 + 2 * r, 60 + 2 * r), 100, 260, fill=SK_D)
    d.arc((r - 10, 70, r + 70, 60 + 2 * r - 20), 200, 300, fill=(200, 80, 60), width=8)
    d.ellipse((r + 40, 20, r + 140, 80), fill=(110, 170, 80))
    d.ellipse((60, 100, 140, 180), fill=(255, 200, 160))
    return L


PEACHS = peach(60); PEACHB = peach(360)


def flute(pure=0.0, pros=0.0, t=0.0, bubbles=False, foam=0.0, scale=1.6):
    """uzun kadeh: altta püre, üstte prosecco; köpük yüksekliği foam 0..1"""
    L = Image.new("RGBA", (300, 640), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    cx, top, bot = 150, 40, 420
    hw = lambda y: 70 - 18 * (y - top) / (bot - top)
    d.polygon([(cx - 70, top), (cx + 70, top), (cx + 52, bot), (cx - 52, bot)], fill=(236, 244, 246, 50))
    lev = lambda f: bot - 10 - (bot - top - 30) * f
    tot = min(1, pure + pros)
    if tot > .01:
        y = lev(tot); w = 3 * math.sin(t * 7)
        col = BELL if pros > .05 else PEACH
        d.polygon([(cx - hw(y) + 8, y + w), (cx + hw(y) - 8, y - w), (cx + 46, bot - 8), (cx - 46, bot - 8)], fill=col)
        if pros > .05 and pure > .01:
            yp = lev(pure)
            d.polygon([(cx - hw(yp) + 8, yp), (cx + hw(yp) - 8, yp), (cx + 46, bot - 8), (cx - 46, bot - 8)], fill=PEACH)
        if foam > .01:
            fh = 70 * foam
            d.rounded_rectangle((cx - hw(y - fh) + 6, y - fh, cx + hw(y - fh) - 6, y + 6), 20, fill=(255, 248, 236))
        if bubbles:
            rr = random.Random(int(t * 14))
            for _ in range(12):
                x = cx + rr.uniform(-40, 40); yy = rr.uniform(y + 10, bot - 20); r = rr.uniform(2, 5)
                d.ellipse((x - r, yy - r, x + r, yy + r), outline=(255, 250, 230), width=2)
    d.line([(cx - 70, top), (cx - 52, bot), (cx + 52, bot), (cx + 70, top)], fill=CREAM, width=8)
    d.ellipse((cx - 70, top - 10, cx + 70, top + 10), outline=CREAM, width=6)
    d.rectangle((cx - 7, bot, cx + 7, 600), fill=CREAM)
    d.ellipse((cx - 80, 590, cx + 80, 618), fill=CREAM)
    d.line((cx - 50, top + 30, cx - 38, bot - 60), fill=(255, 255, 255, 150), width=8)
    return L.resize((int(L.width * scale), int(L.height * scale)), Image.LANCZOS)


def jug(level=.7, t=0.0, scale=1.3):
    L = Image.new("RGBA", (420, 520), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    x0, x1, top, bot = 70, 330, 90, 490
    y = bot - 20 - (bot - top - 60) * level
    d.rounded_rectangle((x0 + 12, y + 4 * math.sin(t * 6), x1 - 12, bot - 12), 30, fill=PEACH)
    d.rounded_rectangle((x0, top, x1, bot), 40, outline=CREAM, width=9)
    d.polygon([(x0 + 10, top), (x0 - 40, top - 30), (x0 + 30, top + 10)], fill=CREAM)
    d.arc((x1 - 40, top + 60, x1 + 70, top + 260), -90, 90, fill=CREAM, width=18)
    return L.resize((int(L.width * scale), int(L.height * scale)), Image.LANCZOS)


rs = random.Random(5)
BUB = [(rs.uniform(0, RW), rs.uniform(0, RH), rs.uniform(3, 9), rs.randint(60, 170), rs.uniform(50, 140)) for _ in range(110)]


def background(t):
    img = Image.new("RGBA", (RW, RH), BG + (255,))
    pb = PEACHB.rotate(6 * math.sin(t * .8), resample=Image.BICUBIC)
    img.alpha_composite(pb, (int(RW - pb.width * .45), int(1760 - pb.height / 2)))
    d = ImageDraw.Draw(img)
    for (x, y, r, a, sp) in BUB:
        yy = (y - t * sp) % RH; xx = x + 18 * math.sin(t + y)
        d.ellipse((xx - r, yy - r, xx + r, yy + r), outline=(255, 240, 220, a), width=2)
    return img


SC = [(0, 2.4), (2.4, 4.2), (4.2, 5.9), (5.9, 8.1), (8.1, 9.7), (9.7, 12.7), (12.7, 14.6), (14.6, 19.4)]
CT = 7
TOTAL = SC[-1][1]; N = int(TOTAL * FPS)
PX = RW / 2; GX, GY = PX, 1150


def steps(img, lt, l1, l2, s=1, big=150):
    slide(img, 180, l1, B(120), CREAM, lt, 0, s)
    slide(img, 310, l2, B(big), ACC, lt, .2, -s)


def frame(fi):
    t = fi / FPS
    img = background(t)
    sc, lt = scene_of(SC, t)
    bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        g = flute(.33, .6, t, bubbles=True, scale=1.75 * (1 + .02 * math.sin(t * 4)))
        paste_c(img, g.rotate(2 * math.sin(t * 2.5), expand=True, resample=Image.BICUBIC), PX, 1220 + bob)
        d = ImageDraw.Draw(img)
        f = fit("BELLINI YAPARKEN", B(150)); d.text((RW / 2 - d.textlength("BELLINI YAPARKEN", font=f) / 2, 150), "BELLINI YAPARKEN", font=f, fill=CREAM)
        hook_box(img, 330, "PROSECCO'YU", t, size=170)
        slide(img, 560, "DÜZ DÖKME!", B(170), ACC, t, .25, 1)
        return img
    if sc == 1:
        steps(img, lt, "1. ŞEFTALİYİ EZ,", "SÜZ, PÜRE YAP.", -1)
        for i in range(3):
            k = ease((lt - .15 * i) / .4)
            sq = 1 - .5 * ease((lt - 1.0) / .5)
            p = PEACHS.resize((int(PEACHS.width * 1.6), max(10, int(PEACHS.height * 1.6 * sq))))
            paste_c(img, p, PX - 220 + 220 * i + (1 - k) * 900, 900 + 60 * (1 - sq))
        paste_c(img, jug(.15 + .5 * ease((lt - .9) / .8), t), PX, 1300 + bob * .5)
        pop(img, 1640, "KIŞIN KONSERVE ŞEFTALİ DE OLUR", B(64), INK, lt, .6, box=CREAM)
    elif sc == 2:
        steps(img, lt, "2. KADEHE", "3 YEMEK KAŞIĞI PÜRE.", 1, 140)
        paste_c(img, flute(.3 * ease((lt - .3) / 1.0), 0, t), GX, GY + bob * .5)
        d = ImageDraw.Draw(img)
        a = ease(lt / .3); sx, sy = GX + 260 - 120 * a, 700 + 40 * math.sin(lt * 9)
        d.line((sx + 60, sy - 260, sx, sy), fill=(210, 210, 214), width=16)
        d.ellipse((sx - 60, sy - 20, sx + 40, sy + 40), fill=(210, 210, 214)); d.ellipse((sx - 46, sy - 10, sx + 26, sy + 28), fill=PEACH)
        pop(img, 1640, "İLK PÜRE GİRER", B(70), INK, lt, .7, box=CREAM)
    elif sc == 3:
        steps(img, lt, "3. KADEHİ EĞ, PROSECCO'YU", "KENARINDAN DÖK.", -1, 150)
        u = ease((lt - .5) / 1.3)
        ang = 30 if lt < 1.8 else 30 * (1 - ease((lt - 1.8) / .3))
        g = flute(.3, .6 * u, t, bubbles=True, foam=.15 * u).rotate(ang, expand=True, resample=Image.BICUBIC)
        paste_c(img, g, GX, GY + bob * .5)
        bottle_pour(img, PROSECCO, (GX + 120, 760), lt, t_in=.0, t_tilt=.35, t_back=1.75, t_out=2.05, ang_max=110,
                    stream=((GX + 40, 880), PROS))
        pop(img, 1640, "SOĞUK OLSUN · KÖPÜKLÜ ŞARAP DA OLUR", B(58), INK, lt, .8, box=CREAM)
    elif sc == 4:
        steps(img, lt, "4. KAŞIKLA", "1 KEZ, YAVAŞÇA KARIŞTIR.", 1, 130)
        paste_c(img, flute(.33, .6, t * 2, bubbles=True), GX, GY + bob * .5)
        d = ImageDraw.Draw(img)
        a = lt * 5; sx = GX + 30 * math.cos(a)
        d.line((sx, GY - 640, sx - 6, GY - 50), fill=(200, 200, 205), width=12)
        pop(img, 1640, "GAZ KAÇMASIN", B(70), INK, lt, .6, box=CREAM)
    elif sc == 5:
        slide(img, 170, "NEDEN EĞİK?", B(140), CREAM, lt, 0, -1)
        pop(img, 410, "KÖPÜK = KAÇAN GAZ", B(130), ACC, lt, .3, rot=-2, pulse=.02)
        # sol: düz döküş, taşan köpük; sağ: eğik, az köpük
        gl = flute(.3, .45, t, bubbles=True, foam=.9 + .1 * math.sin(t * 5), scale=1.0)
        gr = flute(.3, .6, t, bubbles=True, foam=.12, scale=1.0)
        paste_c(img, gl, PX - 230, 880 + bob); paste_c(img, gr, PX + 230, 880 - bob)
        d = ImageDraw.Draw(img)
        d.line((PX - 330, 640, PX - 130, 840), fill=RED, width=22); d.line((PX - 130, 640, PX - 330, 840), fill=RED, width=22)
        d.line((PX + 160, 720, PX + 220, 790), fill=GREEN, width=22); d.line((PX + 220, 790, PX + 330, 630), fill=GREEN, width=22)
        pop(img, 1230, "EĞİK DÖK: 2 KATINA KADAR FAZLA GAZ", B(62), INK, lt, .8, box=ACC)
        if lt > 1.3:
            pn = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); ImageDraw.Draw(pn).rounded_rectangle((30, 1345, RW - 30, 1600), 30, fill=BG + (int(235 * ease((lt - 1.3) / .3)),)); img.alpha_composite(pn)
        fade_lines(img, 1365, ["Reims Üniversitesi (2010): kenarından dökülen", "köpüklüde, ortadan dökülene göre 2 katına", "kadar fazla gaz kaldı. Soğukluk da gazı korur."], lt, 1.4)
    elif sc == 6:
        slide(img, 180, "KALABALIĞA:", B(130), CREAM, lt, 0, 1)
        slide(img, 320, "PÜRE SÜRAHİDE HAZIR,", B(120), ACC, lt, .15, -1)
        slide(img, 450, "PROSECCO KADEHTE.", B(120), ACC, lt, .3, 1)
        paste_c(img, jug(.7, t, 1.1), PX - 260, 1150 + bob)
        for i in range(3):
            k = ease((lt - .4 - .15 * i) / .4)
            paste_c(img, flute(.33, .6, t + i, bubbles=True, scale=.95), PX - 20 + 170 * i + (1 - k) * 700, 1150 - bob)
    else:
        cta_yilbasi(img, lt, ai=True)
        g = flute(.33, .6, t, bubbles=True, scale=.42)
        for i in range(4):
            x = (lt * 220 + i * 320) % (RW + 300) - 150
            paste_c(img, g.rotate(10 * math.sin(t * 3 + i), expand=True, resample=Image.BICUBIC), x, 1800 + 14 * math.sin(t * 4 + i))
    return punch(img, lt)


if render(frame, N, FR, OUT, None, ONLY):
    A = Audio(TOTAL)
    A.put("kadeh", .1, .4, .4); A.put("pop", .35, .3, .5); A.put("pop", .6, .3, .5)
    for a, _ in SC[1:]: A.put("vuus", a, .4, .5)
    for a, _ in SC[1:7]: A.put("pop", a + .25, .25, .4)
    for k in range(3): A.put("plop", SC[1][0] + .2 + k * .15, .25, .4)
    A.put("dokme", SC[2][0] + .4, .9, .6)
    A.put("dokme", SC[3][0] + .5, 1.3, .8); A.put("pop", SC[3][0] + .8, .25, .4)
    A.put("pop", SC[4][0] + .6, .25, .4)
    A.put("pop", SC[5][0] + .3, .3, .6); A.put("pop", SC[5][0] + .8, .3, .5)
    for i in range(3): A.put("pop", SC[5][0] + 1.4 + .5 * i, .2, .3)
    for i in range(3): A.put("kadeh", SC[6][0] + .5 + .15 * i, .3, .3)
    A.put("pop", SC[CT][0] + .5, .3, .55)
    A.finish(f"{FR}/audio.wav", "muzik_yilbasi")
    encode(FR, f"{FR}/audio.wav", OUT)
    print("ok", OUT, N, "frames", round(TOTAL, 1), "s; durağan kare:", stillness(FR))
