"""Reels 32 (KİTAP, 15 Aralık 21:00, Kalabalığa Kokteyl): 'YILBAŞINDA ŞAMPANYAYI PATLATMA!' – köpüklüyü sessiz açmak.
Şişe iyice soğuk; folyo açılır, tel gevşetilir ama çıkarılmaz; başparmak hep mantarda; şişe 45 derece, ağzı kimseye dönük değil;
mantar değil şişe çevrilir, mantar fısıltıyla çıkar. Neden: patlayınca basınç bir anda boşalır, köpük taşar.
Kaynak: winefolly.com tips/how-to-open-champagne-safely ('Loosen the cage... but don't remove it', 'rotate the base ... while holding
the cork and cage firmly', 'fssssszzz', 45°: 'the pressure escapes without wine shooting all over the place');
americastestkitchen.com 4178-open-a-bottle-of-champagne-without-taking-someones-eye-out ('Face the cork-side away from people',
'keeping your hand on the cork', 45°); chowhound.com how-to-open-sparkling-wine (başparmak mantarda, 45 derece, soğuk basıncı azaltır).
Ölçü yok. Kapanış cta_yilbasi; ses r32 (tek parça, atempo 1.05)."""
import sys, os, json
from reelfx import *
from reel_cta import cta_yilbasi
from reel_glass import ice
from reel_bar import bubbly, flute, xmark, check

OUT = sys.argv[1] if len(sys.argv) > 1 else "reel_sampanya_acma.mp4"
ONLY = [float(a) for a in sys.argv[2:]]
FR = "reel32_frames"
BG = (14, 20, 44); ACC = (246, 200, 90); RED = (214, 34, 44)
SPK = (244, 220, 140); FOAM = (255, 248, 236); SKIN = (230, 180, 140)
BOT = bubbly(scale=1.0)

rs = random.Random(32)
CONF = [(rs.uniform(0, RW), rs.uniform(0, RH), rs.uniform(8, 18), rs.uniform(90, 200), rs.choice([(246, 200, 90), (214, 60, 70), (240, 240, 250), (120, 180, 230)]), rs.uniform(0, 6.28)) for _ in range(70)]


def background(t):
    img = Image.new("RGBA", (RW, RH), BG + (255,))
    d = ImageDraw.Draw(img)
    for (x, y, s, sp, c, a) in CONF:  # yılbaşı konfetisi
        yy = (y + t * sp) % (RH + 60) - 30; xx = x + 40 * math.sin(t * 1.3 + y)
        aa = a + t * 3; w = s * abs(math.cos(aa))
        d.rectangle((xx - w / 2, yy - s / 3, xx + w / 2, yy + s / 3), fill=c + (150,))
    return img


def bottle(cork=1.0, cage=1.0, foil=1.0, thumb=False, ang=0.0, scale=1.0, spin=0.0):
    L = bubbly(cork, cage, foil, 1.0)
    d = ImageDraw.Draw(L)
    if spin:  # şişe çevriliyor: etikette kayan çizgiler
        for k in range(3):
            x = 60 + ((spin * 120 + k * 50) % 140); d.line((x, 525, x, 695), fill=(214, 186, 140), width=6)
    if thumb:
        d.ellipse((92, 20, 172, 96), fill=SKIN, outline=(200, 150, 110), width=4)
        d.rounded_rectangle((150, 40, 230, 200), 36, fill=SKIN, outline=(200, 150, 110), width=4)
    if scale != 1.0: L = L.resize((int(L.width * scale), int(L.height * scale)), Image.LANCZOS)
    return L.rotate(ang, expand=True, resample=Image.BICUBIC)


def bucket(t, scale=1.0):
    L = Image.new("RGBA", (520, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.polygon([(40, 60), (480, 60), (430, 400), (90, 400)], fill=(190, 198, 210))
    d.polygon([(70, 80), (110, 80), (130, 380), (100, 380)], fill=(226, 232, 240))
    rr = random.Random(6)
    for i in range(9):
        ice(d, 70 + i * 48, 60 + 10 * math.sin(t * 5 + i), 34, rr.uniform(0, 1.5))
    return L.resize((int(L.width * scale), int(L.height * scale)), Image.LANCZOS)


def spray(img, cx, cy, lt, n=60, spread=420):
    d = ImageDraw.Draw(img); rr = random.Random(int(lt * 25))
    for _ in range(n):
        a = -math.pi / 2 + rr.uniform(-.7, .7); r = rr.uniform(0, spread) * min(1, lt * 2)
        x = cx + r * math.cos(a); y = cy + r * math.sin(a); s = rr.uniform(8, 22)
        d.ellipse((x - s, y - s, x + s, y + s), fill=FOAM + (220,))


SC = [(0, 5.42), (5.42, 8.56), (8.56, 13.93), (13.93, 17.99), (17.99, 24.91), (24.91, 33.98)]
CT = 5
if os.environ.get("REEL_SC"):
    SC = [tuple(x) for x in json.load(open(os.environ["REEL_SC"]))]
TOTAL = SC[-1][1]; N = int(TOTAL * FPS)
PX = RW / 2


def steps(img, lt, l1, l2, s=1, big=150):
    slide(img, 180, l1, B(120), CREAM, lt, 0, s)
    slide(img, 310, l2, B(big), ACC, lt, .2, -s)


def frame(fi):
    t = fi / FPS
    sc, lt = scene_of(SC, t)
    img = background(t)
    bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        pop_t = 1.0
        if t < pop_t:
            b = bottle(1, 0, 0, scale=1.0, ang=4 * math.sin(t * 30))
            paste_c(img, b, PX, 1290)
        else:
            u = t - pop_t
            b = bottle(-0.9, 0, 0, scale=1.0, ang=6 * math.sin(t * 20))
            paste_c(img, b, PX, 1290)
            spray(img, PX, 900, u, n=70, spread=260)
            d = ImageDraw.Draw(img)
            cy = 860 - 1800 * u; cx = PX + 500 * u  # uçan mantar
            if cy > -100:
                cork = Image.new("RGBA", (80, 100), (0, 0, 0, 0)); ImageDraw.Draw(cork).rounded_rectangle((10, 10, 70, 90), 14, fill=(214, 186, 140))
                paste_c(img, cork.rotate(u * 900, expand=True), cx, cy, shadow=False)
        d = ImageDraw.Draw(img)
        f = fit("YILBAŞINDA", B(200)); d.text((RW / 2 - d.textlength("YILBAŞINDA", font=f) / 2, 140), "YILBAŞINDA", font=f, fill=CREAM)
        hook_box(img, 360, "ŞAMPANYAYI PATLATMA!", t, size=128)
        slide(img, 600, "KÖPÜĞÜ TAŞAR.", B(140), ACC, t, .4, 1)
        if t > 2.2: xmark(ImageDraw.Draw(img), PX, 1200, 220 * ease((t - 2.2) / .25))
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. ŞİŞEYİ İYİCE SOĞUT,", "TELİ GEVŞET, ÇIKARMA.", -1, 140)
        if lt < 1.2:
            u = ease(lt / .6)
            paste_c(img, bottle(1, 1, 1, scale=.95), PX, 1250 - 240 * u + bob * .5)
            paste_c(img, bucket(t, 1.4), PX, 1500)
        else:
            foil = 1 - ease((lt - 1.2) / .6); cage = 1 - .5 * ease((lt - 1.8) / .6)
            paste_c(img, bottle(1, cage, foil, scale=1.05, ang=3 * math.sin(t * 4)), PX, 1180 + bob * .5)
            if lt > 1.8:
                d = ImageDraw.Draw(img); a = lt * 8
                for k in range(2):
                    x = PX + 110 * math.cos(a + k * 3.14); y = 820 + 30 * math.sin(a + k * 3.14)
                    d.ellipse((x - 14, y - 14, x + 14, y + 14), outline=ACC, width=6)
        pop(img, 1700, "TEL ÜSTÜNDE KALSIN", B(80), INK, lt, 1.8, box=CREAM)
    elif sc == 2:
        steps(img, lt, "2. BAŞPARMAK MANTARDA,", "ŞİŞE 45 DERECE.", 1, 160)
        ang = 45 * ease((lt - .8) / .8)
        b = bottle(1, .5, 0, thumb=lt > .3, ang=ang + 2 * math.sin(t * 3), scale=1.05)
        paste_c(img, b, PX + 40, 1150 + bob * .5)
        d = ImageDraw.Draw(img)
        if lt > 1.6:  # açı yayı
            pop(img, 1000, "45°", B(150), ACC, lt, 1.6)
        pop(img, 1700, "AĞZI KİMSEYE DÖNÜK DEĞİL", B(72), INK, lt, 2.2, box=CREAM)
    elif sc == 3:
        steps(img, lt, "3. MANTARI DEĞİL,", "ŞİŞEYİ ÇEVİR.", -1, 190)
        out = ease((lt - 2.2) / .5)
        b = bottle(1 - .55 * out if out < 1 else -0.2, .5, 0, thumb=out < 1, ang=45, spin=lt if lt < 2.4 else 0, scale=1.05)
        paste_c(img, b, PX + 40, 1150 + bob * .5)
        d = ImageDraw.Draw(img)
        if lt < 2.4:  # dönme okları şişenin dibinde
            a0 = (lt * 300) % 360
            d.arc((PX + 120, 1330, PX + 400, 1520), a0, a0 + 240, fill=ACC, width=12)
        if lt > 2.4:  # hafif buhar: fısss
            rr = random.Random(int(lt * 10))
            for k in range(14):
                r = 12 + 6 * k * ease((lt - 2.4) / 1.0); x = PX - 230 - 8 * k + rr.uniform(-10, 10); y = 760 - 8 * k
                d.ellipse((x - r, y - r, x + r, y + r), outline=(240, 240, 250, max(0, 160 - 10 * k)), width=3)
            pop(img, 600, "FISSS...", B(120), CREAM, lt, 2.5)
        pop(img, 1700, "PATLAMA YOK, FISILTI VAR", B(76), INK, lt, 1.0, box=CREAM)
    elif sc == 4:
        slide(img, 170, "NEDEN?", B(160), CREAM, lt, 0, -1)
        pop(img, 390, "KABARCIKLAR KADEHTE KALIR!", B(100), ACC, lt, .35, rot=-2, pulse=.02)
        paste_c(img, flute(.6, t, 1.0, SPK, over=.8 + .2 * math.sin(t * 4)), PX - 230, 860 + bob)
        paste_c(img, flute(.85, t, 1.0, SPK, foam=.2), PX + 230, 860 - bob)
        d = ImageDraw.Draw(img)
        if lt > .8: xmark(d, PX - 230, 860, 120 * ease((lt - .8) / .25))
        if lt > 1.1: check(d, PX + 230, 860, 110)
        if lt > 1.5:
            pn = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); ImageDraw.Draw(pn).rounded_rectangle((30, 1220, RW - 30, 1660), 30, fill=BG + (int(240 * ease((lt - 1.5) / .3)),)); img.alpha_composite(pn)
        fade_lines(img, 1255, ["Patlarsa basınç bir anda boşalır,", "şarap köpük olup taşar.", "Yavaş açınca kabarcıklar",
                               "kadehinde kalır."], lt, 1.6, step=1.3, size=56)
    else:
        cta_yilbasi(img, lt)
        g = flute(.8, t, .36, SPK)
        for i in range(3):
            x = (lt * 200 + i * 420) % (RW + 300) - 150
            paste_c(img, g.rotate(10 * math.sin(t * 3 + i), expand=True, resample=Image.BICUBIC), x, 1820 + 14 * math.sin(t * 4 + i))
    return punch(img, lt)


if render(frame, N, FR, OUT, None, ONLY):
    A = Audio(TOTAL)
    A.put("kapak", .95, .4, .9); A.put("kopuk_dokme", 1.05, 1.2, .6); A.put("pop", 2.2, .3, .5)
    for a, _ in SC[1:]: A.put("vuus", a, .4, .5)
    for a, _ in SC[1:5]: A.put("pop", a + .25, .25, .4)
    for k in range(4): A.put("buz", SC[1][0] + .1 + k * .2, .2, .4)
    A.put("fokur", SC[3][0] + 2.3, .8, .4)
    A.put("pop", SC[4][0] + .35, .3, .6); A.put("kadeh", SC[4][0] + 1.0, .4, .4)
    for i in range(4): A.put("pop", SC[4][0] + 1.6 + 1.3 * i, .2, .3)
    A.put("serefe", SC[CT][0] + .3, .8, .5); A.put("pop", SC[CT][0] + 1.4, .3, .55)
    A.finish(f"{FR}/audio.wav", "muzik_yilbasi")
    encode(FR, f"{FR}/audio.wav", OUT)
    print("ok", OUT, N, "frames", round(TOTAL, 1), "s; durağan kare:", stillness(FR))
