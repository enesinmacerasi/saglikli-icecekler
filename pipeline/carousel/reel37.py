"""Reels 37 (KİTAP, 16 Aralık 21:00, Kalabalığa Kokteyl): 'AVUSTURYALILAR ŞARABA SODA KATAR!' – Spritzer (G'spritzter), parti hâli.
Beyaz şarap ve soda buz gibi; partide şarap sürahide, soda ayrı; kadehe önce şarap, soda en son, limon dilimi. Neden: soda erken girerse
sürahide gazı kaçar. Kaynak: en.wikipedia.org/wiki/Spritzer ('usually made with white wine and carbonated water'; Austria 'where the drink
is very popular'); vinepair.com/wine-blog/origin-wine-spritzer ('born in the nineteenth century as a way to create bubbly wine', Avusturya
'more likely origination' -> rivayete göre; 'served in a wine glass with no ice'; limon). Ölçü yok. Kapanış cta_yilbasi + book_badges("yilbasi");
ses r37 (tek parça, atempo 1.08)."""
import sys, os, json
from reelfx import *
from reel_cta import cta_yilbasi, book_badges
from reel_glass import jug
from reel_bar import bubbly, xmark, check
from reel_party import bucket, wglass, WHITE

OUT = sys.argv[1] if len(sys.argv) > 1 else "reel_spritzer.mp4"
ONLY = [float(a) for a in sys.argv[2:]]
FR = "reel37_frames"
BG = (22, 40, 38); ACC = (246, 210, 100); RED = (214, 34, 44)
WINEB = bubbly(glass=(150, 190, 120), label="ŞARAP")
SODAB = bubbly(glass=(180, 214, 230), label="SODA")
WB = WINEB.resize((int(WINEB.width * .6), int(WINEB.height * .6)), Image.LANCZOS)
SB = SODAB.resize((int(SODAB.width * .6), int(SODAB.height * .6)), Image.LANCZOS)

rs = random.Random(37)
BUB = [(rs.uniform(0, RW), rs.uniform(0, RH), rs.uniform(6, 16), rs.uniform(100, 220), rs.uniform(0, 6.28)) for _ in range(46)]


def background(t):
    img = Image.new("RGBA", (RW, RH), BG + (255,))
    lay = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    off = (t * 60) % 360
    for k in range(-2, 8):  # kırmızı-beyaz-kırmızı şerit motifi, kayarak
        y = k * 360 + off; c = (200, 40, 50, 34) if k % 2 == 0 else (240, 240, 240, 22)
        d.polygon([(0, y), (RW, y - 200), (RW, y - 80), (0, y + 120)], fill=c)
    for (x, y, r, sp, a) in BUB:  # yükselen soda kabarcıkları
        yy = (y - t * sp) % (RH + 60) - 30; xx = x + 22 * math.sin(t * 1.6 + a)
        d.ellipse((xx - r, yy - r, xx + r, yy + r), outline=(220, 240, 230, 140), width=3)
    img.alpha_composite(lay)
    return img


SC = [(0, 6.67), (6.67, 9.06), (9.06, 12.01), (12.01, 16.57), (16.57, 25.81), (25.81, 34.58)]
CT = 5
if os.environ.get("REEL_SC"):
    SC = [tuple(x) for x in json.load(open(os.environ["REEL_SC"]))]
TOTAL = SC[-1][1]; N = int(TOTAL * FPS)
PX = RW / 2; GX, GY = PX - 60, 1230


def steps(img, lt, l1, l2, s=1, big=150):
    slide(img, 180, l1, B(116), CREAM, lt, 0, s)
    slide(img, 310, l2, B(big), ACC, lt, .2, -s)


def frame(fi):
    t = fi / FPS
    sc, lt = scene_of(SC, t)
    img = background(t)
    bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        b = min(1, .4 + .6 * ease((t - 1.0) / 1.5))
        paste_c(img, wglass(.6, t, 1.3, bubbles=b, lemon=t > 2.6).rotate(2 * math.sin(t * 2.5), expand=True, resample=Image.BICUBIC), PX + 170, 1210 + bob)
        bottle_pour(img, SB, (PX + 210, 740), t, t_in=.6, t_tilt=1.0, t_back=2.3, t_out=2.6, stream=((PX + 170, 960), (220, 240, 250)))
        d = ImageDraw.Draw(img)
        f = fit("AVUSTURYALILAR", B(190)); d.text((RW / 2 - d.textlength("AVUSTURYALILAR", font=f) / 2, 140), "AVUSTURYALILAR", font=f, fill=CREAM)
        hook_box(img, 370, "ŞARABA SODA KATAR!", t, size=128)
        slide(img, 610, "ADI: SPRITZER.", B(130), ACC, t, .4, 1)
        book_badges(img, t, SC, "yilbasi")
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. BEYAZ ŞARABI VE SODAYI", "BUZ GİBİ SOĞUT.", -1, 170)
        paste_c(img, bucket(t, 1.25, bottles=(WINEB, SODAB), sink=ease((lt - .2) / 1.2), n_ice=9), PX, 1160 + bob * .4)
    elif sc == 2:
        steps(img, lt, "2. ŞARAP SÜRAHİYE,", "SODA AYRI.", 1, 200)
        u = ease((lt - .4) / 1.6)
        paste_c(img, jug(.15 + .6 * u, WHITE, 0, t, 1.5, frost=.6), PX - 120, 1220 + bob * .4)
        paste_c(img, SB.rotate(4 * math.sin(t * 3), expand=True, resample=Image.BICUBIC), PX + 330, 1250 - bob)
        bottle_pour(img, WB, (PX - 90, 820), lt, t_in=0, t_tilt=.3, t_back=1.9, t_out=2.2, stream=((PX - 120, 1000), WHITE))
        pop(img, 1760, "SODA SON ANA KADAR KAPALI", B(76), INK, lt, 1.4, box=CREAM)
    elif sc == 3:
        steps(img, lt, "3. ÖNCE ŞARAP,", "SODA EN SON.", -1, 200)
        lv = .45 * ease((lt - .3) / 1.2) + .3 * ease((lt - 2.2) / 1.2)
        g = wglass(lv, t, 1.35, bubbles=ease((lt - 2.2) / 1.0), lemon=lt > 3.6)
        paste_c(img, g, GX, GY + bob * .4)
        bottle_pour(img, WB, (GX + 40, 740), lt, t_in=0, t_tilt=.3, t_back=1.4, t_out=1.7, stream=((GX + 10, 1060), WHITE))
        bottle_pour(img, SB, (GX + 40, 740), lt, t_in=1.8, t_tilt=2.1, t_back=3.3, t_out=3.6, stream=((GX + 10, 1060), (220, 240, 250)))
        pop(img, 1720, "ÜSTÜNE BİR DİLİM LİMON", B(80), INK, lt, 3.6, box=CREAM)
    elif sc == 4:
        slide(img, 170, "NEDEN?", B(160), CREAM, lt, 0, -1)
        pop(img, 390, "GAZI KAÇMASIN!", B(120), ACC, lt, .35, rot=-2, pulse=.02)
        paste_c(img, jug(.7, WHITE, 0, t, .9), PX - 230, 860 + bob)
        d = ImageDraw.Draw(img); rr = random.Random(int(t * 10))
        for k in range(10):  # sürahiden kaçan kabarcıklar
            x = PX - 260 + rr.uniform(-70, 70); y = 700 - ((lt * 120 + k * 40) % 300); r = rr.uniform(5, 11)
            d.ellipse((x - r, y - r, x + r, y + r), outline=(230, 245, 240), width=3)
        paste_c(img, wglass(.7, t, .85, bubbles=1.0, lemon=True), PX + 230, 860 - bob)
        d = ImageDraw.Draw(img)
        if lt > .8: xmark(d, PX - 230, 860, 120 * ease((lt - .8) / .25))
        if lt > 1.1: check(d, PX + 230, 860, 110)
        if lt > 1.5:
            pn = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); ImageDraw.Draw(pn).rounded_rectangle((30, 1220, RW - 30, 1660), 30, fill=BG + (int(240 * ease((lt - 1.5) / .3)),)); img.alpha_composite(pn)
        fade_lines(img, 1255, ["Soda erken girerse sürahide gazı kaçar.", "Rivayete göre bu içki 19. yüzyılda",
                               "Avusturya'da, şarabı köpüklü", "yapmak için doğdu."], lt, 1.6, step=1.6, size=56)
    else:
        cta_yilbasi(img, lt)
        g = wglass(.6, t, .34, bubbles=1.0, lemon=True)
        for i in range(3):
            x = (lt * 200 + i * 420) % (RW + 300) - 150
            paste_c(img, g.rotate(10 * math.sin(t * 3 + i), expand=True, resample=Image.BICUBIC), x, 1820 + 14 * math.sin(t * 4 + i))
        return punch(img, lt)
    book_badges(img, t, SC, "yilbasi")
    return punch(img, lt)


if render(frame, N, FR, OUT, None, ONLY):
    A = Audio(TOTAL)
    A.put("pop", .4, .3, .5); A.put("kopuk_dokme", 1.1, 1.2, .5); A.put("kadeh", 2.7, .4, .4)
    for a, _ in SC[1:]: A.put("vuus", a, .4, .5)
    for a, _ in SC[1:5]: A.put("pop", a + .25, .25, .4)
    for k in range(4): A.put("buz", SC[1][0] + .2 + k * .2, .2, .4)
    A.put("dokme", SC[2][0] + .5, 1.4, .6)
    A.put("dokme", SC[3][0] + .5, 1.0, .5); A.put("kopuk_dokme", SC[3][0] + 2.3, 1.0, .5)
    A.put("fokur", SC[4][0] + .5, .8, .35)
    A.put("pop", SC[4][0] + .35, .3, .6); A.put("kadeh", SC[4][0] + 1.0, .4, .4)
    for i in range(4): A.put("pop", SC[4][0] + 1.6 + 1.6 * i, .2, .3)
    A.put("serefe", SC[CT][0] + .3, .8, .5); A.put("pop", SC[CT][0] + 1.4, .3, .55)
    A.finish(f"{FR}/audio.wav", "muzik_yilbasi")
    encode(FR, f"{FR}/audio.wav", OUT)
    print("ok", OUT, N, "frames", round(TOTAL, 1), "s; durağan kare:", stillness(FR))
