"""Reels 18 (KİTAP, 11 Aralık 21:00, yapay zeka günü / barmen notu): Viski kola sürahisi – 'PARTİDE VİSKİ KOLAYI SÜRAHİDE KARIŞTIRMA!'
Barmen notu: sürahiye sadece viski (soğuk dursun); buz ve kola servis anında bardağa. Neden: kola beklerse gazı kaçar, buz sürahide
erirse bütün sürahi sulanır. Kaynak: foodrepublic.com (gazlıları batch'e önceden ekleme; 'add the lime juice and Coke at the last minute'),
thedailymeal.com (gazlı kısım servisten hemen önce, yoksa 'go flat'), tastingtable.com 2025 (gazlılar servis anında; buz servisten çok önce değil).
Ölçü yok; kapanış cta_yilbasi(ai=True); ses r18 (tek parça)."""
import sys, os, json
from reelfx import *
from bold import art_bottle
from reel_cta import cta_yilbasi
from reel_glass import glass, jug, ice

OUT = sys.argv[1] if len(sys.argv) > 1 else "reel_viski_kola.mp4"
ONLY = [float(a) for a in sys.argv[2:]]
FR = "reel18_frames"
BG = (44, 20, 16); ACC = (255, 196, 90); RED = (214, 34, 44)
WH = (204, 124, 40); COLA = (74, 34, 22)

WHB = down(art_bottle(WH, glass=(230, 190, 140), label="VİSKİ", cap=(30, 30, 30), h=400))
COB = down(art_bottle(COLA, glass=(120, 70, 50), label="KOLA", label_col=(214, 34, 44), cap=(214, 34, 44), h=440, round_=True))

rs = random.Random(7)
BUB = [(rs.uniform(0, RW), rs.uniform(0, RH), rs.uniform(4, 12), rs.randint(50, 140), rs.uniform(60, 160)) for _ in range(90)]


def background(t, fizz=1.0):
    img = Image.new("RGBA", (RW, RH), BG + (255,))
    d = ImageDraw.Draw(img)
    for (x, y, r, a, sp) in BUB:  # yükselen kola kabarcıkları
        yy = (y - t * sp) % RH; xx = x + 18 * math.sin(t * 1.5 + y)
        d.ellipse((xx - r, yy - r, xx + r, yy + r), outline=(255, 210, 160, int(a * fizz)), width=3)
    return img


SC = [(0, 2.96), (2.96, 4.98), (4.98, 7.93), (7.93, 10.49), (10.49, 14.97), (14.97, 22.42), (22.42, 28.89), (28.89, 34.4)]
CT = 7
if os.environ.get("REEL_SC"):
    SC = [tuple(x) for x in json.load(open(os.environ["REEL_SC"]))]
TOTAL = SC[-1][1]; N = int(TOTAL * FPS)
PX = RW / 2; GX, GY = PX - 30, 1130
RIM = (GX + 30, 860)


def steps(img, lt, l1, l2, s=1, big=150):
    slide(img, 180, l1, B(120), CREAM, lt, 0, s)
    slide(img, 310, l2, B(big), ACC, lt, .2, -s)


def flat_jug(img, t, lt):
    """kanca: kolalı sürahi (gazı kaçmış, kabarcıksız) + kırmızı çarpı"""
    j = jug(.85, COLA, 3, t, 1.5).rotate(3 * math.sin(t * 3), expand=True, resample=Image.BICUBIC)
    paste_c(img, j, PX - 150, 1230)
    paste_c(img, glass(.85, COLA, 6, t, scale=.9, bubbles=True, tall=True), PX + 270, 1300 + 8 * math.sin(t * 4))
    if lt > .6:
        k = ease((lt - .6) / .25); d = ImageDraw.Draw(img); cx, cy, r = PX - 150, 1230, 260 * k
        d.line((cx - r, cy - r, cx + r, cy + r), fill=RED, width=34); d.line((cx - r, cy + r, cx + r, cy - r), fill=RED, width=34)


def frame(fi):
    t = fi / FPS
    sc, lt = scene_of(SC, t)
    img = background(t)
    bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        flat_jug(img, t, t)
        d = ImageDraw.Draw(img)
        f = fit("PARTİDE VİSKİ KOLAYI", B(150)); d.text((RW / 2 - d.textlength("PARTİDE VİSKİ KOLAYI", font=f) / 2, 150), "PARTİDE VİSKİ KOLAYI", font=f, fill=CREAM)
        slide(img, 320, "SÜRAHİDE", B(140), ACC, t, .15, 1)
        hook_box(img, 490, "KARIŞTIRMA!", t, size=190)
        return img
    if sc == 1:
        steps(img, lt, "1. SÜRAHİYE", "SADECE VİSKİ.", -1, 170)
        paste_c(img, jug(.5 * ease((lt - .4) / 1.2), WH, 0, t, 1.4), GX, GY + bob * .5)
        bottle_pour(img, WHB, (GX + 20, 820), lt, t_in=.0, t_tilt=.25, t_back=1.5, t_out=1.8, stream=((GX + 10, GY - 80), WH))
        pop(img, 1580, "KOLA YOK, BUZ YOK", B(70), INK, lt, .9, box=CREAM)
    elif sc == 2:
        steps(img, lt, "2. SÜRAHİYİ", "BUZDOLABINA KALDIR.", 1, 140)
        # buzdolabı kapısı içi: raf çizgileri
        d = ImageDraw.Draw(img)
        d.rounded_rectangle((160, 560, 920, 1620), 40, fill=(214, 232, 240), outline=CREAM, width=10)
        for y in (900, 1300): d.line((190, y, 890, y), fill=(170, 196, 210), width=10)
        k = ease(lt / .7)
        paste_c(img, jug(.5, WH, 0, t, 1.1, frost=min(1, lt / 1.5)), GX + (1 - k) * 700, 1080, shadow=False)
        pop(img, 1500, "SOĞUK DURSUN", B(80), INK, lt, .9, box=ACC)
    elif sc == 3:
        steps(img, lt, "3. BUZU SÜRAHİYE DEĞİL,", "BARDAKLARA KOY.", -1, 150)
        paste_c(img, jug(.5, WH, 0, t, .9, frost=1), 240, 1150 + bob * .5)
        n = min(6, int(lt / .3))
        paste_c(img, glass(0, n_ice=n, t=t, tall=True, scale=1.1), 700, GY + 20 + bob * .5)
        d = ImageDraw.Draw(img)
        if n < 6:
            y = 560 + 420 * ((lt % .3) / .3) ** 2
            ice(d, 700 + 50 * math.sin(n * 2), y, 44, lt * 6)
    elif sc == 4:
        steps(img, lt, "4. VİSKİYİ DÖK,", "KOLA EN SON!", 1, 170)
        lv = .3 * ease((lt - .2) / .8) + .55 * ease((lt - 2.2) / 1.4)
        col = WH if lt < 2.2 else COLA
        paste_c(img, glass(lv, col, 6, t, tall=True, scale=1.25, bubbles=lt > 2.2), GX, GY + bob * .5)
        bottle_pour(img, COB, (GX + 30, 760), lt, t_in=1.6, t_tilt=1.9, t_back=3.6, t_out=4.0, stream=((GX + 10, GY - 160), COLA))
        if lt < 1.6:
            paste_c(img, jug(.5, WH, 0, t, .8, frost=1).rotate(-40 * ease(lt / .4) + 40 * ease((lt - 1.2) / .3), expand=True), GX + 260, 780)
        pop(img, 1640, "SERVİS ANINDA, BARDAKTA", B(70), INK, lt, 2.4, box=CREAM)
    elif sc == 5:
        slide(img, 170, "NEDEN?", B(160), CREAM, lt, 0, -1)
        pop(img, 400, "KOLA BEKLERSE GAZI KAÇAR!", B(110), ACC, lt, .35, rot=-2, pulse=.02)
        j = jug(.85, COLA, 3, t, .95)
        paste_c(img, j, PX - 200, 860 + bob)
        paste_c(img, glass(.85, COLA, 6, t, scale=.7, bubbles=True, tall=True), PX + 220, 880 - bob)
        if lt > 1.1:
            pn = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); ImageDraw.Draw(pn).rounded_rectangle((30, 1200, RW - 30, 1600), 30, fill=BG + (int(240 * ease((lt - 1.1) / .3)),)); img.alpha_composite(pn)
        fade_lines(img, 1235, ["Kola sürahide beklerse gazı kaçar,", "içki yavanlaşır. Buz sürahide erirse", "bütün sürahi sulanır. Sürahide sadece",
                               "soğuk viski; buz ve kola servis anında", "bardağa."], lt, 1.2, step=.9, size=48)
    elif sc == 6:
        slide(img, 160, "KİTAPTAKİ BAR NOTLARINDAN", B(110), CREAM, lt, 0, 1)
        slide(img, 280, "SADECE BİRİ.", B(130), ACC, lt, .2, -1)
        paste_c(img, jug(.5, WH, 0, t, 1.0, frost=1).rotate(3 * math.sin(t * 3), expand=True, resample=Image.BICUBIC), PX - 250, 1000 + bob)
        for i in range(3):
            if lt > .5 + .25 * i:
                k = ease((lt - .5 - .25 * i) / .3)
                paste_c(img, glass(.85, COLA, 4, t + i, scale=.6, bubbles=True, tall=True), 600 + i * 160, 1080 + (1 - k) * 300 - 10 * math.sin(t * 4 + i))
        pop(img, 1520, "10 KİŞİLİK TARİFLER VE ÖLÇÜLER", B(64), INK, lt, 1.0, box=CREAM)
        pop(img, 1640, "KALABALIĞA KOKTEYL'DE", B(80), INK, lt, 1.4, box=ACC)
    else:
        cta_yilbasi(img, lt, ai=True)
        g = glass(.85, COLA, 3, t, scale=.34, tall=True)
        for i in range(3):
            x = (lt * 200 + i * 420) % (RW + 300) - 150
            paste_c(img, g.rotate(10 * math.sin(t * 3 + i), expand=True, resample=Image.BICUBIC), x, 1790 + 14 * math.sin(t * 4 + i))
    return punch(img, lt)


if render(frame, N, FR, OUT, None, ONLY):
    A = Audio(TOTAL)
    A.put("kadeh", .1, .4, .4); A.put("pop", .35, .3, .5); A.put("pop", .8, .3, .5)
    for a, _ in SC[1:]: A.put("vuus", a, .4, .5)
    for a, _ in SC[1:7]: A.put("pop", a + .25, .25, .4)
    A.put("dokme", SC[1][0] + .4, 1.0, .7)
    A.put("kapak", SC[2][0] + .7, .3, .4)
    for k in range(6): A.put("buz", SC[3][0] + .1 + k * .3, .25, .5)
    A.put("dokme", SC[4][0] + .3, .7, .6); A.put("dokme", SC[4][0] + 2.1, 1.4, .7)
    A.put("pop", SC[5][0] + .35, .3, .6)
    for i in range(5): A.put("pop", SC[5][0] + 1.2 + .9 * i, .2, .3)
    for i in range(3): A.put("kadeh", SC[6][0] + .5 + .25 * i, .3, .4)
    A.put("pop", SC[CT][0] + .3, .3, .5); A.put("pop", SC[CT][0] + 1.6, .3, .55)
    A.finish(f"{FR}/audio.wav", "muzik_yilbasi")
    encode(FR, f"{FR}/audio.wav", OUT)
    print("ok", OUT, N, "frames", round(TOTAL, 1), "s; durağan kare:", stillness(FR))
