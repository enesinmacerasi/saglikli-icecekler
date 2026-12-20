"""Reels 36 (KİTAP, 16 Aralık 18:30, e-kitaplar + %20, yapay zeka/barmen notu): 'BİRAYI ŞİŞEDEN İÇME! GAZI MİDENDE AÇILIR.'
Barmen notu: bardağı önce hafif eğik tut, sonra dikleştir ve ortasından dök; üstte köpük kalsın. Neden: köpük olmazsa CO2 birada
çözünmüş kalır ve midede açılır; dökerken gaz bardakta çıkar. Kaynak: thedailymeal.com/drink/beer-bloated-pouring ('return the glass to
its upright position and allow the top to foam'; 'the foam explodes into a barrage of bubbles in your stomach'); theconversation.com
why-more-foam-makes-for-the-best-beer-drinking-experience-and-always-has-206234 ('if there's no foam the CO2 stays dissolved in the beer';
upright pour 'dissipates the trapped CO2'). Ölçü yok. Kapanış cta_kitaplar(ai=True) + book_badges("kitaplar"); ses r36 (tek parça)."""
import sys, os, json
from reelfx import *
from reel_cta import cta_kitaplar, book_badges
from reel_bar import bubbly, xmark, check
from reel_party import pint, BEER

OUT = sys.argv[1] if len(sys.argv) > 1 else "reel_bira.mp4"
ONLY = [float(a) for a in sys.argv[2:]]
FR = "reel36_frames"
BG = (40, 24, 10); ACC = (250, 196, 80); RED = (214, 34, 44)
BEERB = bubbly(glass=(120, 70, 24), label="BİRA")
BB = BEERB.resize((int(BEERB.width * .6), int(BEERB.height * .6)), Image.LANCZOS)

rs = random.Random(36)
BUB = [(rs.uniform(0, RW), rs.uniform(0, RH), rs.uniform(10, 30), rs.uniform(90, 200), rs.uniform(0, 6.28)) for _ in range(40)]


def background(t):
    img = Image.new("RGBA", (RW, RH), BG + (255,))
    lay = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for (x, y, r, sp, a) in BUB:  # yükselen bira kabarcıkları
        yy = (y - t * sp) % (RH + 80) - 40; xx = x + 26 * math.sin(t * 1.5 + a)
        d.ellipse((xx - r, yy - r, xx + r, yy + r), outline=(230, 160, 60, 150), width=4)
    img.alpha_composite(lay)
    return img


SC = [(0, 4.05), (4.05, 6.33), (6.33, 12.29), (12.29, 15.63), (15.63, 24.77), (24.77, 33.82)]
CT = 5
if os.environ.get("REEL_SC"):
    SC = [tuple(x) for x in json.load(open(os.environ["REEL_SC"]))]
TOTAL = SC[-1][1]; N = int(TOTAL * FPS)
PX = RW / 2; GX, GY = PX - 60, 1250
RIM = (GX + 40, 840)


def steps(img, lt, l1, l2, s=1, big=150):
    slide(img, 180, l1, B(116), CREAM, lt, 0, s)
    slide(img, 310, l2, B(big), ACC, lt, .2, -s)


def frame(fi):
    t = fi / FPS
    sc, lt = scene_of(SC, t)
    img = background(t)
    bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        b = BEERB.rotate(-35 + 6 * math.sin(t * 4), expand=True, resample=Image.BICUBIC)
        paste_c(img, b, PX + 120, 1150 + bob)
        d = ImageDraw.Draw(img); rr = random.Random(int(t * 15))
        for _ in range(16):  # şişeden fışkıran kabarcıklar
            x = PX - 60 + rr.uniform(-60, 60); y = 800 - rr.uniform(0, 160); r = rr.uniform(6, 14)
            d.ellipse((x - r, y - r, x + r, y + r), outline=(255, 230, 170), width=3)
        f = fit("BİRAYI", B(220)); d.text((RW / 2 - d.textlength("BİRAYI", font=f) / 2, 130), "BİRAYI", font=f, fill=CREAM)
        hook_box(img, 380, "ŞİŞEDEN İÇME!", t, size=150)
        slide(img, 620, "GAZI MİDENDE AÇILIR.", B(120), ACC, t, .4, 1)
        if t > 1.8: xmark(ImageDraw.Draw(img), PX + 120, 1150, 200 * ease((t - 1.8) / .25))
        book_badges(img, t, SC, "kitaplar")
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. SOĞUK BİRAYI", "BARDAĞA DÖK.", -1, 190)
        u = ease((lt - .4) / 1.6)
        paste_c(img, pint(.35 * u, .1 * u, t, 1.15), GX, GY + bob * .4)
        bottle_pour(img, BB, RIM, lt, t_in=0, t_tilt=.3, t_back=2.0, t_out=2.2, stream=((GX + 10, GY - 80), BEER))
    elif sc == 2:
        steps(img, lt, "2. BARMEN NOTU:", "ÖNCE EĞİK, SONRA DİK.", 1, 150)
        up = ease((lt - 2.4) / .9)
        ang = 28 * (1 - up)
        lv = .35 + .45 * ease((lt - .3) / 4.5)
        g = pint(lv, .9 * ease((lt - 3.0) / 1.5), t, 1.15).rotate(ang, expand=True, resample=Image.BICUBIC)
        paste_c(img, g, GX, GY + bob * .4)
        bottle_pour(img, BB, (RIM[0] - 40 * (1 - up), RIM[1]), lt, t_in=0, t_tilt=.3, t_back=5.2, t_out=5.6,
                    stream=((GX + 10 - 60 * (1 - up), GY - 110), BEER))
        pop(img, 1770, "ÖNCE EĞİK" if lt < 2.4 else "SONRA DİK, ORTASINDAN DÖK", B(80), INK, lt, .6, box=CREAM)
    elif sc == 3:
        steps(img, lt, "3. ÜSTTE KÖPÜK", "KALSIN.", -1, 220)
        g = pint(.8, .9 + .1 * math.sin(t * 3), t, 1.35)
        paste_c(img, g.rotate(3 * math.sin(t * 2.5), expand=True, resample=Image.BICUBIC), GX + 60, GY + bob * .5)
        d = ImageDraw.Draw(img)
        for k in range(3):  # köpükten yükselen kıvrımlar
            x = GX - 20 + 80 * k
            pts = [(x + 18 * math.sin(t * 5 + j * .6 + k), 700 - j * 20 - (lt * 80 % 60)) for j in range(8)]
            d.line(pts, fill=(255, 240, 210, 170), width=6, joint="curve")
        pop(img, 1720, "KÖPÜKTEN KORKMA", B(84), INK, lt, .7, box=CREAM)
    elif sc == 4:
        slide(img, 170, "NEDEN?", B(160), CREAM, lt, 0, -1)
        pop(img, 390, "GAZ BARDAKTA ÇIKSIN!", B(110), ACC, lt, .35, rot=-2, pulse=.02)
        paste_c(img, BB.rotate(4 * math.sin(t * 3), expand=True, resample=Image.BICUBIC), PX - 230, 860 + bob)
        paste_c(img, pint(.75, .9, t, .85), PX + 230, 860 - bob)
        d = ImageDraw.Draw(img)
        if lt > .8: xmark(d, PX - 230, 860, 120 * ease((lt - .8) / .25))
        if lt > 1.1: check(d, PX + 230, 860, 110)
        if lt > 1.5:
            pn = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); ImageDraw.Draw(pn).rounded_rectangle((30, 1220, RW - 30, 1660), 30, fill=BG + (int(240 * ease((lt - 1.5) / .3)),)); img.alpha_composite(pn)
        fade_lines(img, 1255, ["Köpük olmazsa gaz biranın içinde", "kalır ve midende açılır. Bardağa", "dökünce gaz bardakta çıkar,",
                               "bira daha yumuşak içilir."], lt, 1.6, step=1.5, size=56)
    else:
        cta_kitaplar(img, lt, ai=True)
        g = pint(.8, .9, t, .36)
        for i in range(3):
            x = (lt * 200 + i * 420) % (RW + 300) - 150
            paste_c(img, g.rotate(10 * math.sin(t * 3 + i), expand=True, resample=Image.BICUBIC), x, 1820 + 14 * math.sin(t * 4 + i))
        return punch(img, lt)
    book_badges(img, t, SC, "kitaplar")
    return punch(img, lt)


if render(frame, N, FR, OUT, None, ONLY):
    A = Audio(TOTAL)
    A.put("kapak", .1, .4, .6); A.put("fokur", .5, 1.0, .5); A.put("pop", 1.8, .3, .5)
    for a, _ in SC[1:]: A.put("vuus", a, .4, .5)
    for a, _ in SC[1:5]: A.put("pop", a + .25, .25, .4)
    A.put("kopuk_dokme", SC[1][0] + .5, 1.6, .6)
    A.put("kopuk_dokme", SC[2][0] + .5, 2.0, .5); A.put("dokme", SC[2][0] + 2.6, 2.0, .5)
    A.put("fokur", SC[3][0] + .3, 1.0, .35)
    A.put("pop", SC[4][0] + .35, .3, .6); A.put("kadeh", SC[4][0] + 1.0, .4, .4)
    for i in range(4): A.put("pop", SC[4][0] + 1.6 + 1.5 * i, .2, .3)
    A.put("pop", SC[CT][0] + .3, .3, .5); A.put("pop", SC[CT][0] + 1.4, .3, .55)
    A.finish(f"{FR}/audio.wav", "muzik")
    encode(FR, f"{FR}/audio.wav", OUT)
    print("ok", OUT, N, "frames", round(TOTAL, 1), "s; durağan kare:", stillness(FR))
