"""Reels hareket kütüphanesi (Enes, 5 Aralık: ekran hiç sabit durmasın).
slide/pop yazılar, bottle_pour (şişe girer-kalkar-döker-çıkar), punch (sahne girişinde zoom), ses mikseri.
Kullanım: from reelfx import *   (reel8.py örnek)"""
import os, math, random, glob, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from kk import BEBAS, FIRA, S
import sfx

RW, RH, FPS = 1080, 1920, 30
CREAM = (246, 234, 214); INK = (34, 24, 20)
SND = os.environ.get("KK_SESLER", "/home/claude/kk-gorseller/sesler")
B = lambda s: ImageFont.truetype(BEBAS, s)
FI = lambda s: ImageFont.truetype(FIRA, s)
_D = ImageDraw.Draw(Image.new("RGBA", (1, 1)))


def ease(t): t = max(0, min(1, t)); return 1 - (1 - t) ** 3


def back(t):
    t = max(0, min(1, t)); c = 1.9
    return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2


def down(L): return L.resize((max(1, L.width // S), max(1, L.height // S)), Image.LANCZOS)


def paste_c(img, L, cx, cy, shadow=True):
    x, y = int(cx - L.width / 2), int(cy - L.height / 2)
    if shadow:
        sh = Image.new("RGBA", L.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 150), (0, 0), L); sh = sh.filter(ImageFilter.GaussianBlur(14))
        img.alpha_composite(sh, (x + 14, y + 20))
    img.alpha_composite(L, (x, y))


def fit(t, f, maxw=1000):
    while _D.textlength(t, font=f) > maxw: f = B(f.size - 4)
    return f


def text_layer(t, f, col, box=None):
    w = int(_D.textlength(t, font=f)); pad = 34 if box else 6; vp = 14 if box else 4
    L = Image.new("RGBA", (w + 2 * pad, int(f.size * 1.25) + 2 * vp), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    if box: d.rounded_rectangle((0, 0, L.width - 1, L.height - 1), 36, fill=box)
    d.text((pad, vp), t, font=f, fill=col)
    return L


def slide(img, y, t, f, col, lt, delay=0.0, side=1, box=None):
    """yazı yandan kayarak gelir (overshoot), sonra hafif nefes alır"""
    if lt < delay: return
    L = text_layer(t, fit(t, f, 960 if box else 1000), col, box)
    k = back((lt - delay) / .35)
    img.alpha_composite(L, (int(RW / 2 - L.width / 2 + side * (1 - k) * 900), int(y + 4 * math.sin((lt - delay) * 5))))


def pop(img, cy, t, f, col, lt, delay=0.0, box=None, rot=0.0, pulse=.03):
    """yazı küçükten büyüyüp yerine oturur, sonra nabız gibi atar"""
    if lt < delay: return
    L = text_layer(t, fit(t, f, 960), col, box)
    k = max(.05, back((lt - delay) / .3) * (1 + pulse * math.sin((lt - delay) * 8)))
    L = L.resize((max(1, int(L.width * k)), max(1, int(L.height * k))), Image.LANCZOS)
    if rot: L = L.rotate(rot, expand=True, resample=Image.BICUBIC)
    img.alpha_composite(L, (int(RW / 2 - L.width / 2), int(cy - L.height / 2)))


def fade_lines(img, y0, lines, lt, delay=0.0, step=.5, size=44, col=CREAM, gap=62):
    """satırlar sırayla, sağdan/soldan kayıp belirerek gelir"""
    for i, ln in enumerate(lines):
        dl = delay + step * i
        if lt < dl: continue
        f = FI(size)
        while _D.textlength(ln, font=f) > 980: f = FI(f.size - 2)
        k = ease((lt - dl) / .3)
        L = Image.new("RGBA", (RW, gap + 8), (0, 0, 0, 0)); ImageDraw.Draw(L).text((RW / 2 - _D.textlength(ln, font=f) / 2, 4), ln, font=f, fill=col)
        L.putalpha(L.split()[3].point(lambda v: int(v * k)))
        img.alpha_composite(L, (int((1 - k) * 120 * (-1) ** i), int(y0 + i * gap)))


def bottle_pour(img, bot_img, target, lt, t_in=.0, t_tilt=.35, t_back=1.5, t_out=1.85, ang_max=125, stream=None, width=22):
    """şişe sağdan girer + kalkar, eğilip döker (titreyerek), doğrulup çıkar. ağız = görüntünün üst ortası. dönüş: döküyor mu"""
    h = bot_img.height
    if lt < t_in or lt > t_out + .35: return False
    if lt < t_tilt:
        u = ease((lt - t_in) / max(.01, t_tilt - t_in)); a = ang_max * .15 * u; off = (1 - u) * 700
    elif lt < t_tilt + .25:
        a = ang_max * (.15 + .85 * back((lt - t_tilt) / .25)); off = 0
    elif lt < t_back:
        a = ang_max + 6 * math.sin((lt - t_tilt) * 14); off = 0
    elif lt < t_out:
        a = ang_max * (1 - .85 * ease((lt - t_back) / (t_out - t_back))); off = 0
    else:
        a = ang_max * .15; off = ease((lt - t_out) / .35) * 800
    rad = math.radians(a); my = -h / 2 + 12
    cx, cy = target[0] - my * math.sin(rad) + off, target[1] - my * math.cos(rad) - off * .4
    pouring = t_tilt + .2 < lt < t_back
    if pouring and stream:
        d = ImageDraw.Draw(img); wob = 6 * math.sin(lt * 30)
        d.line([target, (target[0] - 30 + wob, target[1] + 60), stream[0]], fill=stream[1], width=width, joint="curve")
        rr = random.Random(int(lt * 30))
        for _ in range(5):
            x = stream[0][0] + rr.uniform(-60, 60); y = stream[0][1] - rr.uniform(0, 50); r = rr.uniform(4, 9)
            d.ellipse((x - r, y - r, x + r, y + r), fill=stream[1])
    paste_c(img, bot_img.rotate(a, expand=True, resample=Image.BICUBIC), cx, cy)
    return pouring


def punch(img, lt, dur=.22, amt=.07):
    """sahne girişinde kamera zoom-punch + ufak sarsıntı"""
    if lt > dur: return img
    k = 1 + amt * (1 - lt / dur)
    big = img.resize((int(RW * k), int(RH * k)), Image.BILINEAR)
    sx = int((big.width - RW) / 2 + 10 * math.sin(lt * 80)); sy = int((big.height - RH) / 2)
    return big.crop((sx, sy, sx + RW, sy + RH))


def hook_box(img, y, text, t, size=230, fill=(214, 34, 44), col=CREAM, shake=(0.9, 1.2)):
    """kanca vurgusu: eğik, nabız gibi atan kırmızı kutu; bir kez titrer"""
    f = B(int(size * (1 + .06 * math.sin(t * 9)))); w = _D.textlength(text, font=f)
    box = Image.new("RGBA", (int(w + 90), f.size + 50), (0, 0, 0, 0)); bd = ImageDraw.Draw(box)
    bd.rounded_rectangle((0, 0, box.width - 1, box.height - 1), 30, fill=fill); bd.text((45, 8), text, font=f, fill=col)
    box = box.rotate(-3 + 2 * math.sin(t * 6), expand=True, resample=Image.BICUBIC)
    sh = 14 * math.sin(t * 40) if shake[0] < t < shake[1] else 0
    img.alpha_composite(box, (int(RW / 2 - box.width / 2 + sh), y))


def scene_of(SC, t):
    sc = max(i for i, (a, _) in enumerate(SC) if t >= a)
    return sc, t - SC[sc][0]


# ---------------- ses ----------------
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


class Audio:
    def __init__(self, total): self.m = sfx.Mix(total); self.total = total
    def put(self, name, t, maxdur=None, gain=1.0):
        x = real(name, maxdur)
        if x is not None: self.m.add(x, t, gain=gain)
    def finish(self, path, music="muzik_kis"):
        m = self.m
        mus = real(music, self.total + .5, fade=1.2, trim=False)
        if mus is not None:
            mus = mus[:len(m.L)]; fi_ = int(.3 * sfx.SR); mus[:fi_] *= np.linspace(0, 1, fi_)
            env = np.abs(m.L) + np.abs(m.R); k_ = int(.08 * sfx.SR); env = np.convolve(env, np.ones(k_) / k_, mode="same")
            bed = mus * (1 - .45 * np.clip(env / .12, 0, 1)) * .34
            m.L[:len(bed)] += bed; m.R[:len(bed)] += bed
        m.write(path, target=-1.5, room=False)


def render(frame, N, FR, OUT, audio_path, only=None):
    os.makedirs(FR, exist_ok=True)
    if only:
        for s_ in only:
            frame(int(s_ * FPS)).convert("RGB").resize((540, 960)).save(f"{FR}/prev_{s_:05.2f}.png")
        return False
    for f in glob.glob(f"{FR}/*.jpg"): os.remove(f)
    for fi in range(N):
        frame(fi).convert("RGB").save(f"{FR}/{fi:04d}.jpg", quality=88)
    return True


def encode(FR, audio_path, OUT):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{FR}/%04d.jpg", "-i", audio_path, "-shortest",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", OUT], check=True)


def stillness(FR, thr=.6):
    """ardışık kare farkı: neredeyse durağan kare sayısı (0'a yakın olmalı)"""
    fs = sorted(glob.glob(f"{FR}/0*.jpg")); prev = None; n = 0
    for f in fs:
        a = np.asarray(Image.open(f).convert("L").resize((270, 480)), dtype=float)
        if prev is not None and np.abs(a - prev).mean() < thr: n += 1
        prev = a
    return n, len(fs)
