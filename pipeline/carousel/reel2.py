"""Reels 2: Yılbaşı kalabalık tarifi – 'Narlı Yılbaşı Punch'ı' (sürahide, 10 kişilik). 1080x1920, 30 fps, gerçek sesler + müzik."""
import sys, os, subprocess, math, glob
import numpy as np
from kk7 import *
import sfx

OUT = sys.argv[1] if len(sys.argv) > 1 else "reel_yilbasi.mp4"
FR = "reel2_frames"; os.makedirs(FR, exist_ok=True)
SND = os.environ.get("KK_SESLER", "/home/claude/kk-gorseller/sesler")
RW, RH, FPS = 1080, 1920, 30
BG = (96, 22, 32); GOLD = (244, 200, 96); ACC = GOLD
NAR = (190, 28, 56); PUNCH = (206, 46, 74)
ITEMS = [("VOTKA: 2 SU BARDAĞI", (236, 236, 226)), ("NAR SUYU: 3 SU BARDAĞI", (176, 18, 46)),
         ("LİMON SUYU: YARIM SU BARDAĞI", (250, 236, 160)), ("ŞEKER ŞURUBU: YARIM SU BARDAĞI", (250, 246, 230))]
NI = len(ITEMS)
B = lambda s: ImageFont.truetype(BEBAS, s)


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


def aril(d, x, y, s_, rr):
    d.ellipse((x - s_, y - s_ * 1.1, x + s_, y + s_ * 1.1), fill=rr.choice([(196, 18, 48), (214, 30, 60), (176, 12, 40)]))
    d.ellipse((x - s_ * .5, y - s_ * .7, x - s_ * .1, y - s_ * .3), fill=(255, 150, 170))


def pomegranate_half(R=520):
    L = Image.new("RGBA", (2 * R + 20, 2 * R + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(L); c = R + 10
    d.ellipse((c - R, c - R, c + R, c + R), fill=(70, 10, 18))
    d.ellipse((c - R * .95, c - R * .95, c + R * .95, c + R * .95), fill=(150, 24, 40))
    d.ellipse((c - R * .88, c - R * .88, c + R * .88, c + R * .88), fill=(246, 222, 200))
    rr = random.Random(11); n = 6
    for i in range(n):
        a0 = i * 2 * math.pi / n + .08; a1 = (i + 1) * 2 * math.pi / n - .08
        for _ in range(160):
            a = rr.uniform(a0, a1); r = R * .84 * math.sqrt(rr.uniform(.04, 1))
            if r < R * .12: continue
            aril(d, c + r * math.cos(a), c + r * math.sin(a), rr.uniform(15, 22), rr)
    for i in range(n):
        a = i * 2 * math.pi / n
        d.line((c, c, c + R * .86 * math.cos(a), c + R * .86 * math.sin(a)), fill=(246, 222, 200), width=14)
    d.ellipse((c - R * .12, c - R * .12, c + R * .12, c + R * .12), fill=(246, 222, 200))
    return L


def pitcher(level, ice=True, fizz=False, t=0.0, spoon=None):
    """tall glass pitcher with handle; level 0..1"""
    L = Image.new("RGBA", (640, 860), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    x0, x1, top, bot = 90, 470, 120, 820
    d.rounded_rectangle((x1 - 20, 220, x1 + 130, 640), 70, outline=CREAM, width=26)  # handle
    d.polygon([(x0, top), (x0 - 50, top - 50), (x0 + 60, top)], fill=(214, 232, 236, 120), outline=CREAM)  # spout
    d.rounded_rectangle((x0, top, x1, bot), 40, fill=(206, 228, 232, 110), outline=CREAM, width=10)
    if level > .02:
        ly = bot - 14 - (bot - top - 60) * level
        d.rounded_rectangle((x0 + 14, ly, x1 - 14, bot - 14), 30, fill=PUNCH)
        if ly + 40 < bot - 50: d.rectangle((x0 + 14, ly, x1 - 14, ly + 40), fill=PUNCH)
        d.ellipse((x0 + 14, ly - 12, x1 - 14, ly + 12), fill=(232, 90, 110))
        rr = random.Random(4)
        for _ in range(int(26 * level)):
            aril(d, rr.uniform(x0 + 40, x1 - 40), rr.uniform(ly + 30, bot - 40), 11, rr)
        if fizz:
            rb = random.Random(int(t * 30))
            for _ in range(40):
                x = rb.uniform(x0 + 30, x1 - 30); y = rb.uniform(ly + 10, bot - 30); r = rb.uniform(3, 7)
                d.ellipse((x - r, y - r, x + r, y + r), outline=(255, 220, 226), width=2)
    if ice:
        rr = random.Random(3)
        for (cx, cy) in [(170, 700), (330, 710), (250, 590), (380, 560), (160, 480), (300, 440)]:
            a = rr.uniform(-.5, .5); r = 58
            pts = [(cx + r * math.cos(a + i * math.pi / 2), cy + r * math.sin(a + i * math.pi / 2)) for i in range(4)]
            d.polygon(pts, fill=(226, 240, 244, 200)); d.line(pts + [pts[0]], fill=(255, 255, 255), width=5)
    if spoon is not None:  # long bar spoon circling
        sx = (x0 + x1) / 2 + 110 * math.cos(spoon); sy = 640 + 30 * math.sin(spoon)
        d.line((sx, sy, (x0 + x1) / 2 + 40 * math.cos(spoon), top - 150), fill=(200, 200, 206), width=12)
        d.ellipse((sx - 22, sy - 12, sx + 22, sy + 12), fill=(200, 200, 206))
    d.line((x0 + 36, top + 60, x0 + 46, bot - 80), fill=(255, 255, 255, 170), width=14)
    return L


def cup(liquid):
    """Turkish water glass (su bardağı), filled"""
    L = Image.new("RGBA", (240, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.polygon([(20, 20), (220, 20), (196, 280), (44, 280)], fill=(214, 232, 236, 120))
    d.polygon([(32, 70), (208, 70), (188, 266), (52, 266)], fill=liquid)
    d.line([(20, 20), (44, 280), (196, 280), (220, 20)], fill=CREAM, width=9)
    d.line((52, 40, 66, 240), fill=(255, 255, 255), width=9)
    return L


def wine_glass(liquid):
    L = Image.new("RGBA", (200, 360), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.chord((10, -60, 190, 200), 0, 180, fill=liquid)
    d.arc((10, -60, 190, 200), 0, 180, fill=CREAM, width=7)
    d.line((10, 70, 10, 30), fill=CREAM, width=7); d.line((190, 70, 190, 30), fill=CREAM, width=7)
    d.rectangle((94, 196, 106, 320), fill=CREAM); d.ellipse((40, 312, 160, 336), fill=CREAM)
    rr = random.Random(int(liquid[0]))
    for _ in range(3): aril(d, rr.uniform(50, 150), rr.uniform(80, 110), 9, rr)
    return L


pom = pomegranate_half()
bottle = down(art_bubbly(label="PROSECCO", h=620))
cover = Image.open("/home/claude/book/assets/cover_evde.png").convert("RGBA")
cover = cover.resize((340, int(340 * cover.height / cover.width)), Image.LANCZOS).rotate(-5, expand=True, resample=Image.BICUBIC)
base = Image.new("RGBA", (RW, RH), BG + (255,)); bd = ImageDraw.Draw(base)
rs = random.Random(8)
for _ in range(70):  # gold confetti / sparkles
    x, y, r = rs.uniform(0, RW), rs.uniform(0, RH), rs.uniform(2, 6)
    bd.ellipse((x - r, y - r, x + r, y + r), fill=(GOLD[0], GOLD[1], GOLD[2], rs.randint(60, 160)))

STEP = 1.0
SC = [(0, 2.2), (2.2, 3.4), (3.4, 3.4 + STEP * NI), (3.4 + STEP * NI, 4.6 + STEP * NI), (4.6 + STEP * NI, 6.2 + STEP * NI),
      (6.2 + STEP * NI, 7.6 + STEP * NI), (7.6 + STEP * NI, 10.8 + STEP * NI)]
TOTAL = SC[-1][1]; N = int(TOTAL * FPS)
PX = RW / 2 - 60


def hook_frame(img, t, final=False):
    """sonuç kareyle açılış: dolu, köpüren sürahi + 3 kadeh, prosecco dökülürken; dev kanca yazısı 0. saniyeden"""
    lvl = .9
    paste_c(img, pitcher(lvl, fizz=True, t=t), PX, 1180)
    for j, x in enumerate((150, 930)):
        paste_c(img, wine_glass(PUNCH), x, 1330)
    d = ImageDraw.Draw(img)
    if not final:
        bt = bottle.rotate(122 + 4 * math.sin(t * 6), expand=True, resample=Image.BICUBIC)
        paste_c(img, bt, 830, 900)
        d = ImageDraw.Draw(img)
        d.line([(670, 950), (590, 975), (520, 1010)], fill=(250, 236, 170), width=18, joint="curve")
        rs_ = random.Random(int(t * 30))
        for _ in range(14):  # köpük sıçraması
            x = rs_.uniform(380, 640); y = rs_.uniform(930, 1000); r = rs_.uniform(4, 9)
            d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 236, 240))
    return d


for fi in range(N):
    t = fi / FPS
    img = base.copy()
    pr = pom.rotate(-t * 5, resample=Image.BICUBIC)
    img.alpha_composite(pr, (int(RW - pr.width * .40), int(1650 - pr.height / 2)))
    d = ImageDraw.Draw(img)
    if t < SC[0][1]:
        d = hook_frame(img, t)
        ctext(d, 150, "YILBAŞINDA", B(150), ACC)
        ctext(d, 290, "10 KİŞİYE KOKTEYL", B(150), CREAM)
        ctext(d, 430, "TEK SÜRAHİDE.", B(150), CREAM)
    elif t < SC[1][1]:
        lt = t - SC[1][0]
        ctext(d, 200, "1. SÜRAHİYE", B(170), CREAM); ctext(d, 360, "BUZ DOLDUR.", B(170), ACC)
        paste_c(img, pitcher(0, ice=lt > .55), PX, 1180)
        d = ImageDraw.Draw(img)
        if lt < .55:
            for j, (cx, sp) in enumerate([(420, 1.0), (560, 1.2), (480, .9), (380, 1.1)]):
                yy = 560 + (lt * sp) * 1100; r = 50; a = lt * 4 + j
                pts = [(cx + r * math.cos(a + i * math.pi / 2), yy + r * math.sin(a + i * math.pi / 2)) for i in range(4)]
                d.polygon(pts, fill=(226, 240, 244)); d.line(pts + [pts[0]], fill=(255, 255, 255), width=5)
    elif t < SC[2][1]:
        lt = t - SC[2][0]
        ctext(d, 170, "2. SU BARDAĞIYLA", B(150), CREAM); ctext(d, 320, "ÖLÇÜP EKLE.", B(150), ACC)
        paste_c(img, pitcher(min(.6, lt / (STEP * NI) * .6)), PX, 1260)
        d = ImageDraw.Draw(img)
        for j, (it, _) in enumerate(ITEMS):
            if lt > j * STEP: pill(d, 480 + j * 92, it, B(66), CREAM if j % 2 == 0 else ACC, INK)
        ph = lt % STEP; j = int(lt // STEP)
        if j < NI and ph < .85:
            sg = cup(ITEMS[j][1]).rotate(40 + 90 * ease(ph / .2), expand=True, resample=Image.BICUBIC)
            paste_c(img, sg, 770, 1010)
            d = ImageDraw.Draw(img)
            if ph > .2: d.line([(680, 1040), (610, 1070), (565, 1140)], fill=gr(ITEMS[j][1], -20), width=22, joint="curve")
    elif t < SC[3][1]:
        lt = t - SC[3][0]
        ctext(d, 200, "3. UZUN KAŞIKLA", B(170), CREAM); ctext(d, 360, "KARIŞTIR.", B(170), ACC)
        paste_c(img, pitcher(.6, spoon=lt * 9), PX, 1180)
    elif t < SC[4][1]:
        lt = t - SC[4][0]
        ctext(d, 170, "4. MİSAFİR GELİNCE", B(150), CREAM); ctext(d, 320, "PROSECCO'YU EKLE.", B(150), ACC)
        pill(d, 500, "1 ŞİŞE PROSECCO YA DA KÖPÜKLÜ ŞARAP", B(70), CREAM, INK)
        paste_c(img, pitcher(.6 + .3 * ease(lt / 1.4), fizz=True, t=t), PX, 1200)
        bt = bottle.rotate(120 + 10 * ease(lt / .3), expand=True, resample=Image.BICUBIC)
        paste_c(img, bt, 830, 900)
        d = ImageDraw.Draw(img)
        d.line([(670, 950), (590, 975), (520, 1010)], fill=(250, 236, 170), width=18, joint="curve")
    elif t < SC[5][1]:
        lt = t - SC[5][0]
        ctext(d, 200, "BİTTİ.", B(190), CREAM); ctext(d, 390, "10 KADEH HAZIR.", B(160), ACC)
        for j in range(5):
            k = ease((lt - j * .06) / .35)
            paste_c(img, wine_glass(PUNCH), 150 + j * 195, 900 + 200 * (1 - k))
        d = ImageDraw.Draw(img)
        if lt > .4: pill(d, 1150, "NARLI YILBAŞI PUNCH'I", B(100), ACC, INK)
    else:
        lt = t - SC[6][0]
        d = hook_frame(img, t, final=True)  # döngü: son kare açılışa benzesin
        ctext(d, 150, "SHAKER YOK, JIGGER YOK.", B(120), CREAM)
        ctext(d, 280, "SÜRAHİ VE SU BARDAĞI YETER.", B(96), ACC)
        if lt > .3:
            pill(d, 420, "ÜCRETSİZ 5 TARİF İÇİN", B(80), CREAM, INK)
            pill(d, 545, "YORUMLARA \"TARİF\" YAZ,", B(80), ACC, INK)
            pill(d, 670, "DM'DEN GÖNDEREYİM.", B(80), CREAM, INK)
    img.convert("RGB").save(f"{FR}/{fi:04d}.jpg", quality=88)


# ---- sound: real recordings (Mixkit) + music bed ----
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


put("kopuk_dokme", 0.0, 2.2, 1.0); put("serefe", 1.5, 1.0, .8)
put("vuus", SC[1][0], .4, .45); put("buz", SC[1][0] + .25, 1.3)
put("vuus", SC[2][0], .4, .4)
for j in range(NI):
    put("pop", SC[2][0] + j * STEP, .3, .4); put("dokme", SC[2][0] + j * STEP + .2, .75, .95)
ice = real("buz", None, trim=False)
if ice is not None:
    rr = np.random.default_rng(5); tt = SC[3][0] + .1
    while tt < SC[3][1] - .1:
        st = rr.uniform(.30, .40); g = ice[int(st * sfx.SR):int((st + .12) * sfx.SR)].copy() * np.hanning(int(.12 * sfx.SR)) ** .5
        m.add(g, tt, gain=rr.uniform(.35, .6)); tt += (2 * math.pi / 9) / 2 + rr.uniform(-.03, .03)
put("kopuk_dokme", SC[4][0] + .1, 1.5, .9)
put("serefe", SC[5][0] + .3, 1.2)
put("kopuk_dokme", SC[6][0], 2.0, .6); put("pop", SC[6][0] + .3, .3, .5); put("kadeh", SC[6][0] + 1.2, 1.2, .6)
mus = real("muzik_yilbasi", TOTAL + .5, fade=1.2, trim=False)
if mus is not None:
    mus = mus[:len(m.L)]; fi_ = int(.4 * sfx.SR); mus[:fi_] *= np.linspace(0, 1, fi_)
    env = np.abs(m.L) + np.abs(m.R); k_ = int(.08 * sfx.SR); env = np.convolve(env, np.ones(k_) / k_, mode="same")
    bed = mus * (1 - .45 * np.clip(env / .12, 0, 1)) * .32
    m.L[:len(bed)] += bed; m.R[:len(bed)] += bed
m.write(f"{FR}/audio.wav", target=-1.5, room=False)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{FR}/%04d.jpg", "-i", f"{FR}/audio.wav", "-shortest",
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", OUT], check=True)
print("ok", OUT, N, "frames", round(TOTAL, 1), "s")
