"""Reels 25 (13 Aralık 15:30, KİTAP %20; eski hit 'Votka patatesten mi?' konusu/perspektifi, mevcut format):
'VOTKANIN ÇOĞU PATATESTEN DEĞİL, TAHILDAN!' Bilgi: chowhound.com 'Most vodka doesn't come from potatoes' (<%5 patates,
tahıl: buğday, çavdar, mısır; nişasta şart), vinepair.com 'base ingredient in vodka not always potatoes' (çoğu tahıldan;
patates soyulur, daha çok işlem/emek; üzüm votkası), decanter.com 'Vodka 101: the raw materials' (patates temizlenip
pişirilir, çabuk bozulur; üzüm kabuğu vb.). Ölçü yok. Kapanış cta_kitaplar (e-kitaplar + %20); ses r25 (tek parça)."""
import sys, os, json
from reelfx import *
from bold import art_bottle
from reel_cta import cta_kitaplar
from reel_glass import glass
from reel_ham import stalk, corn, potato, grapes, RYE, RYE_D

OUT = sys.argv[1] if len(sys.argv) > 1 else "reel_votka_patates.mp4"
ONLY = [float(a) for a in sys.argv[2:]]
FR = "reel25_frames"
BG = (30, 40, 34); ACC = (255, 210, 110); RED = (214, 34, 44); GREEN = (150, 196, 70)
WH = (230, 236, 240)
WHB = down(art_bottle(WH, glass=(200, 214, 224), label="VOTKA", cap=(180, 30, 40), h=420))

rs = random.Random(25)
GR = [(rs.uniform(0, RW), rs.uniform(0, RH), rs.uniform(6, 12), rs.uniform(60, 160), rs.uniform(0, 6)) for _ in range(90)]


def background(t):
    img = Image.new("RGBA", (RW, RH), BG + (255,))
    d = ImageDraw.Draw(img)
    for (x, y, r, sp, a0) in GR:  # süzülen taneler
        yy = (y + t * sp) % RH; xx = x + 20 * math.sin(t * 1.2 + y); a = a0 + t * 2
        pts = [(xx + r * math.cos(a), yy + r * 1.7 * math.sin(a)), (xx - r * math.cos(a), yy - r * 1.7 * math.sin(a))]
        d.line(pts, fill=(120, 140, 90), width=int(r))
    return img


SC = [(0, 5.3), (5.3, 8.53), (8.53, 10.27), (10.27, 13.01), (13.01, 15.31), (15.31, 23.93), (23.93, 32.38)]
CT = 6
if os.environ.get("REEL_SC"):
    SC = [tuple(x) for x in json.load(open(os.environ["REEL_SC"]))]
TOTAL = SC[-1][1]; N = int(TOTAL * FPS)
PX = RW / 2


def steps(img, lt, l1, l2, s=1, big=150):
    slide(img, 180, l1, B(120), CREAM, lt, 0, s)
    slide(img, 310, l2, B(big), ACC, lt, .2, -s)


def xmark(d, cx, cy, r):
    d.line((cx - r, cy - r, cx + r, cy + r), fill=RED, width=30); d.line((cx - r, cy + r, cx + r, cy - r), fill=RED, width=30)


def check(d, cx, cy, k=1.0):
    d.line((cx - 60 * k, cy, cx - 10 * k, cy + 60 * k), fill=GREEN, width=28); d.line((cx - 10 * k, cy + 60 * k, cx + 90 * k, cy - 90 * k), fill=GREEN, width=28)


def drop_in(lt, d0=0.0, dur=.45):
    k = back((lt - d0) / dur) if lt > d0 else 0
    return k


def bottle_side(img, t, bob, x=PX + 290, y=1180):
    paste_c(img, WHB.rotate(6 * math.sin(t * 2), expand=True, resample=Image.BICUBIC), x, y + bob)


def arrow(d, x0, x1, y, lt):
    k = ease((lt - .6) / .4)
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
        g = glass(.45, WH, 4, t, scale=1.15)
        paste_c(img, g.rotate(2 * math.sin(t * 2.5), expand=True, resample=Image.BICUBIC), PX - 220, 1330 + bob)
        paste_c(img, WHB, PX + 120, 1180 - bob)
        st = stalk(t, scale=.75)
        paste_c(img, st, PX + 380, 1300 + bob, shadow=False)
        if t > 1.2:
            pt = potato(t, .55)
            k = ease((t - 1.2) / .4)
            paste_c(img, pt.rotate(10 * math.sin(t * 3), expand=True, resample=Image.BICUBIC), PX - 10, 1760 - 60 * k)
        d = ImageDraw.Draw(img)
        f = fit("VOTKANIN ÇOĞU", B(200)); d.text((RW / 2 - d.textlength("VOTKANIN ÇOĞU", font=f) / 2, 150), "VOTKANIN ÇOĞU", font=f, fill=CREAM)
        hook_box(img, 380, "PATATESTEN DEĞİL!", t, size=160)
        slide(img, 640, "TAHILDAN YAPILIR.", B(150), ACC, t, .3, 1)
        return punch(img, lt)
    d = ImageDraw.Draw(img)
    if sc == 1:
        steps(img, lt, "1. EN ÇOK", "BUĞDAY VE ÇAVDAR", -1, 150)
        k = drop_in(lt, .1)
        for i, (dx, awn) in enumerate([(-330, False), (-200, True), (-70, False)]):
            st = stalk(t, col=RYE if awn else (226, 178, 70), dark=RYE_D if awn else (176, 128, 40), awn=awn, scale=1.0, seed=i)
            paste_c(img, st, PX + dx, 1900 - 780 * k + 20 * i, shadow=False)
        bottle_side(img, t, bob)
        arrow(ImageDraw.Draw(img), PX + 10, PX + 150, 1150, lt)
        pop(img, 1700, "TAHIL", B(80), INK, lt, 1.0, box=CREAM)
    elif sc == 2:
        steps(img, lt, "2. ÇOK YAPILAN", "MISIR", 1, 200)
        k = drop_in(lt, .1)
        paste_c(img, corn(t, .95).rotate(8 * math.sin(t * 3), expand=True, resample=Image.BICUBIC), PX - 200, 1950 - 870 * k)
        bottle_side(img, t, bob)
        arrow(ImageDraw.Draw(img), PX - 20, PX + 150, 1150, lt)
        pop(img, 1700, "YİNE TAHIL", B(80), INK, lt, .8, box=CREAM)
    elif sc == 3:
        steps(img, lt, "3. VAR AMA AZ", "PATATES", -1, 200)
        k = drop_in(lt, .1)
        paste_c(img, potato(t, .9, 0).rotate(12 * math.sin(t * 2.6), expand=True, resample=Image.BICUBIC), PX - 190, 1950 - 820 * k)
        bottle_side(img, t, bob)
        arrow(ImageDraw.Draw(img), PX + 40, PX + 150, 1150, lt)
        pop(img, 1700, "AZINLIKTA", B(80), INK, lt, 1.0, box=CREAM)
    elif sc == 4:
        steps(img, lt, "4. HATTA", "ÜZÜMDEN BİLE!", 1, 180)
        k = drop_in(lt, .1)
        paste_c(img, grapes(t, 1.0).rotate(10 * math.sin(t * 3), expand=True, resample=Image.BICUBIC), PX - 200, 1950 - 820 * k)
        bottle_side(img, t, bob)
        arrow(ImageDraw.Draw(img), PX + 20, PX + 150, 1150, lt)
        pop(img, 1700, "ŞAŞIRTICI AMA VAR", B(76), INK, lt, .8, box=CREAM)
    elif sc == 5:
        slide(img, 170, "NEDEN?", B(160), CREAM, lt, 0, -1)
        pop(img, 400, "PATATES ZAHMETLİ!", B(130), ACC, lt, .35, rot=-2, pulse=.02)
        pe = min(1, max(0, (lt - .8) / 2.5))
        paste_c(img, potato(t, .6, pe).rotate(6 * math.sin(t * 3), expand=True, resample=Image.BICUBIC), PX - 240, 830 + bob)
        for i in range(3):
            paste_c(img, stalk(t, scale=.55, seed=i), PX + 170 + i * 90, 860 - bob, shadow=False)
        d = ImageDraw.Draw(img)
        if lt > 1.2: check(d, PX + 260, 760, ease((lt - 1.2) / .3))
        if lt > 1.5:
            pn = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); ImageDraw.Draw(pn).rounded_rectangle((30, 1180, RW - 30, 1660), 30, fill=BG + (int(240 * ease((lt - 1.5) / .3)),)); img.alpha_composite(pn)
        fade_lines(img, 1220, ["Patates yıkanır, soyulur, pişirilir,", "çabuk da bozulur.", "Tahıl kolay saklanır, daha ucuzdur.",
                               "Votkanın çoğu bu yüzden tahıldan."], lt, 1.6, step=1.6, size=52, gap=100)
    else:
        cta_kitaplar(img, lt)
        for i in range(3):
            x = (lt * 200 + i * 420) % (RW + 300) - 150
            paste_c(img, WHB.resize((WHB.width // 2, WHB.height // 2)).rotate(10 * math.sin(t * 3 + i), expand=True, resample=Image.BICUBIC), x, 1830 + 14 * math.sin(t * 4 + i))
    return punch(img, lt)


if render(frame, N, FR, OUT, None, ONLY):
    A = Audio(TOTAL)
    A.put("kadeh", .1, .4, .4); A.put("pop", .35, .3, .5); A.put("pop", .6, .3, .5)
    for a, _ in SC[1:]: A.put("vuus", a, .4, .5)
    for a, _ in SC[1:6]: A.put("pop", a + .25, .25, .4)
    for a, _ in SC[1:5]: A.put("buz", a + .45, .25, .35)
    A.put("pop", SC[5][0] + .35, .3, .6)
    for i in range(4): A.put("pop", SC[5][0] + 1.6 + 1.6 * i, .2, .3)
    A.put("pop", SC[CT][0] + .3, .3, .5); A.put("pop", SC[CT][0] + 1.4, .3, .55)
    A.finish(f"{FR}/audio.wav", "muzik")
    encode(FR, f"{FR}/audio.wav", OUT)
    print("ok", OUT, N, "frames", round(TOTAL, 1), "s; durağan kare:", stillness(FR))
