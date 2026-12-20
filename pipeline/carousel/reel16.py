"""Reels 16 (KİTAP, 10 Aralık 21:00): Votka greyfurt / Salty Dog – 'VOTKA GREYFURTA ŞEKER DEĞİL, TUZ!'
Bilgi: votka (asıl tarifte cin) + greyfurt suyu, tuzlu kenarlı bardak = Salty Dog; tuzsuzu Greyhound (Difford's Guide 'Salty Dog';
tastingtable.com; masterclass.com). Tuz acılık algısını bastırır (Breslin & Beauchamp, Nature 1997 'Salt enhances flavour by
suppressing bitterness'; Tasting Table: salt can help reduce bitter elements). Oran 1 votka : 2 greyfurt (Tasting Table 1,5 oz : 3 oz).
Enes, 10 Aralık: ölçü verilmez, 10 kişilik tarif Kalabalığa Kokteyl'de (v2). Kapanış cta_yilbasi (ai=False)."""
import sys, os, json
from reelfx import *
from bold import art_bottle, art_wheel
from reel_cta import cta_yilbasi

OUT = sys.argv[1] if len(sys.argv) > 1 else "reel_salty_dog.mp4"
ONLY = [float(a) for a in sys.argv[2:]]
FR = "reel16_frames"
BG = (40, 26, 44); ACC = (255, 170, 150); RED = (214, 34, 44)
GF = (240, 120, 110); GF_L = (250, 170, 150); SALT = (250, 250, 246)
G_R, G_F, G_FL = (226, 120, 60), (240, 96, 90), (250, 160, 150)

VODKA = down(art_bottle((232, 238, 240), glass=(200, 214, 224), label="VOTKA", cap=(180, 30, 40), h=400))
GFB = down(art_bottle(GF, glass=(240, 180, 170), label="GREYFURT", cap=(240, 200, 60), h=420, round_=True))
GFW = down(art_wheel(G_R, G_F, G_FL, r=90, seg=10, seed=4))
GFBIG = down(art_wheel(G_R, G_F, G_FL, r=520, seg=12, seed=6))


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
    d.ellipse((x0, top - 18, x1, top + 18), outline=(250, 190, 180) if wet else CREAM, width=7)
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
    ob = GFBIG.rotate(t * 8, resample=Image.BICUBIC)
    img.alpha_composite(ob, (int(RW - ob.width * .38), int(1780 - ob.height / 2)))
    d = ImageDraw.Draw(img)
    for (x, y, r, a, sp) in SPARK:  # düşen tuz taneleri
        yy = (y + t * sp) % RH; xx = x + 20 * math.sin(t + y)
        d.rectangle((xx - r / 2, yy - r / 2, xx + r / 2, yy + r / 2), fill=(255, 255, 255, a))
    return img


SC = [(0, 2.3), (2.3, 4.0), (4.0, 5.7), (5.7, 7.2), (7.2, 8.8), (8.8, 10.5), (10.5, 13.7), (13.7, 15.7), (15.7, 20.2)]
CT = 8
if os.environ.get("REEL_SC"):  # tek parça seslendirmeye göre sahne zamanları (pipeline/seslendirme/tek.py)
    SC = [tuple(x) for x in json.load(open(os.environ["REEL_SC"]))]
TOTAL = SC[-1][1]; N = int(TOTAL * FPS)
PX = RW / 2; GX, GY = PX - 30, 1130
RIM = (GX + 30, 860)


def steps(img, lt, l1, l2, s=1, big=150):
    slide(img, 180, l1, B(120), CREAM, lt, 0, s)
    slide(img, 310, l2, B(big), ACC, lt, .2, -s)


def frame(fi):
    t = fi / FPS
    img = background(t)
    sc, lt = scene_of(SC, t)
    bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        g = glass(.88, GF, 6, t, salt=1, wedge=True, scale=1.55 * (1 + .02 * math.sin(t * 4)))
        paste_c(img, g.rotate(2 * math.sin(t * 2.5), expand=True, resample=Image.BICUBIC), PX, 1270 + bob)
        d = ImageDraw.Draw(img)
        f = fit("VOTKA GREYFURTA", B(170)); d.text((RW / 2 - d.textlength("VOTKA GREYFURTA", font=f) / 2, 150), "VOTKA GREYFURTA", font=f, fill=CREAM)
        slide(img, 340, "ŞEKER DEĞİL,", B(130), ACC, t, .15, 1)
        hook_box(img, 510, "TUZ KOY!", t, size=200)
        return img
    if sc == 1:
        steps(img, lt, "1. BARDAĞIN KENARINI", "GREYFURTLA ISLAT.", -1, 140)
        paste_c(img, glass(0, t=t, wet=lt > .5), GX, GY + bob * .5)
        a = lt * 4; w = GFW.resize((170, 170)).crop((0, 0, 170, 92)).rotate(160, expand=True)
        paste_c(img, w, GX + 200 * math.cos(a), GY - 330 + 24 * math.sin(a))
    elif sc == 2:
        steps(img, lt, "2. KENARI TABAKTAKİ", "TUZA BATIR.", 1, 160)
        paste_c(img, plate(t), GX, GY + 220)
        k = ease(lt / .5); kb = ease((lt - .8) / .5)
        dy = 260 * k - 260 * kb
        g = glass(0, t=t, salt=min(1, max(0, (lt - .55) / .3)), wet=True).rotate(180)
        paste_c(img, g, GX, GY - 150 + dy)
        pop(img, 1560, "İRİ TUZ OLSUN, SADECE DIŞ KENARA", B(58), INK, lt, .5, box=CREAM)
    elif sc == 3:
        steps(img, lt, "3. BARDAĞI", "BUZLA DOLDUR.", -1, 160)
        n = min(6, int(lt / .18))
        paste_c(img, glass(0, n_ice=n, t=t, salt=1), GX, GY + bob * .5)
        d = ImageDraw.Draw(img)
        if n < 6:
            y = 560 + 420 * ((lt % .18) / .18) ** 2
            ice(d, GX + 60 * math.sin(n * 2), y, 46, lt * 6)
    elif sc == 4:
        steps(img, lt, "4. ÖNCE", "VOTKA,", 1, 170)
        paste_c(img, glass(.3 * ease((lt - .5) / .9), (236, 236, 232), 6, t=t, salt=1), GX, GY + bob * .5)
        bottle_pour(img, VODKA, RIM, lt, t_in=.0, t_tilt=.3, t_back=1.3, t_out=1.5, stream=((GX + 10, GY - 120), (236, 240, 244)))
        pop(img, 1560, "SADE VOTKA, AROMASIZ", B(70), INK, lt, .7, box=CREAM)
    elif sc == 5:
        steps(img, lt, "5. ÜSTÜNE", "GREYFURT SUYU.", -1, 160)
        paste_c(img, glass(.3 + .58 * ease((lt - .5) / 1.0), GF, 6, t=t, salt=1, wedge=lt > 1.4), GX, GY + bob * .5)
        bottle_pour(img, GFB, RIM, lt, t_in=.0, t_tilt=.3, t_back=1.3, t_out=1.5, stream=((GX + 10, GY - 120), GF))
        pop(img, 1560, "ŞEKER YOK, ŞURUP YOK", B(70), INK, lt, .7, box=CREAM)
    elif sc == 6:
        slide(img, 170, "NEDEN TUZ?", B(150), CREAM, lt, 0, -1)
        pop(img, 400, "TUZ, ACIYI BASTIRIR!", B(130), ACC, lt, .35, rot=-2, pulse=.02)
        g = glass(.88, GF, 6, t, salt=1, wedge=True, scale=1.05).rotate(4 * math.sin(t * 2), expand=True, resample=Image.BICUBIC)
        paste_c(img, g, PX, 860 + bob)
        if lt > 1.1:
            pn = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); ImageDraw.Draw(pn).rounded_rectangle((30, 1210, RW - 30, 1520), 30, fill=BG + (int(240 * ease((lt - 1.1) / .3)),)); img.alpha_composite(pn)
        fade_lines(img, 1235, ["Greyfurt acıdır. Biraz tuz, dildeki", "acılık hissini bastırır; meyvenin", "tatlılığı öne çıkar. Tuzlu hâlinin adı", "Salty Dog, tuzsuzu Greyhound."], lt, 1.2, step=.4)
    elif sc == 7:
        slide(img, 170, "10 KİŞİLİK SÜRAHİ:", B(140), CREAM, lt, 0, 1)
        pop(img, 360, "TARİFİ KALABALIĞA KOKTEYL'DE!", B(96), ACC, lt, .25, pulse=.02)
        paste_c(img, jug(.85, t, 1.25).rotate(3 * math.sin(t * 3), expand=True, resample=Image.BICUBIC), PX - 200, 1020 + bob)
        for i in range(3):
            if lt > .5 + .25 * i:
                k = ease((lt - .5 - .25 * i) / .3)
                paste_c(img, glass(.85, GF, 3, t + i, salt=1, scale=.55), 640 + i * 150, 1180 + (1 - k) * 300 - 10 * math.sin(t * 4 + i))
        pop(img, 1520, "TUZ SÜRAHİYE DEĞİL, BARDAĞA", B(64), INK, lt, .8, box=CREAM)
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
    for a, _ in SC[1:8]: A.put("pop", a + .25, .25, .4)
    A.put("kapak", SC[2][0] + .55, .3, .4)
    for k in range(6): A.put("buz", SC[3][0] + .12 + k * .18, .25, .5)
    for s_ in (4, 5): A.put("dokme", SC[s_][0] + .5, .9, .7); A.put("pop", SC[s_][0] + .7, .25, .4)
    A.put("pop", SC[6][0] + .35, .3, .6)
    for i in range(4): A.put("pop", SC[6][0] + 1.2 + .4 * i, .2, .3)
    for i in range(3): A.put("kadeh", SC[7][0] + .5 + .25 * i, .3, .4)
    A.put("pop", SC[7][0] + .8, .3, .5)
    A.put("pop", SC[CT][0] + .3, .3, .5); A.put("pop", SC[CT][0] + 1.6, .3, .55)
    A.finish(f"{FR}/audio.wav", "muzik_yilbasi")
    encode(FR, f"{FR}/audio.wav", OUT)
    print("ok", OUT, N, "frames", round(TOTAL, 1), "s; durağan kare:", stillness(FR))
