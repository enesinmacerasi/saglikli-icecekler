"""DM preview deck: 'Kitapların içinde ne var?' — 8 images 1080x1350 into ./sunum/"""
import json, glob, os
from kk import *
from PIL import ImageFilter

OUT = "sunum4"; os.makedirs(OUT, exist_ok=True)
BK = "/home/claude/book"
R = []
for f in sorted(glob.glob(f"{BK}/out/r*.json")): R += json.load(open(f))
R.sort(key=lambda r: r["n"])
G = json.load(open(f"{BK}/out/guide2.json"))
BN = json.load(open(f"{BK}/out/bonus.json"))
FIRA_R = "/usr/share/fonts/truetype/google-fonts/ofl/firasans/FiraSans-Regular.ttf"
TOT = 4


def head(img, P, i, label):
    d = ImageDraw.Draw(img)
    wordmark(img, MX, 58 * S, 88 * S, *P["logo"])
    f = F(BEBAS, 40); t = f"{label}   {i}/{TOT}"
    d.text((W - MX - d.textlength(t, font=f), 72 * S), t, font=f, fill=P["num"])


def title(img, P, l1, l2, y=170, size=110):
    d = ImageDraw.Draw(img)
    for k, (t, c) in enumerate(((l1, P["text"]), (l2, P["emph_text"]))):
        f = F(BEBAS, size)
        while d.textlength(t, font=f) > W - 2 * MX: f = F(BEBAS, f.size // S - 4)
        d.text((MX, (y + k * size * 0.95) * S), t, font=f, fill=c)


def shadowed(img, im, x, y, ang=0, blur=22):
    im = im.convert("RGBA")
    if ang: im = im.rotate(ang, expand=True, resample=Image.BICUBIC)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 160), (0, 0), im)
    sh = sh.filter(ImageFilter.GaussianBlur(blur * S))
    img.alpha_composite(sh, (int(x + 14 * S), int(y + 22 * S))); img.alpha_composite(im, (int(x), int(y)))


def foot(img, P, txt):
    d = ImageDraw.Draw(img); f = F(BEBAS, 44)
    txt = txt.replace(" →", "").strip()
    tw = d.textlength(txt, font=f); aw = 46 * S; x = (W - tw - aw - 16 * S) / 2; y = H - 110 * S
    d.text((x, y), txt, font=f, fill=P["num"])
    ax = x + tw + 16 * S; ay = y + 24 * S
    d.line((ax, ay, ax + aw, ay), fill=P["num"], width=5 * S)
    d.polygon([(ax + aw + 4 * S, ay), (ax + aw - 14 * S, ay - 12 * S), (ax + aw - 14 * S, ay + 12 * S)], fill=P["num"])


def veil(im, boxes, dark=False):
    im = im.convert("RGB"); W0, H0 = im.size; d = ImageDraw.Draw(im)
    for (x0, y0, x1, y1) in boxes:
        bx = (int(x0 * W0), int(y0 * H0), int(x1 * W0), int(y1 * H0))
        reg = im.crop(bx).filter(ImageFilter.GaussianBlur(max(6, W0 // 110)))
        im.paste(reg, bx[:2])
        # lock pill
        f = ImageFont.truetype(BEBAS, max(18, W0 // 26)); t = "DEVAMI KİTAPTA"
        tw = d.textlength(t, font=f); ph = f.size * 1.5; lw = f.size * 0.9
        cx, cy = (bx[0] + bx[2]) / 2, (bx[1] + bx[3]) / 2
        pw_ = tw + lw + f.size * 1.6
        x = cx - pw_ / 2
        d.rounded_rectangle((x, cy - ph / 2, x + pw_, cy + ph / 2), ph / 2, fill=(34, 24, 20))
        # padlock
        lx = x + f.size * 0.7; ly = cy - lw * 0.15
        d.arc((lx + lw * 0.18, ly - lw * 0.55, lx + lw * 0.82, ly + lw * 0.15), 180, 360, fill=(246, 234, 214), width=max(2, int(lw / 7)))
        d.rounded_rectangle((lx, ly - lw * 0.1, lx + lw, ly + lw * 0.6), lw * 0.12, fill=(246, 234, 214))
        d.text((lx + lw + f.size * 0.4, cy - f.size * 0.55), t, font=f, fill=(246, 234, 214))
    return im


def spread(img, a, b, y, w=930, va=(), vb=()):
    pw = w // 2 * S; A_ = veil(Image.open(a), va); B_ = veil(Image.open(b), vb)
    ph = int(A_.height * pw / A_.width)
    sp = Image.new("RGBA", (2 * pw, ph)); sp.paste(A_.resize((pw, ph), Image.LANCZOS), (0, 0)); sp.paste(B_.resize((pw, ph), Image.LANCZOS), (pw, 0))
    d = ImageDraw.Draw(sp); d.line((pw, 0, pw, ph), fill=(0, 0, 0, 90), width=3 * S)
    shadowed(img, sp, (W - 2 * pw) / 2, y * S)
    return y + ph // S


B_ = PALETTES["bordo"]; K_ = PALETTES["komur"]

def callout(img, P, txt, cx, cy, r=105):
    st = Image.new("RGBA", (2 * r * S + 20 * S, 2 * r * S + 20 * S), (0, 0, 0, 0)); sd = ImageDraw.Draw(st); c = st.width / 2
    sd.ellipse((c - r * S, c - r * S, c + r * S, c + r * S), fill=P["emph_text"])
    sd.ellipse((c - (r - 9) * S, c - (r - 9) * S, c + (r - 9) * S, c + (r - 9) * S), outline=(34, 24, 20), width=3 * S)
    lines = txt.split("\n"); f = F(BEBAS, 50); lh = 48 * S; y0 = c - lh * len(lines) / 2
    for i, l in enumerate(lines):
        sd.text((c - sd.textlength(l, font=f) / 2, y0 + i * lh), l, font=f, fill=(34, 24, 20))
    st = st.rotate(10, expand=True, resample=Image.BICUBIC)
    img.alpha_composite(st, (int(cx * S - st.width / 2), int(cy * S - st.height / 2)))


def mark(img, P, box, label):
    d = ImageDraw.Draw(img); x0, y0, x1, y1 = [v * S for v in box]
    d.rounded_rectangle((x0, y0, x1, y1), 14 * S, outline=P["emph_text"], width=6 * S)
    f = F(BEBAS, 44); tw = d.textlength(label, font=f)
    pw, ph = tw + 50 * S, 70 * S; cy = (y0 + y1) / 2
    px1 = x0 - 26 * S; px0 = px1 - pw
    d.rounded_rectangle((px0, cy - ph / 2, px1, cy + ph / 2), 35 * S, fill=P["emph_text"])
    d.text((px0 + 25 * S, cy - 26 * S), label, font=f, fill=(34, 24, 20))
    d.polygon([(px1 - 2 * S, cy - 14 * S), (x0 - 4 * S, cy), (px1 - 2 * S, cy + 14 * S)], fill=P["emph_text"])


def bullets(d, P, items, y, size=34):
    f = F(FIRA, size)
    for t in items:
        d.ellipse((MX, y + 12 * S, MX + 16 * S, y + 28 * S), fill=P["emph_text"])
        d.text((MX + 34 * S, y), t, font=f, fill=P["text"]); y += int(size * 1.6) * S
    return y

# 1 what's inside
P = B_; img = bg(P, 301); head(img, P, 1, "KİTAPLARIN İÇİ")
title(img, P, "KİTAPLARIN İÇİNDE", "NE VAR?", 150, 110)
c1 = Image.open(f"{BK}/assets/cover_klasik.png"); c2 = Image.open(f"{BK}/assets/cover_evde.png")
cw = 300 * S
c1 = c1.resize((cw, int(c1.height * cw / c1.width)), Image.LANCZOS); c2 = c2.resize((cw, int(c2.height * cw / c2.width)), Image.LANCZOS)
shadowed(img, c1, 150 * S, 380 * S, 4); shadowed(img, c2, 590 * S, 395 * S, -4)
d = ImageDraw.Draw(img)
y = 860 * S
d.text((MX, y), "100 KLASİK KOKTEYL", font=F(BEBAS, 50), fill=P["emph_text"]); y += 60 * S
y = bullets(d, P, ["100 tarif, cl cinsinden tam ölçüleriyle", "Yapılış, bar sırrı, tam sayfa illüstrasyon"], y, 32)
y += 10 * S
d.text((MX, y), "EVDE KOKTEYL", font=F(BEBAS, 50), fill=P["emph_text"]); y += 60 * S
y = bullets(d, P, ["Bar ekipmanı olmadan evde kokteyl rehberi", "Kaşık ölçüleri cl karşılığıyla + 20 tarif"], y, 32)
foot(img, P, "KAYDIR →")
save(img, f"{OUT}/01.jpg")

# 2 sample 100 Klasik
P = B_; img = bg(P, 302); head(img, P, 2, "ÖRNEK SAYFA")
title(img, P, "TÜM ÖLÇÜLER", "CL CİNSİNDEN", 150, 100)
spread(img, "/tmp/sun/k9-009.png", "/tmp/sun/k10-010.png", 380, vb=[(0.08, 0.585, 0.92, 0.725), (0.12, 0.775, 0.90, 0.855)])
mark(img, P, (572, 596, 970, 744), "CL ÖLÇÜLER")
d = ImageDraw.Draw(img); f = F(FIRA, 32)
t = "Her tarifte ölçü (cl), yapılış ve bar sırrı"
d.text(((W - d.textlength(t, font=f)) / 2, 1110 * S), t, font=f, fill=P["text"])
foot(img, P, "KAYDIR →")
save(img, f"{OUT}/02.jpg")

# 3 sample Evde
P = K_; img = bg(P, 303); head(img, P, 3, "ÖRNEK SAYFA")
title(img, P, "BARIN YOK MU?", "EVİNDE KUR.", 150, 100)
spread(img, "/tmp/sun/e6-06.png", "/tmp/sun/e25-25.png", 380, va=[(0.27, 0.43, 0.99, 0.88)], vb=[(0.08, 0.595, 0.92, 0.675), (0.12, 0.735, 0.90, 0.80)])
d = ImageDraw.Draw(img); f = F(FIRA, 32)
t = "Kavanoz shaker olur, çay süzgeci süzgeç olur."
d.text(((W - d.textlength(t, font=f)) / 2, 1110 * S), t, font=f, fill=P["text"])
t = "Evde kokteyl yapmanın bütün yolu, adım adım."
f = F(FIRA, 28)
d.text(((W - d.textlength(t, font=f)) / 2, 1160 * S), t, font=f, fill=P["emph_text"])
t = ""
d.text(((W - d.textlength(t, font=f)) / 2, 1110 * S), t, font=f, fill=P["text"])
foot(img, P, "KAYDIR →")
save(img, f"{OUT}/03.jpg")
# 8 prices
P = B_; img = bg(P, 250); head(img, P, 4, "FİYATLAR")
title(img, P, "LANSMANA ÖZEL", "%20 İNDİRİM", 150, 120)
d = ImageDraw.Draw(img)
rows = [("İKİSİ BİR ARADA (PAKET)", "429,80", "279,90", "En avantajlısı"), ("100 KLASİK KOKTEYL", "249,90", "199,90", "PDF · 209 sayfa"), ("EVDE KOKTEYL", "179,90", "143,90", "PDF · 64 sayfa")]
y = 430 * S
for i, (n, old, new, sub) in enumerate(rows):
    hi = i == 0
    d.rounded_rectangle((MX, y, W - MX, y + 170 * S), 30 * S, fill=P["emph_text"] if hi else (140, 46, 56))
    tc = (34, 24, 20) if hi else P["text"]
    d.text((MX + 40 * S, y + 30 * S), n, font=F(BEBAS, 54), fill=tc)
    d.text((MX + 40 * S, y + 100 * S), sub, font=F(FIRA, 28), fill=tc)
    fp = F(BEBAS, 76); tn = new + " TL"; wn = d.textlength(tn, font=fp)
    d.text((W - MX - 40 * S - wn, y + 22 * S), tn, font=fp, fill=tc)
    fo = F(BEBAS, 40); to = old + " TL"; wo = d.textlength(to, font=fo)
    ox = W - MX - 40 * S - wo; oy = y + 112 * S
    d.text((ox, oy), to, font=fo, fill=tc); d.line((ox - 4 * S, oy + 22 * S, ox + wo + 4 * S, oy + 22 * S), fill=tc, width=4 * S)
    y += 200 * S
f = F(FIRA, 32)
for j, t in enumerate(("Ödemeden sonra indirme linki hemen gelir.", "Telefonda, tablette ve bilgisayarda açılır.")):
    d.text(((W - d.textlength(t, font=f)) / 2, (1060 + j * 46) * S), t, font=f, fill=P["text"])
fl = F(BEBAS, 60); t = "SHOPIER.COM/KONUSANKOKTEYLLER"
d.text(((W - d.textlength(t, font=fl)) / 2, 1190 * S), t, font=fl, fill=P["emph_text"])
save(img, f"{OUT}/04.jpg")
print("ok")
