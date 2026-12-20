"""Reels 41 (KİTAP, 17 Aralık 18:30, e-kitaplar + %20, yapay zeka/barmen notu, geri sayım): 'IRISH COFFEE'DE KREMAYI DİREKT DÖKME! KAHVEYE BATAR.'
Yapılış (ölçüsüz): bardağı sıcak suyla ısıt; sıcak kahve + esmer şeker, erit; İrlanda viskisi; kremayı hafifçe çalkala/çırp,
kaşığın sırtından dök; kahveyi kremanın içinden iç. Kaynak: diffordsguide.com/cocktails/recipe/1021/irish-coffee ('PRE-WARM by filling
with very hot water'; 'lightly whip, shake, or blend your cream before pouring over the bowl of a spoon'; 'Sweetening the coffee with sugar
... helps the cream float'; 'an inch thick layer of cream to sip through'); whiskyadvocate.com/perfect-irish-coffee ('Float whipped cream on
top by pouring it over the back of a spoon'; 'lightly aerated'). Elle hazırlık: bardağı ısıtma, şekeri karıştırma, kremayı çalkalama,
kaşıktan dökme. Kapanış cta_kitaplar(ai=True) + book_badges("kitaplar"); ses r41 (tek parça, atempo 1.06). Render: REEL_DATE=2026-12-17."""
import sys, os, json
from reelfx import *
from reelfx import _D
from bold import art_bottle
from reel_cta import cta_kitaplar, book_badges
from reel_bar import jar, xmark, check

OUT = sys.argv[1] if len(sys.argv) > 1 else "reel_irish_coffee.mp4"
ONLY = [float(a) for a in sys.argv[2:]]
FR = "reel41_frames"
BG = (24, 34, 26); ACC = (240, 200, 120); RED = (214, 34, 44)
COF = (52, 28, 16); CRM = (250, 240, 218); MUD = (150, 104, 64); WAT = (170, 206, 230)

WHISKY = down(art_bottle((196, 120, 44), glass=(120, 150, 100), label="İRLANDA", cap=(40, 70, 40), h=420))

rs = random.Random(41)
CL = [(rs.uniform(0, RW), rs.uniform(0, RH), rs.uniform(10, 26), rs.uniform(100, 190), rs.uniform(0, 6.28)) for _ in range(46)]


def background(t):
    img = Image.new("RGBA", (RW, RH), BG + (255,))
    lay = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for (x, y, r, sp, a) in CL:  # yükselen buhar kabarcıkları / yonca noktaları
        yy = (y - t * sp) % (RH + 60) - 30; xx = x + 24 * math.sin(t * .8 + a)
        d.ellipse((xx - r, yy - r, xx + r, yy + r), fill=(70, 130, 80, 170))
    img.alpha_composite(lay)
    return img


def iglass(coffee=0.0, cream=0.0, t=0.0, scale=1.3, sunk=0.0, water=0.0, steam=False, spoon=None):
    """ayaklı Irish coffee bardağı; coffee 0..1 kahve seviyesi, cream 0..1 üstteki krema katı, sunk 0..1 batmış (bulanık) krema,
    water 0..1 ısıtma suyu, spoon: karıştırma kaşığı açısı (derece)"""
    L = Image.new("RGBA", (560, 820), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    cx, top, bot = 260, 120, 560
    hw = lambda y: 170 - 40 * (y - top) / (bot - top)
    d.arc((cx + 110, 220, cx + 260, 470), 280, 90, fill=CREAM, width=26)
    d.polygon([(cx - 170, top), (cx + 170, top), (cx + 130, bot), (cx - 130, bot)], fill=(236, 244, 246, 50))
    lvl = max(coffee, water)
    if lvl > .01:
        y = bot - 10 - (bot - top - 70) * lvl; w = 3 * math.sin(t * 6)
        col = WAT + (150,) if water > coffee else (COF if sunk < .01 else tuple(int(COF[i] + (MUD[i] - COF[i]) * sunk) for i in range(3)))
        d.polygon([(cx - hw(y) + 8, y + w), (cx + hw(y) - 8, y - w), (cx + 122, bot - 8), (cx - 122, bot - 8)], fill=col)
        if sunk > .01:  # batan krema parçaları
            rb = random.Random(5)
            for k in range(9):
                bx = cx + rb.uniform(-100, 100); by = y + 40 + rb.uniform(0, bot - y - 80) * min(1, sunk + .2) + 6 * math.sin(t * 3 + k)
                r = rb.uniform(14, 28); d.ellipse((bx - r, by - r * .7, bx + r, by + r * .7), fill=(214, 186, 150))
        if cream > .01:
            ch = 90 * cream; yc = y - ch
            d.polygon([(cx - hw(yc) + 8, yc), (cx + hw(yc) - 8, yc), (cx + hw(y) - 8, y), (cx - hw(y) + 8, y)], fill=CRM)
            d.ellipse((cx - hw(yc) + 8, yc - 16, cx + hw(yc) - 8, yc + 16), fill=(255, 250, 238))
            d.line([(cx - hw(y) + 10 + (2 * hw(y) - 20) * j / 16, y + 5 * math.sin(j * 1.4 + t * 2)) for j in range(17)], fill=(220, 190, 150), width=6)
    if spoon is not None:
        a = math.radians(spoon); bx = cx + 60 * math.cos(a); by = bot - 120
        d.line((bx, by, cx + 90 * math.cos(a) * .4 + 40, top - 140), fill=(200, 204, 210), width=12)
        d.ellipse((bx - 30, by - 18, bx + 30, by + 18), fill=(200, 204, 210))
    d.line([(cx - 170, top), (cx - 130, bot), (cx + 130, bot), (cx + 170, top)], fill=CREAM, width=9)
    d.ellipse((cx - 170, top - 16, cx + 170, top + 16), outline=CREAM, width=6)
    d.rectangle((cx - 16, bot, cx + 16, 740), fill=CREAM); d.ellipse((cx - 130, 726, cx + 130, 770), fill=CREAM)
    d.line((cx - 140, top + 50, cx - 110, bot - 60), fill=(255, 255, 255, 140), width=10)
    if steam:
        for k in range(3):
            x = cx - 70 + 70 * k; pts = [(x + 16 * math.sin(t * 5 + j * .7 + k), top - 40 - j * 26) for j in range(6)]
            d.line(pts, fill=(255, 255, 255, 170), width=8, joint="curve")
    return L.resize((int(L.width * scale), int(L.height * scale)), Image.LANCZOS)


def kettle():
    """ağzı üst ortada (bottle_pour için) çaydanlık/cezve gibi sıcak su kabı"""
    L = Image.new("RGBA", (300, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((40, 170, 260, 410), 70, fill=(200, 60, 50))
    d.polygon([(130, 10), (170, 10), (190, 200), (110, 200)], fill=(200, 60, 50))
    d.rounded_rectangle((100, 140, 200, 190), 20, fill=(150, 40, 34))
    d.ellipse((90, 250, 210, 330), fill=(240, 220, 200)); f = B(46); d.text((150 - _D.textlength("SU", font=f) / 2, 262), "SU", font=f, fill=(150, 40, 34))
    return L


KET = kettle()


def sugar_spoon(L_img, cx, cy, ang, full=True):
    L = Image.new("RGBA", (360, 120), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.line((10, 60, 220, 60), fill=(200, 204, 210), width=16); d.ellipse((200, 20, 340, 100), fill=(200, 204, 210))
    if full:
        for k in range(14): d.ellipse((215 + (k % 5) * 22, 30 + (k // 5) * 16, 235 + (k % 5) * 22, 50 + (k // 5) * 16), fill=(150, 96, 50))
    paste_c(L_img, L.rotate(ang, expand=True, resample=Image.BICUBIC), cx, cy)


SC = [(0, 3.46), (3.46, 5.37), (5.37, 8.41), (8.41, 10.24), (10.24, 14.76), (14.76, 23.82), (23.82, 34.4)]
CT = 6
if os.environ.get("REEL_SC"):
    SC = [tuple(x) for x in json.load(open(os.environ["REEL_SC"]))]
TOTAL = SC[-1][1]; N = int(TOTAL * FPS)
PX = RW / 2; GY = 1200


def steps(img, lt, l1, l2, s=1, big=150):
    slide(img, 180, l1, B(116), CREAM, lt, 0, s)
    slide(img, 310, l2, B(big), ACC, lt, .2, -s)


def frame(fi):
    t = fi / FPS
    sc, lt = scene_of(SC, t)
    img = background(t)
    bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        paste_c(img, iglass(.8, 0, t, .95, sunk=.8), PX - 240, 1190 + bob)
        paste_c(img, iglass(.7, 1, t, .95, steam=True), PX + 230, 1190 - bob)
        d = ImageDraw.Draw(img)
        f = fit("IRISH COFFEE'DE", B(190)); d.text((RW / 2 - d.textlength("IRISH COFFEE'DE", font=f) / 2, 140), "IRISH COFFEE'DE", font=f, fill=CREAM)
        hook_box(img, 370, "KREMAYI DİREKT DÖKME!", t, size=120)
        slide(img, 590, "KAHVEYE BATAR.", B(140), ACC, t, .4, 1)
        if t > 1.5: xmark(ImageDraw.Draw(img), PX - 240, 1160, 160 * ease((t - 1.5) / .25))
        if t > 1.9: check(ImageDraw.Draw(img), PX + 230, 1100, 110)
        book_badges(img, t, SC, "kitaplar")
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. BARDAĞI SICAK", "SUYLA ISIT.", -1, 200)
        w = ease((lt - .3) / .8) if lt < 1.4 else 1 - ease((lt - 1.4) / .4)
        g = iglass(water=.8 * w, t=t, scale=1.3, steam=w > .3)
        if lt > 1.4: g = g.rotate(-35 * math.sin(min(1, (lt - 1.4) / .5) * math.pi), expand=True, resample=Image.BICUBIC)
        paste_c(img, g, PX, GY + bob * .4)
        bottle_pour(img, KET, (PX + 30, 820), lt, t_in=0, t_tilt=.2, t_back=1.0, t_out=1.2, stream=((PX, 930), WAT))
        pop(img, 1760, "SONRA SUYU DÖK", B(80), INK, lt, 1.3, box=CREAM)
    elif sc == 2:
        steps(img, lt, "2. SICAK KAHVE + ESMER ŞEKER,", "KARIŞTIR, ERİT.", 1, 170)
        c = .75 * ease(lt / .9)
        stir = lt > 1.9
        paste_c(img, iglass(c, 0, t, 1.3, steam=True, spoon=(lt * 600) if stir else None), PX, GY + bob * .4)
        if lt < .9:
            ImageDraw.Draw(img).line([(PX + 20, 640), (PX + 10, GY - 100)], fill=COF, width=20)
        elif lt < 1.9:
            u = (lt - .9) / 1.0
            sugar_spoon(img, PX + 120, 820, -30 * ease(u * 2), full=u < .45)
            if u > .3:
                d = ImageDraw.Draw(img); rr = random.Random(int(lt * 10))
                for k in range(10):
                    x = PX + 40 + rr.uniform(-40, 40); y = 860 + ((u - .3) * 900 + k * 40) % 300
                    d.ellipse((x - 7, y - 7, x + 7, y + 7), fill=(150, 96, 50))
    elif sc == 3:
        steps(img, lt, "3. İRLANDA VİSKİSİNİ", "EKLE.", -1, 220)
        paste_c(img, iglass(.75 + .1 * ease((lt - .4) / .9), 0, t, 1.3, steam=True), PX, GY + bob * .4)
        bottle_pour(img, WHISKY, (PX + 30, 820), lt, t_in=0, t_tilt=.2, t_back=1.2, t_out=1.4, stream=((PX, 930), (196, 120, 44)))
    elif sc == 4:
        steps(img, lt, "4. BARMEN NOTU: KREMAYI ÇALKALA,", "KAŞIĞIN SIRTINDAN DÖK.", 1, 140)
        if lt < 1.9:
            a = 20 * math.sin(lt * 24) if lt > .3 else 0
            paste_c(img, jar(.35, CRM, 0, True, t * 4, 1.3, (40, 90, 50)).rotate(a, expand=True, resample=Image.BICUBIC), PX + 26 * math.sin(lt * 24) * (lt > .3), 1150)
            pop(img, 1700, "HAFİF ÇIRP, AKIŞKAN KALSIN", B(76), INK, lt, .5, box=CREAM)
        else:
            u = ease((lt - 2.3) / 2.0)
            paste_c(img, iglass(.85, u, t, 1.3, steam=True), PX, GY + bob * .4)
            # ters kaşık: bardağın ağzının hemen üstünde
            sp = Image.new("RGBA", (420, 120), (0, 0, 0, 0)); sd = ImageDraw.Draw(sp)
            sd.line((200, 60, 410, 40), fill=(200, 204, 210), width=16); sd.chord((60, 20, 220, 110), 180, 360, fill=(214, 218, 224))
            paste_c(img, sp, PX + 80, GY - 470)
            if lt < 4.3:
                j = jar(.3 * (1 - u), CRM, 0, False, t, 1.0).rotate(115, expand=True, resample=Image.BICUBIC)
                paste_c(img, j, PX - 10, GY - 720)
                d = ImageDraw.Draw(img)
                d.line([(PX - 40, GY - 640), (PX - 20, GY - 520)], fill=CRM, width=14)
                for s_ in (-1, 1): d.line([(PX - 20 + s_ * 70, GY - 470), (PX - 20 + s_ * 110, GY - 400)], fill=CRM, width=10)
    elif sc == 5:
        slide(img, 170, "NEDEN?", B(160), CREAM, lt, 0, -1)
        pop(img, 390, "ŞEKERLİ KAHVE KREMAYI TAŞIR!", B(104), ACC, lt, .35, rot=-2, pulse=.02)
        paste_c(img, iglass(.8, 0, t, .78, sunk=.8), PX - 230, 830 + bob)
        paste_c(img, iglass(.7, 1, t, .78, steam=True), PX + 230, 830 - bob)
        d = ImageDraw.Draw(img)
        if lt > .8: xmark(d, PX - 230, 820, 120 * ease((lt - .8) / .25))
        if lt > 1.1: check(d, PX + 230, 760, 100)
        if lt > 1.5:
            pn = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); ImageDraw.Draw(pn).rounded_rectangle((30, 1200, RW - 30, 1660), 30, fill=BG + (int(240 * ease((lt - 1.5) / .3)),)); img.alpha_composite(pn)
        fade_lines(img, 1235, ["Hafif çırpılan krema hafifler; şekerli", "kahve de onu taşır. Kaşık akışı", "yavaşlatır, krema üstte kalır.",
                               "Kahveyi kremanın içinden iç."], lt, 1.6, step=1.6, size=56)
    else:
        cta_kitaplar(img, lt, ai=True)
        g = iglass(.7, 1, t, .32)
        for i in range(3):
            x = (lt * 200 + i * 420) % (RW + 300) - 150
            paste_c(img, g.rotate(10 * math.sin(t * 3 + i), expand=True, resample=Image.BICUBIC), x, 1800 + 14 * math.sin(t * 4 + i))
        return punch(img, lt)
    book_badges(img, t, SC, "kitaplar")
    return punch(img, lt)


if render(frame, N, FR, OUT, None, ONLY):
    A = Audio(TOTAL)
    A.put("kapak", .2, .4, .5); A.put("pop", 1.5, .3, .5)
    for a, _ in SC[1:]: A.put("vuus", a, .4, .5)
    for a, _ in SC[1:6]: A.put("pop", a + .25, .25, .4)
    A.put("dokme", SC[1][0] + .4, .8, .5)
    A.put("dokme", SC[2][0] + .1, .8, .5); A.put("kadeh", SC[2][0] + 2.0, .4, .4); A.put("kadeh", SC[2][0] + 2.4, .4, .3)
    A.put("dokme", SC[3][0] + .4, .8, .5)
    A.put("kapak", SC[4][0] + .1, .4, .5); A.put("calkalama", SC[4][0] + .3, 1.5, .5); A.put("dokme", SC[4][0] + 2.3, 1.6, .4)
    A.put("pop", SC[5][0] + .35, .3, .6); A.put("kadeh", SC[5][0] + 1.0, .4, .4)
    for i in range(4): A.put("pop", SC[5][0] + 1.6 + 1.6 * i, .2, .3)
    A.put("pop", SC[CT][0] + .3, .3, .5); A.put("pop", SC[CT][0] + 1.4, .3, .55)
    A.finish(f"{FR}/audio.wav", "muzik")
    encode(FR, f"{FR}/audio.wav", OUT)
    print("ok", OUT, N, "frames", round(TOTAL, 1), "s; durağan kare:", stillness(FR))
