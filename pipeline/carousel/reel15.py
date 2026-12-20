"""Reels 15 (TARİF, 10 Aralık 15:30): Long Island Iced Tea – 'LONG ISLAND ICED TEA'DE BİR DAMLA BİLE ÇAY YOK!'
Bilgi: içinde çay yok, adı buzlu çaya benzeyen renginden (Wikipedia 'Long Island iced tea'; tastingtable.com).
Rivayete göre 1972'de Long Island'daki Oak Beach Inn'de barmen Robert 'Rosebud' Butt buldu (Wikipedia; Tasting Table '1970'ler').
Tarif IBA: 15'er ml votka, tekila, beyaz rom, cin, Cointreau; 25 ml limon suyu; 30 ml şeker şurubu; üstüne kola; buzlu highball, hafifçe karıştır.
Enes, 10 Aralık: ölçü verilmez, ölçüler e-kitapta (v2)."""
import sys, os, json
from reelfx import *
from bold import art_bottle, art_wheel
from reel_cta import cta_tarif

OUT = sys.argv[1] if len(sys.argv) > 1 else "reel_long_island.mp4"
ONLY = [float(a) for a in sys.argv[2:]]
FR = "reel15_frames"
BG = (26, 30, 46); ACC = (255, 196, 70); RED = (214, 34, 44)
TEA = (168, 86, 34); TEA_L = (214, 134, 60); CLEAR = (226, 232, 222); LEMONY = (236, 224, 150); COLA = (70, 30, 16)
LE_R, LE, LE_L = (220, 180, 20), (250, 220, 70), (255, 240, 160)

BOT = {
    "VOTKA": down(art_bottle((232, 238, 240), glass=(200, 214, 224), label="VOTKA", cap=(180, 30, 40), h=380)),
    "CİN": down(art_bottle((236, 240, 236), glass=(200, 222, 214), label="CİN", cap=(40, 70, 60), h=380)),
    "ROM": down(art_bottle((240, 236, 226), glass=(214, 210, 196), label="ROM", cap=(120, 70, 30), h=380)),
    "TEKİLA": down(art_bottle((240, 232, 200), glass=(220, 210, 170), label="TEKİLA", cap=(60, 120, 60), h=380)),
    "LİKÖR": down(art_bottle((246, 170, 60), glass=(240, 190, 120), label="PORTAKAL", cap=(200, 90, 20), h=380, round_=True)),
    "KOLA": down(art_bottle(COLA, glass=(120, 70, 50), label="KOLA", cap=(200, 30, 30), h=380)),
}
LEW = down(art_wheel(LE_R, LE, LE_L, r=80, seg=10, seed=4))
LEBIG = down(art_wheel(LE_R, LE, LE_L, r=520, seg=12, seed=6))


def ice(d, cx, cy, r, a, alpha=255):
    pts = [(cx + r * math.cos(a + i * math.pi / 2), cy + r * math.sin(a + i * math.pi / 2)) for i in range(4)]
    d.polygon(pts, fill=(226, 240, 248, alpha)); d.line(pts + [pts[0]], fill=(255, 255, 255, alpha), width=5)


def tall(level=0.0, col=TEA, n_ice=0, t=0.0, lemon=False, bubbles=False, straw=False, scale=1.2):
    """uzun (highball) bardak: seviye 0..1, buz, limon dilimi, pipet"""
    L = Image.new("RGBA", (420, 700), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    x0, x1, top, bot = 70, 350, 110, 670
    d.polygon([(x0, top), (x0 + 10, bot), (x1 - 10, bot), (x1, top)], fill=(236, 244, 246, 60))
    if level > .01:
        lt = bot - 30 - (bot - top - 50) * level
        w = 3 * math.sin(t * 7)
        d.polygon([(x0 + 8, lt + w), (x0 + 16, bot - 26), (x1 - 16, bot - 26), (x1 - 8, lt - w)], fill=col)
        d.line([(x0 + 10, lt + w), (x1 - 10, lt - w)], fill=tuple(min(255, c + 45) for c in col), width=8)
        if bubbles:
            rr = random.Random(int(t * 12))
            for _ in range(12):
                x = rr.uniform(x0 + 30, x1 - 30); y = rr.uniform(lt + 20, bot - 40); r = rr.uniform(3, 7)
                d.ellipse((x - r, y - r, x + r, y + r), outline=(255, 236, 210), width=2)
    rr = random.Random(3)
    spots = [(150, 590), (270, 580), (210, 490), (140, 400), (275, 390), (205, 300), (150, 210), (270, 200)]
    for i in range(n_ice):
        cx, cy = spots[i]
        ice(d, cx, cy + 4 * math.sin(t * 6 + i), 46, rr.uniform(-.5, .5), 205)
    if straw:
        d.line((250, 20, 215, 600), fill=(246, 234, 214), width=20)
    if lemon:
        w = LEW.resize((150, 150))
        L.alpha_composite(w.rotate(15 * math.sin(t * 2), resample=Image.BICUBIC), (x1 - 110, top - 70))
    d = ImageDraw.Draw(L)
    d.line([(x0, top), (x0 + 10, bot), (x1 - 10, bot), (x1, top)], fill=CREAM, width=9)
    d.rectangle((x0 + 12, bot - 22, x1 - 12, bot), fill=(240, 228, 210))
    d.ellipse((x0, top - 16, x1, top + 16), outline=CREAM, width=7)
    d.line((x0 + 32, top + 50, x0 + 42, bot - 90), fill=(255, 255, 255, 150), width=10)
    return L.resize((int(L.width * scale), int(L.height * scale)), Image.LANCZOS)


def teacup(t, scale=1.0):
    """üstü çarpı ile çizilmiş çay bardağı (çay yok)"""
    L = Image.new("RGBA", (320, 360), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.polygon([(90, 60), (110, 150), (90, 300), (230, 300), (210, 150), (230, 60)], fill=(190, 60, 30))
    d.line([(90, 60), (110, 150), (90, 300), (230, 300), (210, 150), (230, 60)], fill=CREAM, width=8)
    d.ellipse((60, 290, 260, 340), fill=CREAM)
    a = 8 * math.sin(t * 8)
    d.line((40, 40 + a, 280, 320 - a), fill=RED, width=26); d.line((280, 40 - a, 40, 320 + a), fill=RED, width=26)
    return L.resize((int(320 * scale), int(360 * scale)), Image.LANCZOS)


rs = random.Random(5)
SPARK = [(rs.uniform(0, RW), rs.uniform(0, RH), rs.uniform(3, 8), rs.randint(60, 170), rs.uniform(40, 120)) for _ in range(110)]


def background(t):
    img = Image.new("RGBA", (RW, RH), BG + (255,)); d = ImageDraw.Draw(img)
    ob = LEBIG.rotate(-t * 8, resample=Image.BICUBIC)
    img.alpha_composite(ob, (int(-ob.width * .62), int(1780 - ob.height / 2)))
    d = ImageDraw.Draw(img)
    for (x, y, r, a, sp) in SPARK:
        yy = (y - t * sp) % RH; xx = x + 20 * math.sin(t + y)
        d.ellipse((xx - r, yy - r, xx + r, yy + r), outline=(255, 255, 255, a), width=2)
    return img


SC = [(0, 2.3), (2.3, 3.9), (3.9, 5.9), (5.9, 7.6), (7.6, 9.3), (9.3, 10.9), (10.9, 12.5), (12.5, 15.9), (15.9, 19.3)]
CT = 8
if os.environ.get("REEL_SC"):  # tek parça seslendirmeye göre sahne zamanları (pipeline/seslendirme/tek.py)
    SC = [tuple(x) for x in json.load(open(os.environ["REEL_SC"]))]
TOTAL = SC[-1][1]; N = int(TOTAL * FPS)
PX = RW / 2; GX, GY = PX - 40, 1090
RIM = (GX + 30, 745)
LV = dict(a=.3, b=.5, c=.66, k=.92)


def steps(img, lt, l1, l2, s=1, big=150):
    slide(img, 180, l1, B(120), CREAM, lt, 0, s)
    slide(img, 310, l2, B(big), ACC, lt, .2, -s)


def pours(img, names, lt, col, lv0, lv1, step=.6):
    """art arda birkaç şişe hızlıca girip döker"""
    for k, nm in enumerate(names):
        bottle_pour(img, BOT[nm], RIM, lt - k * step, t_in=0, t_tilt=.15, t_back=.45, t_out=.52, stream=((GX + 10, GY - 120), col), width=16)


def frame(fi):
    t = fi / FPS
    img = background(t)
    sc, lt = scene_of(SC, t)
    bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        g = tall(LV["k"], TEA, 8, t, lemon=True, bubbles=True, straw=True, scale=1.45 * (1 + .02 * math.sin(t * 4)))
        paste_c(img, g.rotate(2 * math.sin(t * 2.5), expand=True, resample=Image.BICUBIC), PX - 120, 1280 + bob)
        paste_c(img, teacup(t, 1.15).rotate(-8 + 4 * math.sin(t * 3), expand=True, resample=Image.BICUBIC), PX + 300, 1250 - bob)
        d = ImageDraw.Draw(img)
        f = fit("LONG ISLAND ICED TEA'DE", B(150)); d.text((RW / 2 - d.textlength("LONG ISLAND ICED TEA'DE", font=f) / 2, 150), "LONG ISLAND ICED TEA'DE", font=f, fill=CREAM)
        slide(img, 330, "BİR DAMLA BİLE", B(130), ACC, t, .15, 1)
        hook_box(img, 500, "ÇAY YOK!", t, size=210)
        return img
    if sc == 1:
        steps(img, lt, "1. UZUN BARDAĞI", "BUZLA DOLDUR.", -1)
        n = min(8, int(lt / .15))
        paste_c(img, tall(0, n_ice=n, t=t), GX, GY + bob * .5)
        d = ImageDraw.Draw(img)
        if n < 8:
            y = 560 + 500 * ((lt % .15) / .15) ** 2
            ice(d, GX + 60 * math.sin(n * 2), y, 44, lt * 6)
    elif sc == 2:
        steps(img, lt, "2. VOTKA, CİN VE", "BEYAZ ROM.", 1, 150)
        paste_c(img, tall(LV["a"] * ease(lt / 1.7), CLEAR, 8, t=t), GX, GY + bob * .5)
        pours(img, ["VOTKA", "CİN", "ROM"], lt, CLEAR, 0, LV["a"])
        pop(img, 1570, "5 FARKLI İÇKİ GİRİYOR", B(64), INK, lt, .5, box=CREAM)
    elif sc == 3:
        steps(img, lt, "3. TEKİLA VE", "PORTAKAL LİKÖRÜ.", -1, 150)
        paste_c(img, tall(LV["a"] + (LV["b"] - LV["a"]) * ease(lt / 1.2), LEMONY, 8, t=t), GX, GY + bob * .5)
        pours(img, ["TEKİLA", "LİKÖR"], lt, (246, 200, 120), LV["a"], LV["b"], step=.65)
        pop(img, 1570, "COINTREAU YA DA TRIPLE SEC", B(64), INK, lt, .5, box=CREAM)
    elif sc == 4:
        steps(img, lt, "4. LİMON SUYU VE", "ŞEKER ŞURUBU.", 1, 150)
        paste_c(img, tall(LV["b"] + (LV["c"] - LV["b"]) * ease((lt - .4) / 1.0), LEMONY, 8, t=t), GX, GY + bob * .5)
        d = ImageDraw.Draw(img)
        if lt > .3:  # kaşıktan damlayan limon
            k = (lt * 2.2) % 1; sx = GX + 30
            d.ellipse((sx - 70, 600, sx + 30, 660), fill=(200, 200, 205)); d.line((sx + 20, 628, sx + 260, 540), fill=(200, 200, 205), width=16)
            d.ellipse((sx - 32, 670 + 300 * k, sx - 12, 700 + 300 * k), fill=LE)
        pop(img, 1570, "SIR DENGEDE: ÖLÇÜLER E-KİTAPTA", B(60), INK, lt, .6, box=CREAM)
    elif sc == 5:
        steps(img, lt, "5. ÜSTÜNE", "BİRAZ KOLA.", -1, 160)
        paste_c(img, tall(LV["c"] + (LV["k"] - LV["c"]) * ease((lt - .5) / .9), TEA, 8, t=t, bubbles=True), GX, GY + bob * .5)
        bottle_pour(img, BOT["KOLA"], RIM, lt, t_in=.0, t_tilt=.25, t_back=1.25, t_out=1.4, stream=((GX + 10, GY - 120), COLA))
        pop(img, 1570, "RENGİ BURADAN GELİYOR", B(64), INK, lt, .6, box=CREAM)
    elif sc == 6:
        steps(img, lt, "6. HAFİFÇE KARIŞTIR,", "LİMONLA SÜSLE.", 1, 150)
        paste_c(img, tall(LV["k"], TEA, 8, t=t * 2, lemon=lt > .9, bubbles=True), GX, GY + bob * .5)
        d = ImageDraw.Draw(img)
        if lt < .9:
            a = lt * 9; sx = GX + 70 * math.cos(a); sy = GY - 80 + 20 * math.sin(a)
            d.line((sx, sy - 520, sx - 10, sy + 60), fill=(200, 200, 205), width=14)
        else:
            k = ease((lt - .9) / .4)
            if k < 1:
                w = LEW.resize((150, 150)).rotate(lt * 400, resample=Image.BICUBIC)
                paste_c(img, w, GX + 200 + (1 - k) * 600, 600 + 60 * k)
        pop(img, 1570, "SERT KARIŞTIRMA, KOLANIN GAZI KAÇAR", B(56), INK, lt, .5, box=CREAM)
    elif sc == 7:
        slide(img, 170, "ÇAY NEREDE?", B(140), CREAM, lt, 0, -1)
        pop(img, 390, "SADECE RENGİ BENZİYOR!", B(120), ACC, lt, .35, rot=-2, pulse=.02)
        g = tall(LV["k"], TEA, 8, t, lemon=True, bubbles=True, straw=True, scale=.95).rotate(4 * math.sin(t * 2), expand=True, resample=Image.BICUBIC)
        paste_c(img, g, PX, 880 + bob)
        if lt > 1.2:
            pn = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); ImageDraw.Draw(pn).rounded_rectangle((30, 1290, RW - 30, 1600), 30, fill=BG + (int(235 * ease((lt - 1.2) / .3)),)); img.alpha_composite(pn)
        fade_lines(img, 1315, ["Adını buzlu çaya benzeyen renginden alır.", "Rivayete göre 1970'lerde Long Island'daki", "Oak Beach Inn'de bir barmen buldu.", "İçinde 5 çeşit içki var: yavaş iç."], lt, 1.3, step=.4)
    else:
        cta_tarif(img, lt)
        g = tall(LV["k"], TEA, 4, t, lemon=True, scale=.32)
        for i in range(3):
            x = (lt * 220 + i * 420) % (RW + 300) - 150
            paste_c(img, g.rotate(10 * math.sin(t * 3 + i), expand=True, resample=Image.BICUBIC), x, 1770 + 14 * math.sin(t * 4 + i))
    return punch(img, lt)


if render(frame, N, FR, OUT, None, ONLY):
    A = Audio(TOTAL)
    A.put("kadeh", .1, .4, .4); A.put("pop", .35, .3, .5); A.put("pop", .9, .3, .5)
    for a, _ in SC[1:]: A.put("vuus", a, .4, .5)
    for a, _ in SC[1:7]: A.put("pop", a + .25, .25, .4)
    for k in range(8): A.put("buz", SC[1][0] + .12 + k * .15, .2, .5)
    for k in range(3): A.put("dokme", SC[2][0] + .2 + k * .6, .4, .6)
    for k in range(2): A.put("dokme", SC[3][0] + .2 + k * .65, .45, .6)
    A.put("dokme", SC[5][0] + .45, .9, .7); A.put("fokur", SC[5][0] + .8, .6, .4)
    for s_ in (2, 3, 4, 5): A.put("pop", SC[s_][0] + .6, .25, .4)
    A.put("buz", SC[6][0] + .2, .4, .4); A.put("pop", SC[6][0] + 1.0, .3, .5)
    A.put("pop", SC[7][0] + .35, .3, .6)
    for i in range(4): A.put("pop", SC[7][0] + 1.3 + .4 * i, .2, .3)
    A.put("pop", SC[CT][0] + 1.6, .3, .55)
    A.finish(f"{FR}/audio.wav", "muzik_kis")
    encode(FR, f"{FR}/audio.wav", OUT)
    print("ok", OUT, N, "frames", round(TOTAL, 1), "s; durağan kare:", stillness(FR))
