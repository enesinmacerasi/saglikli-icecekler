"""Sağlıklı İçecekler Reels iskeleti — NEON ANTRENMAN DEFTERİ stili (Enes, 21 Aralık).
Konuşan Kokteyller'den farklı: neon zemin + kayan defter ızgarası, Anton yazı, kalın koyu yeşil çizgili çizimler,
numara rozeti (kronometre ve adım çubuğu 21 Aralık'ta çıkarıldı). Ses/render reelfx'ten (Audio, render, encode)."""
import math, random, sys, os
from PIL import Image, ImageDraw, ImageFont
from reelfx import Audio, render, encode, stillness, ease, back, scene_of, RW, RH, FPS
NE = (200, 245, 96); NE2 = (184, 228, 84); DG = (22, 48, 31); WH = (255, 255, 255); CR = (250, 246, 236)
AN = '/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'; PB = '/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
_FC = {}
def A(s, p=AN):
    k = (s, p)
    if k not in _FC: _FC[k] = ImageFont.truetype(p, s)
    return _FC[k]
_D = ImageDraw.Draw(Image.new('RGBA', (1, 1)))
PX = RW / 2


def bg(t):
    img = Image.new('RGBA', (RW, RH), NE + (255,)); d = ImageDraw.Draw(img); o = (t * 40) % 60
    for x in range(0, RW + 60, 60): d.line((x, 0, x, RH), fill=NE2, width=3)
    for y in range(-60, RH + 60, 60): d.line((0, y + o, RW, y + o), fill=NE2, width=3)
    return img


def watch(img, t):
    d = ImageDraw.Draw(img); s = f'00:{int(t):02d}'; d.rounded_rectangle((770, 56, 1030, 146), 45, fill=DG)
    d.ellipse((796, 84, 830, 118), outline=NE, width=6); a = t * 6.28
    d.line((813, 101, 813 + 12 * math.sin(a), 101 - 12 * math.cos(a)), fill=NE, width=4)
    d.text((930, 101), s, font=A(60), fill=NE, anchor='mm')


def progress(img, step, k, n=3):
    d = ImageDraw.Draw(img); w = 200; g = 30; x0 = PX - (n * w + (n - 1) * g) / 2
    for i in range(n):
        x = x0 + i * (w + g); d.rounded_rectangle((x, 1790, x + w, 1830), 20, fill=NE2)
        f = 1 if i < step - 1 else (k if i == step - 1 else 0)
        if f > 0: d.rounded_rectangle((x, 1790, x + max(40, w * f), 1830), 20, fill=DG)


def tl(t, f, col, box=None, pad=34):
    w = int(_D.textlength(t, font=f)); p = pad if box else 4
    L = Image.new('RGBA', (w + 2 * p, int(f.size * 1.32) + (24 if box else 6)), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    if box: d.rounded_rectangle((0, 0, L.width - 1, L.height - 1), 30, fill=box)
    d.text((p, 10 if box else 2), t, font=f, fill=col); return L


def fitA(t, s, maxw=980):
    while _D.textlength(t, font=A(s)) > maxw: s -= 4
    return A(s)


def slide(img, y, t, s, col, lt, delay=0, side=1, box=None, x=None, maxw=None):
    if lt < delay: return
    L = tl(t, fitA(t, s, maxw or (900 if box else 980)), col, box); k = back((lt - delay) / .35)
    xx = (PX - L.width / 2) if x is None else x
    img.alpha_composite(L, (int(xx + side * (1 - k) * 1000), int(y + 3 * math.sin((lt - delay) * 5))))


def pop(img, cy, t, s, col, lt, delay=0, box=None, rot=0, pulse=.025):
    if lt < delay: return
    L = tl(t, fitA(t, s, 900), col, box); k = max(.05, back((lt - delay) / .3) * (1 + pulse * math.sin((lt - delay) * 8)))
    L = L.resize((max(1, int(L.width * k)), max(1, int(L.height * k))), Image.LANCZOS)
    if rot: L = L.rotate(rot, expand=True, resample=Image.BICUBIC)
    img.alpha_composite(L, (int(PX - L.width / 2), int(cy - L.height / 2)))


def badge(img, n, l1, l2, lt):
    """adım rozeti: koyu daire içinde numara (zıplayarak gelir) + yanında iki satır"""
    k = back(lt / .3); r = int(100 * max(.05, k)); d = ImageDraw.Draw(img)
    d.ellipse((170 - r, 300 - r, 170 + r, 300 + r), fill=DG)
    if r > 30: d.text((170, 300), str(n), font=A(int(150 * min(1, k))), fill=NE, anchor='mm')
    slide(img, 205, l1, 88, DG, lt, .1, 1, x=300, maxw=740); slide(img, 290, l2, 116, DG, lt, .22, 1, x=300, maxw=740)


def lines(img, y0, ls, lt, delay=0, step=.5, size=58, gap=84, col=NE):
    for i, ln in enumerate(ls):
        dl = delay + step * i
        if lt < dl: continue
        f = A(size, PB); k = ease((lt - dl) / .3); L = Image.new('RGBA', (RW, gap + 10), (0, 0, 0, 0))
        ImageDraw.Draw(L).text((PX, 4), ln, font=f, fill=col, anchor='mt'); L.putalpha(L.split()[3].point(lambda v: int(v * k)))
        img.alpha_composite(L, (int((1 - k) * 100 * (-1) ** i), int(y0 + i * gap)))


def punch(img, lt, dur=.2, amt=.05):
    if lt > dur: return img
    k = 1 + amt * (1 - lt / dur); big = img.resize((int(RW * k), int(RH * k)), Image.BILINEAR)
    sx = int((big.width - RW) / 2); sy = int((big.height - RH) / 2); return big.crop((sx, sy, sx + RW, sy + RH))


# ---------- çizimler (kalın koyu yeşil çizgi) ----------
def glass(d, cx, by, w, h, lvl, col, t=0, ice=0, lw=14, empty=WH, foam=None):
    tp = by - h; x0, x1 = cx - w / 2, cx + w / 2; b0, b1 = cx - w / 2 + 30, cx + w / 2 - 30
    d.polygon([(x0, tp), (b0, by), (b1, by), (x1, tp)], fill=empty)
    if lvl > .01:
        ly = by - (h - 30) * lvl; k = (ly - tp) / h; wv = 4 * math.sin(t * 7)
        d.polygon([(x0 + (b0 - x0) * k + 8, ly + wv), (b0 + 6, by - 6), (b1 - 6, by - 6), (x1 - (x1 - b1) * k - 8, ly - wv)], fill=col)
        if foam: d.polygon([(x0 + (b0 - x0) * k + 8, ly + wv), (x1 - (x1 - b1) * k - 8, ly - wv), (x1 - (x1 - b1) * k - 10, ly - wv + 34), (x0 + (b0 - x0) * k + 10, ly + wv + 34)], fill=foam)
        for i in range(ice):
            ix, iy = cx - 70 + i * 70, ly + 70 + (i % 2) * 60 + 5 * math.sin(t * 5 + i)
            d.rounded_rectangle((ix - 38, iy - 38, ix + 38, iy + 38), 12, fill=(225, 240, 248), outline=DG, width=8)
    d.rectangle((x0 + 40, tp + 40, x0 + 60, by - 60), fill=(255, 255, 255))
    d.line([(x0, tp), (b0, by), (b1, by), (x1, tp), (x0, tp)], fill=DG, width=lw, joint='curve')


def bottle(img, cx, cy, ang):
    L = Image.new('RGBA', (260, 560), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((90, 10, 170, 90), 14, fill=(40, 120, 190), outline=DG, width=12)
    d.rounded_rectangle((20, 80, 240, 550), 50, fill=(190, 226, 244), outline=DG, width=14)
    d.rounded_rectangle((40, 260, 220, 380), 10, fill=WH, outline=DG, width=8); d.text((130, 320), 'SU', font=A(80), fill=DG, anchor='mm')
    L = L.rotate(ang, expand=True, resample=Image.BICUBIC); img.alpha_composite(L, (int(cx - L.width / 2), int(cy - L.height / 2)))
    return L


def pour(img, lt, tgt, t_in=0, t_tilt=.3, t_back=1.8, t_out=2.1, col=(190, 226, 244)):
    """şişe sağdan gelir, eğilir, döker, döner, çıkar. tgt = bardak ağzı"""
    if lt < t_in or lt > t_out + .4: return
    if lt < t_tilt: u = ease((lt - t_in) / max(.01, t_tilt - t_in)); a = 20 * u; off = (1 - u) * 700
    elif lt < t_tilt + .25: a = 20 + 120 * back((lt - t_tilt) / .25); off = 0
    elif lt < t_back: a = 140 + 5 * math.sin(lt * 14); off = 0
    elif lt < t_out: a = 140 - 120 * ease((lt - t_back) / (t_out - t_back)); off = 0
    else: a = 20; off = ease((lt - t_out) / .4) * 800
    if t_tilt + .2 < lt < t_back:
        d = ImageDraw.Draw(img); m = (tgt[0] + 70, tgt[1] - 160); e = (tgt[0], tgt[1] + 140)
        d.line([m, e], fill=DG, width=34); d.line([m, e], fill=col, width=20)
    bottle(img, tgt[0] + 190 + off, tgt[1] - 330 - off * .3, a)


def orange_whole(r=130):
    L = Image.new('RGBA', (2 * r + 20, 2 * r + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(L); c = r + 10
    d.ellipse((10, 10, 2 * r + 10, 2 * r + 10), fill=(246, 146, 34), outline=DG, width=12)
    d.ellipse((c - 30, 20, c + 10, 46), fill=(90, 170, 70), outline=DG, width=6)
    d.arc((40, 40, 2 * r - 40, 2 * r - 40), 200, 250, fill=(255, 200, 120), width=10); return L


def orange_half(r=120):
    L = Image.new('RGBA', (2 * r + 20, 2 * r + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(L); c = r + 10
    d.ellipse((10, 10, 2 * r + 10, 2 * r + 10), fill=(246, 146, 34), outline=DG, width=12)
    d.ellipse((30, 30, 2 * r - 10, 2 * r - 10), fill=(255, 196, 92))
    for i in range(8):
        a = i * math.pi / 4; d.line((c, c, c + (r - 28) * math.cos(a), c + (r - 28) * math.sin(a)), fill=(255, 232, 170), width=8)
    d.ellipse((c - 10, c - 10, c + 10, c + 10), fill=(255, 232, 170)); return L


def knife():
    L = Image.new('RGBA', (120, 520), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.polygon([(40, 20), (90, 60), (90, 330), (40, 330)], fill=(220, 228, 232), outline=DG); d.line([(40, 20), (90, 60), (90, 330), (40, 330), (40, 20)], fill=DG, width=10)
    d.rounded_rectangle((30, 320, 100, 510), 20, fill=DG); return L


def board(d, cx, cy):
    d.rounded_rectangle((cx - 360, cy - 50, cx + 360, cy + 50), 30, fill=(214, 164, 104), outline=DG, width=12)
    d.ellipse((cx + 290, cy - 14, cx + 318, cy + 14), fill=NE, outline=DG, width=6)


def spoon(img, cx, cy, ang):
    L = Image.new('RGBA', (90, 640), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((32, 0, 58, 560), 13, fill=(220, 228, 232), outline=DG, width=8); d.ellipse((12, 540, 78, 636), fill=(220, 228, 232), outline=DG, width=8)
    L = L.rotate(ang, expand=True, resample=Image.BICUBIC); img.alpha_composite(L, (int(cx - L.width / 2), int(cy - L.height / 2)))


def paste_c(img, L, cx, cy): img.alpha_composite(L, (int(cx - L.width / 2), int(cy - L.height / 2)))


def logo(path, s):
    L = Image.open(path).convert('RGBA').resize((s, s)); m = Image.new('L', (s, s), 0); ImageDraw.Draw(m).ellipse((0, 0, s - 1, s - 1), fill=255); L.putalpha(m)
    r = Image.new('RGBA', (s + 24, s + 24), (0, 0, 0, 0)); ImageDraw.Draw(r).ellipse((0, 0, s + 23, s + 23), fill=DG); r.alpha_composite(L, (12, 12)); return r


def go(frame, SC, FR, OUT, ONLY, cues, music='muzik'):
    TOTAL = SC[-1][1]; N = int(TOTAL * FPS)
    if not render(frame, N, FR, OUT, None, ONLY): return
    au = Audio(TOTAL)
    for a, _ in SC[1:]: au.put('swoosh', a - .12, .5, .6)
    for n, s, dl, du, g in cues: au.put(n, SC[s][0] + dl, du, g)
    au.finish(f'{FR}/audio.wav', music); encode(FR, f'{FR}/audio.wav', OUT)
    print('ok', OUT, N, 'kare', round(TOTAL, 1), 's; durağan:', stillness(FR))


def bowl(img, cx, cy, ang, fill=(255, 253, 245)):
    """yoğurt kasesi (eğilince ağzından koyu beyaz akar)"""
    L = Image.new('RGBA', (360, 220), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.chord((10, -150, 350, 210), 0, 180, fill=(120, 190, 220), outline=DG, width=14)
    d.ellipse((24, 10, 336, 60), fill=fill, outline=DG, width=10)
    L = L.rotate(ang, expand=True, resample=Image.BICUBIC); img.alpha_composite(L, (int(cx - L.width / 2), int(cy - L.height / 2)))


def whisk(img, cx, cy, ang):
    L = Image.new('RGBA', (160, 640), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((64, 0, 96, 260), 16, fill=DG)
    for w in (70, 50, 28):
        d.ellipse((80 - w, 250, 80 + w, 630), outline=(220, 228, 232), width=9); d.ellipse((80 - w, 250, 80 + w, 630), outline=DG, width=3)
    L = L.rotate(ang, expand=True, resample=Image.BICUBIC); img.alpha_composite(L, (int(cx - L.width / 2), int(cy - L.height / 2)))


# ---------- blender tarifleri için çizimler (24 Aralık) ----------
def blender(img, cx, by, lvl, col, t=0, spin=0, items=()):
    """cam hazne + kapak + gövde. lvl 0-1 sıvı seviyesi; spin>0 ise girdap; items: haznede duran nesneler [(Layer, dx, dy)]"""
    d = ImageDraw.Draw(img); w, h = 380, 520; top = by - 150 - h; x0, x1 = cx - w / 2, cx + w / 2; b0, b1 = cx - w / 2 + 50, cx + w / 2 - 50
    d.polygon([(x0, top), (b0, top + h), (b1, top + h), (x1, top)], fill=(232, 242, 246))
    if lvl > .01:
        ly = top + h - (h - 30) * lvl; k = (ly - top) / h; wv = (14 if spin else 4) * math.sin(t * (30 if spin else 7))
        d.polygon([(x0 + (b0 - x0) * k + 8, ly + wv), (b0 + 6, top + h - 6), (b1 - 6, top + h - 6), (x1 - (x1 - b1) * k - 8, ly - wv)], fill=col)
        if spin:
            for i in range(3):
                a = t * 25 + i * 2.1; r = 60 + 30 * i
                d.arc((cx - r, ly + 60 + i * 40, cx + r, ly + 140 + i * 50), math.degrees(a) % 360, math.degrees(a) % 360 + 120, fill=WH, width=8)
    for L, dx, dy in items: paste_c(img, L, cx + dx, top + h - dy)
    d.rectangle((x0 + 40, top + 40, x0 + 60, top + h - 60), fill=WH)
    d.line([(x0, top), (b0, top + h), (b1, top + h), (x1, top), (x0, top)], fill=DG, width=14, joint='curve')
    d.line([(x1 - 10, top + 80), (x1 + 50, top + 120), (x1 + 50, top + 330), (b1 + 20, top + 380)], fill=DG, width=14)
    d.rounded_rectangle((x0 - 10, top - 40, x1 + 10, top + 6), 16, fill=DG)
    j = 6 * math.sin(t * 60) if spin else 0
    d.rounded_rectangle((b0 - 40 + j, top + h, b1 + 40 + j, by), 26, fill=(70, 70, 70), outline=DG, width=12)
    d.ellipse((cx - 34 + j, by - 110, cx + 34 + j, by - 42), fill=NE if spin else (200, 200, 200), outline=DG, width=8)


def banana(s=1.0, ang=0):
    L = Image.new('RGBA', (360, 220), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    pts = [(20, 60), (90, 150), (200, 180), (320, 130), (340, 100), (300, 120), (200, 140), (100, 110), (40, 40)]
    d.polygon(pts, fill=(250, 214, 60)); d.line(pts + [pts[0]], fill=DG, width=12, joint='curve')
    d.line([(20, 60), (8, 40)], fill=DG, width=16); d.ellipse((330, 96, 348, 114), fill=DG)
    L = L.resize((int(360 * s), int(220 * s))); return L.rotate(ang, expand=True, resample=Image.BICUBIC)


def cup(fill=(90, 56, 34)):
    L = Image.new('RGBA', (260, 220), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.arc((170, 50, 250, 150), 270, 90, fill=DG, width=14)
    d.chord((20, -120, 200, 200), 0, 180, fill=WH, outline=DG, width=12); d.ellipse((30, 20, 190, 60), fill=fill, outline=DG, width=8); return L


def carton(col=(70, 130, 200)):
    L = Image.new('RGBA', (220, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.polygon([(20, 110), (110, 20), (200, 110)], fill=WH, outline=DG); d.rectangle((20, 110, 200, 410), fill=WH, outline=DG, width=12)
    d.line([(20, 110), (110, 20), (200, 110)], fill=DG, width=12); d.rectangle((20, 220, 200, 320), fill=col)
    d.text((110, 270), 'SÜT', font=A(70), fill=WH, anchor='mm'); return L


def jar(fill, label=None, lc=WH):
    L = Image.new('RGBA', (220, 280), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((30, 10, 190, 60), 12, fill=DG); d.rounded_rectangle((14, 50, 206, 270), 40, fill=fill, outline=DG, width=12)
    if label: d.text((110, 165), label, font=A(56), fill=lc, anchor='mm')
    return L


def tilt_pour(img, L, at, lt, t0, t1, stream_col, ang=110, to=None):
    """nesne sağdan gelir, eğilip döker, gider. at=(x,y) dökme ucu hedefi; to=akışın bittiği nokta"""
    if lt < t0 - .25 or lt > t1 + .3: return
    if lt < t0: u = ease((lt - t0 + .25) / .25); a = 0; off = (1 - u) * 600
    elif lt < t1: a = ang * back(min(1, (lt - t0) / .25)); off = 0
    else: u = ease((lt - t1) / .3); a = ang * (1 - u); off = u * 700
    R = L.rotate(a, expand=True, resample=Image.BICUBIC); img.alpha_composite(R, (int(at[0] + 40 + off), int(at[1] - R.height + 60)))
    if t0 + .2 < lt < t1 and to:
        d = ImageDraw.Draw(img); d.line([at, to], fill=DG, width=30); d.line([at, to], fill=stream_col, width=16)
