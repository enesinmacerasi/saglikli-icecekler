"""Reels 45 (KİTAP Kalabalığa Kokteyl, 18 Aralık 21:00): 'ALMANLAR ŞARABA ŞEFTALİ KATAR!' (Bowle; 116 bin izlenen spritzer kalıbı: ülke + şarap)
Yapılış (ölçüsüz): şeftaliyi kes/dilimle (kışın konserve), sürahide beyaz şarap, buzdolabında birkaç saat, köpüklü şarap en son.
Kaynak: winesofgermany.com .../324/bowle ('wine, sparkling wine and fruit'; 'a couple of hours, preferably on ice'; köpüklü 'just before you
serve', 'fizzing for that much longer'); food.com pfirsichbowle 62157; coppenrath-wiese.de Früchtebowle (konserve şeftali, en son dökülür).
Yılbaşı geleneği iddiası YOK (kaynak yok). Elle hazırlık: şeftali kesme, dilim atma. Ses r45 (tek parça, atempo 1.05)."""
import sys, os, json
from reelfx import *
from bold import art_bottle, art_wheel
from reel_cta import cta_yilbasi, book_badges
from reel_glass import jug, ice
from reel_bar import bubbly, xmark, check
from reel_party import cut_scene, half, wglass, WHITE, PEACH

OUT = sys.argv[1] if len(sys.argv) > 1 else "reel45.mp4"
ONLY = [float(a) for a in sys.argv[2:]]
FR = "reel45_frames"
BG = (86, 34, 30); ACC = (255, 204, 110); RED = (214, 34, 44)
WINE = (240, 222, 140); FIZZ = (250, 236, 180)

WB = down(art_bottle(WINE, glass=(150, 170, 90), label="BEYAZ ŞARAP", cap=(230, 210, 150), h=440))
SEKT = bubbly(cork=0, cage=0, foil=0, scale=.62, label="KÖPÜKLÜ")
SEKT = SEKT.crop(SEKT.getbbox())
HALF = half(PEACH, 90)


def slice_(s=1.0, ang=0.0):
    """hilal şeftali dilimi"""
    L = Image.new("RGBA", (170, 170), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.ellipse((10, 10, 160, 160), fill=PEACH[0]); d.ellipse((16, 2, 154, 150), fill=PEACH[1]); d.ellipse((-20, -110, 190, 62), fill=(0, 0, 0, 0))
    d.arc((-20, -110, 190, 62), 48, 132, fill=(226, 90, 60), width=7)
    return L.resize((int(170 * s), int(170 * s)), Image.LANCZOS).rotate(ang, expand=True, resample=Image.BICUBIC)


SLC = slice_(1.0)
rs = random.Random(45)
SL = [(rs.uniform(0, RW), rs.uniform(0, RH), rs.uniform(.5, .95), rs.uniform(80, 170), rs.uniform(0, 6.28)) for _ in range(15)]


def background(t):
    img = Image.new("RGBA", (RW, RH), BG + (255,)); d = ImageDraw.Draw(img)
    r = 660 + 24 * math.sin(t * 2); d.ellipse((PX - r, 1130 - r, PX + r, 1130 + r), fill=(116, 48, 38))
    for (x, y, s, sp, a) in SL:
        w = SLC.resize((int(170 * s), int(170 * s))).rotate(math.degrees(a) + t * 30, resample=Image.BICUBIC)
        yy_ = (y - t * sp) % (RH + 100) - 50
        if yy_ < 470: continue
        if yy_ < 640: w.putalpha(w.split()[3].point(lambda v, k=(yy_ - 470) / 170: int(v * k)))
        img.alpha_composite(w, (int(x + 30 * math.sin(t + a)) % RW, int(yy_)))
    return img


def bowle(level, t, n=0, scale=1.5, bub=0.0, frost=0.0):
    """sürahi + yüzen şeftali dilimleri + kabarcık"""
    L = jug(level, WINE if bub < .05 else FIZZ, 0, t, 1.0, frost)
    bot = 478; y = 470 - 340 * level
    pos = [(130, .08), (240, .12), (180, .34), (270, .42), (120, .5), (210, .66), (140, .78), (265, .8)]
    for i in range(min(n, 8)):
        px, k = pos[i]
        yy = (y + (bot - y) * k if level > .3 else bot - 62 - 46 * (i // 3)) + (5 * math.sin(t * 4 + i) if level > .3 else 0)
        s = SLC.resize((92, 92)).rotate(i * 50 + (8 * math.sin(t * 3 + i) if level > .3 else 0), resample=Image.BICUBIC)
        L.alpha_composite(s, (int(px - 46), int(min(bot - 88, yy - 20))))
    if bub > .05:
        d = ImageDraw.Draw(L); rb = random.Random(int(t * 12))
        for _ in range(int(34 * bub)):
            bx = rb.uniform(95, 305); by = rb.uniform(y + 10, bot - 20); r = rb.uniform(3, 7); d.ellipse((bx - r, by - r, bx + r, by + r), outline=(255, 255, 240), width=2)
        for k in range(8):
            bx = 100 + k * 28; d.ellipse((bx - 16, y - 12 + 4 * math.sin(t * 6 + k), bx + 16, y + 12), fill=(255, 250, 226))
    return L.resize((int(L.width * scale), int(L.height * scale)), Image.LANCZOS)


def cup(t, scale=.6):
    L = wglass(.62, t, 1.0, bubbles=1.0, col=FIZZ)
    L.alpha_composite(SLC.resize((130, 130)).rotate(20 + 8 * math.sin(t * 3), resample=Image.BICUBIC), (130, 200))
    return L.resize((int(L.width * scale), int(L.height * scale)), Image.LANCZOS)


def fridge(t, opn=1.0):
    """buzdolabı içi: raflar, soğuk buğu, kapak soldan kapanır"""
    L = Image.new("RGBA", (860, 1060), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((10, 10, 850, 1050), 50, fill=(206, 216, 224)); d.rounded_rectangle((50, 50, 810, 1010), 30, fill=(232, 244, 250))
    d.rounded_rectangle((330, 64, 530, 84), 10, fill=(255, 250, 210))
    for y in (230, 900): d.rectangle((50, y, 810, y + 14), fill=(170, 196, 212))
    for x, c in ((130, (90, 150, 60)), (250, (214, 60, 50)), (640, (240, 200, 80)), (730, (200, 210, 220))):
        d.rounded_rectangle((x - 42, 120, x + 42, 230), 14, fill=c)
    return L


SC = [(0.0, 5.38), (5.38, 9.07), (9.07, 12.16), (12.16, 16.07), (16.07, 19.08), (19.08, 25.78), (25.78, 34.84)]
CT = 6
if os.environ.get("REEL_SC"):
    SC = [tuple(x) for x in json.load(open(os.environ["REEL_SC"]))]
TOTAL = SC[-1][1]; N = int(TOTAL * FPS)
PX = RW / 2


def steps(img, lt, l1, l2, s=1, big=150):
    slide(img, 180, l1, B(116), CREAM, lt, 0, s)
    slide(img, 310, l2, B(big), ACC, lt, .2, -s)


def title(img, t, y=140, size=190):
    d = ImageDraw.Draw(img); f = fit(t, B(size)); d.text((RW / 2 - d.textlength(t, font=f) / 2, y), t, font=f, fill=CREAM)


def panel(img, lt, y0, y1, d0=1.5):
    if lt > d0:
        pn = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); ImageDraw.Draw(pn).rounded_rectangle((30, y0, RW - 30, y1), 30, fill=BG + (int(240 * ease((lt - d0) / .3)),)); img.alpha_composite(pn)


def parade(img, lt, t, g):
    for i in range(3):
        x = (lt * 200 + i * 420) % (RW + 300) - 150
        paste_c(img, g.rotate(10 * math.sin(t * 3 + i), expand=True, resample=Image.BICUBIC), x, 1810 + 14 * math.sin(t * 4 + i))


def frame(fi):
    t = fi / FPS
    sc, lt = scene_of(SC, t)
    img = background(t)
    bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        paste_c(img, bowle(.8, t, 8, 1.75, bub=1.0).rotate(2 * math.sin(t * 2.5), expand=True, resample=Image.BICUBIC), PX - 90, 1130 + bob)
        paste_c(img, HALF.resize((240, 240)).rotate(10 * math.sin(t * 2), resample=Image.BICUBIC), PX + 360, 1290 - bob)
        for i in range(2):  # dilimler sürahiye düşer
            u = (t * .8 + i * .5) % 1
            if t < 5: paste_c(img, slice_(.8, u * 300), PX - 120 + i * 90, 560 + 330 * u * u + 60, shadow=False) if u < .95 and t > 1.2 else None
        title(img, "ALMANLAR ŞARABA")
        hook_box(img, 350, "ŞEFTALİ KATAR!", t, size=165)
        if t > 3.2: pop(img, 660, "ADI: BOWLE", B(120), ACC, t, 3.2, box=BG + (235,))
        book_badges(img, t, SC, "yilbasi")
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. ŞEFTALİYİ", "KES, DİLİMLE.", -1, 200)
        if lt < 2.0: cut_scene(img, lt, PX, 1150, PEACH, paste_c, t_cut=.6)
        else:
            from reel_party import board
            paste_c(img, board(1.1), PX, 1260)
            for i in range(6):
                k = ease((lt - 2.0 - i * .07) / .25)
                if k > 0: paste_c(img, slice_(1.15, 10 * math.sin(t * 3 + i)), PX + (i - 2.5) * 122 * k, 1130 - 14 * math.sin(t * 4 + i), shadow=False)
        pop(img, 1740, "KIŞIN KONSERVE DE OLUR", B(84), INK, lt, 2.1, box=CREAM)
    elif sc == 2:
        steps(img, lt, "2. SÜRAHİYE AT,", "BEYAZ ŞARABI DÖK.", 1, 175)
        n = min(8, int(lt / .16)); u = ease((lt - 1.5) / 1.3)
        paste_c(img, bowle(.62 * u, t, n, 1.5), PX - 40, 1230 + bob * .3)
        if n < 8:
            v = (lt % .16) / .16; paste_c(img, slice_(.8, lt * 400), PX - 40 + 60 * math.sin(n * 2), 620 + 500 * v * v, shadow=False)
        bottle_pour(img, WB, (PX + 30, 840), lt - 1.1, t_in=0, t_tilt=.2, t_back=1.6, t_out=1.85, stream=((PX - 20, 1100), WINE))
    elif sc == 3:
        steps(img, lt, "3. BUZDOLABINDA", "BİRKAÇ SAAT BEKLET.", -1, 170)
        paste_c(img, fridge(t), PX, 1120)
        k = ease(lt / .6)
        paste_c(img, bowle(.62, t, 8, 1.15, frost=ease((lt - .6) / 1.5)), PX + (1 - k) * 700, 1170)
        d = ImageDraw.Draw(img); cx, cy, r = PX + 290, 830, 92  # dönen saat
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=CREAM, outline=RED, width=12)
        for L_, a, w in ((66, lt * 5, 9), (44, lt * 5 / 12, 13)): d.line((cx, cy, cx + L_ * math.sin(a), cy - L_ * math.cos(a)), fill=INK, width=w)
        pop(img, 1740, "ŞEFTALİNİN TADI ŞARABA GEÇER", B(76), INK, lt, 1.8, box=CREAM)
    elif sc == 4:
        steps(img, lt, "4. MİSAFİR GELİNCE", "KÖPÜKLÜ EN SON.", 1, 190)
        u = ease((lt - .7) / 1.4)
        paste_c(img, bowle(.62 + .2 * u, t, 8, 1.5, bub=u), PX - 40, 1230 + bob * .3)
        bottle_pour(img, SEKT, (PX + 30, 840), lt, t_in=0, t_tilt=.3, t_back=2.1, t_out=2.4, stream=((PX - 20, 1000), FIZZ))
    elif sc == 5:
        slide(img, 170, "NEDEN EN SON?", B(150), CREAM, lt, 0, -1)
        pop(img, 425, "GAZI KAÇMASIN!", B(130), ACC, lt, .35, rot=-2, pulse=.02)
        paste_c(img, bowle(.8, t, 8, 1.15, bub=1.0), PX - 240, 830 + bob)
        for i in range(3):
            if lt > .6 + .25 * i:
                k = ease((lt - .6 - .25 * i) / .3); paste_c(img, cup(t + i, .62), PX + 60 + i * 175, 880 + (1 - k) * 300 - 10 * math.sin(t * 4 + i))
        panel(img, lt, 1200, 1620)
        fade_lines(img, 1245, ["Köpüklü şarap erken girerse", "sürahide gazı kaçar.", "Son anda eklersen 10 kişilik sürahi", "masaya köpük köpük gelir."], lt, 1.6, step=1.3, size=58, gap=84)
    else:
        cta_yilbasi(img, lt, ai=False)
        parade(img, lt, t, cup(t, .42))
        return punch(img, lt)
    book_badges(img, t, SC, "yilbasi")
    return punch(img, lt)


if render(frame, N, FR, OUT, None, ONLY):
    A = Audio(TOTAL)
    for a, _ in SC[1:]: A.put("vuus", a, .4, .5)
    for a, _ in SC[1:6]: A.put("pop", a + .25, .25, .4)
    A.put("kadeh", .1, .4, .5); A.put("pop", .4, .3, .5); A.put("plop", 1.6, .3, .4); A.put("pop", 3.2, .3, .5)
    A.put("kadeh", SC[1][0] + .65, .3, .4); A.put("pop", SC[1][0] + 2.1, .3, .4)
    for k in range(4): A.put("plop", SC[2][0] + .2 + k * .32, .25, .4)
    A.put("dokme", SC[2][0] + 1.5, 1.4, .6)
    A.put("kapak", SC[3][0] + .5, .4, .5)
    A.put("kopuk_dokme", SC[4][0] + .6, 1.6, .6)
    A.put("serefe", SC[5][0] + .7, .8, .5)
    for i in range(3): A.put("pop", SC[5][0] + 1.6 + 1.6 * i, .2, .3)
    A.put("pop", SC[CT][0] + .3, .3, .5); A.put("pop", SC[CT][0] + 1.4, .3, .55)
    A.finish(f"{FR}/audio.wav", "muzik_yilbasi")
    encode(FR, f"{FR}/audio.wav", OUT)
    print("ok", OUT, N, "frames", round(TOTAL, 1), "s; durağan kare:", stillness(FR))
