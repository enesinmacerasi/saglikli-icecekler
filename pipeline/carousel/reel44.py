"""Reels 44 (KİTAP, 18 Aralık 18:30, e-kitaplar + %20, barmen notu): 'MARGARITA'DA KADEHİN TAMAMINI TUZLAMA! YARISI YETER.'
Yapılış (ölçüsüz): lime kes; kadehin yarısını lime ile ıslat, dış kenarını tuza bandır; kavanoza lime suyu, tekila, portakal likörü; buzla
çalkala, süz. Kaynak: vinepair.com/articles/how-rim-cocktail-salt-margarita ('only half or a portion... taste your drink with and without';
dış kenar: 'keeps your garnish from falling into your cocktail and throwing off its flavor'); chowhound.com/1712427 (yarım kenar);
foodrepublic.com/1462758 (içeri kaçan tuz). Elle hazırlık: lime kesme, kenar ıslatma + tuza bandırma, sıkma, çalkalama.
Ses r44 (tek parça, atempo 1.10). Render: REEL_DATE=2026-12-18."""
import sys, os, json
from reelfx import *
from bold import art_bottle, art_wheel
from reel_cta import cta_kitaplar, book_badges
from reel_glass import ice
from reel_bar import coupe, jar, xmark, check
from reel_party import cut_scene, squeeze_scene, half, LIME

OUT = sys.argv[1] if len(sys.argv) > 1 else "reel44.mp4"
ONLY = [float(a) for a in sys.argv[2:]]
FR = "reel44_frames"
BG = (10, 58, 66); ACC = (255, 206, 84); RED = (214, 34, 44)
MG = (222, 232, 150); CLEAR = (240, 226, 170); ORL = (250, 170, 70)

TEQ = down(art_bottle((240, 214, 130), glass=(236, 226, 180), label="TEKİLA", cap=(60, 110, 60), h=420))
LIQ = down(art_bottle(ORL, glass=(220, 130, 50), label="P. LİKÖRÜ", cap=(60, 40, 30), h=400))
WHEEL = down(art_wheel(*LIME, r=90, seg=10, seed=4))
BIG = down(art_wheel(*LIME, r=520, seg=12, seed=6))
rs = random.Random(44)
SPARK = [(rs.uniform(0, RW), rs.uniform(0, RH), rs.uniform(4, 9), rs.randint(60, 170), rs.uniform(40, 120)) for _ in range(90)]


def background(t):
    img = Image.new("RGBA", (RW, RH), BG + (255,)); d = ImageDraw.Draw(img)
    for k in range(16):  # dönen güneş ışınları
        a = t * .12 + k * math.pi / 8
        d.polygon([(PX, 1100), (PX + 1700 * math.cos(a), 1100 + 1700 * math.sin(a)), (PX + 1700 * math.cos(a + .2), 1100 + 1700 * math.sin(a + .2))], fill=(16, 74, 82))
    ob = BIG.rotate(t * 8, resample=Image.BICUBIC)
    img.alpha_composite(ob, (int(RW - ob.width * .35), int(1750 - ob.height / 2)))
    for (x, y, r, a, sp) in SPARK:
        yy = (y + t * sp) % RH; xx = x + 20 * math.sin(t + y)
        d.rectangle((xx - r / 2, yy - r / 2, xx + r / 2, yy + r / 2), fill=(200, 222, 222))
    return img


def mcoupe(level=0.0, t=0.0, scale=1.4, salt=0.0, side=-1, wet=False, wheel=False):
    """margarita kadehi; tuz sadece side tarafındaki yarıda (side 0: tamamı), dış kenarda"""
    L = coupe(level, MG, t, 1.0); d = ImageDraw.Draw(L); cx, top = 210, 110
    x0, x1 = (cx - 170, cx - 6) if side < 0 else (cx - 170, cx + 170)
    if wet: d.line((x0, top, x1, top), fill=(190, 230, 120), width=12)
    if salt > 0:
        rr = random.Random(5)
        for _ in range(int((170 if side < 0 else 320) * salt)):
            x = rr.uniform(x0 - 8, x1); e = abs(x - cx) / 170
            y = top + rr.uniform(-9, 14 + 12 * e); r = rr.uniform(3, 6)
            d.rectangle((x - r, y - r, x + r, y + r), fill=(252, 252, 248))
    if wheel:
        w = WHEEL.resize((120, 120)).rotate(8 * math.sin(t * 2), resample=Image.BICUBIC); L.alpha_composite(w, (cx + 92, top - 78))
    return L.resize((int(L.width * scale), int(L.height * scale)), Image.LANCZOS)


def plate(t):
    L = Image.new("RGBA", (560, 160), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.ellipse((10, 30, 550, 150), fill=(214, 92, 50)); d.ellipse((60, 45, 500, 125), fill=(240, 240, 236))
    rr = random.Random(int(t * 10))
    for _ in range(40):
        x = rr.uniform(90, 470); y = rr.uniform(60, 112); r = rr.uniform(3, 6); d.rectangle((x - r, y - r, x + r, y + r), fill=(255, 255, 255))
    return L


SC = [(0.0, 3.45), (3.45, 5.21), (5.21, 10.34), (10.34, 14.49), (14.49, 17.12), (17.12, 24.98), (24.98, 34.84)]
CT = 6
if os.environ.get("REEL_SC"):
    SC = [tuple(x) for x in json.load(open(os.environ["REEL_SC"]))]
TOTAL = SC[-1][1]; N = int(TOTAL * FPS)
PX = RW / 2


def steps(img, lt, l1, l2, s=1, big=150):
    slide(img, 180, l1, B(116), CREAM, lt, 0, s)
    slide(img, 310, l2, B(big), ACC, lt, .2, -s)


def title(img, t, y=140, size=190):
    d = ImageDraw.Draw(img); f = fit(t, B(size)); d.text((RW / 2 - d.textlength(t, font=f) / 2, y), t, font=f, fill=CREAM)


def panel(img, lt, y0, y1, d0=1.5):
    if lt > d0:
        pn = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); ImageDraw.Draw(pn).rounded_rectangle((30, y0, RW - 30, y1), 30, fill=BG + (int(240 * ease((lt - d0) / .3)),)); img.alpha_composite(pn)


def parade(img, lt, t, g):
    for i in range(3):
        x = (lt * 200 + i * 420) % (RW + 300) - 150
        paste_c(img, g.rotate(10 * math.sin(t * 3 + i), expand=True, resample=Image.BICUBIC), x, 1810 + 14 * math.sin(t * 4 + i))


def frame(fi):
    t = fi / FPS
    sc, lt = scene_of(SC, t)
    img = background(t)
    bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        paste_c(img, mcoupe(.8, t, 1.6, 1, -1, wheel=True).rotate(3 * math.sin(t * 2.5), expand=True, resample=Image.BICUBIC), PX, 1130 + bob)
        title(img, "MARGARITA'DA KADEHİN")
        hook_box(img, 350, "TAMAMINI TUZLAMA!", t, size=138)
        slide(img, 590, "YARISI YETER.", B(150), ACC, t, .4, 1)
        book_badges(img, t, SC, "kitaplar")
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. LIME'I", "İKİYE KES.", -1, 200)
        cut_scene(img, lt, PX, 1150, LIME, paste_c, t_cut=.45)
    elif sc == 2:
        steps(img, lt, "2. BARMEN NOTU:", "YARISINI TUZA BANDIR.", 1, 160)
        T = 2.6
        if lt < T:
            paste_c(img, mcoupe(0, t, 1.7, wet=lt > .7), PX, 1250)
            x = PX - 145 + 130 * math.cos(lt * 5)
            paste_c(img, half(LIME, 62), x, 930 + 6 * math.sin(lt * 10))
        else:
            u = lt - T
            paste_c(img, plate(t).resize((700, 200)), PX, 1330)
            k = ease(u / .5); kb = ease((u - 1.4) / .5)
            g = mcoupe(0, t, 1.3, salt=min(1, max(0, (u - .5) / .3)), wet=True).rotate(155 + 4 * math.sin(u * 14) * (0 if u > 1.4 else 1), expand=True, resample=Image.BICUBIC)
            paste_c(img, g, PX - 70, 760 + 250 * k - 230 * kb)
        pop(img, 1760, "SADECE DIŞ KENAR", B(84), INK, lt, 3.0, box=CREAM)
    elif sc == 3:
        steps(img, lt, "3. LIME SUYU, TEKİLA,", "PORTAKAL LİKÖRÜ.", -1, 180)
        a, b, c = ease(lt / 1.3), ease((lt - 1.7) / .8), ease((lt - 3.0) / .8)
        paste_c(img, jar(.1 * a + .2 * b + .14 * c, MG, 0, False, t, 1.35), PX, 1320 + bob * .3)
        if lt < 1.4: squeeze_scene(img, lt, PX, 730, LIME, paste_c, target_y=1480)
        bottle_pour(img, TEQ, (PX + 20, 930), lt - 1.4, t_in=0, t_tilt=.2, t_back=1.05, t_out=1.25, stream=((PX, 1080), CLEAR))
        bottle_pour(img, LIQ, (PX + 20, 930), lt - 2.7, t_in=0, t_tilt=.2, t_back=1.05, t_out=1.25, stream=((PX, 1080), ORL))
    elif sc == 4:
        steps(img, lt, "4. BUZLA ÇALKALA,", "TUZLU KADEHE SÜZ.", 1, 170)
        if lt < 1.3:
            a = 22 * math.sin(lt * 24)
            paste_c(img, jar(.5, MG, 5, True, t * 4, 1.35).rotate(a, expand=True, resample=Image.BICUBIC), PX + 30 * math.sin(lt * 24), 1150)
            d = ImageDraw.Draw(img)
            for k in range(4):
                y = 940 + k * 110
                for s in (-1, 1): d.line((PX + s * 330, y, PX + s * 420, y + 10 * math.sin(lt * 30 + k)), fill=ACC, width=10)
        else:
            u = ease((lt - 1.4) / 1.1)
            paste_c(img, mcoupe(.8 * u, t, 1.6, 1, wheel=lt > 2.4), PX - 40, 1250)
            if lt < 2.6:
                ImageDraw.Draw(img).line([(PX + 70, 850), (PX + 20, 1150)], fill=MG, width=16)
                paste_c(img, jar(.5 * (1 - u), MG, 4, False, t, 1.0).rotate(112, expand=True, resample=Image.BICUBIC), PX + 240, 790)
    elif sc == 5:
        slide(img, 170, "NEDEN?", B(160), CREAM, lt, 0, -1)
        pop(img, 425, "HER YUDUMU SEN SEÇERSİN!", B(112), ACC, lt, .35, rot=-2, pulse=.02)
        paste_c(img, mcoupe(.8, t, .95, 1, 0), PX - 250, 830 + bob); paste_c(img, mcoupe(.8, t, .95, 1, -1, wheel=True), PX + 240, 830 - bob)
        d = ImageDraw.Draw(img)
        if lt > .8: xmark(d, PX - 250, 830, 110 * ease((lt - .8) / .25))
        if lt > 1.1: check(d, PX + 240, 830, 100)
        for x, lab in ((PX - 250, "TAMAMI TUZLU"), (PX + 240, "YARISI TUZLU")):
            f = B(70); d.text((x - d.textlength(lab, font=f) / 2, 1100), lab, font=f, fill=CREAM)
        panel(img, lt, 1225, 1650)
        fade_lines(img, 1270, ["Bir yudum tuzlu, bir yudum sade:", "dönüp istediğin taraftan içersin.", "İçeri kaçan tuz içkinin tadını bozar,", "o yüzden sadece dış kenar."], lt, 1.6, step=1.5, size=56, gap=84)
    else:
        cta_kitaplar(img, lt, ai=True)
        parade(img, lt, t, mcoupe(.8, t, .48, 1, wheel=True))
        return punch(img, lt)
    book_badges(img, t, SC, "kitaplar")
    return punch(img, lt)


if render(frame, N, FR, OUT, None, ONLY):
    A = Audio(TOTAL)
    for a, _ in SC[1:]: A.put("vuus", a, .4, .5)
    for a, _ in SC[1:6]: A.put("pop", a + .25, .25, .4)
    A.put("kadeh", .2, .4, .5); A.put("pop", .4, .3, .5)
    A.put("kadeh", SC[1][0] + .5, .3, .4)
    A.put("kapak", SC[2][0] + 3.1, .3, .5)
    A.put("dokme", SC[3][0] + .3, .9, .4); A.put("dokme", SC[3][0] + 1.8, .8, .5); A.put("dokme", SC[3][0] + 3.1, .8, .5)
    A.put("calkalama", SC[4][0] + .05, 1.25, .6); A.put("dokme", SC[4][0] + 1.4, 1.1, .5)
    A.put("kadeh", SC[5][0] + 1.0, .4, .4)
    for i in range(3): A.put("pop", SC[5][0] + 1.6 + 1.6 * i, .2, .3)
    A.put("pop", SC[CT][0] + .3, .3, .5); A.put("pop", SC[CT][0] + 1.4, .3, .55)
    A.finish(f"{FR}/audio.wav", "muzik")
    encode(FR, f"{FR}/audio.wav", OUT)
    print("ok", OUT, N, "frames", round(TOTAL, 1), "s; durağan kare:", stillness(FR))
