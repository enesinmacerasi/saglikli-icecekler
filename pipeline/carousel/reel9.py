"""Reels 9 (KİTAP, yapay zeka günü, barmen notu): Rom Punch – "PUNCH'A KÜP BUZ ATMA!" 1080x1920, 30 fps.
Barmen notu: punch kasesine küp buz değil tek büyük blok buz; yüzeyi az olduğu için yavaş erir, punch sulanmaz
(Difford's Guide punch ipuçları, Imbibe 'Making and Serving Perfect Punch', Tasting Table 'bigger ice for big batch').
Tarif: eski Karayip kafiyesi 1 ekşi, 2 tatlı, 3 sert, 4 hafif (Planter's/rum punch). Kapanış cta_yilbasi(ai=True)."""
import sys
from reelfx import *
from bold import art_bottle, art_wheel
from reel_cta import cta_yilbasi

OUT = sys.argv[1] if len(sys.argv) > 1 else "reel_punch.mp4"
ONLY = [float(a) for a in sys.argv[2:]]
FR = "reel9_frames"
BG = (18, 52, 40); ACC = (246, 196, 84); RED = (214, 34, 44)
PUN = (214, 96, 52); PUN_L = (240, 140, 80)
LEMJ = (246, 226, 120); SYR = (240, 236, 220); WATER = (196, 224, 240); ICE = (214, 238, 250)
LIM_R, LIM, LIM_L = (60, 140, 50), (150, 210, 90), (210, 240, 160)

ROM = down(art_bottle((150, 76, 30), glass=(200, 150, 90), label="ROM", cap=(40, 30, 20), h=560))
LIMW = down(art_wheel(LIM_R, LIM, LIM_L, r=60, seg=10, seed=3))
LIMBIG = down(art_wheel(LIM_R, LIM, LIM_L, r=520, seg=12, seed=8))


def cup(col):
    """su bardağı (ölçü), içi dolu; ağzı üstte"""
    L = Image.new("RGBA", (170, 230), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.polygon([(18, 40), (152, 40), (140, 216), (30, 216)], fill=col)
    d.line([(10, 10), (30, 220), (140, 220), (160, 10)], fill=CREAM, width=8)
    d.line((40, 60, 48, 190), fill=(255, 255, 255, 150), width=8)
    return L


def bowl(level=0.0, col=PUN, t=0.0, block=0.0, cubes=0, melt=0.0, limes=False, scale=1.0, slosh=0.0):
    """punch kasesi: level 0..1, block = blok buzun düşüş ilerlemesi (0 yok, 1 yerinde), cubes = küçük küp sayısı"""
    Wd, Hd = 640, 470
    L = Image.new("RGBA", (Wd, Hd), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    top, bot = 150, 390
    shape = [(30, top)] + [(30 + 580 * i / 40, top + (bot - top) * math.sin(math.pi * i / 40) ** .6) for i in range(41)] + [(610, top)]
    if level > .01:
        m = Image.new("L", (Wd, Hd), 0); ImageDraw.Draw(m).polygon(shape, fill=255)
        liq = Image.new("RGBA", (Wd, Hd), (0, 0, 0, 0)); ld = ImageDraw.Draw(liq)
        lt_ = bot - (bot - top - 10) * level
        wob = [lt_ + slosh * 10 * math.sin(t * 12 + k) for k in range(2)]
        ld.polygon([(0, wob[0]), (Wd, wob[1]), (Wd, Hd), (0, Hd)], fill=col)
        ld.line([(0, wob[0]), (Wd, wob[1])], fill=tuple(min(255, c + 40) for c in col[:3]), width=10)
        L.paste(liq, (0, 0), Image.composite(liq, Image.new("RGBA", (Wd, Hd), (0, 0, 0, 0)), m).split()[3])
        d = ImageDraw.Draw(L); surf = lt_
    else:
        surf = bot
    if block > 0:
        by = -260 + (surf - 70 + 260) * min(1, block) + 6 * math.sin(t * 3)
        d.rounded_rectangle((200, by, 440, by + 150), 22, fill=ICE + (235,), outline=(255, 255, 255), width=5)
        d.line((225, by + 25, 300, by + 25), fill=(255, 255, 255), width=8); d.line((225, by + 25, 225, by + 90), fill=(255, 255, 255), width=8)
    rr = random.Random(9)
    for i in range(cubes):
        s = 58 * (1 - .7 * melt); x = 90 + rr.uniform(0, 400); y = surf - 30 + rr.uniform(-8, 20) + 5 * math.sin(t * 4 + i)
        d.rounded_rectangle((x, y, x + s, y + s), 10, fill=ICE + (230,), outline=(255, 255, 255), width=4)
    if limes:
        for i, x in enumerate((130, 470)):
            lw = LIMW.rotate(t * 30 + i * 90, expand=True); L.alpha_composite(lw, (int(x - lw.width / 2), int(surf - lw.height / 2 + 4 * math.sin(t * 3 + i))))
        d = ImageDraw.Draw(L)
    d.line(shape, fill=CREAM, width=10)
    d.line([(30, top), (610, top)], fill=CREAM, width=6)
    d.rectangle((280, bot - 4, 360, bot + 40), fill=CREAM); d.rounded_rectangle((200, bot + 36, 440, bot + 60), 12, fill=CREAM)
    d.arc((70, top + 30, 300, bot + 20), 110, 160, fill=(255, 255, 255, 150), width=12)
    return L.resize((int(Wd * scale), int(Hd * scale)), Image.LANCZOS) if scale != 1 else L


rs = random.Random(7)
SNOW = [(rs.uniform(0, RW), rs.uniform(0, RH), rs.uniform(3, 8), rs.randint(60, 170), rs.uniform(40, 120)) for _ in range(110)]


def background(t, lime=True):
    img = Image.new("RGBA", (RW, RH), BG + (255,)); d = ImageDraw.Draw(img)
    if lime:
        ob = LIMBIG.rotate(t * 8, resample=Image.BICUBIC)
        img.alpha_composite(ob, (int(-ob.width * .62), int(1700 - ob.height / 2)))
    d = ImageDraw.Draw(img)
    for (x, y, r, a, sp) in SNOW:
        yy = (y + t * sp) % RH; xx = x + 20 * math.sin(t + y)
        d.ellipse((xx - r, yy - r, xx + r, yy + r), fill=(255, 255, 255, a))
    return img


SC = [(0, 2.0), (2.0, 3.8), (3.8, 5.6), (5.6, 7.5), (7.5, 9.4), (9.4, 11.4), (11.4, 15.2), (15.2, 19.6)]
CT = 7
TOTAL = SC[-1][1]; N = int(TOTAL * FPS)
PX = RW / 2; GX, GY = PX, 1180
RIM = (GX + 40, 780)
LV = [0, .12, .32, .62, .9]
COLS = [LEMJ, (246, 214, 150), (226, 150, 80), PUN]


def frame(fi):
    t = fi / FPS
    sc, lt = scene_of(SC, t)
    img = background(t, lime=sc != CT)
    bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        g = bowl(.9, PUN, t, block=1, limes=True, scale=1.45 * (1 + .02 * math.sin(t * 4)))
        paste_c(img, g.rotate(2 * math.sin(t * 2.5), expand=True, resample=Image.BICUBIC), PX, 1230 + bob)
        d = ImageDraw.Draw(img)
        f = fit("PUNCH'A", B(210)); d.text((RW / 2 - d.textlength("PUNCH'A", font=f) / 2, 160), "PUNCH'A", font=f, fill=CREAM)
        hook_box(img, 420, "KÜP BUZ ATMA!", t, size=200)
        return punch(img, lt)
    if 1 <= sc <= 4:
        i = sc - 1
        top = ["1 ÖLÇÜ EKŞİ:", "2 ÖLÇÜ TATLI:", "3 ÖLÇÜ SERT:", "4 ÖLÇÜ HAFİF:"][i]
        big = ["1 SU BARDAĞI LİMON SUYU", "2 SU BARDAĞI ŞEKER ŞURUBU", "3 SU BARDAĞI ROM", "4 SU BARDAĞI SOĞUK SU"][i]
        slide(img, 180, top, B(120), CREAM, lt, 0, -1 if i % 2 == 0 else 1)
        slide(img, 320, big, B(120), ACC, lt, .2, 1 if i % 2 == 0 else -1)
        u = ease((lt - .6) / 1.0)
        paste_c(img, bowl(LV[i] + (LV[i + 1] - LV[i]) * u, COLS[i], t, slosh=.7, scale=1.4), GX, GY + bob * .5)
        pourer = ROM if i == 2 else cup([LEMJ, SYR, None, WATER][i])
        bottle_pour(img, pourer, RIM, lt, t_in=.0, t_tilt=.3, t_back=1.5, t_out=1.75, ang_max=125 if i == 2 else 105,
                    stream=((GX + 20, GY - 30), [LEMJ, SYR, (200, 120, 60), WATER][i]))
        if i == 0: pop(img, 1650, "10 KİŞİLİK", B(80), INK, lt, .7, box=CREAM)
        if i == 3: pop(img, 1650, "+ BİRKAÇ DAMLA BİTTER", B(70), INK, lt, .8, box=CREAM)
    elif sc == 5:
        slide(img, 180, "SON: BUZ.", B(130), CREAM, lt, 0, -1)
        slide(img, 320, "TEK BÜYÜK BLOK.", B(150), ACC, lt, .2, 1)
        sp = 1.0 if lt < .9 else 0.0
        paste_c(img, bowl(.9, PUN, t, block=ease((lt - .3) / .5), limes=lt > 1.1, slosh=1.2 if .8 < lt < 1.4 else .2, scale=1.4), GX, GY + bob * .5)
        d = ImageDraw.Draw(img)
        if .75 < lt < 1.2:
            rr = random.Random(int(t * 30))
            for _ in range(10):
                x = GX + rr.uniform(-200, 200); y = GY - 120 - rr.uniform(0, 160) * (1.2 - lt) * 2; r = rr.uniform(6, 12)
                d.ellipse((x - r, y - r, x + r, y + r), fill=PUN_L)
        pop(img, 1650, "MUSKAT RENDESİ, LİME DİLİMİ", B(64), INK, lt, 1.1, box=CREAM)
    elif sc == 6:
        slide(img, 160, "NEDEN KÜP DEĞİL?", B(130), CREAM, lt, 0, -1)
        m = .55 * ease((lt - .4) / 2.2)
        a = bowl(.9 - .0 * m, tuple(int(c + (220 - c) * .45 * m) for c in PUN), t, cubes=7, melt=m, scale=.72, slosh=.3)
        b = bowl(.9, PUN, t, block=1, scale=.72, slosh=.3)
        paste_c(img, a, 280, 720 + bob); paste_c(img, b, 800, 720 - bob)
        d = ImageDraw.Draw(img)
        for x, lab, col in ((280, "KÜP: HEMEN ERİR", (240, 150, 140)), (800, "BLOK: YAVAŞ ERİR", (190, 230, 150))):
            f = B(64); d.text((x - d.textlength(lab, font=f) / 2, 920), lab, font=f, fill=col)
        pop(img, 1090, "BÜYÜK BUZ = SULANMAYAN PUNCH", B(80), INK, lt, .9, box=ACC)
        if lt > 1.3:
            pn = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); ImageDraw.Draw(pn).rounded_rectangle((30, 1200, RW - 30, 1470), 30, fill=BG + (int(235 * ease((lt - 1.3) / .3)),)); img.alpha_composite(pn)
        fade_lines(img, 1220, ["Küçük küplerin yüzeyi çok, hızla erir;", "punch çabucak sulanır, tadı kaçar.", "Blok buz: akşamdan saklama kabında su dondur."], lt, 1.4, size=44, gap=78)
    else:
        cta_yilbasi(img, lt, ai=True)
        g = bowl(.9, PUN, t, block=1, scale=.4)
        for i in range(3):
            x = (lt * 220 + i * 420) % (RW + 300) - 150
            paste_c(img, g.rotate(10 * math.sin(t * 3 + i), expand=True, resample=Image.BICUBIC), x, 1640 + 20 * math.sin(t * 4 + i))
    return punch(img, lt)


if render(frame, N, FR, OUT, None, ONLY):
    A = Audio(TOTAL)
    A.put("buz", .2, .6, .6); A.put("pop", .9, .3, .5)
    for a, _ in SC[1:]: A.put("vuus", a, .4, .5)
    for a, _ in SC[1:7]: A.put("pop", a + .25, .25, .4)
    for a, _ in SC[1:5]: A.put("dokme", a + .55, 1.0, .7)
    A.put("buz", SC[5][0] + .7, .8, .9); A.put("plop", SC[5][0] + .8, .4, .6)
    A.put("buz", SC[6][0] + .5, .6, .4); A.put("pop", SC[6][0] + .9, .3, .5)
    for i in range(3): A.put("pop", SC[6][0] + 1.4 + .5 * i, .2, .3)
    A.put("pop", SC[CT][0] + 1.6, .3, .55)
    A.finish(f"{FR}/audio.wav", "muzik_yilbasi")
    encode(FR, f"{FR}/audio.wav", OUT)
    print("ok", OUT, N, "frames", round(TOTAL, 1), "s; durağan kare:", stillness(FR))
