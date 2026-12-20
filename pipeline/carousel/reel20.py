"""Reels 20 – İLK BELGESEL REELS (EK, 11 Aralık 22:30; Enes'in kafein örneği): 'Şampanyanın kabarcıkları aslında bir hataydı.'
Kaynaklar: theconversation.com (bubbles a fault; Dom Pérignon 'trying to get rid of the bubbles'; yöntem, sağlam şişe, mantar İngiltere'den;
Merret 1662 şeker), discovermagazine.com (wine with bubbles a failure; kışın mayalanma durur; zayıf Fransız şişeleri patlar),
nationalgeographic.com (soğuk kış mayalanmayı keser, ısınınca şişede gaz; şişeler patlar; Merret ilk belgelenmiş şeker ekleme),
foodrepublic.com (bubbles a flaw). Görsel dil: kâğıt dokulu sakin animasyon, üstte karaoke altyazı (r20_align.json'dan kelime zamanları).
Kapanış tek CTA: cta_yilbasi (Kalabalığa Kokteyl). Ses r20 (tek parça, %6 hızlandırıldı)."""
import sys, os, json
from reelfx import *
from bold import art_bottle, art_sugar
from kk3 import art_flute
from kk6 import grape
from reel_cta import cta_yilbasi

OUT = sys.argv[1] if len(sys.argv) > 1 else "reel_sampanya_belgesel.mp4"
ONLY = [float(a) for a in sys.argv[2:]]
FR = "reel20_frames"
PAPER = (236, 228, 210); INKB = (58, 46, 38); MUTE = (170, 158, 140); GLASS = (58, 92, 64); WINE = (226, 208, 140)
VO = "/home/claude/kk-gorseller/pipeline/seslendirme/r20"
CFG = json.load(open(VO + ".json")); AL = json.load(open(VO + "_align.json")); LEAD = 0.15

SC = [(0, 2.75), (2.75, 7.73), (7.73, 12.73), (12.73, 16.28), (16.28, 24.63), (24.63, 31.39), (31.39, 36.39), (36.39, 44.64)]
CT = 7
if os.environ.get("REEL_SC"):
    SC = [tuple(x) for x in json.load(open(os.environ["REEL_SC"]))]
TOTAL = SC[-1][1]; N = int(TOTAL * FPS)

# kelime zamanları: her sahne metninin kelimeleri + sesteki başlama anı
WORDS = []; pos = 0
for k, p in enumerate(CFG["sahneler"]):
    p = p.strip(); ws = []; i = 0
    for w in p.split(" "):
        ci = pos + i; ws.append((w, AL["character_start_times_seconds"][min(ci, len(AL["character_start_times_seconds"]) - 1)] + LEAD)); i += len(w) + 1
    WORDS.append(ws); pos += len(p) + 1

# kâğıt doku + vinyet (bir kez)
rs = random.Random(3)
_tex = Image.new("RGBA", (RW, RH), PAPER + (255,)); _d = ImageDraw.Draw(_tex)
for _ in range(9000):
    x, y = rs.uniform(0, RW), rs.uniform(0, RH); c = rs.randint(-14, 10)
    _d.point((x, y), fill=tuple(max(0, min(255, v + c)) for v in PAPER))
_vig = Image.new("L", (RW, RH), 0); ImageDraw.Draw(_vig).ellipse((-300, -200, RW + 300, RH + 200), fill=255)
_vig = _vig.filter(ImageFilter.GaussianBlur(220))
_dark = Image.new("RGBA", (RW, RH), (120, 96, 70, 120)); _dark.putalpha(_vig.point(lambda v: int((255 - v) * .55)))
_tex.alpha_composite(_dark)
DUST = [(rs.uniform(0, RW), rs.uniform(0, RH), rs.uniform(2, 5), rs.uniform(10, 30)) for _ in range(70)]

BOT = down(art_bottle((70, 110, 70), glass=GLASS, label="", label_col=(236, 220, 180), h=620, cap=(150, 120, 60)))
FLUTE = down(art_flute(WINE, twist=False))
SUGAR = down(art_sugar(3, 120))


def background(t):
    img = _tex.copy(); d = ImageDraw.Draw(img)
    for (x, y, r, sp) in DUST:
        yy = (y - t * sp) % RH; xx = x + 14 * math.sin(t * .6 + y)
        d.ellipse((xx - r, yy - r, xx + r, yy + r), fill=(200, 184, 150, 120))
    return img


def subtitle(img, sc, t):
    d = ImageDraw.Draw(img); f = FI(46); maxw = 900
    lines, cur, w = [], [], 0
    for wd, ts in WORDS[sc]:
        ww = d.textlength(wd + " ", font=f)
        if cur and w + ww > maxw: lines.append(cur); cur, w = [], 0
        cur.append((wd, ts)); w += ww
    if cur: lines.append(cur)
    y = 210
    for ln in lines[:4]:
        tw = sum(d.textlength(wd + " ", font=f) for wd, _ in ln); x = RW / 2 - tw / 2
        for wd, ts in ln:
            k = ease((t - ts + .05) / .25)
            col = tuple(int(MUTE[i] + (INKB[i] - MUTE[i]) * k) for i in range(3))
            d.text((x, y), wd, font=f, fill=col); x += d.textlength(wd + " ", font=f)
        y += 62


def bubbles_in(img, cx, top, bot, hw, t, n=30, seed=1, col=(255, 250, 225)):
    d = ImageDraw.Draw(img); rr = random.Random(seed)
    for i in range(n):
        x0 = rr.uniform(-hw, hw); sp = rr.uniform(60, 160); ph = rr.uniform(0, 10); r = rr.uniform(3, 7)
        y = bot - ((t * sp + ph * 50) % (bot - top))
        d.ellipse((cx + x0 - r, y - r, cx + x0 + r, y + r), outline=col, width=2)


def vine(img, t, x0, y0, bare=False):
    d = ImageDraw.Draw(img)
    pts = [(x0 + i * 60, y0 + 30 * math.sin(i * .7 + t * .3)) for i in range(16)]
    d.line(pts, fill=(110, 84, 60), width=14, joint="curve")
    for i in range(1, 15, 2):
        x, y = pts[i]
        if not bare:
            for k in range(7):
                grape(d, x + (k % 3 - 1) * 22, y + 40 + (k // 3) * 34, 18)
        else:
            d.line((x, y, x + 30, y - 50), fill=(110, 84, 60), width=8)


def snow(img, t, k=1.0):
    d = ImageDraw.Draw(img); rr = random.Random(7)
    for _ in range(int(110 * k)):
        x = rr.uniform(0, RW); sp = rr.uniform(50, 120); y = (rr.uniform(0, RH) + t * sp) % RH; r = rr.uniform(4, 9)
        d.ellipse((x + 20 * math.sin(t + x) - r, y - r, x + 20 * math.sin(t + x) + r, y + r), fill=(255, 255, 255, 220))


def frame(fi):
    t = fi / FPS
    sc, lt = scene_of(SC, t)
    img = background(t)
    z = 1 + .03 * lt / max(1, SC[sc][1] - SC[sc][0])  # çok yavaş yakınlaşma
    if sc == 0:
        fl = FLUTE.resize((int(FLUTE.width * 1.7 * z), int(FLUTE.height * 1.7 * z)), Image.LANCZOS)
        paste_c(img, fl, RW / 2, 1150, shadow=False)
        bubbles_in(img, RW / 2, 820, 1150, 120, t, 40)
    elif sc == 1:
        vine(img, t, -40, 1000, bare=True)
        snow(img, t)
        d = ImageDraw.Draw(img)
        bs = BOT.resize((int(BOT.width * .5), int(BOT.height * .5)), Image.LANCZOS).rotate(90, expand=True)
        for r_ in range(2):  # mahzende yatan şişeler
            for i in range(3):
                paste_c(img, bs, 200 + i * 340 + 40 * r_, 1380 + r_ * 150 + 4 * math.sin(t + i), shadow=False)
    elif sc == 2:
        d = ImageDraw.Draw(img); k = ease(lt / 2)
        d.ellipse((RW / 2 - 140, 520 - 60 * k, RW / 2 + 140, 800 - 60 * k), fill=(246, 206, 120, int(200 * k)))
        b = BOT.resize((int(BOT.width * 1.6), int(BOT.height * 1.6)), Image.LANCZOS)
        paste_c(img, b, RW / 2, 1220, shadow=False)
        bubbles_in(img, RW / 2, 1100, 1560, 110, t, int(10 + 40 * ease(lt / 3)), seed=3)
    elif sc == 3:
        b = BOT.resize((int(BOT.width * 1.6), int(BOT.height * 1.6)), Image.LANCZOS)
        if lt < 1.6:
            sh = 6 * math.sin(lt * 50) * ease(lt / 1.6)
            paste_c(img, b.rotate(sh * .4, expand=True), RW / 2 + sh, 1220, shadow=False)
            bubbles_in(img, RW / 2, 1100, 1560, 110, t, 60, seed=3)
        else:
            d = ImageDraw.Draw(img); u = lt - 1.6; rr = random.Random(9)
            for _ in range(26):  # cam kırıkları
                a = rr.uniform(0, 2 * math.pi); v = rr.uniform(300, 700); x = RW / 2 + math.cos(a) * v * u; y = 1250 + math.sin(a) * v * u + 400 * u * u
                s = rr.uniform(14, 34); pts = [(x + s * math.cos(a + j * 2.1), y + s * math.sin(a + j * 2.1)) for j in range(3)]
                d.polygon(pts, fill=GLASS)
            for _ in range(60):  # köpük
                a = rr.uniform(0, 2 * math.pi); v = rr.uniform(100, 500); x = RW / 2 + math.cos(a) * v * u; y = 1250 + math.sin(a) * v * u; r = rr.uniform(6, 16)
                d.ellipse((x - r, y - r, x + r, y + r), fill=(250, 244, 220))
    elif sc == 4:
        d = ImageDraw.Draw(img)
        d.rectangle((140, 700, 940, 1700), fill=(214, 204, 184)); d.pieslice((140, 400, 940, 1000), 180, 360, fill=(214, 204, 184))  # manastır kemeri
        d.rectangle((260, 860, 820, 1700), fill=(196, 184, 160)); d.pieslice((260, 600, 820, 1120), 180, 360, fill=(196, 184, 160))
        bs = BOT.resize((int(BOT.width * .36), int(BOT.height * .36)), Image.LANCZOS).rotate(90, expand=True)
        for r_ in range(3):
            for c_ in range(2):
                ok = (r_ * 2 + c_) % 3 != 1
                x, y = 420 + c_ * 250, 1100 + r_ * 170
                if ok: paste_c(img, bs, x, y + 3 * math.sin(t + c_), shadow=False)
                else:
                    d = ImageDraw.Draw(img); d.line((x - 50, y - 20, x + 50, y + 20), fill=GLASS, width=10); d.line((x - 30, y + 25, x + 40, y - 25), fill=GLASS, width=8)
        if lt > 3.0:
            k = ease((lt - 3.0) / .6); d = ImageDraw.Draw(img); f = FI(40)
            d.text((RW / 2 - d.textlength("Dom Pérignon, keşiş", font=f) / 2, 1760), "Dom Pérignon, keşiş", font=f, fill=tuple(int(MUTE[i] + (INKB[i] - MUTE[i]) * k) for i in range(3)))
    elif sc == 5:
        d = ImageDraw.Draw(img)
        b = BOT.resize((int(BOT.width * 1.5), int(BOT.height * 1.5)), Image.LANCZOS)
        paste_c(img, b, RW / 2 + 140, 1250, shadow=False)
        k = ease(lt / 1.4)
        paste_c(img, SUGAR, 300, 700 + 560 * k + 10 * math.sin(t * 2), shadow=False)
        if lt > 3.5:  # mantar + tel
            u = ease((lt - 3.5) / .5); cx, cy = RW / 2 + 140, 1250 - b.height / 2 + 10 - 120 * (1 - u)
            d = ImageDraw.Draw(img); d.rounded_rectangle((cx - 34, cy - 50, cx + 34, cy + 20), 16, fill=(200, 160, 110)); d.line((cx - 40, cy + 10, cx + 40, cy - 40), fill=(150, 150, 150), width=5); d.line((cx - 40, cy - 40, cx + 40, cy + 10), fill=(150, 150, 150), width=5)
        f = FI(38); d = ImageDraw.Draw(img)
        for i, (txt, dl) in enumerate((("şeker", .8), ("sağlam şişe", 2.5), ("mantar tıpa", 4.0))):
            if lt > dl:
                kk = ease((lt - dl) / .5); d.text((120, 1640 + i * 56), "· " + txt, font=f, fill=tuple(int(MUTE[j] + (INKB[j] - MUTE[j]) * kk) for j in range(3)))
    elif sc == 6:
        a = 6 * math.sin(lt * 1.2) + (8 * ease((lt - 1.5) / .5) if lt > 1.5 else 0)
        for side in (-1, 1):
            fl = FLUTE.resize((int(FLUTE.width * 1.3), int(FLUTE.height * 1.3)), Image.LANCZOS).rotate(-side * a, expand=True, resample=Image.BICUBIC)
            paste_c(img, fl, RW / 2 + side * 170, 1200, shadow=False)
            bubbles_in(img, RW / 2 + side * 170, 880, 1130, 70, t, 20, seed=4 + side)
        if lt > 1.9:
            d = ImageDraw.Draw(img); rr = random.Random(int(lt * 8))
            for _ in range(12):
                x, y = RW / 2 + rr.uniform(-120, 120), 780 + rr.uniform(-80, 60); d.line((x - 10, y, x + 10, y), fill=(220, 180, 80), width=4); d.line((x, y - 10, x, y + 10), fill=(220, 180, 80), width=4)
    else:
        cta_yilbasi(img, lt)
        return img
    subtitle(img, sc, t)
    return img


if render(frame, N, FR, OUT, None, ONLY):
    A = Audio(TOTAL)
    A.put("kadeh", .2, .4, .25)
    A.put("plop", SC[3][0] + 1.6, .4, .6)
    A.put("kapak", SC[5][0] + 3.6, .3, .35)
    A.put("kopuk_dokme", SC[6][0] + .2, 1.2, .35); A.put("kadeh", SC[6][0] + 1.9, .4, .4)
    A.finish(f"{FR}/audio.wav", "muzik_kis")
    encode(FR, f"{FR}/audio.wav", OUT)
    print("ok", OUT, N, "frames", round(TOTAL, 1), "s; durağan kare:", stillness(FR))
