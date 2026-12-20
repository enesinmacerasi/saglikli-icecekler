"""Reels 22 (KİTAP, 12 Aralık 21:00): Kalimotxo – 'İSPANYOLLAR ŞARABA KOLA KATAR!'
Bilgi: Wikipedia 'Kalimotxo' (kırmızı şarap + kola, Bask Bölgesi klasiği; adı 1972'de Algorta'daki bir festivalde kondu;
'stir together over plenty of ice'); tastingtable.com (1972 Bask festivali, şarap ekşimiş, kolayla kurtarılmış; ucuz kırmızı, buzla;
İspanya'da 'tapas kadar yaygın'); matadornetwork.com (12 Ağustos 1972, Algorta Eski Liman, bozuk şarap + Coca-Cola; gençlerin hafta sonu içkisi).
Köken hikâyesi 'rivayete göre'. Ölçü/oran YOK (eşit miktar da söylenmez). Kapanış cta_yilbasi (normal, yapay zeka günü değil); ses r22."""
import sys, os, json
from reelfx import *
from bold import art_bottle, art_wheel
from reel_cta import cta_yilbasi
from reel_glass import glass, ice

OUT = sys.argv[1] if len(sys.argv) > 1 else "reel_kalimotxo.mp4"
ONLY = [float(a) for a in sys.argv[2:]]
FR = "reel22_frames"
BG = (52, 18, 26); ACC = (255, 196, 90); RED = (214, 34, 44)
WINE = (128, 22, 44); KALI = (78, 20, 26); COLA = (74, 34, 22)
WB = down(art_bottle((70, 20, 30), glass=(60, 80, 50), label="ŞARAP", cap=(120, 20, 40), h=560))
COB = down(art_bottle(COLA, glass=(120, 70, 50), label="KOLA", label_col=(214, 34, 44), cap=(214, 34, 44), h=440, round_=True))
LW = down(art_wheel((220, 200, 40), (246, 230, 90), (255, 246, 170), r=90, seg=10, seed=3))

rs = random.Random(11)
BUB = [(rs.uniform(0, RW), rs.uniform(0, RH), rs.uniform(4, 12), rs.randint(50, 140), rs.uniform(60, 160)) for _ in range(90)]
FLAGS = [(rs.uniform(0, RW), rs.uniform(-RH, 0), rs.uniform(-.6, .6), rs.choice([(214, 34, 44), (246, 234, 214), (40, 120, 60)])) for _ in range(26)]


def background(t, confetti=False):
    img = Image.new("RGBA", (RW, RH), BG + (255,))
    d = ImageDraw.Draw(img)
    for (x, y, r, a, sp) in BUB:
        yy = (y - t * sp) % RH; xx = x + 18 * math.sin(t * 1.5 + y)
        d.ellipse((xx - r, yy - r, xx + r, yy + r), outline=(255, 200, 170, a), width=3)
    if confetti:  # festival flamaları (Bask renkleri: kırmızı, beyaz, yeşil)
        for (x, y, a, c) in FLAGS:
            yy = (y + t * 260) % (RH + 200) - 100; xx = x + 40 * math.sin(t * 2 + x)
            ang = a + t * 2
            pts = [(xx + 22 * math.cos(ang + k * 2.1), yy + 22 * math.sin(ang + k * 2.1)) for k in range(3)]
            d.polygon(pts, fill=c + (200,))
    return img


SC = [(0, 3.63), (3.63, 6.11), (6.11, 10.17), (10.17, 14.25), (14.25, 25.21), (25.21, 34.79)]
CT = 5
if os.environ.get("REEL_SC"):
    SC = [tuple(x) for x in json.load(open(os.environ["REEL_SC"]))]
TOTAL = SC[-1][1]; N = int(TOTAL * FPS)
PX = RW / 2; GX, GY = PX - 30, 1130


def steps(img, lt, l1, l2, s=1, big=150):
    slide(img, 180, l1, B(120), CREAM, lt, 0, s)
    slide(img, 310, l2, B(big), ACC, lt, .2, -s)


def frame(fi):
    t = fi / FPS
    sc, lt = scene_of(SC, t)
    img = background(t, confetti=(sc == 4))
    bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        g = glass(.85, KALI, 6, t, tall=True, scale=1.35 * (1 + .02 * math.sin(t * 4)), bubbles=True)
        paste_c(img, g.rotate(2 * math.sin(t * 2.5), expand=True, resample=Image.BICUBIC), PX, 1300 + bob)
        paste_c(img, WB.rotate(14 + 6 * math.sin(t * 2), expand=True, resample=Image.BICUBIC), PX - 340, 1250 - bob)
        paste_c(img, COB.rotate(-14 - 6 * math.sin(t * 2), expand=True, resample=Image.BICUBIC), PX + 340, 1300 + bob)
        d = ImageDraw.Draw(img)
        f = fit("İSPANYOLLAR", B(190)); d.text((RW / 2 - d.textlength("İSPANYOLLAR", font=f) / 2, 150), "İSPANYOLLAR", font=f, fill=CREAM)
        hook_box(img, 370, "ŞARABA KOLA", t, size=190)
        slide(img, 610, "KATAR!", B(190), ACC, t, .25, 1)
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. BARDAĞI AĞZINA KADAR", "BUZLA DOLDUR.", -1, 160)
        n = min(6, int(lt / .3))
        paste_c(img, glass(0, n_ice=n, t=t, tall=True, scale=1.3), GX, GY + bob * .5)
        d = ImageDraw.Draw(img)
        if n < 6:
            y = 560 + 420 * ((lt % .3) / .3) ** 2
            ice(d, GX + 60 * math.sin(n * 2), y, 46, lt * 6)
        pop(img, 1640, "BOL BUZ", B(76), INK, lt, 1.0, box=CREAM)
    elif sc == 2:
        steps(img, lt, "2. ÖNCE UCUZ BİR", "KIRMIZI ŞARAP.", 1, 160)
        paste_c(img, glass(.42 * ease((lt - .5) / 1.6), WINE, 6, t=t, tall=True, scale=1.3), GX, GY + bob * .5)
        bottle_pour(img, WB, (GX + 30, 800), lt, t_in=.0, t_tilt=.3, t_back=2.2, t_out=2.5, stream=((GX + 10, GY - 180), WINE))
        pop(img, 1640, "PAHALI ŞARABINI HARCAMA", B(70), INK, lt, 1.6, box=CREAM)
    elif sc == 3:
        steps(img, lt, "3. ÜSTÜNE BUZ GİBİ KOLA,", "1 KEZ KARIŞTIR.", -1, 160)
        u = ease((lt - .3) / 1.6)
        col = WINE if u < .3 else KALI
        paste_c(img, glass(.42 + .43 * u, col, 6, t=t, tall=True, scale=1.3, bubbles=u > .2), GX, GY + bob * .5)
        if lt < 2.4:
            bottle_pour(img, COB, (GX + 30, 760), lt, t_in=.0, t_tilt=.3, t_back=1.9, t_out=2.3, stream=((GX + 10, GY - 200), COLA))
        else:
            d = ImageDraw.Draw(img); a = (lt - 2.4) * 8; sx = GX + 30 * math.cos(a)
            d.line((sx, 560, sx - 6, 1200), fill=(200, 200, 205), width=12)
        pop(img, 1640, "GAZ KAÇMASIN, BİR KEZ YETER", B(66), INK, lt, 2.6, box=CREAM)
    elif sc == 4:
        slide(img, 170, "NEDEN KOLA?", B(150), CREAM, lt, 0, -1)
        pop(img, 400, "ŞARAP EKŞİ ÇIKMIŞ!", B(130), ACC, lt, .35, rot=-2, pulse=.02)
        g = glass(.85, KALI, 6, t, tall=True, scale=.95, bubbles=True).rotate(4 * math.sin(t * 2), expand=True, resample=Image.BICUBIC)
        paste_c(img, g, PX + 180, 860 + bob)
        paste_c(img, WB.rotate(-8 + 4 * math.sin(t * 3), expand=True, resample=Image.BICUBIC), PX - 200, 860 - bob)
        if lt > 1.1:
            pn = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); ImageDraw.Draw(pn).rounded_rectangle((30, 1180, RW - 30, 1640), 30, fill=BG + (int(240 * ease((lt - 1.1) / .3)),)); img.alpha_composite(pn)
        fade_lines(img, 1210, ["Rivayete göre 1972'de Bask Bölgesi'ndeki", "bir festivalde şarap ekşi çıkmış.", "Gençler onu kolayla kurtarmış.",
                               "Adı: Kalimotxo (okunuşu: kalimoço).", "Bugün İspanya'da partilerin klasiği."], lt, 1.2, step=1.7, size=48)
    else:
        cta_yilbasi(img, lt)
        g = glass(.85, KALI, 3, t, scale=.34, tall=True)
        for i in range(3):
            x = (lt * 200 + i * 420) % (RW + 300) - 150
            paste_c(img, g.rotate(10 * math.sin(t * 3 + i), expand=True, resample=Image.BICUBIC), x, 1790 + 14 * math.sin(t * 4 + i))
    return punch(img, lt)


if render(frame, N, FR, OUT, None, ONLY):
    A = Audio(TOTAL)
    A.put("kadeh", .1, .4, .4); A.put("pop", .35, .3, .5); A.put("pop", .6, .3, .5)
    for a, _ in SC[1:]: A.put("vuus", a, .4, .5)
    for a, _ in SC[1:5]: A.put("pop", a + .25, .25, .4)
    for k in range(6): A.put("buz", SC[1][0] + .1 + k * .3, .25, .5)
    A.put("dokme", SC[2][0] + .5, 1.6, .7); A.put("dokme", SC[3][0] + .4, 1.4, .7)
    A.put("pop", SC[4][0] + .35, .3, .6)
    for i in range(5): A.put("pop", SC[4][0] + 1.2 + 1.7 * i, .2, .3)
    A.put("pop", SC[CT][0] + .5, .3, .55)
    A.finish(f"{FR}/audio.wav", "muzik_yilbasi")
    encode(FR, f"{FR}/audio.wav", OUT)
    print("ok", OUT, N, "frames", round(TOTAL, 1), "s; durağan kare:", stillness(FR))
