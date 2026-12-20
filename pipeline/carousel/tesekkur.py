"""Teşekkür postu (Enes, 7 Aralık): 'İlgin için teşekkürler, sınırlı süreyle hâlâ satışta' – ÜÇ KİTAP AYNI POSTTA (Enes'in isteği; bu posta özel istisna).
3 sayfa: 1 kapak (üç kitap) · 2 Kalabalığa Kokteyl afişi (2/3) · 3 e-kitaplar + %20 (3/3).  Çıktılar: TK_01..03.jpg"""
import shutil, os
from kk_yilbasi import *
import kk

P = PALETTES["komur"]; GOLD = (246, 196, 84)
A = "/home/claude/book/assets/"


def mkbook(path, w_, spine, rot):
    cv = Image.open(path).convert("RGBA")
    h_ = int(cv.height * w_ / cv.width)
    b = Image.new("RGBA", (w_ + 22 * S, h_), (0, 0, 0, 0))
    ImageDraw.Draw(b).rectangle((0, 0, 22 * S, h_), fill=spine)
    b.alpha_composite(cv.resize((w_, h_), Image.LANCZOS), (22 * S, 0))
    return b.rotate(rot, expand=True, resample=Image.BICUBIC)


def sticker(lines, R, col, rot=12):
    R = R * S
    st = Image.new("RGBA", (2 * R + 20 * S, 2 * R + 20 * S), (0, 0, 0, 0)); sd = ImageDraw.Draw(st); c = st.width / 2
    sd.ellipse((c - R, c - R, c + R, c + R), fill=col)
    sd.ellipse((c - R + 10 * S, c - R + 10 * S, c + R - 10 * S, c + R - 10 * S), outline=INK, width=4 * S)
    k = R / (172 * S)
    for t, fs, yy in lines:
        f_ = F(BEBAS, int(fs * k)); sd.text((c - sd.textlength(t, font=f_) / 2, c + yy * k * S), t, font=f_, fill=INK)
    return st.rotate(rot, expand=True, resample=Image.BICUBIC)


img = bg(P, 707)
sunburst(img, 540 * S, 820 * S, 660 * S, GOLD, alpha=36)
d = ImageDraw.Draw(img)
lw = wordmark(img, MX, 58 * S, 88 * S, *P["logo"])
d.text((MX, 150 * S), "İLGİN İÇİN", font=F(BEBAS, 120), fill=P["text"])
d.text((MX, 262 * S), "TEŞEKKÜRLER!", font=F(BEBAS, 150), fill=P["emph_text"])
t3 = "SINIRLI SÜREYLE HÂLÂ İNDİRİMLİ"; f3 = F(BEBAS, 78); w3 = d.textlength(t3, font=f3)
ban = Image.new("RGBA", (int(w3 + 70 * S), int(110 * S)), (0, 0, 0, 0)); bd = ImageDraw.Draw(ban)
bd.rounded_rectangle((0, 0, ban.width - 1, ban.height - 1), 18 * S, fill=GOLD)
bd.text((35 * S, 14 * S), t3, font=f3, fill=INK)
ban = ban.rotate(-2, expand=True, resample=Image.BICUBIC)
shadowed(img, ban, MX - 10 * S, 440 * S, op=140)
# three books
b1 = mkbook(A + "cover_klasik.png", 270 * S, (70, 14, 22), -8)
b2 = mkbook(A + "cover_evde.png", 270 * S, (8, 8, 10), 7)
b3 = book(330 * S, -3)
shadowed(img, b1, 70 * S, 610 * S, op=190)
shadowed(img, b2, 700 * S, 620 * S, op=190)
shadowed(img, b3, 360 * S, 560 * S, op=210)
chip(img, 50 * S, 1010 * S, "100 KLASİK KOKTEYL + EVDE KOKTEYL: %20 İNDİRİM", P["emph_text"], 1, 44)
chip(img, 50 * S, 1112 * S, "KALABALIĞA KOKTEYL: SADECE 49,90 TL", GOLD, -1, 44)
d = ImageDraw.Draw(img)
d.rectangle((0, 1238 * S, W, H), fill=(18, 14, 12))
t = "LİNKLERİ PROFİLİN AÇIKLAMA KISMINDA"; f = F(BEBAS, 58)
d.text(((W - d.textlength(t, font=f)) / 2, 1260 * S), t, font=f, fill=GOLD)
save(img, "TK_01.jpg")

# 2: Kalabalığa Kokteyl afişi, 3: e-kitaplar + %20
promo_page("komur", "TK_02.jpg", num="2/3")
kk.TOTAL = 3; kk.BOOKS_IDX = 3; kk.AI_LINE = False
kk.render("bordo", "_tk")
shutil.move("_tk_08.jpg", "TK_03.jpg")
for i in range(1, 8):
    if os.path.exists(f"_tk_0{i}.jpg"): os.remove(f"_tk_0{i}.jpg")
print("ok")
