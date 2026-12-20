"""Reels 13 (TARİF): Americano – 'JAMES BOND'UN İLK İÇKİSİ MARTINI DEĞİLDİ!' Sürekli hareketli (reelfx). 1080x1920, 30 fps.
Bilgi: Ian Fleming'in ilk Bond romanı Casino Royale'de (1953) Bond'un ilk sipariş ettiği içki Americano (Wikipedia 'Americano (cocktail)';
jamesbonddossier.com). Milano'da Gaspare Campari'nin barında 1860'larda; atası Milano-Torino; adı rivayete göre Amerikalı turistlerden.
Tarif IBA: 30 Campari, 30 tatlı kırmızı vermut, bir miktar soda; buzlu kısa bardak, yarım portakal dilimi."""
import sys
from reelfx import *
from bold import art_bottle, art_wheel
from reel_cta import cta_tarif

OUT = sys.argv[1] if len(sys.argv) > 1 else "reel_americano.mp4"
ONLY = [float(a) for a in sys.argv[2:]]
FR = "reel13_frames"
BG = (22, 34, 52); ACC = (255, 150, 70); RED = (214, 34, 44)
AMR = (204, 46, 40); AMR_L = (236, 96, 70); CAMP = (196, 18, 40); VERM = (110, 24, 30)
OR_R, OR, OR_L = (220, 110, 20), (250, 160, 40), (255, 205, 110)

CAMPARI = down(art_bottle(CAMP, glass=(230, 120, 130), label="CAMPARI", cap=(40, 40, 40), h=560))
VERMUT = down(art_bottle(VERM, glass=(170, 90, 90), label="VERMUT", cap=(200, 170, 60), h=540, round_=True))
SODA = down(art_bottle((226, 238, 244), glass=(200, 226, 236), label="SODA", cap=(40, 120, 200), h=500))
ORW = down(art_wheel(OR_R, OR, OR_L, r=80, seg=10, seed=4))
ORBIG = down(art_wheel(OR_R, OR, OR_L, r=520, seg=12, seed=6))


def ice(d, cx, cy, r, a, alpha=255):
    pts = [(cx + r * math.cos(a + i * math.pi / 2), cy + r * math.sin(a + i * math.pi / 2)) for i in range(4)]
    d.polygon(pts, fill=(226, 240, 248, alpha)); d.line(pts + [pts[0]], fill=(255, 255, 255, alpha), width=5)


def rglass(level=0.0, col=AMR, n_ice=0, t=0.0, orange=False, bubbles=False, scale=1.6):
    """kısa (old fashioned) bardak: seviye 0..1, buz, portakal dilimi"""
    L = Image.new("RGBA", (420, 440), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    x0, x1, top, bot = 50, 370, 90, 410
    d.polygon([(x0, top), (x0 + 22, bot), (x1 - 22, bot), (x1, top)], fill=(236, 244, 246, 60))
    if level > .01:
        lt = bot - 30 - (bot - top - 50) * level
        w = 3 * math.sin(t * 7)
        d.polygon([(x0 + 10, lt + w), (x0 + 28, bot - 28), (x1 - 28, bot - 28), (x1 - 10, lt - w)], fill=col)
        d.line([(x0 + 14, lt + w), (x1 - 14, lt - w)], fill=AMR_L if col == AMR else tuple(min(255, c + 40) for c in col), width=8)
        if bubbles:
            rr = random.Random(int(t * 12))
            for _ in range(10):
                x = rr.uniform(x0 + 40, x1 - 40); y = rr.uniform(lt + 20, bot - 40); r = rr.uniform(3, 7)
                d.ellipse((x - r, y - r, x + r, y + r), outline=(255, 230, 220), width=2)
    rr = random.Random(3)
    spots = [(130, 330), (270, 320), (200, 250), (120, 200), (285, 190), (205, 140)]
    for i in range(n_ice):
        cx, cy = spots[i]
        ice(d, cx, cy + 4 * math.sin(t * 6 + i), 46, rr.uniform(-.5, .5), 215)
    if orange:
        w = ORW.resize((150, 150))
        L.alpha_composite(w.rotate(15 * math.sin(t * 2), resample=Image.BICUBIC), (x1 - 120, top - 70))
    d.line([(x0, top), (x0 + 22, bot), (x1 - 22, bot), (x1, top)], fill=CREAM, width=9)
    d.rectangle((x0 + 24, bot - 22, x1 - 24, bot), fill=(240, 228, 210))
    d.ellipse((x0, top - 18, x1, top + 18), outline=CREAM, width=7)
    d.line((x0 + 40, top + 50, x0 + 55, bot - 70), fill=(255, 255, 255, 150), width=10)
    return L.resize((int(L.width * scale), int(L.height * scale)), Image.LANCZOS)


rs = random.Random(5)
SPARK = [(rs.uniform(0, RW), rs.uniform(0, RH), rs.uniform(3, 8), rs.randint(60, 170), rs.uniform(40, 120)) for _ in range(110)]


def background(t):
    img = Image.new("RGBA", (RW, RH), BG + (255,)); d = ImageDraw.Draw(img)
    ob = ORBIG.rotate(-t * 8, resample=Image.BICUBIC)
    img.alpha_composite(ob, (int(RW - ob.width * .38), int(1760 - ob.height / 2)))
    d = ImageDraw.Draw(img)
    for (x, y, r, a, sp) in SPARK:  # yükselen kabarcıklar
        yy = (y - t * sp) % RH; xx = x + 20 * math.sin(t + y)
        d.ellipse((xx - r, yy - r, xx + r, yy + r), outline=(255, 255, 255, a), width=2)
    return img


SC = [(0, 2.2), (2.2, 3.9), (3.9, 5.7), (5.7, 7.5), (7.5, 9.1), (9.1, 10.7), (10.7, 12.3), (12.3, 15.6), (15.6, 19.0)]
CT = 8
TOTAL = SC[-1][1]; N = int(TOTAL * FPS)
PX = RW / 2; GX, GY = PX - 40, 1200
RIM = (GX + 20, 930)
LV = dict(c=.3, v=.6, s=.9)


def steps(img, lt, l1, l2, s=1, big=150):
    slide(img, 180, l1, B(120), CREAM, lt, 0, s)
    slide(img, 310, l2, B(big), ACC, lt, .2, -s)


def frame(fi):
    t = fi / FPS
    img = background(t)
    sc, lt = scene_of(SC, t)
    bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        g = rglass(LV["s"], AMR, 6, t, orange=True, bubbles=True, scale=1.9 * (1 + .02 * math.sin(t * 4)))
        paste_c(img, g.rotate(2 * math.sin(t * 2.5), expand=True, resample=Image.BICUBIC), PX, 1260 + bob)
        d = ImageDraw.Draw(img)
        f = fit("JAMES BOND'UN", B(170)); d.text((RW / 2 - d.textlength("JAMES BOND'UN", font=f) / 2, 150), "JAMES BOND'UN", font=f, fill=CREAM)
        slide(img, 340, "İLK İÇKİSİ", B(130), ACC, t, .15, 1)
        hook_box(img, 510, "MARTINI DEĞİLDİ!", t, size=170)
        return img
    if sc == 1:
        steps(img, lt, "1. KISA BARDAĞI", "BUZLA DOLDUR.", -1)
        n = min(6, int(lt / .18))
        paste_c(img, rglass(0, n_ice=n, t=t), GX, GY + bob * .5)
        d = ImageDraw.Draw(img)
        if n < 6:
            y = 640 + 480 * ((lt % .18) / .18) ** 2
            ice(d, GX + 60 * math.sin(n * 2), y, 44, lt * 6)
    elif sc == 2:
        steps(img, lt, "2. 2 YEMEK KAŞIĞI", "CAMPARI.", 1, 170)
        paste_c(img, rglass(LV["c"] * ease((lt - .6) / 1.0), CAMP, 6, t=t), GX, GY + bob * .5)
        bottle_pour(img, CAMPARI, RIM, lt, t_in=.0, t_tilt=.3, t_back=1.5, t_out=1.75, stream=((GX + 10, GY - 120), CAMP))
        pop(img, 1600, "ACI, KIRMIZI İTALYAN LİKÖRÜ", B(64), INK, lt, .7, box=CREAM)
    elif sc == 3:
        steps(img, lt, "3. 2 YEMEK KAŞIĞI", "KIRMIZI VERMUT.", -1)
        paste_c(img, rglass(LV["c"] + (LV["v"] - LV["c"]) * ease((lt - .6) / 1.0), (160, 30, 36), 6, t=t), GX, GY + bob * .5)
        bottle_pour(img, VERMUT, RIM, lt, t_in=.0, t_tilt=.3, t_back=1.5, t_out=1.75, stream=((GX + 10, GY - 120), VERM))
        pop(img, 1600, "TATLI KIRMIZI VERMUT (ROSSO)", B(64), INK, lt, .7, box=CREAM)
    elif sc == 4:
        steps(img, lt, "4. ÜSTÜNÜ", "SODAYLA TAMAMLA.", 1, 150)
        paste_c(img, rglass(LV["v"] + (LV["s"] - LV["v"]) * ease((lt - .6) / 1.0), AMR, 6, t=t, bubbles=True), GX, GY + bob * .5)
        bottle_pour(img, SODA, RIM, lt, t_in=.0, t_tilt=.3, t_back=1.4, t_out=1.6, stream=((GX + 10, GY - 120), (220, 236, 244)))
        pop(img, 1600, "SADE SODA", B(70), INK, lt, .7, box=CREAM)
    elif sc == 5:
        steps(img, lt, "5. KAŞIKLA", "2-3 TUR KARIŞTIR.", -1, 150)
        paste_c(img, rglass(LV["s"], AMR, 6, t=t * 2, bubbles=True), GX, GY + bob * .5)
        d = ImageDraw.Draw(img)
        a = lt * 9; sx = GX + 90 * math.cos(a); sy = GY - 60 + 20 * math.sin(a)
        d.line((sx, sy - 420, sx - 10, sy + 60), fill=(200, 200, 205), width=14)
        d.ellipse((sx - 26, sy + 40, sx + 10, sy + 90), fill=(200, 200, 205))
        pop(img, 1600, "SERT KARIŞTIRMA, GAZI KAÇAR", B(64), INK, lt, .6, box=CREAM)
    elif sc == 6:
        steps(img, lt, "6. YARIM PORTAKAL", "DİLİMİYLE SÜSLE.", 1, 150)
        paste_c(img, rglass(LV["s"], AMR, 6, t=t, orange=lt > .7, bubbles=True), GX, GY + bob * .5)
        if lt <= .7:
            k = ease(lt / .7)
            w = ORW.resize((150, 150)).rotate(lt * 400, resample=Image.BICUBIC)
            paste_c(img, w, GX + 200 + (1 - k) * 700, 700 + 200 * k)
        pop(img, 1600, "İSTERSEN LİMON KABUĞU DA", B(64), INK, lt, .7, box=CREAM)
    elif sc == 7:
        slide(img, 170, "BOND NE İÇTİ?", B(130), CREAM, lt, 0, -1)
        pop(img, 400, "İLK ROMANDA AMERICANO!", B(130), ACC, lt, .35, rot=-2, pulse=.02)
        g = rglass(LV["s"], AMR, 6, t, orange=True, bubbles=True, scale=1.2).rotate(4 * math.sin(t * 2), expand=True, resample=Image.BICUBIC)
        paste_c(img, g, PX, 860 + bob)
        pop(img, 1240, "MARTINI SONRA GELDİ", B(76), INK, lt, .9, box=ACC)
        if lt > 1.3:
            pn = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); ImageDraw.Draw(pn).rounded_rectangle((30, 1345, RW - 30, 1600), 30, fill=BG + (int(235 * ease((lt - 1.3) / .3)),)); img.alpha_composite(pn)
        fade_lines(img, 1365, ["Ian Fleming'in ilk Bond romanı Casino Royale'de", "(1953) Bond'un ilk sipariş ettiği içki Americano.", "Adı da rivayete göre Amerikalı turistlerden gelir."], lt, 1.4)
    else:
        cta_tarif(img, lt)
        g = rglass(LV["s"], AMR, 4, t, orange=True, scale=.5)
        for i in range(3):
            x = (lt * 220 + i * 420) % (RW + 300) - 150
            paste_c(img, g.rotate(10 * math.sin(t * 3 + i), expand=True, resample=Image.BICUBIC), x, 1790 + 14 * math.sin(t * 4 + i))
    return punch(img, lt)


if render(frame, N, FR, OUT, None, ONLY):
    A = Audio(TOTAL)
    A.put("kadeh", .1, .4, .4); A.put("pop", .35, .3, .5); A.put("pop", .9, .3, .5)
    for a, _ in SC[1:]: A.put("vuus", a, .4, .5)
    for a, _ in SC[1:7]: A.put("pop", a + .25, .25, .4)
    for k in range(6): A.put("buz", SC[1][0] + .15 + k * .18, .25, .5)
    for s_ in (2, 3, 4):
        A.put("dokme", SC[s_][0] + .5, 1.0, .7); A.put("pop", SC[s_][0] + .7, .25, .4)
    A.put("buz", SC[5][0] + .2, .4, .4); A.put("buz", SC[5][0] + .8, .4, .4)
    A.put("pop", SC[6][0] + .7, .3, .5)
    A.put("pop", SC[7][0] + .35, .3, .6); A.put("pop", SC[7][0] + .9, .3, .5)
    for i in range(3): A.put("pop", SC[7][0] + 1.4 + .5 * i, .2, .3)
    A.put("pop", SC[CT][0] + 1.6, .3, .55)
    A.finish(f"{FR}/audio.wav", "muzik_kis")
    encode(FR, f"{FR}/audio.wav", OUT)
    print("ok", OUT, N, "frames", round(TOTAL, 1), "s; durağan kare:", stillness(FR))
