"""Reels 42 (KİTAP Kalabalığa Kokteyl, 17 Aralık 21:00): 'MEKSİKALILAR BİRAYA TUZ VE LIME KATAR!' (Chelada; viral içki kalıbı + 10 kişilik hâli)
Yapılış (ölçüsüz): lime'ı kes; bardağın kenarını lime ile ıslat, tabaktaki tuza bandır; lime suyunu sık, buz; soğuk birayı yavaşça dök.
Parti: lime suyu sürahide, bardaklar önceden tuzlu, bira her bardağa en son (gaz). Kaynak: isabeleats.com/chelada ('This Mexican beer
cocktail features a salt-rimmed glass, lime juice, and a Mexican lager beer'; 'Cheladas are strictly Mexican lager beer with salt and
lime'); acouplecooks.com/chelada ('The Chelada is a Mexican beer cocktail', fresh lime juice, salt rim, ice). Elle hazırlık: lime kesme,
kenarı ıslatıp tuza bandırma, lime sıkma, buz atma (reel_party, reel16 bandırma). Kapanış cta_yilbasi + book_badges("yilbasi"); ses r42."""
import sys, os, json
from reelfx import *
from bold import art_bottle, art_wheel
from reel_cta import cta_yilbasi, book_badges
from reel_glass import ice, jug
from reel_party import cut_scene, squeeze_scene, half, pint, LIME, BEER

OUT = sys.argv[1] if len(sys.argv) > 1 else "reel_chelada.mp4"
ONLY = [float(a) for a in sys.argv[2:]]
FR = "reel42_frames"
BG = (16, 52, 56); ACC = (190, 230, 90); RED = (214, 34, 44)

BEERB = down(art_bottle(BEER, glass=(150, 100, 40), label="BİRA", cap=(214, 180, 60), h=440))
WHEEL = down(art_wheel(*LIME, r=90, seg=10, seed=4))
BIG = down(art_wheel(*LIME, r=520, seg=12, seed=6))

rs = random.Random(42)
SPARK = [(rs.uniform(0, RW), rs.uniform(0, RH), rs.uniform(3, 8), rs.randint(60, 170), rs.uniform(40, 120)) for _ in range(100)]


def background(t):
    img = Image.new("RGBA", (RW, RH), BG + (255,))
    ob = BIG.rotate(-t * 8, resample=Image.BICUBIC)
    img.alpha_composite(ob, (int(RW - ob.width * .4), int(1760 - ob.height / 2)))
    d = ImageDraw.Draw(img)
    for (x, y, r, a, sp) in SPARK:  # düşen tuz taneleri
        yy = (y + t * sp) % RH; xx = x + 20 * math.sin(t + y)
        d.rectangle((xx - r / 2, yy - r / 2, xx + r / 2, yy + r / 2), fill=(255, 255, 255, a))
    return img


def sglass(level=0.0, foam=0.0, t=0.0, salt=0.0, wet=False, n_ice=0, wedge=False, scale=1.2):
    """bira bardağı (reel_party.pint) + tuzlu kenar, buz, lime dilimi"""
    L = pint(level, foam, t, 1.0, bubbles=level > .05)
    d = ImageDraw.Draw(L)
    x0, x1, top = 50, 310, 60
    rr = random.Random(3)
    for i in range(min(4, n_ice)):
        cy = 520 - i * 70 - (0 if level > .3 else 0); ice(d, 130 + (i % 2) * 100, cy + 4 * math.sin(t * 6 + i), 40, rr.uniform(-.5, .5), 200)
    if wet: d.ellipse((x0, top - 14, x1, top + 14), outline=(190, 230, 120), width=8)
    if salt > 0:
        rs_ = random.Random(11)
        for i in range(int(200 * salt)):
            a = rs_.uniform(0, 2 * math.pi); x = 180 + 130 * math.cos(a) + rs_.uniform(-5, 5); y = top + 14 * math.sin(a) + rs_.uniform(-12, 12)
            r = rs_.uniform(2.5, 5); d.rectangle((x - r, y - r, x + r, y + r), fill=(252, 252, 248))
    if wedge:
        w = WHEEL.resize((150, 150)).crop((0, 0, 150, 82))
        L.alpha_composite(w.rotate(-25 + 6 * math.sin(t * 2), expand=True, resample=Image.BICUBIC), (x1 - 110, top - 70))
    return L.resize((int(L.width * scale), int(L.height * scale)), Image.LANCZOS)


def plate(t):
    L = Image.new("RGBA", (560, 160), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.ellipse((10, 30, 550, 150), fill=(200, 80, 50)); d.ellipse((60, 45, 500, 125), fill=(240, 240, 236))
    rr = random.Random(int(t * 10))
    for _ in range(40):
        x = rr.uniform(90, 470); y = rr.uniform(60, 112); r = rr.uniform(3, 6); d.rectangle((x - r, y - r, x + r, y + r), fill=(255, 255, 255))
    return L


SC = [(0, 7.09), (7.09, 8.93), (8.93, 12.51), (12.51, 14.94), (14.94, 17.28), (17.28, 25.29), (25.29, 34.79)]
CT = 6
if os.environ.get("REEL_SC"):
    SC = [tuple(x) for x in json.load(open(os.environ["REEL_SC"]))]
TOTAL = SC[-1][1]; N = int(TOTAL * FPS)
PX = RW / 2; GY = 1180


def steps(img, lt, l1, l2, s=1, big=150):
    slide(img, 180, l1, B(116), CREAM, lt, 0, s)
    slide(img, 310, l2, B(big), ACC, lt, .2, -s)


def frame(fi):
    t = fi / FPS
    sc, lt = scene_of(SC, t)
    img = background(t)
    bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        paste_c(img, BEERB.rotate(8 * math.sin(t * 2.5), expand=True, resample=Image.BICUBIC), PX - 250, 1180 + bob)
        g = sglass(.82, .6, t, 1, n_ice=3, wedge=True, scale=1.45 * (1 + .02 * math.sin(t * 4)))
        paste_c(img, g.rotate(2 * math.sin(t * 2.5), expand=True, resample=Image.BICUBIC), PX + 170, 1220 - bob)
        d = ImageDraw.Draw(img)
        f = fit("MEKSİKALILAR BİRAYA", B(170)); d.text((RW / 2 - d.textlength("MEKSİKALILAR BİRAYA", font=f) / 2, 150), "MEKSİKALILAR BİRAYA", font=f, fill=CREAM)
        hook_box(img, 370, "TUZ VE LIME KATAR!", t, size=150)
        if t > 3.4: pop(img, 640, "ADI: CHELADA", B(120), ACC, t, 3.4)
        book_badges(img, t, SC, "yilbasi")
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. LIME'I", "İKİYE KES.", -1, 200)
        cut_scene(img, lt, PX, 1150, LIME, paste_c, t_cut=.4)
    elif sc == 2:
        steps(img, lt, "2. KENARI LIME İLE ISLAT,", "TUZA BANDIR.", 1, 180)
        if lt < 1.2:
            paste_c(img, sglass(0, 0, t, wet=lt > .4, scale=1.3), PX, GY + 60)
            a = lt * 6; h = half(LIME, 60)
            paste_c(img, h, PX + 160 * math.cos(a), GY - 380 + 18 * math.sin(a))
        else:
            u = lt - 1.2
            paste_c(img, plate(t).resize((640, 180)), PX, GY + 100)
            k = ease(u / .5); kb = ease((u - 1.1) / .5)
            g = sglass(0, 0, t, salt=min(1, max(0, (u - .55) / .3)), wet=True, scale=1.0).rotate(180)
            paste_c(img, g, PX, GY - 410 + 200 * k - 200 * kb)
            pop(img, 1770, "TUZ SADECE DIŞ KENARA", B(70), INK, lt, 1.6, box=CREAM)
    elif sc == 3:
        steps(img, lt, "3. LIME'I SIK,", "BUZ AT.", -1, 200)
        n = 0 if lt < 1.3 else min(4, int((lt - 1.3) / .2))
        paste_c(img, sglass(.1 * ease(lt / 1.2), 0, t, 1, n_ice=n, scale=1.3), PX, GY + 60)
        if lt < 1.3:
            squeeze_scene(img, lt, PX, 700, LIME, paste_c, target_y=GY - 160)
        elif n < 4:
            ice(ImageDraw.Draw(img), PX + 50 * math.sin(n * 2), 640 + 420 * (((lt - 1.3) % .2) / .2) ** 2, 44, lt * 6)
    elif sc == 4:
        steps(img, lt, "4. SOĞUK BİRAYI", "YAVAŞÇA DÖK.", 1, 190)
        u = ease((lt - .4) / 1.4)
        paste_c(img, sglass(.1 + .72 * u, .6 * u, t, 1, n_ice=4, wedge=lt > 1.9, scale=1.3), PX, GY + 60)
        bottle_pour(img, BEERB, (PX + 40, 760), lt, t_in=0, t_tilt=.25, t_back=1.6, t_out=1.85, stream=((PX + 10, 880), BEER))
    elif sc == 5:
        slide(img, 170, "10 KİŞİLİK PARTİDE:", B(140), CREAM, lt, 0, 1)
        pop(img, 360, "LIME SUYU SÜRAHİDE!", B(110), ACC, lt, .25, pulse=.02)
        paste_c(img, jug(.75, (200, 230, 120), 0, t, 1.15).rotate(3 * math.sin(t * 3), expand=True, resample=Image.BICUBIC), PX - 250, 900 + bob)
        for i in range(3):
            if lt > .5 + .25 * i:
                k = ease((lt - .5 - .25 * i) / .3)
                paste_c(img, sglass(.8, .5, t + i, 1, n_ice=2, scale=.55), 640 + i * 150, 960 + (1 - k) * 300 - 10 * math.sin(t * 4 + i))
        if lt > 1.5:
            pn = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); ImageDraw.Draw(pn).rounded_rectangle((30, 1260, RW - 30, 1700), 30, fill=BG + (int(240 * ease((lt - 1.5) / .3)),)); img.alpha_composite(pn)
        fade_lines(img, 1295, ["Lime suyunu sürahide hazırla,", "bardakların kenarını önceden tuzla.", "Birayı her bardağa en son dök,",
                               "gazı kaçmasın."], lt, 1.6, step=1.4, size=58)
    else:
        cta_yilbasi(img, lt, ai=False)
        g = sglass(.8, .5, t, 1, n_ice=2, wedge=True, scale=.4)
        for i in range(3):
            x = (lt * 200 + i * 420) % (RW + 300) - 150
            paste_c(img, g.rotate(10 * math.sin(t * 3 + i), expand=True, resample=Image.BICUBIC), x, 1800 + 14 * math.sin(t * 4 + i))
        return punch(img, lt)
    book_badges(img, t, SC, "yilbasi")
    return punch(img, lt)


if render(frame, N, FR, OUT, None, ONLY):
    A = Audio(TOTAL)
    A.put("kadeh", .1, .4, .4); A.put("pop", .35, .3, .5); A.put("pop", 3.4, .3, .5)
    for a, _ in SC[1:]: A.put("vuus", a, .4, .5)
    for a, _ in SC[1:6]: A.put("pop", a + .25, .25, .4)
    A.put("kadeh", SC[1][0] + .45, .3, .4)
    A.put("kapak", SC[2][0] + 1.75, .3, .4)
    A.put("dokme", SC[3][0] + .4, .8, .4)
    for k in range(4): A.put("buz", SC[3][0] + 1.3 + k * .2, .25, .5)
    A.put("dokme", SC[4][0] + .4, 1.3, .7)
    for i in range(3): A.put("kadeh", SC[5][0] + .5 + .25 * i, .3, .4)
    for i in range(4): A.put("pop", SC[5][0] + 1.6 + 1.4 * i, .2, .3)
    A.put("pop", SC[CT][0] + .3, .3, .5); A.put("pop", SC[CT][0] + 1.6, .3, .55)
    A.finish(f"{FR}/audio.wav", "muzik_yilbasi")
    encode(FR, f"{FR}/audio.wav", OUT)
    print("ok", OUT, N, "frames", round(TOTAL, 1), "s; durağan kare:", stillness(FR))
