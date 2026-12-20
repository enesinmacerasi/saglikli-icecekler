"""Reels 33 (KİTAP, 15 Aralık 15:30, e-kitaplar + %20; Enes'in isteğiyle Reels 30 Daiquiri'nin yerine): 'KIRMIZI ŞARABI ODA SICAKLIĞINDA İÇME!'
Kaloriferli odada kırmızı şarap fazla ılınır: alkol öne çıkar, meyve tadı kaybolur; içmeden önce kısa süre buzdolabı; kadeh sapından tutulur.
Kaynak: decanter.com/learn/red-wine-serving-temperature-420885 ('harks back to the days of chilly stone houses', 'Central heating ...
far warmer', 'Too much warmth exaggerates the alcohol', 'About 20 minutes in the kitchen fridge'); americastestkitchen.com should-you-chill-red-wine
('It mellows the alcohol', 'pop the bottle in the fridge for 10 minutes before meals'). Ölçü yok. Kapanış cta_kitaplar; ses r33 (atempo 1.06)."""
import sys, os, json
from reelfx import *
from bold import art_bottle
from reel_cta import cta_kitaplar
from reel_bar import xmark, check

OUT = sys.argv[1] if len(sys.argv) > 1 else "reel_sarap.mp4"
ONLY = [float(a) for a in sys.argv[2:]]
FR = "reel33_frames"
BG = (44, 16, 24); ACC = (255, 186, 120); RED = (214, 34, 44); WINE = (128, 18, 40)
WB = down(art_bottle(WINE, glass=(40, 60, 40), label="ŞARAP", cap=(110, 20, 30), h=520))

rs = random.Random(33)
BUB = [(rs.uniform(0, RW), rs.uniform(0, RH), rs.uniform(30, 60), rs.uniform(120, 220), rs.uniform(0, 6.28)) for _ in range(26)]


def background(t):
    img = Image.new("RGBA", (RW, RH), BG + (255,))
    lay = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for (x, y, r, sp, a) in BUB:  # süzülen üzüm taneleri
        yy = (y - t * sp) % (RH + 120) - 60; xx = x + 30 * math.sin(t + a)
        d.ellipse((xx - r, yy - r, xx + r, yy + r), fill=(140, 44, 80, 160)); d.ellipse((xx - r * .5, yy - r * .6, xx - r * .1, yy - r * .2), fill=(210, 130, 160, 140))
    img.alpha_composite(lay)
    return img


def wglass(level=.4, t=0.0, scale=1.4, swirl=0.0, heat=0.0, frost=0.0):
    L = Image.new("RGBA", (400, 640), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    cx, top, bot = 200, 60, 360
    d.ellipse((cx - 150, top - 40, cx + 150, bot), fill=(236, 244, 246, 50))
    if level > .01:
        lay = Image.new("RGBA", L.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        ld.ellipse((cx - 150, top - 40, cx + 150, bot), fill=WINE)
        y = bot - (bot - top + 20) * level
        tilt = 40 * swirl * math.sin(t * 8)
        ld.polygon([(0, 0), (400, 0), (400, y - tilt), (0, y + tilt)], fill=(0, 0, 0, 0))
        L.alpha_composite(lay); d = ImageDraw.Draw(L)
        d.line((cx - 140, y + tilt * .7, cx + 140, y - tilt * .7), fill=(180, 50, 80), width=6)
    d.ellipse((cx - 150, top - 40, cx + 150, bot), outline=CREAM, width=8)
    d.rectangle((cx - 150, top - 44, cx + 150, top + 20), fill=(0, 0, 0, 0))
    d.line((cx - 128, top + 20, cx + 128, top + 20), fill=CREAM, width=6)
    d.rectangle((cx - 7, bot - 4, cx + 7, 590), fill=CREAM); d.ellipse((cx - 100, 580, cx + 100, 612), fill=CREAM)
    d.arc((cx - 120, top, cx + 120, bot - 20), 140, 190, fill=(255, 255, 255, 150), width=8)
    if heat > 0:
        for k in range(3):
            x = cx - 70 + 70 * k
            pts = [(x + 14 * math.sin(t * 6 + j * .8 + k), top - 20 - j * 14) for j in range(8)]
            d.line(pts, fill=(255, 150, 90, int(200 * heat)), width=6, joint="curve")
    if frost > 0:
        rf = random.Random(4)
        for _ in range(int(50 * frost)):
            a = rf.uniform(.2, 2.9); r = rf.uniform(60, 140); x = cx + r * math.cos(a); y = (top + bot) / 2 + .8 * r * math.sin(a)
            d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=(255, 255, 255, 170))
    return L.resize((int(L.width * scale), int(L.height * scale)), Image.LANCZOS)


def radiator(t, scale=1.0):
    L = Image.new("RGBA", (420, 360), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for i in range(7):
        x = 20 + i * 56; d.rounded_rectangle((x, 60, x + 44, 340), 18, fill=(214, 210, 200), outline=(170, 164, 150), width=4)
    d.rectangle((10, 90, 410, 110), fill=(190, 186, 176)); d.rectangle((10, 290, 410, 310), fill=(190, 186, 176))
    for k in range(5):
        x = 60 + k * 75; pts = [(x + 12 * math.sin(t * 5 + j * .7 + k), 50 - j * 14) for j in range(4)]
        d.line(pts, fill=(255, 140, 80, 200), width=6, joint="curve")
    return L.resize((int(L.width * scale), int(L.height * scale)), Image.LANCZOS)


def fridge(t, door=1.0, scale=1.0, inside=None):
    L = Image.new("RGBA", (520, 900), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((20, 20, 420, 880), 30, fill=(150, 190, 210))
    d.rounded_rectangle((40, 40, 400, 860), 20, fill=(214, 236, 246))
    for y in (300, 560): d.rectangle((50, y, 390, y + 12), fill=(180, 210, 226))
    rf = random.Random(int(t * 4))
    for _ in range(24):
        x, y = rf.uniform(60, 380), rf.uniform(60, 840); d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=(255, 255, 255))
    if inside is not None: L.alpha_composite(inside, (220 - inside.width // 2, 560 - inside.height))
    w = int(60 + 340 * (1 - door))
    d.rounded_rectangle((420 - 0, 20, 420 + 80 * door, 880), 20, fill=(130, 170, 190))
    return L.resize((int(L.width * scale), int(L.height * scale)), Image.LANCZOS)


SC = [(0, 6.08), (6.08, 10.88), (10.88, 15.41), (15.41, 18.24), (18.24, 26.48), (26.48, 34.87)]
CT = 5
if os.environ.get("REEL_SC"):
    SC = [tuple(x) for x in json.load(open(os.environ["REEL_SC"]))]
TOTAL = SC[-1][1]; N = int(TOTAL * FPS)
PX = RW / 2; GX, GY = PX - 20, 1180
RIM = (GX + 20, 850)


def steps(img, lt, l1, l2, s=1, big=150):
    slide(img, 180, l1, B(110), CREAM, lt, 0, s)
    slide(img, 300, l2, B(big), ACC, lt, .2, -s)


def frame(fi):
    t = fi / FPS
    sc, lt = scene_of(SC, t)
    img = background(t)
    bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        paste_c(img, radiator(t, 1.2), PX - 250, 1500)
        paste_c(img, wglass(.6, t, 1.5, heat=1.0).rotate(2 * math.sin(t * 2.5), expand=True, resample=Image.BICUBIC), PX + 150, 1250 + bob)
        d = ImageDraw.Draw(img)
        f = fit("KIRMIZI ŞARABI", B(190)); d.text((RW / 2 - d.textlength("KIRMIZI ŞARABI", font=f) / 2, 140), "KIRMIZI ŞARABI", font=f, fill=CREAM)
        hook_box(img, 360, "ODA SICAKLIĞINDA İÇME!", t, size=118)
        slide(img, 590, "ALKOLÜ BURNUNA VURUR.", B(120), ACC, t, .4, 1)
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. İÇMEDEN ÖNCE KISA BİR SÜRE", "BUZDOLABINA KOY.", -1, 170)
        u = ease((lt - .4) / 1.0); door = 1 - ease((lt - 1.6) / .5)
        b = WB.rotate(0)
        fr = fridge(t, door, 1.0, inside=b if lt > 1.4 else None)
        paste_c(img, fr, PX, 1150)
        if lt <= 1.4:
            paste_c(img, WB, PX + 420 - 220 * u, 1100 + bob)
        pop(img, 1700, "ELİNDE HAFİF SERİN GELSİN", B(76), INK, lt, 2.0, box=CREAM)
    elif sc == 2:
        steps(img, lt, "2. KADEHİ AĞZINA KADAR", "DOLDURMA.", 1, 180)
        u = ease((lt - .4) / 1.2)
        paste_c(img, wglass(.35 * u, t, 1.5, frost=.6), GX, GY + bob * .5)
        bottle_pour(img, WB, RIM, lt, t_in=.0, t_tilt=.3, t_back=1.6, t_out=1.95, stream=((GX + 10, GY - 120), WINE))
        if lt > 2.2:
            d = ImageDraw.Draw(img)  # sapından tutan el
            y = GY + 260
            d.rounded_rectangle((GX - 70, y - 30, GX + 70, y + 40), 30, fill=(230, 180, 140), outline=(200, 150, 110), width=4)
            d.rounded_rectangle((GX + 40, y - 70, GX + 150, y + 50), 40, fill=(230, 180, 140), outline=(200, 150, 110), width=4)
        pop(img, 1700, "SAPINDAN TUT, ELİN ISITMASIN", B(72), INK, lt, 2.2, box=CREAM)
    elif sc == 3:
        steps(img, lt, "3. KADEHTE HAFİFÇE", "ÇEVİR.", -1, 220)
        g = wglass(.35, t, 1.5, swirl=1.0, frost=.4)
        paste_c(img, g.rotate(8 * math.sin(t * 8), expand=True, resample=Image.BICUBIC), GX + 30 * math.sin(t * 8), GY + bob * .5)
        d = ImageDraw.Draw(img)
        for k in range(3):  # koku kıvrımları
            x = GX - 80 + 80 * k
            pts = [(x + 20 * math.sin(t * 5 + j * .6 + k), 820 - j * 22 - (lt * 80 % 60)) for j in range(9)]
            d.line(pts, fill=(255, 200, 220, 180), width=6, joint="curve")
        pop(img, 1700, "KOKUSU AÇILSIN", B(84), INK, lt, .6, box=CREAM)
    elif sc == 4:
        slide(img, 170, "NEDEN?", B(160), CREAM, lt, 0, -1)
        pop(img, 390, "O SÖZ KALORİFERSİZ EVLERDEN KALMA!", B(84), ACC, lt, .35, rot=-2, pulse=.02)
        paste_c(img, wglass(.4, t, .85, heat=1.0), PX - 230, 860 + bob)
        paste_c(img, wglass(.4, t, .85, frost=.8), PX + 230, 860 - bob)
        d = ImageDraw.Draw(img)
        if lt > .8: xmark(d, PX - 230, 860, 120 * ease((lt - .8) / .25))
        if lt > 1.1: check(d, PX + 230, 860, 110)
        if lt > 1.5:
            pn = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); ImageDraw.Draw(pn).rounded_rectangle((30, 1220, RW - 30, 1660), 30, fill=BG + (int(240 * ease((lt - 1.5) / .3)),)); img.alpha_composite(pn)
        fade_lines(img, 1255, ["Oda sıcaklığı sözü kaloriferin", "olmadığı serin evlerden kalma.", "Sıcak odada alkol öne çıkar,",
                               "meyve tadı kaybolur."], lt, 1.6, step=1.5, size=56)
    else:
        cta_kitaplar(img, lt, ai=False)
        g = wglass(.4, t, .32)
        for i in range(3):
            x = (lt * 200 + i * 420) % (RW + 300) - 150
            paste_c(img, g.rotate(10 * math.sin(t * 3 + i), expand=True, resample=Image.BICUBIC), x, 1820 + 14 * math.sin(t * 4 + i))
    return punch(img, lt)


if render(frame, N, FR, OUT, None, ONLY):
    A = Audio(TOTAL)
    A.put("kadeh", .1, .4, .4); A.put("pop", .4, .3, .5)
    for a, _ in SC[1:]: A.put("vuus", a, .4, .5)
    for a, _ in SC[1:5]: A.put("pop", a + .25, .25, .4)
    A.put("kapak", SC[1][0] + 1.9, .4, .6)
    A.put("dokme", SC[2][0] + .4, 1.2, .7)
    A.put("pop", SC[4][0] + .35, .3, .6)
    for i in range(4): A.put("pop", SC[4][0] + 1.6 + 1.5 * i, .2, .3)
    A.put("pop", SC[CT][0] + .3, .3, .5); A.put("pop", SC[CT][0] + 1.4, .3, .55)
    A.finish(f"{FR}/audio.wav", "muzik")
    encode(FR, f"{FR}/audio.wav", OUT)
    print("ok", OUT, N, "frames", round(TOTAL, 1), "s; durağan kare:", stillness(FR))
