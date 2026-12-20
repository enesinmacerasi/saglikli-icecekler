"""Reels 27 (13 Aralık 21:00, KİTAP Kalabalığa Kokteyl): Paloma – 'MEKSİKA'NIN GÖZDESİ MARGARITA DEĞİL, PALOMA!'
Bilgi: talesofthecocktail.org 'In praise of La Paloma, Mexico's preferred tequila drink' ('the real treasured drink of Mexico');
amp.scmp.com 'Mexico's favourite cocktail: La Paloma, not margarita' ('For most Mexicans, the preferred agave-spirit-based drink');
texasmonthly.com 'History of the Paloma' ('widely considered to be our neighbor's favorite cocktail', bölgesel farklar var).
IBA Paloma: bardakta yapılır (shaker yok), tuzlu kenar, tekila, lime, greyfurt gazozu. Türkiye'de greyfurt gazozu yoksa taze
greyfurt suyu + soda. Kalabalık: sürahide tekila+greyfurt+lime, gazlı bardağa en son. Ölçü yok. Çizimler reel16'dan
(tuzlu kenarlı bardak, tabak, sürahi). Kapanış cta_yilbasi; ses r27 (tek parça)."""
import sys, os, json
from reelfx import *
from bold import art_bottle, art_wheel
from reel_cta import cta_yilbasi

OUT = sys.argv[1] if len(sys.argv) > 1 else "reel_paloma.mp4"
ONLY = [float(a) for a in sys.argv[2:]]
FR = "reel27_frames"
BG = (26, 46, 38); ACC = (255, 190, 170); RED = (214, 34, 44)
GF = (246, 150, 140); GF_L = (252, 190, 180); SALT = (250, 250, 246)
G_R, G_F, G_FL = (226, 120, 60), (240, 96, 90), (250, 160, 150)
L_R, L_F, L_FL = (70, 110, 35), (150, 196, 70), (205, 228, 140)

TEQ = down(art_bottle((240, 226, 190), glass=(220, 214, 190), label="TEKİLA", cap=(40, 120, 60), h=420))
GAZ = down(art_bottle(GF, glass=(240, 190, 180), label="GAZOZ", cap=(240, 200, 60), h=420, round_=True))
GFW = down(art_wheel(L_R, L_F, L_FL, r=90, seg=10, seed=4))
GFBIG = down(art_wheel(G_R, G_F, G_FL, r=520, seg=12, seed=6))
LIMEBIG = down(art_wheel(L_R, L_F, L_FL, r=300, seg=10, seed=8))


def ice(d, cx, cy, r, a, alpha=255):
    pts = [(cx + r * math.cos(a + i * math.pi / 2), cy + r * math.sin(a + i * math.pi / 2)) for i in range(4)]
    d.polygon(pts, fill=(236, 242, 248, alpha)); d.line(pts + [pts[0]], fill=(255, 255, 255, alpha), width=5)


def glass(level=0.0, col=GF, n_ice=0, t=0.0, salt=0.0, wet=False, wedge=False, scale=1.25):
    """kısa-geniş bardak; salt: tuzlu kenar oranı 0..1"""
    L = Image.new("RGBA", (460, 560), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    x0, x1, top, bot = 60, 400, 110, 530
    d.polygon([(x0, top), (x0 + 24, bot), (x1 - 24, bot), (x1, top)], fill=(236, 244, 246, 60))
    if level > .01:
        lt = bot - 30 - (bot - top - 50) * level; w = 3 * math.sin(t * 7)
        d.polygon([(x0 + 10, lt + w), (x0 + 30, bot - 28), (x1 - 30, bot - 28), (x1 - 10, lt - w)], fill=col)
        d.line([(x0 + 14, lt + w), (x1 - 14, lt - w)], fill=GF_L, width=8)
    rr = random.Random(3)
    spots = [(150, 440), (300, 430), (225, 350), (140, 270), (310, 260), (225, 190)]
    for i in range(n_ice):
        cx, cy = spots[i]; ice(d, cx, cy + 4 * math.sin(t * 6 + i), 50, rr.uniform(-.5, .5), 210)
    d.line([(x0, top), (x0 + 24, bot), (x1 - 24, bot), (x1, top)], fill=CREAM, width=9)
    d.rectangle((x0 + 26, bot - 22, x1 - 26, bot), fill=(240, 228, 210))
    d.ellipse((x0, top - 18, x1, top + 18), outline=(200, 230, 150) if wet else CREAM, width=7)
    if salt > 0:
        rs_ = random.Random(11)
        for i in range(int(260 * salt)):
            a = rs_.uniform(0, 2 * math.pi); x = 230 + 172 * math.cos(a) + rs_.uniform(-6, 6); y = top + 22 * math.sin(a) + rs_.uniform(-14, 14)
            r = rs_.uniform(2.5, 5.5); d.rectangle((x - r, y - r, x + r, y + r), fill=SALT)
    d.line((x0 + 44, top + 50, x0 + 60, bot - 70), fill=(255, 255, 255, 150), width=10)
    if wedge:
        w = GFW.resize((170, 170)); w = w.crop((0, 0, 170, 92))
        L.alpha_composite(w.rotate(-25 + 6 * math.sin(t * 2), expand=True, resample=Image.BICUBIC), (x1 - 130, top - 80))
    return L.resize((int(L.width * scale), int(L.height * scale)), Image.LANCZOS)


def plate(t):
    L = Image.new("RGBA", (560, 160), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.ellipse((10, 30, 550, 150), fill=(70, 120, 150)); d.ellipse((60, 45, 500, 125), fill=(240, 240, 236))
    rr = random.Random(int(t * 10))
    for _ in range(40):
        x = rr.uniform(90, 470); y = rr.uniform(60, 112); r = rr.uniform(3, 6); d.rectangle((x - r, y - r, x + r, y + r), fill=(255, 255, 255))
    return L


def jug(level=.8, t=0.0, scale=1.0):
    L = Image.new("RGBA", (420, 520), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    x0, x1, top, bot = 70, 330, 90, 490
    y = bot - 20 - (bot - top - 60) * level
    d.rounded_rectangle((x0 + 12, y + 4 * math.sin(t * 6), x1 - 12, bot - 12), 30, fill=GF)
    rr = random.Random(2)
    for (cx, cy) in [(140, y + 60), (250, y + 90), (190, y + 170)]:
        ice(d, cx, cy + 4 * math.sin(t * 5 + cx), 40, rr.uniform(-.5, .5), 200)
    d.rounded_rectangle((x0, top, x1, bot), 40, outline=CREAM, width=9)
    d.polygon([(x0 + 10, top), (x0 - 40, top - 30), (x0 + 30, top + 10)], fill=CREAM)
    d.arc((x1 - 40, top + 60, x1 + 70, top + 260), -90, 90, fill=CREAM, width=18)
    return L.resize((int(L.width * scale), int(L.height * scale)), Image.LANCZOS)


rs = random.Random(5)
SPARK = [(rs.uniform(0, RW), rs.uniform(0, RH), rs.uniform(3, 8), rs.randint(60, 170), rs.uniform(40, 120)) for _ in range(110)]


def background(t):
    img = Image.new("RGBA", (RW, RH), BG + (255,))
    ob = LIMEBIG.rotate(t * 8, resample=Image.BICUBIC)
    img.alpha_composite(ob, (int(RW - ob.width * .38), int(1780 - ob.height / 2)))
    d = ImageDraw.Draw(img)
    for (x, y, r, a, sp) in SPARK:  # düşen tuz taneleri
        yy = (y + t * sp) % RH; xx = x + 20 * math.sin(t + y)
        d.rectangle((xx - r / 2, yy - r / 2, xx + r / 2, yy + r / 2), fill=(255, 255, 255, a))
    return img


SC = [(0, 5.95), (5.95, 9.25), (9.25, 11.33), (11.33, 12.75), (12.75, 17.15), (17.15, 25.31), (25.31, 34.63)]
CT = 6
if os.environ.get("REEL_SC"):
    SC = [tuple(x) for x in json.load(open(os.environ["REEL_SC"]))]
TOTAL = SC[-1][1]; N = int(TOTAL * FPS)
PX = RW / 2; GX, GY = PX - 30, 1130
RIM = (GX + 30, 860)


def steps(img, lt, l1, l2, s=1, big=150):
    slide(img, 180, l1, B(120), CREAM, lt, 0, s)
    slide(img, 310, l2, B(big), ACC, lt, .2, -s)


def fizz(img, t, cx, cy, w=300, n=14):
    d = ImageDraw.Draw(img); rr = random.Random(7)
    for i in range(n):
        x = cx + rr.uniform(-w / 2, w / 2); y = cy - ((t * rr.uniform(120, 220) + rr.uniform(0, 300)) % 300); r = rr.uniform(4, 8)
        d.ellipse((x - r, y - r, x + r, y + r), outline=(255, 235, 230), width=3)


def frame(fi):
    t = fi / FPS
    img = background(t)
    sc, lt = scene_of(SC, t)
    bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        g = glass(.88, GF, 6, t, salt=1, wedge=True, scale=1.5 * (1 + .02 * math.sin(t * 4)))
        paste_c(img, g.rotate(2 * math.sin(t * 2.5), expand=True, resample=Image.BICUBIC), PX, 1300 + bob)
        fizz(img, t, PX, 1300, 380)
        d = ImageDraw.Draw(img)
        f = fit("MEKSİKA'NIN GÖZDESİ", B(170)); d.text((RW / 2 - d.textlength("MEKSİKA'NIN GÖZDESİ", font=f) / 2, 150), "MEKSİKA'NIN GÖZDESİ", font=f, fill=CREAM)
        slide(img, 340, "MARGARITA DEĞİL,", B(130), ACC, t, .15, 1)
        hook_box(img, 510, "PALOMA!", t, size=220)
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. KENARI LIME İLE ISLAT,", "TUZA BANDIR.", -1, 160)
        if lt < 1.3:
            paste_c(img, glass(0, t=t, wet=lt > .5), GX, GY + bob * .5)
            a = lt * 5; w = GFW.resize((170, 170)).crop((0, 0, 170, 92)).rotate(160, expand=True)
            paste_c(img, w, GX + 200 * math.cos(a), GY - 330 + 24 * math.sin(a))
        else:
            u = lt - 1.3
            paste_c(img, plate(t), GX, GY + 220)
            k = ease(u / .5); kb = ease((u - .9) / .5)
            g = glass(0, t=t, salt=min(1, max(0, (u - .55) / .3)), wet=True).rotate(180)
            paste_c(img, g, GX, GY - 150 + 260 * k - 260 * kb)
        pop(img, 1600, "SADECE DIŞ KENARA", B(66), INK, lt, .6, box=CREAM)
    elif sc == 2:
        steps(img, lt, "2. BUZLA DOLDUR,", "TEKİLAYI DÖK.", 1, 160)
        n = min(6, int(lt / .1))
        u = ease((lt - .9) / .9)
        paste_c(img, glass(.3 * u, (240, 232, 210), n, t=t, salt=1), GX, GY + bob * .5)
        d = ImageDraw.Draw(img)
        if n < 6:
            y = 560 + 420 * ((lt % .1) / .1) ** 2
            ice(d, GX + 60 * math.sin(n * 2), y, 46, lt * 6)
        bottle_pour(img, TEQ, RIM, lt, t_in=.5, t_tilt=.75, t_back=1.6, t_out=1.8, stream=((GX + 10, GY - 120), (240, 232, 210)))
    elif sc == 3:
        steps(img, lt, "3. TAZE", "LIME SIK.", -1, 190)
        paste_c(img, glass(.32, (236, 236, 200), 6, t=t, salt=1), GX, GY + bob * .5)
        sq = .8 + .2 * math.sin(lt * 14)
        lw = GFW.resize((int(200 * sq), 200)).crop((0, 0, int(200 * sq), 110)).rotate(180, expand=True)
        paste_c(img, lw, GX + 20, GY - 380)
        d = ImageDraw.Draw(img)
        for i in range(3):
            y = GY - 300 + ((lt * 500 + i * 90) % 260)
            d.ellipse((GX + 10 + 18 * i - 9, y - 12, GX + 10 + 18 * i + 9, y + 12), fill=(190, 230, 120))
    elif sc == 4:
        steps(img, lt, "4. ÜSTÜNE", "GREYFURT GAZOZU", 1, 150)
        paste_c(img, glass(.32 + .56 * ease((lt - .5) / 1.6), GF, 6, t=t, salt=1, wedge=lt > 2.4), GX, GY + bob * .5)
        if lt > .9: fizz(img, t, GX, GY + 40, 300)
        bottle_pour(img, GAZ, RIM, lt, t_in=.0, t_tilt=.3, t_back=2.0, t_out=2.3, stream=((GX + 10, GY - 120), GF))
        pop(img, 1560, "YOKSA: TAZE GREYFURT SUYU + SODA", B(62), INK, lt, 1.4, box=CREAM)
    elif sc == 5:
        slide(img, 170, "SHAKER İSTEMEZ!", B(150), CREAM, lt, 0, -1)
        pop(img, 360, "PARTİDE SÜRAHİDE HAZIRLA", B(100), ACC, lt, .25, pulse=.02)
        paste_c(img, jug(.85, t, 1.25).rotate(3 * math.sin(t * 3), expand=True, resample=Image.BICUBIC), PX - 200, 1000 + bob)
        for i in range(3):
            if lt > .5 + .25 * i:
                k = ease((lt - .5 - .25 * i) / .3)
                paste_c(img, glass(.85, GF, 3, t + i, salt=1, scale=.55), 640 + i * 150, 1160 + (1 - k) * 300 - 10 * math.sin(t * 4 + i))
        if lt > 1.2:
            pn = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); ImageDraw.Draw(pn).rounded_rectangle((30, 1380, RW - 30, 1690), 30, fill=BG + (int(240 * ease((lt - 1.2) / .3)),)); img.alpha_composite(pn)
        fade_lines(img, 1410, ["Sürahiye: tekila, greyfurt suyu, lime.", "Gazlıyı her bardağa en son ekle,", "gazı kaçmasın."], lt, 1.3, step=1.8, size=54, gap=92)
    else:
        cta_yilbasi(img, lt, ai=False)
        g = glass(.85, GF, 3, t, salt=1, scale=.38)
        for i in range(3):
            x = (lt * 200 + i * 420) % (RW + 300) - 150
            paste_c(img, g.rotate(10 * math.sin(t * 3 + i), expand=True, resample=Image.BICUBIC), x, 1790 + 14 * math.sin(t * 4 + i))
    return punch(img, lt)


if render(frame, N, FR, OUT, None, ONLY):
    A = Audio(TOTAL)
    A.put("kadeh", .1, .4, .4); A.put("pop", .35, .3, .5); A.put("pop", .9, .3, .5)
    for a, _ in SC[1:]: A.put("vuus", a, .4, .5)
    for a, _ in SC[1:6]: A.put("pop", a + .25, .25, .4)
    A.put("kapak", SC[1][0] + 1.85, .3, .4)
    for k in range(6): A.put("buz", SC[2][0] + .05 + k * .1, .2, .45)
    A.put("dokme", SC[2][0] + .95, .8, .7); A.put("dokme", SC[4][0] + .5, 1.6, .6)
    for i in range(3): A.put("kadeh", SC[5][0] + .5 + .25 * i, .3, .4)
    for i in range(3): A.put("pop", SC[5][0] + 1.3 + 1.8 * i, .2, .3)
    A.put("pop", SC[CT][0] + .3, .3, .5); A.put("pop", SC[CT][0] + 1.6, .3, .55)
    A.finish(f"{FR}/audio.wav", "muzik_yilbasi")
    encode(FR, f"{FR}/audio.wav", OUT)
    print("ok", OUT, N, "frames", round(TOTAL, 1), "s; durağan kare:", stillness(FR))
