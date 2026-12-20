"""Reels 7 (TARİF): White Russian – 'WHITE RUSSIAN RUS DEĞİL!' 1080x1920, 30 fps.
Kanca 0. saniyede, ilk karede dolu bardak; adımlar (votka, kahve likörü, krema, karıştır); bilgi (1949 Brüksel, Gustave Tops); kapanış cta_tarif."""
import sys, os, subprocess, math, glob
import numpy as np
from kk8 import *
import sfx
from reel_cta import cta_tarif

OUT = sys.argv[1] if len(sys.argv) > 1 else "reel_wr.mp4"
ONLY = [float(a) for a in sys.argv[2:]]
FR = "reel7_frames"; os.makedirs(FR, exist_ok=True)
SND = os.environ.get("KK_SESLER", "/home/claude/kk-gorseller/sesler")
RW, RH, FPS = 1080, 1920, 30
BG = (40, 26, 20); ACC = (246, 196, 84); RED = (214, 34, 44)
KAH = (66, 36, 20); KAH_L = (110, 64, 36); VOD = (226, 236, 238); CRM = (250, 242, 222)
B = lambda s: ImageFont.truetype(BEBAS, s)
FI = lambda s: ImageFont.truetype(FIRA, s)


def ctext(d, y, t, f, col, maxw=1000):
    while d.textlength(t, font=f) > maxw: f = B(f.size - 4)
    d.text((RW / 2 - d.textlength(t, font=f) / 2, y), t, font=f, fill=col)


def pill(d, y, t, f, fill, col, maxw=940):
    while d.textlength(t, font=f) > maxw: f = B(f.size - 2)
    w = d.textlength(t, font=f)
    d.rounded_rectangle((RW / 2 - w / 2 - 34, y - 14, RW / 2 + w / 2 + 34, y + f.size + 18), 40, fill=fill)
    d.text((RW / 2 - w / 2, y), t, font=f, fill=col)


def ease(t): t = max(0, min(1, t)); return 1 - (1 - t) ** 3


def paste_c(img, L, cx, cy, shadow=True):
    x, y = int(cx - L.width / 2), int(cy - L.height / 2)
    if shadow:
        sh = Image.new("RGBA", L.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 150), (0, 0), L); sh = sh.filter(ImageFilter.GaussianBlur(14))
        img.alpha_composite(sh, (x + 14, y + 20))
    img.alpha_composite(L, (x, y))


def down(L): return L.resize((max(1, L.width // S), max(1, L.height // S)), Image.LANCZOS)


VODKA = down(art_bottle(VOD, glass=(200, 222, 228), label="VOTKA", cap=(170, 40, 40), h=560))
LIQ = down(art_bottle(KAH, glass=(70, 44, 30), label="KAHVE LİKÖRÜ", cap=(230, 190, 90), h=520, round_=True))
JUG = down(art_jug(1.15))
SPOON = down(art_spoon(.9))
ICE = [(110, 210, .2), (200, 180, .9), (150, 300, 1.4), (220, 320, .5)]


def rocks(v=0.0, c=0.0, cr=0.0, swirl=0.0, t=0.0, scale=2.0, ice_n=4, ice_dy=None):
    """old fashioned glass with ice; layers: vodka v, coffee liqueur c (mixes into a dark body), cream float cr; swirl 0..1 marbles cream into it"""
    L = Image.new("RGBA", (320, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    x0, x1, top, bot = 30, 290, 60, 400
    H_ = bot - 12 - (top + 30)
    dys = ice_dy or [0] * 4
    ICE_ = [(cx, cy - dys[i], a + dys[i] / 200) for i, (cx, cy, a) in enumerate(ICE[:ice_n])]
    for (cx, cy, a) in ICE_:
        r = 50; pts = [(cx + r * math.cos(a + i * math.pi / 2), cy + r * math.sin(a + i * math.pi / 2)) for i in range(4)]
        d.polygon(pts, fill=(220, 236, 244, 170))
    body = v + c
    if body > .01:
        lt = bot - 12 - H_ * body
        if c > .01:
            mix = min(1, c / .12)
            col = tuple(int(VOD[i] * (1 - mix) + KAH[i] * mix) for i in range(3))
        else:
            col = (214, 226, 230)
        if swirl > 0:
            col = tuple(int(col[i] * (1 - .55 * swirl) + (196, 150, 104)[i] * .55 * swirl) for i in range(3))
        d.rectangle((x0 + 10, lt, x1 - 10, bot - 12), fill=col)
        for (cx, cy, a) in ICE_:
            if cy > lt + 20:
                r = 50; pts = [(cx + r * math.cos(a + i * math.pi / 2), cy + r * math.sin(a + i * math.pi / 2)) for i in range(4)]
                d.polygon(pts, fill=tuple(min(255, k + 40) for k in col)); d.line(pts + [pts[0]], fill=(240, 236, 230), width=4)
    if cr > .01:
        ct = bot - 12 - H_ * (body + cr)
        cb = bot - 12 - H_ * body
        if swirl < 1:
            d.rectangle((x0 + 10, ct, x1 - 10, cb), fill=CRM)
            # cream tendrils sinking into the dark body
            rr = random.Random(3)
            for j in range(6):
                sx = rr.uniform(x0 + 40, x1 - 40); ln = rr.uniform(40, 120) * (.4 + .6 * min(1, cr / .2)) * (1 - swirl * .5)
                pts = [(sx + 14 * math.sin(k / 2 + j + t * 2), cb + ln * k / 8) for k in range(9)]
                d.line(pts, fill=CRM, width=int(12 - j % 3 * 3), joint="curve")
        if swirl > 0:
            rr = random.Random(7)
            for j in range(10):
                cy = rr.uniform(ct + 10, bot - 40); amp = rr.uniform(20, 60)
                pts = [(x0 + 20 + (x1 - x0 - 40) * k / 14, cy + amp * .3 * math.sin(k / 2 + j + t * 6)) for k in range(15)]
                d.line(pts, fill=(238, 214, 182, int(200 * swirl)), width=8, joint="curve")
        d.ellipse((x0 + 10, ct - 10, x1 - 10, ct + 10), fill=(255, 250, 238) if swirl < .5 else (226, 196, 160))
    d.line([(x0, top), (x0 + 10, bot), (x1 - 10, bot), (x1, top)], fill=CREAM, width=9)
    d.rectangle((x0 + 10, bot - 16, x1 - 10, bot), fill=CREAM)
    d.ellipse((x0, top - 12, x1, top + 12), outline=CREAM, width=6)
    d.line((x0 + 32, top + 50, x0 + 42, bot - 60), fill=(255, 255, 255, 150), width=10)
    return L.resize((int(L.width * scale), int(L.height * scale)), Image.LANCZOS)


# ================= v2: sürekli hareket (Enes, 5 Aralık: sabit ekran yok; her an bir şey hareket etsin) =================
def back(t):  # easeOutBack: overshoot then settle
    t = max(0, min(1, t)); c = 1.9
    return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2


BEANS = [(930, 1700, 260, .5), (120, 1620, 200, -.6), (980, 760, 150, 1.1), (90, 900, 120, 2.0)]
rs = random.Random(21)
DOTS = [(rs.uniform(0, RW), rs.uniform(0, RH), rs.uniform(2, 6), rs.randint(30, 100), rs.uniform(20, 70)) for _ in range(90)]


def background(t):
    img = Image.new("RGBA", (RW, RH), BG + (255,)); d = ImageDraw.Draw(img)
    for (x, y, r, a, sp) in DOTS:  # yukarı süzülen tozlar
        yy = (y - t * sp) % RH
        d.ellipse((x - r, yy - r, x + r, yy + r), fill=(255, 240, 220, a))
    for i, (cx, cy, l, ang) in enumerate(BEANS):  # yavaşça dönen, salınan çekirdekler
        coffee_bean(d, cx + 18 * math.sin(t * 1.3 + i), cy + 14 * math.cos(t * 1.1 + i), l, l * .66, ang + t * (.25 if i % 2 else -.2),
                    col=(70, 44, 30), crease=(46, 28, 18), hi=(86, 56, 38))
    return img


def text_layer(t, f, col, box=None):
    w = int(ImageDraw.Draw(Image.new("RGBA", (1, 1))).textlength(t, font=f))
    pad = 34 if box else 6
    L = Image.new("RGBA", (w + 2 * pad, int(f.size * 1.25) + 2 * (14 if box else 4)), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    if box: d.rounded_rectangle((0, 0, L.width - 1, L.height - 1), 36, fill=box)
    d.text((pad, (14 if box else 4)), t, font=f, fill=col)
    return L


def fit(t, f, maxw=1000):
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    while d.textlength(t, font=f) > maxw: f = B(f.size - 4)
    return f


def slide(img, y, t, f, col, lt, delay=0.0, side=1, box=None, wob=True):
    """yazı yandan kayarak gelir (overshoot), sonra hafif nefes alır"""
    f = fit(t, f, 1000 if not box else 960)
    L = text_layer(t, f, col, box)
    k = back((lt - delay) / .35)
    if lt < delay: return
    x = RW / 2 - L.width / 2 + side * (1 - k) * 900
    if wob: y = y + 4 * math.sin((lt - delay) * 5)
    img.alpha_composite(L, (int(x), int(y)))


def pop(img, cy, t, f, col, lt, delay=0.0, box=None, rot=0.0, pulse=.03):
    """yazı küçükten büyüyüp yerine oturur, sonra nabız gibi atar"""
    if lt < delay: return
    f = fit(t, f, 960)
    L = text_layer(t, f, col, box)
    k = back((lt - delay) / .3) * (1 + pulse * math.sin((lt - delay) * 8))
    k = max(.05, k)
    L = L.resize((max(1, int(L.width * k)), max(1, int(L.height * k))), Image.LANCZOS)
    if rot: L = L.rotate(rot, expand=True, resample=Image.BICUBIC)
    img.alpha_composite(L, (int(RW / 2 - L.width / 2), int(cy - L.height / 2)))


def bottle_pour(img, bot_img, target, lt, t_in=.0, t_tilt=.35, t_back=1.5, t_out=1.85, ang_max=125, stream=None):
    """şişe sağdan girer + kalkar, eğilip döker, doğrulup çıkar. dönüş: döküyor mu"""
    h = bot_img.height
    if lt < t_in or lt > t_out + .35: return False
    if lt < t_tilt:
        a = ang_max * .15 * ease((lt - t_in) / (t_tilt - t_in)); off = (1 - ease((lt - t_in) / (t_tilt - t_in))) * 700
    elif lt < t_tilt + .25:
        a = ang_max * (.15 + .85 * back((lt - t_tilt) / .25)); off = 0
    elif lt < t_back:
        a = ang_max + 6 * math.sin((lt - t_tilt) * 14); off = 0  # döküşte hafif titreme
    elif lt < t_out:
        a = ang_max * (1 - .85 * ease((lt - t_back) / (t_out - t_back))); off = 0
    else:
        a = ang_max * .15; off = ease((lt - t_out) / .35) * 800
    rad = math.radians(a); my = -h / 2 + 12
    mx_, my_ = my * math.sin(rad), my * math.cos(rad)
    cx, cy = target[0] - mx_ + off, target[1] - my_ - off * .4
    bt = bot_img.rotate(a, expand=True, resample=Image.BICUBIC)
    pouring = t_tilt + .2 < lt < t_back
    if pouring and stream:
        d = ImageDraw.Draw(img)
        wob = 6 * math.sin(lt * 30)
        d.line([target, (target[0] - 30 + wob, target[1] + 60), stream[0]], fill=stream[1], width=22, joint="curve")
        rr = random.Random(int(lt * 30))
        for _ in range(5):  # sıçrayan damlalar
            x = stream[0][0] + rr.uniform(-60, 60); y = stream[0][1] - rr.uniform(0, 50); r = rr.uniform(4, 9)
            d.ellipse((x - r, y - r, x + r, y + r), fill=stream[1])
    paste_c(img, bt, cx, cy)
    return pouring


SC = [(0, 1.7), (1.7, 4.1), (4.1, 6.2), (6.2, 8.4), (8.4, 9.8), (9.8, 13.6), (13.6, 17.2)]
CT = 6
TOTAL = SC[-1][1]; N = int(TOTAL * FPS)
PX = RW / 2
GX, GY = PX - 80, 1250
RIM = (GX + 40, 900)


def punch(img, lt):
    """sahne girişinde kamera 'zoom punch' + ufak sarsıntı"""
    if lt > .22: return img
    k = 1 + .07 * (1 - lt / .22)
    big = img.resize((int(RW * k), int(RH * k)), Image.BILINEAR)
    sx = int((big.width - RW) / 2 + 10 * math.sin(lt * 80)); sy = int((big.height - RH) / 2)
    return big.crop((sx, sy, sx + RW, sy + RH))


def frame(fi):
    t = fi / FPS
    img = background(t)
    sc = max(i for i, (a, _) in enumerate(SC) if t >= a)
    lt = t - SC[sc][0]
    bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        g = rocks(.42, .18, .22, 0, t, scale=2.2 * (1 + .02 * math.sin(t * 4)))
        paste_c(img, g.rotate(2 * math.sin(t * 2.5), expand=True, resample=Image.BICUBIC), PX, GY + 60 + bob)
        d = ImageDraw.Draw(img)
        ctext(d, 170, "WHITE RUSSIAN", B(190), CREAM)
        sh = 14 * math.sin(t * 40) if 0.9 < t < 1.2 else 0  # "RUS DEĞİL" bir kez titrer
        f3 = B(int(230 * (1 + .06 * math.sin(t * 9)))); t3 = "RUS DEĞİL!"
        w3 = d.textlength(t3, font=f3)
        box = Image.new("RGBA", (int(w3 + 90), f3.size + 50), (0, 0, 0, 0)); bd_ = ImageDraw.Draw(box)
        bd_.rounded_rectangle((0, 0, box.width - 1, box.height - 1), 30, fill=RED); bd_.text((45, 8), t3, font=f3, fill=CREAM)
        box = box.rotate(-3 + 2 * math.sin(t * 6), expand=True, resample=Image.BICUBIC)
        img.alpha_composite(box, (int(RW / 2 - box.width / 2 + sh), 390))
        return img
    if sc == 1:
        slide(img, 180, "1. BARDAĞI BUZLA DOLDUR,", B(104), CREAM, lt, 0, -1)
        slide(img, 310, "2 SHOT VOTKA.", B(170), ACC, lt, .25, 1)
        # buzlar sırayla zıplayarak düşer (0-0.7), sonra votka dökülür
        dys = []
        for i in range(4):
            u = (lt - .1 * i) / .3
            dys.append(0 if u >= 1 else (600 if u <= 0 else 600 * (1 - u) ** 2 - 40 * math.sin(u * math.pi)))
        lvl = .42 * ease((lt - 1.0) / 1.0)
        paste_c(img, rocks(lvl, 0, 0, 0, t, ice_dy=dys), GX, GY + bob * .5)
        bottle_pour(img, VODKA, RIM, lt, t_in=.5, t_tilt=.8, t_back=2.0, t_out=2.2, stream=((GX + 10, GY - 120), (236, 244, 246)))
    elif sc == 2:
        slide(img, 180, "2. ÜSTÜNE", B(120), CREAM, lt, 0, 1)
        slide(img, 310, "1 SHOT KAHVE LİKÖRÜ.", B(150), ACC, lt, .2, -1)
        paste_c(img, rocks(.42, .18 * ease((lt - .5) / 1.0), 0, 0, t), GX, GY + bob * .5)
        bottle_pour(img, LIQ, RIM, lt, t_in=0, t_tilt=.3, t_back=1.5, t_out=1.75, stream=((GX + 10, GY - 120), KAH_L))
        pop(img, 1650, "YOKSA: SOĞUK ESPRESSO + BİRAZ ŞEKER", B(64), INK, lt, .9, box=CREAM)
    elif sc == 3:
        slide(img, 180, "3. EN ÜSTE", B(120), CREAM, lt, 0, -1)
        slide(img, 310, "1 SHOT KREMA.", B(170), ACC, lt, .2, 1)
        paste_c(img, rocks(.42, .18, .22 * ease((lt - .6) / 1.3), 0, t), GX, GY + bob * .5)
        # kaşık soldan kayar gelir, krema sürahisi sağdan girer ve eğilir
        sk = ease(lt / .4)
        sp = SPOON.rotate(30, expand=True, resample=Image.BICUBIC); paste_c(img, sp, GX + 80 - (1 - sk) * 700, 880)
        bottle_pour(img, JUG, (GX + 150, 800), lt, t_in=.1, t_tilt=.4, t_back=1.8, t_out=2.0, ang_max=95, stream=((GX + 120, 870), CRM))
        pop(img, 1650, "KAŞIĞIN SIRTINDAN YAVAŞÇA DÖK", B(72), INK, lt, .7, box=CREAM)
    elif sc == 4:
        slide(img, 180, "4. İSTERSEN KARIŞTIR,", B(120), CREAM, lt, 0, 1)
        slide(img, 310, "İSTERSEN BÖYLE İÇ.", B(140), ACC, lt, .2, -1)
        sw = ease(lt / 1.0)
        g = rocks(.42, .18, .22, sw, t).rotate(3 * math.sin(t * 12), expand=True, resample=Image.BICUBIC)
        paste_c(img, g, PX, GY + bob)
        d = ImageDraw.Draw(img)
        a = t * 10  # bar kaşığı daire çizerek karıştırır
        x = PX + 70 * math.cos(a); d.line((x, 1000 + 20 * math.sin(a), x + 40, 620), fill=(190, 196, 202), width=16)
        d.ellipse((x + 22, 600, x + 58, 636), fill=(190, 196, 202))
    elif sc == 5:
        slide(img, 170, "PEKİ NEDEN “RUS”?", B(130), CREAM, lt, 0, -1)
        pop(img, 400, "1949, BRÜKSEL.", B(170), ACC, lt, .35, rot=-2, pulse=.02)
        g = rocks(.42, .18, .22, 1, t, scale=1.3).rotate(4 * math.sin(t * 2), expand=True, resample=Image.BICUBIC)
        paste_c(img, g, PX, 900 + bob)
        pop(img, 1310, "BELÇİKALI BARMEN GUSTAVE TOPS", B(70), INK, lt, .9, box=ACC)
        for i, ln in enumerate(["Önce kremasız halimi yaptı: Black Russian.", "Adımdaki “Rus” sadece votkadan geliyor.", "Kremalı halim 1960'larda çıktı."]):
            dl = 1.4 + .5 * i
            if lt < dl: continue
            f = FI(44); d = ImageDraw.Draw(img)
            while d.textlength(ln, font=f) > 980: f = FI(f.size - 2)
            k = ease((lt - dl) / .3)
            L = Image.new("RGBA", (RW, 70), (0, 0, 0, 0)); ImageDraw.Draw(L).text((RW / 2 - d.textlength(ln, font=f) / 2, 4), ln, font=f, fill=CREAM)
            L.putalpha(L.split()[3].point(lambda v: int(v * k)))
            img.alpha_composite(L, (int((1 - k) * 120 * (-1) ** i), int(1400 + i * 62)))
    else:
        cta_tarif(img, lt)
        # kapanışta da kıpırtı: arka planda kayan bardak ikonları
        g = rocks(.42, .18, .22, 1, t, scale=.6)
        for i in range(3):
            x = (lt * 220 + i * 420) % (RW + 300) - 150
            paste_c(img, g.rotate(10 * math.sin(t * 3 + i), expand=True, resample=Image.BICUBIC), x, 1560 + 20 * math.sin(t * 4 + i))
    return punch(img, lt) if sc > 0 else img


if ONLY:
    for s_ in ONLY:
        frame(int(s_ * FPS)).convert("RGB").resize((540, 960)).save(f"{FR}/prev_{s_:05.2f}.png")
    sys.exit()

for fi in range(N):
    frame(fi).convert("RGB").save(f"{FR}/{fi:04d}.jpg", quality=88)


def real(name, maxdur=None, fade=.08, trim=True):
    fs = sorted(glob.glob(f"{SND}/{name}.*"))
    if not fs: return None
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", fs[0], "-ac", "1", "-ar", str(sfx.SR), "-f", "s16le", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, "<i2").astype(float) / 32768
    if trim:
        nz = np.where(np.abs(x) > .02)[0]
        if len(nz): x = x[max(0, nz[0] - int(.01 * sfx.SR)):]
    if maxdur: x = x[:int(maxdur * sfx.SR)]
    k = min(len(x) // 2, int(fade * sfx.SR)); x[-k:] *= np.linspace(1, 0, k)
    return x / (np.max(np.abs(x)) + 1e-9) * .8


m = sfx.Mix(TOTAL)
def put(name, t, maxdur=None, gain=1.0):
    x = real(name, maxdur)
    if x is not None: m.add(x, t, gain=gain)


# ses: her sahne girişi vuus, her yazı pop, her buz tık, döküşler, karıştırmada kadeh şıngırtısı
put("buz", 0.05, .9, .6); put("pop", .9, .3, .5)
for a, _ in SC[1:]: put("vuus", a, .4, .5)
for a, _ in SC[1:5]: put("pop", a + .25, .25, .4)
for i in range(4): put("buz", SC[1][0] + .1 * i + .25, .35, .55)
put("dokme", SC[1][0] + 1.0, 1.2, .9)
put("dokme", SC[2][0] + .5, 1.0, .85); put("pop", SC[2][0] + .9, .25, .45)
put("dokme", SC[3][0] + .6, 1.2, .6); put("pop", SC[3][0] + .7, .25, .45)
for k in range(4): put("kadeh", SC[4][0] + .15 + .3 * k, .25, .35)
put("pop", SC[5][0] + .35, .3, .6); put("pop", SC[5][0] + .9, .3, .5)
for i in range(3): put("pop", SC[5][0] + 1.4 + .5 * i, .2, .3)
put("pop", SC[CT][0] + 1.6, .3, .55)
mus = real("muzik_kis", TOTAL + .5, fade=1.2, trim=False)
if mus is not None:
    mus = mus[:len(m.L)]; fi_ = int(.3 * sfx.SR); mus[:fi_] *= np.linspace(0, 1, fi_)
    env = np.abs(m.L) + np.abs(m.R); k_ = int(.08 * sfx.SR); env = np.convolve(env, np.ones(k_) / k_, mode="same")
    bed = mus * (1 - .45 * np.clip(env / .12, 0, 1)) * .34
    m.L[:len(bed)] += bed; m.R[:len(bed)] += bed
m.write(f"{FR}/audio.wav", target=-1.5, room=False)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{FR}/%04d.jpg", "-i", f"{FR}/audio.wav", "-shortest",
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", OUT], check=True)
print("ok", OUT, N, "frames", round(TOTAL, 1), "s")
