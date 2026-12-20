"""Reels 3: 'Sıcak şarabı sakın kaynatma' – tencerede sıcak şarap (5 kupa). 1080x1920, 30 fps, gerçek sesler + müzik.
Kanca 0. saniyede, ilk karede sonuç (buharı tüten tencere + kupalar), son kare açılışa döner."""
import sys, os, subprocess, math, glob
import numpy as np
from kk7 import *
import sfx

OUT = sys.argv[1] if len(sys.argv) > 1 else "reel_sicak_sarap.mp4"
FR = "reel3_frames"; os.makedirs(FR, exist_ok=True)
SND = os.environ.get("KK_SESLER", "/home/claude/kk-gorseller/sesler")
RW, RH, FPS = 1080, 1920, 30
BG = (58, 20, 26); ACC = (250, 170, 60); WINE = (120, 18, 34); WINE_L = (170, 40, 56)
ITEMS = [("1 PORTAKAL (DİLİMLE)", "orange"), ("2 ÇUBUK TARÇIN", "cinnamon"), ("5 KARANFİL", "clove"), ("3 YEMEK KAŞIĞI ŞEKER YA DA BAL", "sugar")]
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


ORW = down(art_wheel(OR_RIND, ORANGE, ORANGE_L, pith=OR_PITH, r=70, seg=10, seed=3))
ORBIG = down(art_wheel(OR_RIND, ORANGE, ORANGE_L, pith=OR_PITH, r=520, seg=12, seed=6))


def cinnamon(d, cx, cy, L, ang):
    dx, dy = L / 2 * math.cos(ang), L / 2 * math.sin(ang)
    d.line((cx - dx, cy - dy, cx + dx, cy + dy), fill=(120, 66, 34), width=26)
    d.line((cx - dx, cy - dy, cx + dx, cy + dy), fill=(160, 96, 52), width=12)
    for k in (-1, 1): d.ellipse((cx + k * dx - 13, cy + k * dy - 13, cx + k * dx + 13, cy + k * dy + 13), fill=(90, 48, 24))


def clove(d, cx, cy, s=1.0):
    d.line((cx, cy, cx, cy + 34 * s), fill=(70, 36, 20), width=int(8 * s))
    for a in range(4):
        aa = a * math.pi / 2 + .4
        d.ellipse((cx + 10 * s * math.cos(aa) - 7 * s, cy + 10 * s * math.sin(aa) - 7 * s, cx + 10 * s * math.cos(aa) + 7 * s, cy + 10 * s * math.sin(aa) + 7 * s), fill=(90, 46, 24))


def pot(level, t=0.0, steam=True, flame=False, contents=4):
    """tencere: kırmızı şarap, yüzen portakal dilimleri, tarçın, karanfil; buhar"""
    L = Image.new("RGBA", (820, 900), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    x0, x1, top, bot = 120, 700, 440, 800
    if flame:
        for k, (fx, h) in enumerate([(300, 70), (410, 90), (520, 70)]):
            hh = h + 12 * math.sin(t * 14 + k)
            d.polygon([(fx - 26, bot + 70), (fx, bot + 70 - hh), (fx + 26, bot + 70)], fill=(60, 120, 250))
            d.polygon([(fx - 12, bot + 70), (fx, bot + 70 - hh * .55), (fx + 12, bot + 70)], fill=(160, 210, 255))
        d.rectangle((200, bot + 70, 620, bot + 86), fill=(80, 80, 86))
    d.rounded_rectangle((x0 - 70, top + 40, x0 + 10, top + 90), 20, fill=(70, 70, 78))
    d.rounded_rectangle((x1 - 10, top + 40, x1 + 70, top + 90), 20, fill=(70, 70, 78))
    d.rounded_rectangle((x0, top, x1, bot), 50, fill=(150, 150, 160))
    d.rectangle((x0, top, x1, top + 60), fill=(150, 150, 160))
    d.ellipse((x0, top - 50, x1, top + 50), fill=(110, 110, 120))
    if level > .02:
        d.ellipse((x0 + 22, top - 36, x1 - 22, top + 36), fill=WINE)
        d.ellipse((x0 + 60, top - 24, x0 + 260, top + 6), fill=WINE_L)
        if contents >= 1:
            for (ox, oy) in [(300, top - 4), (500, top + 6)]:
                L.alpha_composite(ORW.resize((120, 120)), (ox - 60, oy - 40))
            d = ImageDraw.Draw(L)
        if contents >= 2: cinnamon(d, 420, top - 6, 170, .3)
        if contents >= 3:
            for (cx, cy) in [(250, top + 10), (380, top + 18), (560, top - 14), (610, top + 8), (470, top + 16)]: clove(d, cx, cy - 16, .8)
    d.line((x0 + 40, top + 90, x0 + 50, bot - 60), fill=(200, 200, 210), width=16)
    if steam:
        for k in range(4):
            ph = (t * .8 + k * .25) % 1.0
            sx = 260 + k * 110; sy = top - 70 - ph * 300
            pts = [(sx + 26 * math.sin(ph * 8 + j * .6 + k), sy - j * 22) for j in range(10)]
            al = int(200 * (1 - ph))
            d.line(pts, fill=(255, 245, 240, al), width=14, joint="curve")
    return L


def mug(fill=1.0):
    L = Image.new("RGBA", (300, 320), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((200, 90, 290, 220), 40, outline=CREAM, width=22)
    d.rounded_rectangle((20, 40, 230, 300), 30, fill=(236, 226, 206))
    d.ellipse((20, 20, 230, 70), fill=(214, 204, 186))
    if fill > .05:
        d.ellipse((34, 28, 216, 62), fill=WINE)
        L.alpha_composite(ORW.resize((70, 70)), (120, 10))
        d = ImageDraw.Draw(L)
        cinnamon(d, 90, 30, 120, -1.1)
    return L


bottle = down(art_bottle(WINE, glass=(60, 26, 32), label="ŞARAP", cap=(150, 30, 40), h=600))
base = Image.new("RGBA", (RW, RH), BG + (255,)); bd = ImageDraw.Draw(base)
rs = random.Random(8)
for _ in range(90):  # kar taneleri
    x, y, r = rs.uniform(0, RW), rs.uniform(0, RH), rs.uniform(2, 6)
    bd.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, rs.randint(50, 140)))

STEP = 1.0
SC = [(0, 1.2), (1.2, 2.6), (2.6, 2.6 + STEP * NI), (2.6 + STEP * NI, 4.6 + STEP * NI), (4.6 + STEP * NI, 6.0 + STEP * NI),
      (6.0 + STEP * NI, 7.4 + STEP * NI), (7.4 + STEP * NI, 10.6 + STEP * NI)]
TOTAL = SC[-1][1]; N = int(TOTAL * FPS)
PX = RW / 2


def hook_frame(img, t):
    paste_c(img, pot(1, t, flame=True), PX, 1180)
    for x in (170, 910): paste_c(img, mug(), x, 1500)
    return ImageDraw.Draw(img)


for fi in range(N):
    t = fi / FPS
    img = base.copy()
    ob = ORBIG.rotate(-t * 5, resample=Image.BICUBIC)
    img.alpha_composite(ob, (int(RW - ob.width * .38), int(1700 - ob.height / 2)))
    d = ImageDraw.Draw(img)
    if t < SC[0][1]:
        d = hook_frame(img, t)
        ctext(d, 170, "SICAK ŞARABI", B(190), CREAM)
        ctext(d, 360, "SAKIN KAYNATMA.", B(190), ACC)
    elif t < SC[1][1]:
        lt = t - SC[1][0]
        ctext(d, 200, "1. ŞARABI", B(170), CREAM); ctext(d, 360, "TENCEREYE DÖK.", B(170), ACC)
        paste_c(img, pot(min(1, lt / 1.0), t, steam=False, contents=0), PX, 1240)
        bt = bottle.rotate(125, expand=True, resample=Image.BICUBIC)
        paste_c(img, bt, 800, 1010)
        d = ImageDraw.Draw(img)
        d.line([(665, 1065), (600, 1095), (560, 1200)], fill=WINE_L, width=20, joint="curve")
    elif t < SC[2][1]:
        lt = t - SC[2][0]
        ctext(d, 170, "2. İÇİNE EKLE:", B(160), CREAM)
        j = min(NI - 1, int(lt // STEP)); ph = lt % STEP
        paste_c(img, pot(1, t, steam=False, contents=min(3, j + (1 if ph > .5 else 0))), PX, 1260)
        d = ImageDraw.Draw(img)
        for k, (it, _) in enumerate(ITEMS):
            if lt > k * STEP: pill(d, 380 + k * 100, it, B(70), CREAM if k % 2 == 0 else ACC, INK)
        if ph < .5:  # malzeme düşüyor
            yy = 760 + ph / .5 * 380; kind = ITEMS[j][1]
            if kind == "orange": img.alpha_composite(ORW, (int(PX - 70), int(yy - 70)))
            elif kind == "cinnamon": cinnamon(d, PX, yy, 170, .4 + ph * 3)
            elif kind == "clove":
                for q in range(3): clove(d, PX - 60 + q * 60, yy - q * 20, 1.0)
            else:
                d.ellipse((PX - 90, yy - 30, PX + 30, yy + 30), fill=(200, 200, 206)); d.line((PX + 20, yy, PX + 170, yy - 60), fill=(200, 200, 206), width=18)
                d.ellipse((PX - 70, yy - 20, PX + 10, yy + 14), fill=(250, 246, 236))
    elif t < SC[3][1]:
        lt = t - SC[3][0]
        ctext(d, 170, "3. KISIK ATEŞTE", B(160), CREAM); ctext(d, 330, "15 DAKİKA ISIT.", B(160), ACC)
        pill(d, 530, "KAYNATMA! ALKOLÜ UÇAR.", B(90), CREAM, INK)
        paste_c(img, pot(1, t, flame=True), PX, 1220)
    elif t < SC[4][1]:
        lt = t - SC[4][0]
        ctext(d, 200, "4. SÜZ,", B(170), CREAM); ctext(d, 360, "KUPALARA DOLDUR.", B(170), ACC)
        paste_c(img, pot(1, t), PX - 150, 1180)
        paste_c(img, mug(ease(lt / .8)), 830, 1380)
        d = ImageDraw.Draw(img)
        if lt < .8: d.line([(560, 880), (720, 1000), (800, 1240)], fill=WINE_L, width=16, joint="curve")
    elif t < SC[5][1]:
        lt = t - SC[5][0]
        ctext(d, 200, "BİTTİ.", B(190), CREAM); ctext(d, 390, "5 KUPA HAZIR.", B(170), ACC)
        for j in range(3):
            k = ease((lt - j * .08) / .35)
            paste_c(img, mug(), 220 + j * 320, 1000 + 200 * (1 - k))
        d = ImageDraw.Draw(img)
        if lt > .4: pill(d, 1250, "SICAK ŞARAP", B(110), ACC, INK)
    else:
        lt = t - SC[6][0]
        d = hook_frame(img, t)
        ctext(d, 150, "SHAKER YOK, JIGGER YOK.", B(120), CREAM)
        ctext(d, 280, "TENCERE VE KAŞIK YETER.", B(100), ACC)
        if lt > .3:
            pill(d, 420, "ÜCRETSİZ 5 TARİF İÇİN", B(80), CREAM, INK)
            pill(d, 545, "YORUMLARA \"TARİF\" YAZ,", B(80), ACC, INK)
            pill(d, 670, "DM'DEN GÖNDEREYİM.", B(80), CREAM, INK)
    img.convert("RGB").save(f"{FR}/{fi:04d}.jpg", quality=88)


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


put("fokur", 0.0, 1.1, .7)
put("vuus", SC[1][0], .4, .45); put("dokme", SC[1][0] + .1, 1.3, .95)
put("vuus", SC[2][0], .4, .4)
for j in range(NI):
    put("pop", SC[2][0] + j * STEP, .3, .4); put("plop", SC[2][0] + j * STEP + .45, .6, .7)
for k in range(3): put("fokur", SC[3][0] + .1 + k * .65, .7, .65)
put("dokme", SC[4][0] + .05, 1.0, .85)
put("serefe", SC[5][0] + .3, 1.2)
put("vuus", SC[6][0], .5, .45); put("pop", SC[6][0] + .3, .3, .5); put("fokur", SC[6][0] + .6, 1.0, .5)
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
