"""Reels 26 (13 Aralık 18:30, KİTAP %20, yapay zeka/barmen notu; eski hit 'Rakı vs ouzo' konusu/perspektifi, mevcut format):
'RAKI İLE OUZO AYNI DEĞİL!' Bilgi: en.wikipedia.org 'Rakı' (üzüm sumasının anasonla bakır kazanda ikinci kez damıtılması,
4250 sayılı kanun; suyla süt beyazı) ve 'Ouzo' (anasonlu damıtık 'ouzo yeast' çoğu üreticide daha ucuz etil alkolle karıştırılır;
anetol alkolde çözünür, suda çözünmez -> emülsiyon); mcgill.ca OSS 'Why does ouzo turn cloudy when water is added'
(su eklenince çözünmeyen yağlar ayrılır, beyazlık). Barmen notu: önce rakı, üstüne buz gibi soğuk su (mashed.com: 'pour a small
amount of ice-cold water into the ouzo'; greekcitytimes.com: neat, then 'a splash of very cold water'). Buz sırası (tartışmalı)
kullanılmadı. Ölçü yok. Kapanış cta_kitaplar(ai=True); ses r26 (tek parça, atempo 1.05)."""
import sys, os, json
from reelfx import *
from bold import art_bottle
from reel_cta import cta_kitaplar
from reel_glass import glass
from reel_ham import grapes

OUT = sys.argv[1] if len(sys.argv) > 1 else "reel_raki_ouzo.mp4"
ONLY = [float(a) for a in sys.argv[2:]]
FR = "reel26_frames"
BG = (22, 34, 52); ACC = (255, 214, 120); RED = (214, 34, 44); GREEN = (150, 196, 70)
CLEAR = (206, 220, 228); MILK = (248, 248, 242)
RAKI = down(art_bottle((226, 234, 238), glass=(200, 214, 224), label="RAKI", cap=(190, 30, 40), h=430))
OUZO = down(art_bottle((226, 234, 238), glass=(200, 214, 224), label="OUZO", cap=(40, 90, 170), h=430))
ALK = down(art_bottle((236, 238, 240), glass=(214, 220, 226), label="ALKOL", cap=(120, 120, 120), h=360, round_=True))
SU = down(art_bottle((210, 230, 246), glass=(190, 214, 236), label="SU", cap=(60, 140, 200), h=400, round_=True))

rs = random.Random(26)
ST = [(rs.uniform(0, RW), rs.uniform(0, RH), rs.uniform(12, 24), rs.uniform(80, 170), rs.uniform(0, 6)) for _ in range(70)]


def anise(d, x, y, r, a, col=(150, 90, 50), alpha=255):
    """yıldız anason"""
    for i in range(8):
        aa = a + i * math.pi / 4
        d.ellipse((x + r * .6 * math.cos(aa) - r * .3, y + r * .6 * math.sin(aa) - r * .3,
                   x + r * .6 * math.cos(aa) + r * .3, y + r * .6 * math.sin(aa) + r * .3), fill=col + (alpha,))


def background(t):
    img = Image.new("RGBA", (RW, RH), BG + (255,))
    d = ImageDraw.Draw(img)
    for (x, y, r, sp, a0) in ST:
        yy = (y - t * sp) % RH; xx = x + 18 * math.sin(t + y)
        anise(d, xx, yy, r, a0 + t * 1.5, (74, 92, 122), 255)
    return img


SC = [(0, 3.23), (3.23, 7.25), (7.25, 11.17), (11.17, 15.62), (15.62, 18.07), (18.07, 26.37), (26.37, 34.55)]
CT = 6
if os.environ.get("REEL_SC"):
    SC = [tuple(x) for x in json.load(open(os.environ["REEL_SC"]))]
TOTAL = SC[-1][1]; N = int(TOTAL * FPS)
PX = RW / 2; GX, GY = PX - 60, 1150
RIM = (GX + 40, 760)


def steps(img, lt, l1, l2, s=1, big=150):
    slide(img, 180, l1, B(120), CREAM, lt, 0, s)
    slide(img, 310, l2, B(big), ACC, lt, .2, -s)


def mix_col(u):
    return tuple(int(CLEAR[i] + (MILK[i] - CLEAR[i]) * u) for i in range(3))


def arrow(d, x0, x1, y, lt, d0=.6):
    k = ease((lt - d0) / .4)
    if k <= 0: return
    xe = x0 + (x1 - x0) * k
    d.line((x0, y, xe, y), fill=CREAM, width=14)
    if k > .9: d.polygon([(xe, y - 30), (xe, y + 30), (xe + 44, y)], fill=CREAM)


def frame(fi):
    t = fi / FPS
    sc, lt = scene_of(SC, t)
    img = background(t)
    bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        gl = glass(.7, MILK, 0, t, tall=True, scale=1.0)
        paste_c(img, gl.rotate(2 * math.sin(t * 2.5), expand=True, resample=Image.BICUBIC), PX - 230, 1320 + bob)
        paste_c(img, gl.rotate(-2 * math.sin(t * 2.5), expand=True, resample=Image.BICUBIC), PX + 230, 1320 - bob)
        d = ImageDraw.Draw(img)
        for x, lab in ((PX - 230, "RAKI"), (PX + 230, "OUZO")):
            f = B(90); w = d.textlength(lab, font=f)
            d.rounded_rectangle((x - w / 2 - 24, 1700, x + w / 2 + 24, 1810), 26, fill=CREAM); d.text((x - w / 2, 1706), lab, font=f, fill=INK)
        if t > .9:
            k = back((t - .9) / .3); dd = ImageDraw.Draw(img); cy = 1320
            dd.line((PX - 60 * k, cy - 30, PX + 60 * k, cy - 30), fill=ACC, width=22); dd.line((PX - 60 * k, cy + 30, PX + 60 * k, cy + 30), fill=ACC, width=22)
            dd.line((PX + 40 * k, cy - 90 * k, PX - 40 * k, cy + 90 * k), fill=RED, width=22)
        d = ImageDraw.Draw(img)
        f = fit("RAKI İLE OUZO", B(210)); d.text((RW / 2 - d.textlength("RAKI İLE OUZO", font=f) / 2, 150), "RAKI İLE OUZO", font=f, fill=CREAM)
        hook_box(img, 390, "AYNI DEĞİL!", t, size=220)
        slide(img, 700, "AYNI İÇKİ SANILIR.", B(120), ACC, t, .3, 1)
        return punch(img, lt)
    d = ImageDraw.Draw(img)
    if sc == 1:
        steps(img, lt, "1. RAKI", "ÜZÜM + ANASON", -1, 170)
        k = back(lt / .45)
        paste_c(img, grapes(t, .8).rotate(8 * math.sin(t * 3), expand=True, resample=Image.BICUBIC), PX - 300, 1950 - 860 * k)
        d = ImageDraw.Draw(img)
        if lt > .3: anise(d, PX - 120, 1150 + bob, 60 * ease((lt - .3) / .3), t * .6, (170, 100, 55))
        paste_c(img, RAKI.rotate(5 * math.sin(t * 2), expand=True, resample=Image.BICUBIC), PX + 300, 1150 + bob)
        arrow(ImageDraw.Draw(img), PX - 30, PX + 170, 1150, lt)
        pop(img, 1650, "ANASONLA YENİDEN DAMITILIR", B(70), INK, lt, 1.2, box=CREAM)
    elif sc == 2:
        steps(img, lt, "2. OUZO", "ANASON + NÖTR ALKOL", 1, 150)
        k = back(lt / .45)
        d = ImageDraw.Draw(img)
        anise(d, PX - 330, 1100 + bob, 60, t * .6, (170, 100, 55))
        paste_c(img, ALK.rotate(6 * math.sin(t * 2.4), expand=True, resample=Image.BICUBIC), PX - 150, 1950 - 800 * k)
        paste_c(img, OUZO.rotate(5 * math.sin(t * 2), expand=True, resample=Image.BICUBIC), PX + 300, 1150 + bob)
        arrow(ImageDraw.Draw(img), PX - 20, PX + 170, 1150, lt)
        pop(img, 1650, "ÇOĞU ZAMAN", B(76), INK, lt, 1.0, box=CREAM)
    elif sc == 3:
        steps(img, lt, "3. BARMEN NOTU: ÖNCE RAKI,", "ÜSTÜNE BUZ GİBİ SU", -1, 140)
        T1 = 1.6; L = SC[3][1] - SC[3][0]
        lv = .35 * ease((lt - .3) / 1.0)
        u = 0.0
        if lt > T1 + .4:
            p = ease((lt - T1 - .4) / max(.5, L - T1 - 1.0)); lv = .35 + .4 * p; u = p
        paste_c(img, glass(lv, mix_col(u), 0, t, tall=True, scale=1.1), GX, GY + bob * .5)
        bottle_pour(img, RAKI, RIM, lt, t_in=.0, t_tilt=.25, t_back=1.2, t_out=T1 - .1, stream=((GX + 10, GY - 160), CLEAR))
        bottle_pour(img, SU, RIM, lt, t_in=T1, t_tilt=T1 + .3, t_back=L - .6, t_out=L - .2, ang_max=110, stream=((GX + 10, GY - 160), (200, 226, 246)))
        pop(img, 1650, "SU BUZ GİBİ SOĞUK", B(76), INK, lt, 1.8, box=CREAM)
    elif sc == 4:
        steps(img, lt, "4. BEMBEYAZ:", "ASLAN SÜTÜ", 1, 200)
        g = glass(.75, MILK, 0, t, tall=True, scale=1.2)
        paste_c(img, g.rotate(4 * math.sin(t * 3), expand=True, resample=Image.BICUBIC), PX, 1150 + bob)
        d = ImageDraw.Draw(img); rr = random.Random(int(t * 8))
        for _ in range(10):
            a = rr.uniform(0, 2 * math.pi); r = 330 + 30 * math.sin(t * 4)
            x, y = PX + r * math.cos(a), 1150 + r * 1.2 * math.sin(a)
            d.line((x - 16, y, x + 16, y), fill=ACC, width=6); d.line((x, y - 16, x, y + 16), fill=ACC, width=6)
        pop(img, 1700, "ŞEREFE", B(80), INK, lt, .8, box=CREAM)
    elif sc == 5:
        slide(img, 170, "NEDEN BEYAZLAR?", B(150), CREAM, lt, 0, -1)
        pop(img, 400, "ANASON YAĞI SUDA ÇÖZÜNMEZ!", B(100), ACC, lt, .35, rot=-2, pulse=.02)
        u = .5 + .5 * math.sin(t * 1.5)
        paste_c(img, glass(.6, CLEAR, 0, t, tall=True, scale=.75), PX - 230, 860 + bob)
        paste_c(img, glass(.75, MILK, 0, t, tall=True, scale=.75), PX + 230, 860 - bob)
        d = ImageDraw.Draw(img)
        arrow(d, PX - 90, PX + 60, 860, lt, .8)
        f = B(56)
        for x, lab in ((PX - 230, "SADECE RAKI"), (PX + 230, "+ SU")):
            w = d.textlength(lab, font=f); d.text((x - w / 2, 1150), lab, font=f, fill=CREAM)
        if lt > 1.5:
            pn = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); ImageDraw.Draw(pn).rounded_rectangle((30, 1250, RW - 30, 1680), 30, fill=BG + (int(240 * ease((lt - 1.5) / .3)),)); img.alpha_composite(pn)
        fade_lines(img, 1290, ["Anason yağı alkolde çözünür,", "suda çözünmez. Su gelince", "minicik damlalara ayrılır,",
                               "içki süt gibi beyazlar."], lt, 1.6, step=1.7, size=54, gap=92)
    else:
        cta_kitaplar(img, lt, ai=True)
        g = glass(.75, MILK, 0, t, scale=.34, tall=True)
        for i in range(3):
            x = (lt * 200 + i * 420) % (RW + 300) - 150
            paste_c(img, g.rotate(10 * math.sin(t * 3 + i), expand=True, resample=Image.BICUBIC), x, 1840 + 14 * math.sin(t * 4 + i))
    return punch(img, lt)


if render(frame, N, FR, OUT, None, ONLY):
    A = Audio(TOTAL)
    A.put("kadeh", .1, .4, .4); A.put("pop", .35, .3, .5); A.put("pop", .9, .3, .5)
    for a, _ in SC[1:]: A.put("vuus", a, .4, .5)
    for a, _ in SC[1:6]: A.put("pop", a + .25, .25, .4)
    A.put("dokme", SC[3][0] + .5, .8, .7); A.put("dokme", SC[3][0] + 2.0, 1.8, .6)
    A.put("kadeh", SC[4][0] + .6, .4, .5)
    A.put("pop", SC[5][0] + .35, .3, .6)
    for i in range(4): A.put("pop", SC[5][0] + 1.6 + 1.7 * i, .2, .3)
    A.put("pop", SC[CT][0] + .3, .3, .5); A.put("pop", SC[CT][0] + 1.4, .3, .55)
    A.finish(f"{FR}/audio.wav", "muzik")
    encode(FR, f"{FR}/audio.wav", OUT)
    print("ok", OUT, N, "frames", round(TOTAL, 1), "s; durağan kare:", stillness(FR))
