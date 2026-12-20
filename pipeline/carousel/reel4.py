"""Reels 4: 'Şampanyayı patlatarak açma' – yılbaşı Şampanya Kokteyli. 1080x1920, 30 fps, gerçek sesler + müzik.
Kanca 0. saniyede, ilk karede sonuç (köpüren kadeh + şişe); son sahne gönderilerin 8. sayfası gibi:
E-KİTAPLARIN LİNKİ PROFİL AÇIKLAMASINDA + iki kitap + LANSMANA ÖZEL %20 İNDİRİM etiketi + shopier linki."""
import sys, os, subprocess, math, glob
import numpy as np
from kk7 import *
import sfx

OUT = sys.argv[1] if len(sys.argv) > 1 else "reel_sampanya.mp4"
ONLY = [float(a) for a in sys.argv[2:]]  # preview: render only these seconds as PNG
FR = "reel4_frames"; os.makedirs(FR, exist_ok=True)
SND = os.environ.get("KK_SESLER", "/home/claude/kk-gorseller/sesler")
RW, RH, FPS = 1080, 1920, 30
BG = (16, 22, 42); ACC = (244, 200, 90); CHAMP = (242, 214, 128); CHAMP_L = (252, 238, 186); AMBER = (196, 112, 40)
BOT_G = (40, 90, 56)
ITEMS = [("1 ŞEKER KÜPÜ", "sugar"), ("2 DAMLA ANGOSTURA", "bitters"), ("2 TATLI KAŞIĞI KONYAK", "cognac")]
NI = len(ITEMS)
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


def flute(level=1.0, cube=True, amber=0.0, t=0.0, foam=True, scale=1.0):
    """tall champagne flute (1x px); level 0..1 of the bowl, amber = cognac layer at the bottom, rising bubbles"""
    L = Image.new("RGBA", (320, 760), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    cx, top, bot = 160, 60, 470
    hw = 82
    def half(y):  # bowl half-width at height y
        u = (y - top) / (bot - top)
        return hw * (1 - .12 * u) if u < .78 else hw * .88 * (1 - (u - .78) / .22) + 6
    bowl = [(cx - half(y), y) for y in range(top, bot + 1, 10)] + [(cx + half(y), y) for y in range(bot, top - 1, -10)]
    d.polygon(bowl, fill=(255, 255, 255, 34))
    lt = bot - (bot - top - 20) * level
    if amber > 0 and level < .05:
        ay = bot - 70 * amber
        d.polygon([(cx - half(y), y) for y in range(int(ay), bot + 1, 5)] + [(cx + half(y), y) for y in range(bot, int(ay) - 1, -5)], fill=AMBER)
    if level > .02:
        d.polygon([(cx - half(y), y) for y in range(int(lt), bot + 1, 5)] + [(cx + half(y), y) for y in range(bot, int(lt) - 1, -5)], fill=CHAMP)
        if amber > 0:  # cognac glow at the bottom
            d.polygon([(cx - half(y) * .9, y) for y in range(bot - 60, bot + 1, 5)] + [(cx + half(y) * .9, y) for y in range(bot, bot - 61, -5)], fill=(226, 170, 80))
        if foam and level > .3:
            d.ellipse((cx - half(lt) - 4, lt - 16, cx + half(lt) + 4, lt + 12), fill=CHAMP_L)
        rr = random.Random(3)
        for k in range(36):
            x0 = cx + rr.uniform(-.6, .6) * hw; sp = rr.uniform(60, 140); ph = rr.uniform(0, 1)
            y = bot - 40 - ((t * sp + ph * 400) % max(1, (bot - 40 - lt)))
            if y > lt + 10:
                r = rr.uniform(2.5, 5.5); d.ellipse((x0 - r, y - r, x0 + r, y + r), fill=(255, 250, 222))
    if cube:
        d.rectangle((cx - 16, bot - 44, cx + 16, bot - 12), fill=(250, 246, 236) if amber == 0 else (214, 150, 120))
    d.line([(cx - half(y), y) for y in range(top, bot + 1, 10)], fill=CREAM, width=7)
    d.line([(cx + half(y), y) for y in range(top, bot + 1, 10)], fill=CREAM, width=7)
    d.line((cx - hw + 26, top + 40, cx - hw + 36, top + 290), fill=(255, 255, 255, 170), width=8)
    d.line((cx, bot, cx, bot + 230), fill=CREAM, width=12)
    d.ellipse((cx - 100, bot + 220, cx + 100, bot + 252), fill=CREAM)
    if scale != 1.0: L = L.resize((int(L.width * scale), int(L.height * scale)), Image.LANCZOS)
    return L


BOTTLE = down(art_champagne(h=700))
ANGO = down(art_bottle((120, 40, 20), glass=(70, 34, 22), label="ANGOSTURA", cap=(230, 190, 60), h=300))
COG = down(art_bottle(AMBER, glass=(214, 170, 110), label="KONYAK", cap=(40, 30, 20), round_=True, h=280))
PEEL = down(art_peel(1.0))
SUGAR = down(art_sugar(1, 120))


def mkbook(path, w_, spine):
    cv = Image.open(path).convert("RGBA")
    h_ = int(cv.height * w_ / cv.width)
    book = Image.new("RGBA", (w_ + 12, h_), (0, 0, 0, 0))
    ImageDraw.Draw(book).rectangle((0, 0, 12, h_), fill=spine)
    book.alpha_composite(cv.resize((w_, h_), Image.LANCZOS), (12, 0))
    return book


BK1 = mkbook("/home/claude/book/assets/cover_klasik.png", 420, (70, 14, 22)).rotate(-5, expand=True, resample=Image.BICUBIC)
BK2 = mkbook("/home/claude/book/assets/cover_evde.png", 420, (8, 8, 10)).rotate(4, expand=True, resample=Image.BICUBIC)


def sticker(R=190):
    st = Image.new("RGBA", (2 * R + 20, 2 * R + 20), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
    c = st.width / 2
    sd.ellipse((c - R, c - R, c + R, c + R), fill=ACC)
    sd.ellipse((c - R + 13, c - R + 13, c + R - 13, c + R - 13), outline=INK, width=4)
    k = R / 172
    for txt, fs, yy in (("LANSMANA ÖZEL", 36, -96), ("%20", 130, -60), ("İNDİRİM", 46, 66)):
        fs = int(fs * k); yy = yy * k; f_ = B(fs)
        top, bot = yy, yy + f_.size * .85; far = max(abs(top), abs(bot)); chord = 2 * max(1, (R - 30 * k) ** 2 - far ** 2) ** .5
        while sd.textlength(txt, font=f_) > chord * .92 and fs > 14:
            fs -= 1; f_ = B(fs); bot = yy + f_.size * .85; far = max(abs(top), abs(bot)); chord = 2 * max(1, (R - 30 * k) ** 2 - far ** 2) ** .5
        sd.text((c - sd.textlength(txt, font=f_) / 2, c + yy), txt, font=f_, fill=INK)
    return st.rotate(12, expand=True, resample=Image.BICUBIC)


STK = sticker()

base = Image.new("RGBA", (RW, RH), BG + (255,)); bd = ImageDraw.Draw(base)
rs = random.Random(11)
for _ in range(110):  # kar taneleri / yıldızlar
    x, y, r = rs.uniform(0, RW), rs.uniform(0, RH), rs.uniform(2, 6)
    bd.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, rs.randint(40, 130)))
for _ in range(24):  # altın konfeti
    x, y = rs.uniform(0, RW), rs.uniform(0, RH); a = rs.uniform(0, 3)
    bd.line((x, y, x + 22 * math.cos(a), y + 22 * math.sin(a)), fill=(244, 200, 90, 150), width=7)

STEP = 1.0
SC = [(0, 1.3), (1.3, 3.3), (3.3, 3.3 + STEP * NI), (3.3 + STEP * NI, 5.3 + STEP * NI), (5.3 + STEP * NI, 6.6 + STEP * NI),
      (6.6 + STEP * NI, 7.8 + STEP * NI), (7.8 + STEP * NI, 12.6 + STEP * NI)]
TOTAL = SC[-1][1]; N = int(TOTAL * FPS)
PX = RW / 2


def hook_frame(img, t):
    paste_c(img, BOTTLE.rotate(-12, expand=True, resample=Image.BICUBIC), 790, 1230)
    paste_c(img, flute(1, cube=True, amber=1, t=t, scale=1.35), 380, 1250)
    d = ImageDraw.Draw(img)
    rr = random.Random(int(t * 10))  # sparkles
    for _ in range(10):
        x, y = rr.uniform(160, 620), rr.uniform(700, 860); r = rr.uniform(3, 8)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 240, 180))
    return d


def frame(fi):
    t = fi / FPS
    img = base.copy()
    d = ImageDraw.Draw(img)
    if t < SC[0][1]:
        d = hook_frame(img, t)
        ctext(d, 200, "ŞAMPANYAYI", B(200), CREAM)
        ctext(d, 400, "PATLATARAK AÇMA.", B(200), ACC)
    elif t < SC[1][1]:
        lt = t - SC[1][0]
        ctext(d, 200, "1. MANTARI TUT,", B(160), CREAM); ctext(d, 360, "ŞİŞEYİ ÇEVİR.", B(160), ACC)
        wob = 10 * math.sin(lt * 9) if lt < 1.3 else 0
        bt = BOTTLE.rotate(-40 + wob, expand=True, resample=Image.BICUBIC)
        BCX, BCY = PX - 40, 1080
        paste_c(img, bt, BCX, BCY)
        d = ImageDraw.Draw(img)
        r_ = BOTTLE.height / 2 - 12; a_ = math.radians(40 - wob)
        tipx, tipy = BCX + r_ * math.sin(a_), BCY - r_ * math.cos(a_)
        botx, boty = BCX - r_ * .75 * math.sin(a_), BCY + r_ * .75 * math.cos(a_)
        # rotation arrows around the bottle base (the bottle turns, the cork stays)
        for k in (0, 1):
            a0 = 200 + k * 180 + lt * 160
            d.arc((botx - 150, boty - 70, botx + 150, boty + 70), a0, a0 + 110, fill=ACC, width=12)
        if lt > 1.3:  # gentle sigh: small vapour wisp, no flying cork
            ph = min(1, (lt - 1.3) / .5)
            for k in range(3):
                pts = [(tipx + 10 + j * 10 + 10 * math.sin(j * .8 + k), tipy - 10 - j * 14 * ph - k * 8) for j in range(8)]
                d.line(pts, fill=(235, 240, 250), width=9, joint="curve")
            pill(d, 1440, "'PAT' DEĞİL, 'PSST' OLSUN.", B(84), CREAM, INK)
    elif t < SC[2][1]:
        lt = t - SC[2][0]
        ctext(d, 200, "2. KADEHE EKLE:", B(160), CREAM)
        j = min(NI - 1, int(lt // STEP)); ph = lt % STEP
        cube = j > 0 or ph > .5
        amb = 1 if (j == 2 and ph > .55) else 0
        tint = j >= 1 and (j > 1 or ph > .5)
        fl = flute(0, cube=cube, amber=amb, t=t, scale=1.25)
        if tint and not amb:  # angostura-soaked cube
            fl = flute(0, cube=True, amber=0, t=t, scale=1.25)
            dd = ImageDraw.Draw(fl); cx = fl.width / 2; bot = 470 * 1.25
            dd.rectangle((cx - 20, bot - 55, cx + 20, bot - 15), fill=(196, 110, 96))
        paste_c(img, fl, PX, 1330)
        d = ImageDraw.Draw(img)
        for k, (it, _) in enumerate(ITEMS):
            if lt > k * STEP: pill(d, 380 + k * 96, it, B(68), CREAM if k % 2 == 0 else ACC, INK)
        kind = ITEMS[j][1]
        if ph < .55:
            if kind == "sugar":
                yy = 820 + ph / .55 * 560
                img.alpha_composite(SUGAR.resize((70, 70)), (int(PX - 35), int(yy - 35)))
            elif kind == "bitters":
                bt = ANGO.rotate(150, expand=True, resample=Image.BICUBIC)
                paste_c(img, bt, PX + 70, 860)
                d = ImageDraw.Draw(img)
                for q in range(2):
                    yy = 960 + ((ph * 2 + q * .5) % 1) * 380
                    d.ellipse((PX - 12, yy - 16, PX + 12, yy + 16), fill=(150, 50, 30))
            else:
                bt = COG.rotate(130, expand=True, resample=Image.BICUBIC)
                paste_c(img, bt, PX + 100, 860)
                d = ImageDraw.Draw(img)
                d.line([(PX + 10, 930), (PX + 2, 1020), (PX, 1380)], fill=AMBER, width=12, joint="curve")
    elif t < SC[3][1]:
        lt = t - SC[3][0]
        ctext(d, 200, "3. KADEHİ EĞ,", B(160), CREAM); ctext(d, 360, "YAVAŞÇA DOLDUR.", B(160), ACC)
        lev = ease(lt / 1.6)
        tilt = 28 * (1 - ease(lt / 1.7))
        fl = flute(lev, cube=True, amber=1, t=t, scale=1.25).rotate(tilt, expand=True, resample=Image.BICUBIC)
        paste_c(img, fl, PX - 60, 1210)
        bt = BOTTLE.rotate(118, expand=True, resample=Image.BICUBIC)
        paste_c(img, bt, PX + 300, 700)
        d = ImageDraw.Draw(img)
        if lt < 1.6:
            mx_, my_ = PX + 300 - (BOTTLE.height / 2 - 12) * math.sin(math.radians(118 - 90) + math.pi / 2) * 0, 0
            d.line([(PX + 135, 800), (PX + 90, 850), (PX + 20, 930)], fill=CHAMP, width=16, joint="curve")
        pill(d, 1440, "KÖPÜK AZ, KABARCIK ÇOK.", B(84), CREAM, INK)
    elif t < SC[4][1]:
        lt = t - SC[4][0]
        ctext(d, 200, "4. PORTAKAL KABUĞUNU", B(150), CREAM); ctext(d, 360, "ÜSTÜNE SIK.", B(160), ACC)
        paste_c(img, flute(1, cube=True, amber=1, t=t, scale=1.25), PX, 1300)
        sq = .8 + .2 * math.cos(min(1, lt / .6) * math.pi)
        pe = PEEL.resize((int(PEEL.width * 1.3), int(PEEL.height * 1.3 * sq)))
        paste_c(img, pe, PX + 20, 830)
        d = ImageDraw.Draw(img)
        if lt > .3:
            rr = random.Random(4)
            for _ in range(26):
                a = rr.uniform(1.3, 1.9); r_ = rr.uniform(40, 190) * min(1, (lt - .3) / .5)
                x = PX + 20 + r_ * math.cos(a); y = 880 + r_ * math.sin(a); r = rr.uniform(3, 7)
                d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 214, 120))
    elif t < SC[5][1]:
        lt = t - SC[5][0]
        ctext(d, 200, "BİTTİ.", B(190), CREAM); ctext(d, 390, "ŞAMPANYA KOKTEYLİ.", B(170), ACC)
        k = ease(lt / .5)
        f1 = flute(1, cube=True, amber=1, t=t, scale=1.15).rotate(-10 * k, expand=True, resample=Image.BICUBIC)
        f2 = flute(1, cube=True, amber=1, t=t + .3, scale=1.15).rotate(10 * k, expand=True, resample=Image.BICUBIC)
        paste_c(img, f1, 240 + 150 * k, 1250); paste_c(img, f2, 840 - 150 * k, 1250)
        d = ImageDraw.Draw(img)
        if lt > .5:
            for a in range(8):
                aa = a * math.pi / 4
                d.line((PX + 50 * math.cos(aa), 850 + 50 * math.sin(aa), PX + 110 * math.cos(aa), 850 + 110 * math.sin(aa)), fill=ACC, width=9)
    else:
        lt = t - SC[6][0]
        ctext(d, 220, "E-KİTAPLARIN LİNKİ", B(128), CREAM)
        ctext(d, 350, "PROFİL AÇIKLAMASINDA", B(128), ACC)
        k1, k2 = ease(lt / .45), ease((lt - .15) / .45)
        for bk, bx, by, kk in ((BK2, 520, 560, k2), (BK1, 90, 530, k1)):
            off = int((1 - kk) * 700) * (1 if bx > 300 else -1)
            sh = Image.new("RGBA", bk.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 160), (0, 0), bk); sh = sh.filter(ImageFilter.GaussianBlur(18))
            img.alpha_composite(sh, (bx + off + 18, by + 26)); img.alpha_composite(bk, (bx + off, by))
        if lt > .6:
            ks = min(1.0, .6 + .4 * ease((lt - .6) / .25)) * (1 + .06 * max(0, math.sin((lt - .6) * 10)) * (lt < 1.2))
            st = STK.resize((int(STK.width * ks), int(STK.height * ks)), Image.LANCZOS)
            paste_c(img, st, 820, 1080)
        d = ImageDraw.Draw(img)
        if lt > .9:
            f = FI(48)
            for i, (ln, col) in enumerate([("Ölçüler, yapılış, bar sırları ve", CREAM), ("evde kokteyl rehberi:", CREAM), ("shopier.com/konusankokteyller", ACC)]):
                ff = FI(58) if i == 2 else f
                d.text((RW / 2 - d.textlength(ln, font=ff) / 2, 1250 + i * 66 + (10 if i == 2 else 0)), ln, font=ff, fill=col)
    return img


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


put("kopuk_dokme", 0.0, 1.2, .6)
put("vuus", SC[1][0], .4, .45); put("kapak", SC[1][0] + .3, .5, .6); put("kapak", SC[1][0] + .8, .5, .5)
put("kopuk_dokme", SC[1][0] + 1.3, .6, .55)
put("vuus", SC[2][0], .4, .4)
for j in range(NI):
    put("pop", SC[2][0] + j * STEP, .3, .4); put("plop", SC[2][0] + j * STEP + .5, .4, .45)
put("kopuk_dokme", SC[3][0], 1.8, .95)
put("pop", SC[4][0] + .3, .3, .45)
put("serefe", SC[5][0] + .45, 1.2)
put("vuus", SC[6][0], .5, .45); put("pop", SC[6][0] + .6, .3, .55)
mus = real("muzik_yilbasi", TOTAL + .5, fade=1.2, trim=False)
if mus is not None:
    mus = mus[:len(m.L)]; fi_ = int(.3 * sfx.SR); mus[:fi_] *= np.linspace(0, 1, fi_)
    env = np.abs(m.L) + np.abs(m.R); k_ = int(.08 * sfx.SR); env = np.convolve(env, np.ones(k_) / k_, mode="same")
    bed = mus * (1 - .45 * np.clip(env / .12, 0, 1)) * .34
    m.L[:len(bed)] += bed; m.R[:len(bed)] += bed
m.write(f"{FR}/audio.wav", target=-1.5, room=False)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{FR}/%04d.jpg", "-i", f"{FR}/audio.wav", "-shortest",
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", OUT], check=True)
print("ok", OUT, N, "frames", round(TOTAL, 1), "s")
