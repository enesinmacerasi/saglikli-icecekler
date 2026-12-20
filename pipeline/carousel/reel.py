"""Reels prototipi: 'Shaker'ın yok mu? Kavanozla Daiquiri' (1080x1920, 30 fps, ~17 sn, müziksiz; müzik Instagram'da eklenir)."""
import sys, os, subprocess, math
from kk7 import *

import json
OUT = sys.argv[1] if len(sys.argv) > 1 else "reel_daiquiri.mp4"
# config: {"name": "DAIQUIRI", "items": ["4 KAŞIK BEYAZ ROM", ...3 satır], "liquid": [r,g,b], "glass": "coupe|rocks|highball",
#          "fruit": "lime|lemon|orange", "spirit_label": "ROM"}
CFG = dict(name="DAIQUIRI", items=["ROM: 1 SHOT VEYA 3 YEMEK KAŞIĞI", "LIME: YARIM SHOT VEYA 1,5 YEMEK KAŞIĞI", "ŞEKER ŞURUBU: 1/3 SHOT VEYA 1 YEMEK KAŞIĞI"], liquid=[226, 236, 176],
           glass="coupe", fruit="lime", spirit_label="ROM")
if len(sys.argv) > 2: CFG.update(json.load(open(sys.argv[2])))
FR = "reel_frames"; os.makedirs(FR, exist_ok=True)
RW, RH, FPS = 1080, 1920, 30
P = PALETTES["komur"]
BG = P["bg"]; LIMEG = P["emph_text"]
DAQ = tuple(CFG["liquid"])
FRUITS = {"lime": (LIME_D, LIME, LIME_L), "lemon": ((214, 170, 30), (250, 214, 60), (255, 236, 150)), "orange": (OR_RIND, ORANGE, ORANGE_L)}
FR_C = FRUITS.get(CFG["fruit"], FRUITS["lime"])
ACC = tuple(CFG.get("accent", LIMEG))


def down(L):  # S-scaled layer -> 1x
    return L.resize((max(1, L.width // S), max(1, L.height // S)), Image.LANCZOS)


def fnt(p, s): return ImageFont.truetype(p, s)


B = lambda s: fnt(BEBAS, s)
FI = lambda s: fnt(FIRA, s)

# ---- static layers ----
base = Image.new("RGB", (RW, RH), BG)
grain_src = Image.effect_noise((RW, RH), 10).convert("L")
base = Image.composite(Image.new("RGB", (RW, RH), gr(BG, 8)), base, grain_src.point(lambda v: 60 if v > 140 else 0)).convert("RGBA")
logo = Image.new("RGBA", (W, 200 * S), (0, 0, 0, 0)); lw = wordmark(logo, 0, 0, 110 * S, *P["logo"]); logo = down(logo.crop((0, 0, lw, 110 * S)))
def pomegranate_half(R=520):
    """giant pomegranate cross-section: rind, cream membranes, ruby arils in chambers"""
    L = Image.new("RGBA", (2 * R + 20, 2 * R + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(L); c = R + 10
    d.ellipse((c - R, c - R, c + R, c + R), fill=(140, 22, 36))
    d.ellipse((c - R * .93, c - R * .93, c + R * .93, c + R * .93), fill=(246, 222, 200))
    rr = random.Random(11); n = 6
    for i in range(n):
        a0 = i * 2 * math.pi / n + .08; a1 = (i + 1) * 2 * math.pi / n - .08
        for _ in range(170):
            a = rr.uniform(a0, a1); r = R * .9 * math.sqrt(rr.uniform(.04, 1))
            if r < R * .12: continue
            x = c + r * math.cos(a); y = c + r * math.sin(a); s_ = rr.uniform(16, 26); ang = rr.uniform(0, math.pi)
            pts = [(x + s_ * math.cos(ang + k * math.pi / 3) * (1 if k % 2 else .8), y + s_ * math.sin(ang + k * math.pi / 3) * (1 if k % 2 else .8)) for k in range(6)]
            d.polygon(pts, fill=rr.choice([(196, 18, 48), (214, 30, 60), (176, 12, 40)]))
            d.ellipse((x - s_ * .35, y - s_ * .5, x - s_ * .05, y - s_ * .2), fill=(255, 140, 160))
    for i in range(n):
        a = i * 2 * math.pi / n
        d.line((c, c, c + R * .92 * math.cos(a), c + R * .92 * math.sin(a)), fill=(246, 222, 200), width=14)
    d.ellipse((c - R * .12, c - R * .12, c + R * .12, c + R * .12), fill=(246, 222, 200))
    return L


lime_bg = pomegranate_half() if CFG["fruit"] == "pomegranate" else down(art_wheel(*FR_C, r=520, seg=12, seed=4))
from mj_art import art_highball
coupe = down({"coupe": lambda: art_coupe(DAQ, k=1.1, garnish="lime" if CFG["fruit"] == "lime" else None),
              "rocks": lambda: art_rocks(DAQ, k=1.0, peel=CFG["fruit"] == "orange"),
              "highball": lambda: art_highball(DAQ, k=.9)}[CFG["glass"]]())
if CFG["fruit"] == "pomegranate":  # nar taneleri süs
    dd = ImageDraw.Draw(coupe); rr_ = random.Random(5); cx_ = coupe.width / 2; top_ = int(120 * 1.1)
    for k_ in range(9):
        x_ = cx_ + rr_.uniform(-150, 150); y_ = top_ + rr_.uniform(-14, 10); s_ = rr_.uniform(13, 17)
        dd.ellipse((x_ - s_, y_ - s_ * 1.1, x_ + s_, y_ + s_ * 1.1), fill=(200, 20, 50)); dd.ellipse((x_ - s_ * .5, y_ - s_ * .7, x_ - s_ * .1, y_ - s_ * .3), fill=(255, 150, 170))
rum = down(art_bottle((240, 240, 232), glass=(206, 226, 222), label=CFG["spirit_label"], cap=(196, 60, 50), h=560))
limew = down(art_wheel(*FR_C, r=150, seg=10, seed=2))


def jar(level, liquid=DAQ, ice=True, lid=True, ang=0.0):
    """mason jar 420x620; level 0..1"""
    L = Image.new("RGBA", (520, 760), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    x0, x1, top, bot = 60, 460, 150, 720
    d.rounded_rectangle((x0, top, x1, bot), 60, fill=(206, 228, 232, 120), outline=CREAM, width=10)
    if level > 0.02:
        ly = bot - 14 - (bot - top - 40) * level
        d.rounded_rectangle((x0 + 14, ly, x1 - 14, bot - 14), 46, fill=liquid)
        if ly + 40 < bot - 60: d.rectangle((x0 + 14, ly, x1 - 14, ly + 40), fill=liquid)
        d.ellipse((x0 + 14, ly - 14, x1 - 14, ly + 14), fill=gr(liquid, 20))
    if ice:
        rr = random.Random(3)
        for (cx, cy) in [(170, 600), (320, 610), (240, 480), (360, 470), (150, 380)]:
            a = rr.uniform(-.5, .5); r = 62
            pts = [(cx + r * math.cos(a + i * math.pi / 2), cy + r * math.sin(a + i * math.pi / 2)) for i in range(4)]
            d.polygon(pts, fill=(226, 240, 244, 210)); d.line(pts + [pts[0]], fill=(255, 255, 255), width=5)
    d.line((x0 + 40, top + 60, x0 + 50, bot - 80), fill=(255, 255, 255, 180), width=14)
    d.rectangle((x0 + 20, top - 30, x1 - 20, top + 10), fill=(206, 228, 232, 160), outline=CREAM, width=8)
    if lid:
        d.rounded_rectangle((x0 + 4, top - 110, x1 - 4, top - 24), 18, fill=(196, 160, 80))
        for i in range(5):
            d.line((x0 + 30, top - 96 + i * 16, x1 - 30, top - 96 + i * 16), fill=(170, 132, 60), width=4)
    if ang: L = L.rotate(ang, expand=True, resample=Image.BICUBIC)
    return L


def shot_glass(liquid):
    L = Image.new("RGBA", (200, 240), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.polygon([(20, 20), (180, 20), (160, 220), (40, 220)], fill=(214, 232, 236, 140), outline=CREAM)
    d.polygon([(34, 70), (166, 70), (152, 190), (48, 190)], fill=liquid)
    d.rectangle((40, 190, 160, 222), fill=(230, 240, 242))
    d.line([(20, 20), (40, 220), (160, 220), (180, 20)], fill=CREAM, width=8)
    d.line((48, 40, 60, 180), fill=(255, 255, 255), width=8)
    return L


def paste_c(img, L, cx, cy, shadow=True):
    x, y = int(cx - L.width / 2), int(cy - L.height / 2)
    if shadow:
        sh = Image.new("RGBA", L.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 150), (0, 0), L); sh = sh.filter(ImageFilter.GaussianBlur(14))
        img.alpha_composite(sh, (x + 14, y + 20))
    img.alpha_composite(L, (x, y))


def ctext(d, y, t, f, col):
    d.text((RW / 2 - d.textlength(t, font=f) / 2, y), t, font=f, fill=col)


def ease(t): t = max(0, min(1, t)); return 1 - (1 - t) ** 3


def pill(d, y, t, f, fill, col, maxw=940):
    while d.textlength(t, font=f) > maxw: f = B(f.size - 2)
    w = d.textlength(t, font=f)
    d.rounded_rectangle((RW / 2 - w / 2 - 34, y - 14, RW / 2 + w / 2 + 34, y + f.size + 18), 40, fill=fill)
    ctext(d, y, t, f, col)


NI = len(CFG["items"])
_s2 = 1.2 * NI + .4
SCENES = [(0, 3.4), (3.4, 5.8), (5.8, 5.8 + _s2), (5.8 + _s2, 8.8 + _s2), (8.8 + _s2, 10.4 + _s2), (10.4 + _s2, 13.8 + _s2)]
TOTAL = SCENES[-1][1]
N = int(TOTAL * FPS)
for fi in range(N):
    t = fi / FPS
    img = base.copy(); d = ImageDraw.Draw(img)
    # big lime backdrop, slowly rotating
    lb = lime_bg.rotate(-t * 6, resample=Image.BICUBIC)
    img.alpha_composite(lb, (int(RW - lb.width * .42), int(1560 - lb.height / 2)))
    d = ImageDraw.Draw(img)
    if t < SCENES[0][1]:
        k = ease(t / .5)
        ctext(d, 230 - 60 * (1 - k), "EVDE KOKTEYL", B(150), CREAM)
        ctext(d, 380 - 60 * (1 - k), "YAPMAK İSTİYORSUN.", B(120), CREAM)
        if t > 1.2:
            k2 = ease((t - 1.2) / .4)
            ctext(d, 560 + 50 * (1 - k2), "SHAKER'IN YOK MU?", B(150), ACC)
        if t > 2.3:
            pill(d, 790, "SORUN DEĞİL.", B(110), CREAM, INK)
        paste_c(img, jar(0, ice=False, ang=6 * math.sin(t * 5)), RW / 2, 1380)
    elif t < SCENES[1][1]:
        lt = t - SCENES[1][0]
        ctext(d, 330, "1. KAVANOZA", B(150), CREAM); ctext(d, 480, "BUZ DOLDUR.", B(150), ACC)
        J = jar(0, ice=lt > .9, lid=False)
        paste_c(img, J, RW / 2, 1230)
        d = ImageDraw.Draw(img)
        if lt < .9:  # falling cubes
            for j, (cx, sp) in enumerate([(470, 1.0), (600, 1.2), (540, .9)]):
                yy = 700 + (lt * sp) * 700
                r = 50; a = lt * 3 + j
                pts = [(cx + r * math.cos(a + i * math.pi / 2), yy + r * math.sin(a + i * math.pi / 2)) for i in range(4)]
                d.polygon(pts, fill=(226, 240, 244)); d.line(pts + [pts[0]], fill=(255, 255, 255), width=5)
    elif t < SCENES[2][1]:
        lt = t - SCENES[2][0]
        ctext(d, 260, "2. SHOT BARDAĞIYLA", B(130), CREAM); ctext(d, 390, "YA DA KAŞIKLA EKLE.", B(130), ACC)
        lvl = min(.62, lt / (1.2 * NI) * .62)
        paste_c(img, jar(lvl, lid=False), RW / 2, 1360)
        d = ImageDraw.Draw(img)
        items = CFG["items"]
        for j, it in enumerate(items):
            if lt > j * 1.2:
                pill(d, 545 + j * (100 if NI > 3 else 108), it, B(64 if NI > 3 else 70), CREAM if j % 2 == 0 else ACC, INK)
        ph = lt % 1.2; j = int(lt // 1.2)
        if j < NI and ph < .95:  # shot glass tipping in, pouring a stream
            tilt = 40 + 90 * ease(ph / .25)
            cols = [(236, 236, 226), LIME_L, (250, 246, 230)] if CFG.get("pour_cols") is None else [tuple(c) for c in CFG["pour_cols"]]
            sg = shot_glass(cols[j]).rotate(tilt, expand=True, resample=Image.BICUBIC)
            paste_c(img, sg, 745, 1060)
            d = ImageDraw.Draw(img)
            if ph > .25:
                d.line([(675, 1085), (625, 1110), (595, 1200)], fill=gr(cols[j], -20), width=14, joint="curve")
    elif t < SCENES[3][1]:
        lt = t - SCENES[3][0]
        ctext(d, 300, "3. KAPAĞI KAPAT,", B(130), CREAM); ctext(d, 430, "15 SANİYE SALLA.", B(130), ACC)
        a = 22 * math.sin(lt * 14); dx = 40 * math.sin(lt * 14 + .6)
        paste_c(img, jar(.62, ang=a), RW / 2 + dx, 1180)
        d = ImageDraw.Draw(img)
        for side in (-1, 1):
            for j in range(3):
                x = RW / 2 + side * (330 + j * 10); y = 1000 + j * 90
                d.line((x, y, x + side * 90, y - 30), fill=CREAM, width=10)
        sec = min(15, int(lt / 3 * 15) + 1)
        pill(d, 1620, f"{sec} SN", B(90), CREAM, INK)
    elif t < SCENES[4][1]:
        lt = t - SCENES[4][0]
        ctext(d, 300, "4. SÜZ.", B(160), CREAM); ctext(d, 460, "BİTTİ.", B(160), ACC)
        k = ease(lt / .6)
        paste_c(img, coupe, RW / 2, 1150 + 300 * (1 - k))
        d = ImageDraw.Draw(img)
        if lt > .55: pill(d, 1600, CFG["name"], B(110), ACC, INK)
    else:
        lt = t - SCENES[5][0]
        ctext(d, 300, "SHAKER YOK,", B(150), CREAM); ctext(d, 450, "JIGGER YOK.", B(150), CREAM)
        ctext(d, 600, "KAVANOZ VE SHOT BARDAĞI YETER.", B(88), ACC)
        paste_c(img, coupe, RW / 2 - 250, 1130)
        c = Image.open("/home/claude/book/assets/cover_evde.png").convert("RGBA")
        c = c.resize((360, int(360 * c.height / c.width)), Image.LANCZOS).rotate(-5, expand=True, resample=Image.BICUBIC)
        paste_c(img, c, RW / 2 + 260, 1110)
        d = ImageDraw.Draw(img)
        if lt > .4:
            pill(d, 1400, "ÜCRETSİZ 5 TARİF İÇİN", B(80), CREAM, INK)
            pill(d, 1525, "YORUMLARA \"TARİF\" YAZ,", B(80), ACC, INK)
            pill(d, 1650, "DM'DEN GÖNDEREYİM.", B(80), CREAM, INK)
    img.convert("RGB").save(f"{FR}/{fi:04d}.jpg", quality=88)
# ---- sound design (procedural SFX, synced to scenes) ----
import sfx
import numpy as np
SND = os.environ.get("KK_SESLER", "/home/claude/kk-gorseller/sesler")  # gerçek kayıtlar: buz, dokme, kapak, calkalama, kadeh, vuus (.wav/.mp3/.m4a...)


def real(name, maxdur=None, fade=.08):
    """Enes'in arşivinden gerçek ses (varsa); yoksa None -> sentez yedeği"""
    import glob
    fs = sorted(glob.glob(f"{SND}/{name}.*")) + sorted(glob.glob(f"{SND}/{name}_*.*"))
    if not fs: return None
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", fs[0], "-ac", "1", "-ar", str(sfx.SR), "-f", "s16le", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, "<i2").astype(float) / 32768
    nz = np.where(np.abs(x) > .02)[0]  # baştaki sessizliği kırp
    if len(nz): x = x[max(0, nz[0] - int(.01 * sfx.SR)):]
    if maxdur: x = x[:int(maxdur * sfx.SR)]
    k = min(len(x) // 2, int(fade * sfx.SR)); x[-k:] *= np.linspace(1, 0, k)
    return x / (np.max(np.abs(x)) + 1e-9) * .8


def put(name, synth, t, maxdur=None, pan=0.0, gain=1.0):
    x = real(name, maxdur)
    m.add(x if x is not None else synth, t, pan=pan, gain=gain)


m = sfx.Mix(TOTAL)
put("vuus", sfx.whoosh(.5, .7), 0.0, .7, gain=.6); put("vuus", sfx.whoosh(.4, .5), 1.15, .5, gain=.45); put("pop", sfx.pop(.5), 2.3, .3, gain=.6)
put("vuus", sfx.whoosh(.4, .5), SCENES[1][0], .5, gain=.5)
put("buz", sfx.ice_drop(4, .3, 1.0), SCENES[1][0] + .5, 1.9)
put("vuus", sfx.whoosh(.4, .5), SCENES[2][0], .5, gain=.5)
for j in range(NI):
    t0 = SCENES[2][0] + j * 1.2
    put("pop", sfx.pop(.4), t0, .3, gain=.45)
    put("dokme", sfx.pour(.7, .9, pitch=1.0 + .1 * j), t0 + .25, .85, gain=.9)
put("kapak", sfx.lid_twist(), SCENES[3][0], .6, gain=1.0)
strokes = [(math.pi / 2 + k * math.pi) / 14 for k in range(40)]
strokes = [x for x in strokes if .35 < x < 2.95]
put("calkalama", sfx.shake(strokes, 3.0, 1.1), SCENES[3][0] + .3, 2.7, gain=1.0)
put("dokme", sfx.pour(.85, .8, pitch=.85), SCENES[4][0] + .05, 1.1, gain=.8)
put("kadeh", sfx.glass_ting(1.4, .9), SCENES[4][0] + .6, 1.4)
put("vuus", sfx.whoosh(.5, .6), SCENES[5][0], .7, gain=.5); put("pop", sfx.pop(.4), SCENES[5][0] + .4, .3, gain=.5); put("kadeh", sfx.glass_ting(1.6, .6), SCENES[5][0] + .7, 1.2, gain=.6)
mus = real("muzik", TOTAL + .5, fade=1.2)
if mus is not None:
    mus = mus[:len(m.L)]; fi_ = int(.4 * sfx.SR); mus[:fi_] *= np.linspace(0, 1, fi_)
    env = np.abs(m.L) + np.abs(m.R)
    k_ = int(.08 * sfx.SR); env = np.convolve(env, np.ones(k_) / k_, mode="same")
    duck = 1 - .45 * np.clip(env / .12, 0, 1)
    bed = mus * duck * .32
    m.L[:len(bed)] += bed; m.R[:len(bed)] += bed
m.write(f"{FR}/audio.wav", target=-1.5, room=False)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{FR}/%04d.jpg", "-i", f"{FR}/audio.wav", "-shortest",
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", OUT], check=True)
print("ok", OUT, N, "frames")
