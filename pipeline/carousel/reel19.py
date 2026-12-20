"""Reels 19 (EK, 11 Aralık 20:00; Enes'in isteği): Cin tonik – 'CİN TONİKTE AZ BUZ DAHA ÇOK SULANDIRIR!' (VS #30 karuselinin Reels hâli).
Bilgi: bardak ağzına kadar buz -> içki çabuk soğur, buz yavaş erir; az buz ılık içkide hızla erir, sulandırır
(beefeatergin.com 'the gin guide to ice'; thedailymeal.com 'why never less ice'). Ölçü yok.
Kapanış (Enes, 11 Aralık): e-kitaplar + LANSMANA ÖZEL %20 İNDİRİM (KK5_komur_05 afişi, cta_kitaplar). Ses r19 (tek parça)."""
import sys, os, json
from reelfx import *
from bold import art_bottle, art_wheel
from reel_glass import glass, ice, spoon_layer

OUT = sys.argv[1] if len(sys.argv) > 1 else "reel_cin_tonik.mp4"
ONLY = [float(a) for a in sys.argv[2:]]
FR = "reel19_frames"
BG = (18, 40, 44); ACC = (190, 230, 120); RED = (214, 34, 44); GREEN = (150, 196, 70)
GT = (226, 238, 222); GT_W = (206, 222, 214)
GIN = down(art_bottle((236, 242, 240), glass=(190, 220, 214), label="CİN", cap=(40, 90, 80), h=420))
TON = down(art_bottle((230, 240, 226), glass=(170, 210, 160), label="TONİK", cap=(214, 180, 60), h=400, round_=True))
LW = down(art_wheel((200, 200, 40), (236, 230, 110), (248, 246, 180), r=90, seg=10, seed=4))
LBIG = down(art_wheel((200, 200, 40), (236, 230, 110), (248, 246, 180), r=520, seg=12, seed=6))

_pst = Image.open("/home/claude/kk-gorseller/kalabaliga-kokteyl/kisa/KK5_komur_05.jpg").convert("RGBA")
_pst = _pst.crop((0, 170, 1080, 1350)).resize((980, int(1180 * 980 / 1080)), Image.LANCZOS)

rs = random.Random(5)
BUB = [(rs.uniform(0, RW), rs.uniform(0, RH), rs.uniform(4, 11), rs.randint(50, 140), rs.uniform(60, 160)) for _ in range(90)]


def background(t):
    img = Image.new("RGBA", (RW, RH), BG + (255,))
    ob = LBIG.rotate(t * 8, resample=Image.BICUBIC)
    img.alpha_composite(ob, (int(RW - ob.width * .38), int(1780 - ob.height / 2)))
    d = ImageDraw.Draw(img)
    for (x, y, r, a, sp) in BUB:
        yy = (y - t * sp) % RH; xx = x + 18 * math.sin(t * 1.5 + y)
        d.ellipse((xx - r, yy - r, xx + r, yy + r), outline=(220, 240, 220, a), width=3)
    return img


def cta_kitaplar(img, lt):
    """e-kitaplar kapanışı: üstte LANSMANA ÖZEL %20 İNDİRİM etiketi (nabız), altında iki kitap afişi kayarak gelir, kıpırdar"""
    k = ease(lt / .45)
    y0 = int(330 + (1 - k) * 200 + 8 * math.sin(lt * 4))
    p = _pst.copy(); p.putalpha(int(255 * k))
    p = p.rotate(1.2 * math.sin(lt * 3), expand=True, resample=Image.BICUBIC)
    paste_c(img, p, RW / 2, y0 + p.height / 2)
    if lt > .3:
        d = ImageDraw.Draw(img)
        t1 = "LANSMANA ÖZEL %20 İNDİRİM"
        f = B(int(96 * (1 + .05 * math.sin(2 * math.pi * 1.6 * lt)))); w = d.textlength(t1, font=f)
        d.rounded_rectangle((RW / 2 - w / 2 - 30, 160, RW / 2 + w / 2 + 30, 160 + f.size * 1.1), 26, fill=GREEN)
        d.text((RW / 2 - w / 2, 166), t1, font=f, fill=INK)
    if lt > 1.2:
        pop(img, 1700, "LİNKİ PROFİLİN AÇIKLAMA KISMINDA", B(64), INK, lt, 1.2, box=CREAM)


SC = [(0, 3.04), (3.04, 5.61), (5.61, 7.01), (7.01, 8.51), (8.51, 11.53), (11.53, 20.08), (20.08, 25.55), (25.55, 32.96)]
CT = 7
if os.environ.get("REEL_SC"):
    SC = [tuple(x) for x in json.load(open(os.environ["REEL_SC"]))]
TOTAL = SC[-1][1]; N = int(TOTAL * FPS)
PX = RW / 2; GX, GY = PX - 30, 1130
RIM = (GX + 30, 760)


def steps(img, lt, l1, l2, s=1, big=150):
    slide(img, 180, l1, B(120), CREAM, lt, 0, s)
    slide(img, 310, l2, B(big), ACC, lt, .2, -s)


def frame(fi):
    t = fi / FPS
    img = background(t)
    sc, lt = scene_of(SC, t)
    bob = 8 * math.sin(t * 3.2)
    if sc == 0:  # solda az buz (sulanmış), sağda ağzına kadar buz
        paste_c(img, glass(.8, GT_W, 2, t, scale=.95, tall=True).rotate(3 * math.sin(t * 3), expand=True), PX - 230, 1330 + bob)
        paste_c(img, glass(.88, GT, 6, t, wedge=LW, scale=.95, bubbles=True, tall=True).rotate(-3 * math.sin(t * 3), expand=True), PX + 230, 1330 - bob)
        d = ImageDraw.Draw(img)
        if t > .5:
            kx = ease((t - .5) / .25); cx, cy, r = PX - 230, 1330, 200 * kx
            d.line((cx - r, cy - r, cx + r, cy + r), fill=RED, width=28); d.line((cx - r, cy + r, cx + r, cy - r), fill=RED, width=28)
        f = fit("CİN TONİKTE AZ BUZ", B(160)); d.text((RW / 2 - d.textlength("CİN TONİKTE AZ BUZ", font=f) / 2, 150), "CİN TONİKTE AZ BUZ", font=f, fill=CREAM)
        slide(img, 330, "DAHA ÇOK", B(140), ACC, t, .15, 1)
        hook_box(img, 500, "SULANDIRIR!", t, size=190)
        return img
    if sc == 1:
        steps(img, lt, "1. BARDAĞI AĞZINA KADAR", "BUZLA DOLDUR.", -1, 160)
        n = min(6, int(lt / .28))
        paste_c(img, glass(0, n_ice=n, t=t, tall=True, scale=1.25), GX, GY + bob * .5)
        d = ImageDraw.Draw(img)
        if n < 6:
            y = 560 + 420 * ((lt % .28) / .28) ** 2
            ice(d, GX + 60 * math.sin(n * 2), y, 46, lt * 6)
        pop(img, 1640, "AZ DEĞİL, AĞZINA KADAR", B(70), INK, lt, 1.2, box=CREAM)
    elif sc == 2:
        steps(img, lt, "2. ÖNCE", "CİN,", 1, 170)
        paste_c(img, glass(.25 * ease((lt - .4) / .8), GT, 6, t=t, tall=True, scale=1.25), GX, GY + bob * .5)
        bottle_pour(img, GIN, RIM, lt, t_in=.0, t_tilt=.25, t_back=1.0, t_out=1.2, stream=((GX + 10, GY - 160), (236, 242, 240)))
    elif sc == 3:
        steps(img, lt, "3. ÜSTÜNE", "SOĞUK TONİK.", -1, 170)
        paste_c(img, glass(.25 + .6 * ease((lt - .4) / 1.0), GT, 6, t=t, tall=True, scale=1.25, bubbles=True), GX, GY + bob * .5)
        bottle_pour(img, TON, RIM, lt, t_in=.0, t_tilt=.25, t_back=1.1, t_out=1.3, stream=((GX + 10, GY - 160), (230, 240, 226)))
    elif sc == 4:
        steps(img, lt, "4. LİMON DİLİMİ,", "BİR KEZ KARIŞTIR.", 1, 160)
        paste_c(img, glass(.85, GT, 6, t=t, tall=True, scale=1.25, bubbles=True, wedge=LW if lt > .6 else None), GX, GY + bob * .5)
        if lt < .6:
            paste_c(img, LW.resize((150, 150)), GX + 120, 500 + 400 * ease(lt / .6))
        else:
            a = (lt - .6) * 6
            paste_c(img, spoon_layer(10 * math.sin(a)), GX + 30 * math.cos(a), GY - 260, shadow=False)
        pop(img, 1640, "SERT KARIŞTIRMA, GAZ KAÇAR", B(66), INK, lt, 1.0, box=CREAM)
    elif sc == 5:
        slide(img, 170, "NEDEN?", B(160), CREAM, lt, 0, -1)
        pop(img, 400, "AZ BUZ ÇABUK ERİR!", B(130), ACC, lt, .35, rot=-2, pulse=.02)
        paste_c(img, glass(.8, GT_W, 2, t, scale=.75, tall=True), PX - 220, 880 + bob)
        paste_c(img, glass(.88, GT, 6, t, wedge=LW, scale=.75, bubbles=True, tall=True), PX + 220, 880 - bob)
        if lt > 1.1:
            pn = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); ImageDraw.Draw(pn).rounded_rectangle((30, 1220, RW - 30, 1600), 30, fill=BG + (int(240 * ease((lt - 1.1) / .3)),)); img.alpha_composite(pn)
        fade_lines(img, 1255, ["Az buz, içkinin içinde hızla erir;", "suyu bardağa karışır. Bardak buzla", "doluyken içki çabuk soğur, buz yavaş", "erir; cin tonik sonuna kadar diri kalır."], lt, 1.3, step=1.3, size=48)
    elif sc == 6:
        slide(img, 160, "KİTAPTAKİ BAR NOTLARINDAN", B(110), CREAM, lt, 0, 1)
        slide(img, 280, "SADECE BİRİ.", B(130), ACC, lt, .2, -1)
        paste_c(img, glass(.88, GT, 6, t, wedge=LW, scale=1.2, bubbles=True, tall=True).rotate(3 * math.sin(t * 3), expand=True, resample=Image.BICUBIC), PX, 1050 + bob)
        pop(img, 1600, "ÖLÇÜLER 100 KLASİK KOKTEYL'DE", B(72), INK, lt, .8, box=ACC)
    else:
        cta_kitaplar(img, lt)
    return punch(img, lt)


if render(frame, N, FR, OUT, None, ONLY):
    A = Audio(TOTAL)
    A.put("kadeh", .1, .4, .4); A.put("pop", .35, .3, .5); A.put("pop", .9, .3, .5)
    for a, _ in SC[1:]: A.put("vuus", a, .4, .5)
    for a, _ in SC[1:7]: A.put("pop", a + .25, .25, .4)
    for k in range(6): A.put("buz", SC[1][0] + .1 + k * .28, .25, .5)
    A.put("dokme", SC[2][0] + .4, .6, .7); A.put("kopuk_dokme", SC[3][0] + .4, .8, .7)
    A.put("pop", SC[5][0] + .35, .3, .6)
    for i in range(4): A.put("pop", SC[5][0] + 1.3 + 1.3 * i, .2, .3)
    A.put("pop", SC[6][0] + .8, .3, .5)
    A.put("pop", SC[CT][0] + .3, .3, .5); A.put("pop", SC[CT][0] + 1.2, .3, .55)
    A.finish(f"{FR}/audio.wav", "muzik")
    encode(FR, f"{FR}/audio.wav", OUT)
    print("ok", OUT, N, "frames", round(TOTAL, 1), "s; durağan kare:", stillness(FR))
