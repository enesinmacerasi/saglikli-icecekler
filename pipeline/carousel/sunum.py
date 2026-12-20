"""DM preview deck: 'Kitapların içinde ne var?' — 8 images 1080x1350 into ./sunum/"""
import json, glob, os
from kk import *
from PIL import ImageFilter

OUT = "sunum"; os.makedirs(OUT, exist_ok=True)
BK = "/home/claude/book"
R = []
for f in sorted(glob.glob(f"{BK}/out/r*.json")): R += json.load(open(f))
R.sort(key=lambda r: r["n"])
G = json.load(open(f"{BK}/out/guide2.json"))
BN = json.load(open(f"{BK}/out/bonus.json"))
FIRA_R = "/usr/share/fonts/truetype/google-fonts/ofl/firasans/FiraSans-Regular.ttf"
TOT = 8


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


def spread(img, a, b, y, w=930):
    pw = w // 2 * S; A_ = Image.open(a).convert("RGB"); B_ = Image.open(b).convert("RGB")
    ph = int(A_.height * pw / A_.width)
    sp = Image.new("RGBA", (2 * pw, ph)); sp.paste(A_.resize((pw, ph), Image.LANCZOS), (0, 0)); sp.paste(B_.resize((pw, ph), Image.LANCZOS), (pw, 0))
    d = ImageDraw.Draw(sp); d.line((pw, 0, pw, ph), fill=(0, 0, 0, 90), width=3 * S)
    shadowed(img, sp, (W - 2 * pw) / 2, y * S)
    return y + ph // S


B_ = PALETTES["bordo"]; K_ = PALETTES["komur"]

# 1 cover
img = bg(B_, 201); head(img, B_, 1, "KİTAPLARIN İÇİ")
title(img, B_, "KİTAPLARIN İÇİNDE", "NE VAR?", 190, 130)
c1 = Image.open(f"{BK}/assets/cover_klasik.png"); c2 = Image.open(f"{BK}/assets/cover_evde.png")
cw = 400 * S
c1 = c1.resize((cw, int(c1.height * cw / c1.width)), Image.LANCZOS); c2 = c2.resize((cw, int(c2.height * cw / c2.width)), Image.LANCZOS)
shadowed(img, c1, 95 * S, 520 * S, 4); shadowed(img, c2, 560 * S, 540 * S, -4)
d = ImageDraw.Draw(img); f = F(FIRA, 40)
t = "Tarif listesi, örnek sayfalar ve fiyatlar."
d.text(((W - d.textlength(t, font=f)) / 2, 1150 * S), t, font=f, fill=B_["text"])
foot(img, B_, "KAYDIR →")
save(img, f"{OUT}/01.jpg")

# 2-3 recipe lists
for k, (chunk, lab) in enumerate(((R[:50], "TARİFLER 1–50"), (R[50:], "TARİFLER 51–100"))):
    P = B_; img = bg(P, 210 + k); head(img, P, 2 + k, "100 KLASİK KOKTEYL")
    title(img, P, "100 KLASİK KOKTEYL", lab, 150, 92)
    d = ImageDraw.Draw(img); fn = F(BEBAS, 30); ft = F(FIRA, 25)
    y0 = 360 * S; lh = 30.5 * S; colw = (W - 2 * MX) / 2
    for i, r in enumerate(chunk):
        col, row = divmod(i, 25)
        x = MX + col * colw; y = y0 + row * lh
        d.text((x, y + 2 * S), f"{r['n']:02d}", font=fn, fill=P["num"])
        name = r["name"]
        while d.textlength(name, font=ft) > colw - 70 * S: name = name[:-2]
        if name != r["name"]: name = name.rstrip() + "…"
        d.text((x + 52 * S, y), name, font=ft, fill=P["text"])
    f2 = F(FIRA, 30)
    t = "Her tarifte: ölçüler, yapılış, bar sırrı ve tam sayfa illüstrasyon."
    while d.textlength(t, font=f2) > W - 2 * MX: f2 = F(FIRA, f2.size // S - 1)
    d.text((MX, 1170 * S), t, font=f2, fill=P["emph_text"])
    foot(img, P, "KAYDIR →")
    save(img, f"{OUT}/0{2 + k}.jpg")

# 4-5 sample spreads from 100 Klasik
for k, (a, b, cap) in enumerate((("/tmp/sun/k9-009.png", "/tmp/sun/k10-010.png", "NEGRONI"), ("/tmp/sun/k23-023.png", "/tmp/sun/k24-024.png", "ESPRESSO MARTINI"))):
    P = B_ if k == 0 else K_
    img = bg(P, 220 + k); head(img, P, 4 + k, "ÖRNEK SAYFA")
    title(img, P, "BİR TARİF, İKİ SAYFA:", "SOLDA RESMİ, SAĞDA TARİFİ", 150, 84)
    spread(img, a, b, 380)
    d = ImageDraw.Draw(img); f = F(FIRA, 34); t = f"100 Klasik Kokteyl · {cap.title() if k else 'Negroni'}"
    d.text(((W - d.textlength(t, font=f)) / 2, 1110 * S), t, font=f, fill=P["text"])
    foot(img, P, "KAYDIR →")
    save(img, f"{OUT}/0{4 + k}.jpg")

# 6 Evde Kokteyl contents
P = K_; img = bg(P, 230); head(img, P, 6, "EVDE KOKTEYL")
title(img, P, "EVDE KOKTEYL", "SHAKER'SIZ, JIGGER'SIZ", 150, 92)
d = ImageDraw.Draw(img); ft = F(FIRA, 26); fn = F(BEBAS, 30)
secs = [s["h"].split(". ", 1)[-1] for s in G if s["h"][0].isdigit()]
y = 360 * S
for i, s in enumerate(secs):
    d.text((MX, y + 2 * S), f"{i + 1:02d}", font=fn, fill=P["num"])
    t = s
    while d.textlength(t, font=ft) > W - 2 * MX - 60 * S: t = t[:-2]
    if t != s: t = t.rstrip(" :,") + "…"
    d.text((MX + 52 * S, y), t, font=ft, fill=P["text"]); y += 34 * S
y += 18 * S
f2 = F(BEBAS, 46); d.text((MX, y), "+ 20 RESİMLİ BONUS TARİF", font=f2, fill=P["emph_text"]); y += 56 * S
f3 = F(FIRA_R, 25)
t = ", ".join(b["name"] for b in BN[:8]) + " ve fazlası."
words = t.split(); line = ""
for w in words:
    if d.textlength(line + " " + w, font=f3) > W - 2 * MX: d.text((MX, y), line.strip(), font=f3, fill=P["text"]); y += 34 * S; line = w
    else: line += " " + w
d.text((MX, y), line.strip(), font=f3, fill=P["text"])
save(img, f"{OUT}/06.jpg")

# 7 Evde samples: guide page + bonus spread
P = K_; img = bg(P, 240); head(img, P, 7, "ÖRNEK SAYFA")
title(img, P, "MUTFAĞINDAKİ EŞYALARLA", "BAR KURMAK", 150, 84)
spread(img, "/tmp/sun/e34-34.png", "/tmp/sun/e35-35.png", 380)
d = ImageDraw.Draw(img); f = F(FIRA, 34); t = "Evde Kokteyl · Çay Bardağında Negroni"
d.text(((W - d.textlength(t, font=f)) / 2, 1110 * S), t, font=f, fill=P["text"])
foot(img, P, "KAYDIR →")
save(img, f"{OUT}/07.jpg")

# 8 prices
P = B_; img = bg(P, 250); head(img, P, 8, "FİYATLAR")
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
save(img, f"{OUT}/08.jpg")
print("ok")
