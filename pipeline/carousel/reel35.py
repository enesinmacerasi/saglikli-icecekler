"""Reels 35 (KİTAP, 16 Aralık 15:30, Kalabalığa Kokteyl): 'İÇKİYİ BUZLUKTA SOĞUTMA! BUZLU SUYA TUZ AT.'
Parti öncesi pratik ipucu: kova/leğen buz + su + bol tuz; şişeler boyunlarına kadar gömülür. Neden: tuz donma noktasını düşürür,
su sıfırın altına iner ve şişeyi her yerinden sarar. Kaynak: americastestkitchen.com/how-tos/5749-quick-chilling-wine ('The wine in the
ice brine took 34 minutes, compared with 67 minutes in the freezer and 105 minutes in the plain ice water'; 'lowering the ice's melting
temperature'); tastingtable.com/2033202/how-to-chill-wine-saltwater-hack (salt 'lowers water's freezing point'; water must 'cover the
submerged bottle'). Ölçü yok. Kapanış cta_yilbasi + book_badges("yilbasi"); ses r35 (tek parça, atempo 1.08)."""
import sys, os, json
from reelfx import *
from reel_cta import cta_yilbasi, book_badges
from reel_glass import ice
from reel_bar import bubbly, xmark, check
from reel_party import bucket, freezer, shaker

OUT = sys.argv[1] if len(sys.argv) > 1 else "reel_tuzlu_buz.mp4"
ONLY = [float(a) for a in sys.argv[2:]]
FR = "reel35_frames"
BG = (16, 34, 52); ACC = (246, 200, 90); RED = (214, 34, 44)
WINEB = bubbly(glass=(40, 86, 56), label="ŞARAP")
BEERB = bubbly(glass=(120, 70, 24), label="BİRA")
SPARK = bubbly(glass=(30, 60, 44), label="KÖPÜKLÜ")
BOTS = (WINEB, BEERB, SPARK)

rs = random.Random(35)
FLK = [(rs.uniform(0, RW), rs.uniform(0, RH), rs.uniform(10, 22), rs.uniform(90, 180), rs.uniform(0, 6.28)) for _ in range(46)]
CONF = [(rs.uniform(0, RW), rs.uniform(0, RH), rs.uniform(8, 16), rs.uniform(100, 190), rs.choice([(246, 200, 90), (214, 60, 70), (240, 240, 250)]), rs.uniform(0, 6.28)) for _ in range(30)]


def background(t):
    img = Image.new("RGBA", (RW, RH), BG + (255,))
    lay = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for (x, y, r, sp, a) in FLK:  # düşen kar taneleri / buz kristalleri
        yy = (y + t * sp) % (RH + 60) - 30; xx = x + 30 * math.sin(t * 1.2 + a)
        for k in range(3):
            an = a + t + k * math.pi / 3
            d.line((xx - r * math.cos(an), yy - r * math.sin(an), xx + r * math.cos(an), yy + r * math.sin(an)), fill=(170, 210, 240, 120), width=3)
    for (x, y, s, sp, c, a) in CONF:
        yy = (y + t * sp) % (RH + 60) - 30; xx = x + 40 * math.sin(t * 1.3 + y); w = s * abs(math.cos(a + t * 3))
        d.rectangle((xx - w / 2, yy - s / 3, xx + w / 2, yy + s / 3), fill=c + (130,))
    img.alpha_composite(lay)
    return img


SC = [(0, 5.57), (5.57, 9.07), (9.07, 10.85), (10.85, 15.88), (15.88, 25.87), (25.87, 35.02)]
CT = 5
if os.environ.get("REEL_SC"):
    SC = [tuple(x) for x in json.load(open(os.environ["REEL_SC"]))]
TOTAL = SC[-1][1]; N = int(TOTAL * FPS)
PX = RW / 2


def steps(img, lt, l1, l2, s=1, big=150):
    slide(img, 180, l1, B(116), CREAM, lt, 0, s)
    slide(img, 310, l2, B(big), ACC, lt, .2, -s)


def thermo(img, cx, cy, lvl, col):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((cx - 22, cy - 200, cx + 22, cy + 120), 22, fill=(240, 240, 246), outline=CREAM, width=5)
    d.ellipse((cx - 44, cy + 90, cx + 44, cy + 178), fill=col)
    d.rounded_rectangle((cx - 10, cy + 110 - 300 * lvl, cx + 10, cy + 120), 10, fill=col)


def frame(fi):
    t = fi / FPS
    sc, lt = scene_of(SC, t)
    img = background(t)
    bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        paste_c(img, freezer(t, 1.05, bottles=(WINEB, BEERB)).rotate(2 * math.sin(t * 2), expand=True, resample=Image.BICUBIC), PX + 140, 1130 + bob)
        d = ImageDraw.Draw(img)
        f = fit("MİSAFİR GELMEDEN", B(170)); d.text((RW / 2 - d.textlength("MİSAFİR GELMEDEN", font=f) / 2, 140), "MİSAFİR GELMEDEN", font=f, fill=CREAM)
        hook_box(img, 350, "İÇKİYİ BUZLUKTA SOĞUTMA!", t, size=100)
        slide(img, 560, "BUZLU SUYA TUZ AT.", B(130), ACC, t, .4, 1)
        if t > 2.0: xmark(ImageDraw.Draw(img), PX + 140, 1130, 200 * ease((t - 2.0) / .25))
        book_badges(img, t, SC, "yilbasi")
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. KOVAYI BUZLA DOLDUR,", "ÜSTÜNE SU EKLE.", -1, 160)
        w = ease((lt - 1.2) / 1.2)
        paste_c(img, bucket(t, 1.25, water=w, n_ice=int(min(9, 1 + lt * 7))), PX, 1260 + bob * .4)
        d = ImageDraw.Draw(img); rr = random.Random(int(lt * 12))
        if lt < 1.3:  # yağan buz küpleri
            for k in range(6):
                y = 560 + ((lt * 900 + k * 130) % 560); ice(d, PX - 220 + k * 90, y, 34, lt * 4 + k)
        elif lt < 2.8:  # dökülen su
            d.line([(PX + 300, 640), (PX + 240, 760), (PX + 150 + 6 * math.sin(lt * 30), 940)], fill=(140, 196, 236), width=26, joint="curve")
            for _ in range(6):
                x = PX + 150 + rr.uniform(-50, 50); y = 940 - rr.uniform(0, 40); r = rr.uniform(5, 10); d.ellipse((x - r, y - r, x + r, y + r), fill=(160, 210, 240))
        pop(img, 1720, "LEĞEN DE OLUR", B(80), INK, lt, 1.6, box=CREAM)
    elif sc == 2:
        steps(img, lt, "2. BOL TUZ SERP,", "KARIŞTIR.", 1, 200)
        paste_c(img, bucket(t, 1.25, salt=ease(lt / 1.0)), PX, 1260 + bob * .4)
        ang = 160 + 25 * math.sin(lt * 18)
        paste_c(img, shaker(ang, 1.0), PX + 60, 700 + 20 * math.sin(lt * 18))
        d = ImageDraw.Draw(img); rr = random.Random(int(lt * 20))
        for _ in range(40):
            x = PX + 60 + rr.uniform(-70, 70); y = 800 + rr.uniform(0, 300); d.ellipse((x - 4, y - 4, x + 4, y + 4), fill=(255, 255, 255))
        a0 = (lt * 400) % 360
        d.arc((PX - 200, 1000, PX + 200, 1120), a0, a0 + 220, fill=ACC, width=12)
    elif sc == 3:
        steps(img, lt, "3. ŞİŞELERİ BOYUNLARINA", "KADAR GÖM.", -1, 190)
        paste_c(img, bucket(t, 1.25, bottles=BOTS, sink=ease((lt - .3) / 1.4), n_ice=9), PX, 1160 + bob * .4)
        pop(img, 1720, "ŞARAP, BİRA, KÖPÜKLÜ: HEPSİ SIĞAR", B(70), INK, lt, 1.6, box=CREAM)
    elif sc == 4:
        slide(img, 170, "NEDEN?", B(160), CREAM, lt, 0, -1)
        pop(img, 380, "SU SIFIRIN ALTINA İNER!", B(110), ACC, lt, .35, rot=-2, pulse=.02)
        u = ease((lt - .6) / 3.0)
        paste_c(img, freezer(t, .6, bottles=(WINEB,)), PX - 210, 800 + bob)
        paste_c(img, bucket(t, .55, bottles=(WINEB, SPARK), sink=1.0), PX + 210, 760 - bob)
        thermo(img, 60, 860, .55 - .2 * u, (230, 120, 60))
        thermo(img, RW - 60, 860, .55 - .45 * u, (90, 170, 240))
        d = ImageDraw.Draw(img)
        if lt > 3.2: xmark(d, PX - 210, 800, 110 * ease((lt - 3.2) / .25))
        if lt > 3.5: check(d, PX + 210, 760, 100)
        if lt > 3.5: pop(img, 1170, "2 KAT HIZLI", B(90), INK, lt, 3.5, box=ACC)
        if lt > 1.5:
            pn = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); ImageDraw.Draw(pn).rounded_rectangle((30, 1290, RW - 30, 1720), 30, fill=BG + (int(240 * ease((lt - 1.5) / .3)),)); img.alpha_composite(pn)
        fade_lines(img, 1325, ["Tuz suyun donma noktasını düşürür,", "su sıfırın altına iner ve şişeyi", "her yerinden sarar. Denemede",
                               "buzluğun iki katı hızlı soğuttu."], lt, 1.6, step=1.6, size=56)
    else:
        cta_yilbasi(img, lt)
        for i in range(3):
            x = (lt * 200 + i * 420) % (RW + 300) - 150
            b = BOTS[i].resize((90, 312), Image.LANCZOS)
            paste_c(img, b.rotate(10 * math.sin(t * 3 + i), expand=True, resample=Image.BICUBIC), x, 1790 + 14 * math.sin(t * 4 + i))
        return punch(img, lt)
    book_badges(img, t, SC, "yilbasi")
    return punch(img, lt)


if render(frame, N, FR, OUT, None, ONLY):
    A = Audio(TOTAL)
    A.put("pop", .4, .3, .5)
    for k in range(3): A.put("buz", 2.0 + k * .25, .2, .4)
    for a, _ in SC[1:]: A.put("vuus", a, .4, .5)
    for a, _ in SC[1:5]: A.put("pop", a + .25, .25, .4)
    for k in range(5): A.put("buz", SC[1][0] + .1 + k * .2, .2, .45)
    A.put("dokme", SC[1][0] + 1.3, 1.4, .6)
    A.put("calkalama", SC[2][0] + .2, 1.2, .35)
    A.put("fokur", SC[3][0] + .5, 1.0, .4)
    A.put("pop", SC[4][0] + .35, .3, .6)
    for i in range(4): A.put("pop", SC[4][0] + 1.6 + 1.6 * i, .2, .3)
    A.put("kadeh", SC[4][0] + 3.5, .4, .5)
    A.put("serefe", SC[CT][0] + .3, .8, .5); A.put("pop", SC[CT][0] + 1.4, .3, .55)
    A.finish(f"{FR}/audio.wav", "muzik_yilbasi")
    encode(FR, f"{FR}/audio.wav", OUT)
    print("ok", OUT, N, "frames", round(TOTAL, 1), "s; durağan kare:", stillness(FR))
