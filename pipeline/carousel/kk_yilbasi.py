"""Yılbaşı kampanyası (Aralık 2026): 'Kalabalığa Kokteyl' e-kitabı (50 tarif, 49,90 TL).
python3 kk_yilbasi.py  ->  YB_bordo_09.jpg, YB_komur_09.jpg (gönderilerin 9. sayfası) + DUYURU_01..05.jpg (duyuru gönderisi).
Kitap kapağı: /home/claude/book/assets/cover_kalabalik.jpg ; örnek sayfalar: /home/claude/book/assets/kk_ornek_*.png"""
from kk7 import *
import kk
import math

A = "/home/claude/book/assets/"
COVER = Image.open(A + "cover_kalabalik.jpg").convert("RGBA")
GREEN = (150, 196, 70)
URL = "shopier.com/konusankokteyller/53810127"


def head(img, P, label, num=None):
    d = ImageDraw.Draw(img)
    lw = wordmark(img, MX, 58 * S, 88 * S, *P["logo"])
    d.text((MX + lw + 30 * S, 82 * S), label, font=F(BEBAS, 44), fill=P["text"])
    if num:
        f = F(BEBAS, 44); d.text((W - MX - d.textlength(num, font=f), 73 * S), num, font=f, fill=P["num"])


def book(w, rot):
    h = int(COVER.height * w / COVER.width)
    b = Image.new("RGBA", (w + 26 * S, h), (0, 0, 0, 0))
    ImageDraw.Draw(b).rectangle((0, 0, 26 * S, h), fill=(10, 46, 36))
    b.alpha_composite(COVER.resize((w, h), Image.LANCZOS), (26 * S, 0))
    return b.rotate(rot, expand=True, resample=Image.BICUBIC)


def shadowed(img, L, x, y, op=170):
    sh = Image.new("RGBA", L.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, op), (0, 0), L); sh = sh.filter(ImageFilter.GaussianBlur(22 * S))
    img.alpha_composite(sh, (int(x + 22 * S), int(y + 30 * S))); img.alpha_composite(L, (int(x), int(y)))


def price_tag(R=170, col=GREEN, l1="SADECE", l2="49,90", l3="TL"):
    R = R * S
    st = Image.new("RGBA", (2 * R + 20 * S, 2 * R + 20 * S), (0, 0, 0, 0)); sd = ImageDraw.Draw(st); c = st.width / 2
    sd.ellipse((c - R, c - R, c + R, c + R), fill=col)
    sd.ellipse((c - R + 12 * S, c - R + 12 * S, c + R - 12 * S, c + R - 12 * S), outline=INK, width=4 * S)
    k = R / (172 * S)
    for t, fs, yy in ((l1, 40, -100), (l2, 118, -62), (l3, 56, 52)):
        f_ = F(BEBAS, int(fs * k))
        sd.text((c - sd.textlength(t, font=f_) / 2, c + yy * k * S), t, font=f_, fill=INK)
    return st.rotate(12, expand=True, resample=Image.BICUBIC)


def sunburst(img, cx, cy, R, col, n=24, alpha=60):
    L = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for i in range(n):
        a0 = 2 * math.pi * i / n; a1 = a0 + math.pi / n
        d.polygon([(cx, cy), (cx + R * math.cos(a0), cy + R * math.sin(a0)), (cx + R * math.cos(a1), cy + R * math.sin(a1))], fill=col + (alpha,))
    g = Image.new("L", img.size, 0); ImageDraw.Draw(g).ellipse((cx - R, cy - R, cx + R, cy + R), fill=255)
    g = g.filter(ImageFilter.GaussianBlur(R * .35))
    L.putalpha(Image.composite(L.split()[3], Image.new("L", img.size, 0), g))
    img.alpha_composite(L)
    glow = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(glow).ellipse((cx - R * .45, cy - R * .45, cx + R * .45, cy + R * .45), fill=col + (70,))
    img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(R * .2)))


def chip(img, x, y, text, fill, rot, size=58):
    f = F(BEBAS, size); tmp = ImageDraw.Draw(img)
    tw = tmp.textlength(text, font=f); h = int(f.size * 1.25)
    L = Image.new("RGBA", (int(tw + 120 * S), h + 20 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((0, 0, L.width - 1, h), h // 2, fill=fill)
    r = h * .3; cx, cy = h * .5, h * .5
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=INK)
    d.line([(cx - r * .45, cy), (cx - r * .1, cy + r * .38), (cx + r * .5, cy - r * .35)], fill=fill, width=6 * S, joint="curve")
    d.text((h * .95, h * .14), text, font=f, fill=INK)
    L = L.rotate(rot, expand=True, resample=Image.BICUBIC)
    shadowed(img, L, x, y, op=120)


def promo_page(pal, out, num="9/9", draw_book=True, band=None):
    """9. sayfa (final afişi, Reels kapanışında da): dikkat çekici, okura faydası öne çıkar.
    Işın patlaması önünde büyük kitap, dev fiyat etiketi, tikli fayda çıkartmaları, alt bant."""
    P = PALETTES[pal]
    acc = P["emph_text"]; GOLD = (246, 196, 84)
    img = bg(P, 909)
    sunburst(img, 720 * S, 760 * S, 620 * S, GOLD, alpha=38)
    head(img, P, "KALABALIĞA KOKTEYL", num)
    d = ImageDraw.Draw(img)
    d.text((MX, 150 * S), "MİSAFİRLER GELMEDEN", font=F(BEBAS, 104), fill=P["text"])
    t2 = "KOKTEYLLER HAZIR!"; f2 = F(BEBAS, 150); w2 = d.textlength(t2, font=f2)
    d.rounded_rectangle((MX - 16 * S, 262 * S, MX + w2 + 22 * S, 420 * S), 18 * S, fill=GOLD)
    d.text((MX, 262 * S), t2, font=f2, fill=INK)
    if draw_book:
        b = book(420 * S, -6)
        shadowed(img, b, 520 * S, 455 * S, op=200)
    for i, (t, c, rot) in enumerate([("10 KİŞİLİK TARİFLER", (246, 234, 214), 3), ("BUZ VE BARDAK HESABI", acc, -2), ("HAZIRLIK PLANI", GREEN, 2)]):
        chip(img, (40 + (i % 2) * 20) * S, (480 + i * 120) * S, t, c, rot, 52)
    if draw_book:
        st = price_tag(150)
        img.alpha_composite(st, (int(300 * S), int(835 * S)))
    d = ImageDraw.Draw(img)
    d.rectangle((0, 1238 * S, W, H), fill=(18, 14, 12))
    if band:  # (beyaz kısım, altın kısım)
        a1, a2 = band; f = F(BEBAS, 56)
        while d.textlength(a1 + a2, font=f) > W - 120 * S: f = F(BEBAS, f.size // S - 2)
        x = (W - d.textlength(a1 + a2, font=f)) / 2
        d.text((x, 1262 * S), a1, font=f, fill=(255, 255, 255)); d.text((x + d.textlength(a1, font=f), 1262 * S), a2, font=f, fill=GOLD)
    else:
        t = "50 TARİF · LİNKİ PROFİLİN AÇIKLAMA KISMINDA"; f = F(BEBAS, 56)
        while d.textlength(t, font=f) > W - 120 * S: f = F(BEBAS, f.size // S - 2)
        d.text(((W - d.textlength(t, font=f)) / 2, 1262 * S), t, font=f, fill=GOLD)
    save(img, out)


def page_cover():
    P = PALETTES["bordo"]
    img = bg(P, 501); head(img, P, "YILBAŞINA ÖZEL")
    d = ImageDraw.Draw(img)
    d.text((MX, 165 * S), "50 TARİF,", font=F(BEBAS, 230), fill=P["text"])
    d.text((MX, 375 * S), "49,90 TL.", font=F(BEBAS, 230), fill=GREEN)
    d.text((MX, 600 * S), "Tarif başına 1 lira bile değil.", font=F(FIRA, 50), fill=P["text"])
    b = book(420 * S, -6); shadowed(img, b, W - b.width - 40 * S, 690 * S)
    d = ImageDraw.Draw(img)
    pill_t = "YENİ E-KİTAP"; f = F(BEBAS, 64); tw = d.textlength(pill_t, font=f)
    d.rounded_rectangle((MX, 760 * S, MX + tw + 60 * S, 860 * S), 40 * S, fill=P["emph_text"])
    d.text((MX + 30 * S, 772 * S), pill_t, font=f, fill=INK)
    d.text((MX, 900 * S), "KALABALIĞA", font=F(BEBAS, 120), fill=P["text"])
    d.text((MX, 1010 * S), "KOKTEYL", font=F(BEBAS, 120), fill=P["emph_text"])
    d.text((MX, 1150 * S), "kaydır →", font=F(FIRA, 36), fill=P["num"])
    save(img, "DUYURU_01.jpg")


def page_inside():
    P = PALETTES["komur"]
    img = bg(P, 502); head(img, P, "İÇİNDE NE VAR?")
    big_stack(img, P, ["YILBAŞI SOFRASI", "İÇİN 50 TARİF."], 160 * S, 120, {1})
    d = ImageDraw.Draw(img)
    rows = [("8", "SANGRIA"), ("10", "PUNCH"), ("7", "SICAK İÇKİ"), ("7", "KÖPÜKLÜ"), ("12", "SÜRAHİDE KLASİK"), ("6", "ALKOLSÜZ")]
    for i, (n, t) in enumerate(rows):
        cx = MX + (i % 2) * 470 * S; cy = 440 * S + (i // 2) * 200 * S
        d.rounded_rectangle((cx, cy, cx + 440 * S, cy + 170 * S), 28 * S, fill=(44, 41, 38))
        d.text((cx + 30 * S, cy + 12 * S), n, font=F(BEBAS, 140), fill=GREEN)
        f = F(BEBAS, 56)
        while d.textlength(t, font=f) > 260 * S: f = F(BEBAS, f.size // S - 4)
        d.text((cx + 175 * S, cy + 58 * S), t, font=f, fill=P["text"])
    body(img, P, [("Hepsi 10 kişilik ölçülerle. Shaker yok: sürahi, kâse, tencere ya da şişe yeter.", 0)], 1080 * S, 48)
    save(img, "DUYURU_02.jpg")


def page_sample():
    P = PALETTES["bordo"]
    img = bg(P, 503); head(img, P, "KİTAPTAN BİR SAYFA")
    big_stack(img, P, ["SU BARDAĞIYLA", "ÖLÇ, SÜRAHİYE DÖK."], 160 * S, 120, {1})
    pg = Image.open(A + "kk_ornek_tarif.png").convert("RGBA")
    w = 560 * S; pg = pg.resize((w, int(pg.height * w / pg.width)), Image.LANCZOS).rotate(-3, expand=True, resample=Image.BICUBIC)
    shadowed(img, pg, (W - pg.width) / 2, 420 * S)
    save(img, "DUYURU_03.jpg")


def page_bonus():
    P = PALETTES["komur"]
    img = bg(P, 504); head(img, P, "BONUS")
    big_stack(img, P, ["PARTİ PLANI", "DA İÇİNDE."], 160 * S, 120, {1})
    names = ["kk_ornek_hesap.png", "kk_ornek_plan.png", "kk_ornek_liste.png"]
    for i, nm in enumerate(names):
        pg = Image.open(A + nm).convert("RGBA")
        w = 300 * S; pg = pg.resize((w, int(pg.height * w / pg.width)), Image.LANCZOS).rotate((-5, 2, 6)[i], expand=True, resample=Image.BICUBIC)
        shadowed(img, pg, 30 * S + i * 345 * S, (450 + (i % 2) * 40) * S)
    body(img, P, [("Kaç bardak, ne kadar buz, neyi ne zaman hazırlayacağın ve tek bir alışveriş listesi.", 0)], 1080 * S, 48)
    save(img, "DUYURU_04.jpg")


def page_cta():
    P = PALETTES["bordo"]
    img = bg(P, 505); head(img, P, "YILBAŞINA ÖZEL")
    big_stack(img, P, ["LİNK PROFİLİN", "AÇIKLAMA KISMINDA"], 160 * S, 112, {1})
    b = book(440 * S, -5); shadowed(img, b, 100 * S, 430 * S)
    st = price_tag(175); img.alpha_composite(st, (int(W - st.width - 40 * S), int(520 * S)))
    body(img, P, [("Kalabalığa Kokteyl · 50 tarif · 64 sayfa PDF", 0), (URL, 1)], 1100 * S, 48)
    save(img, "DUYURU_05.jpg")


if __name__ == "__main__":
    promo_page("bordo", "YB_bordo_09.jpg"); promo_page("komur", "YB_komur_09.jpg")
    promo_page("bordo", "/home/claude/book/assets/afis_reels.jpg", num=None, draw_book=False,
               band=("YENİ E-KİTAP · ", "LİNKİ PROFİLİN AÇIKLAMA KISMINDA"))  # Reels kapanışı: kitap ve etiket reel_cta'da hareketli
    page_cover(); page_inside(); page_sample(); page_bonus(); page_cta()
    print("ok")


# ---------------- "Yorumlara TARİF yaz" (otomatik DM) ----------------
def comment_card(w, typed="TARİF", user="sen", heart=True):
    """Instagram yorum satırı gibi beyaz kart: avatar + kullanıcı adı + yazılan yorum"""
    h = 190 * S
    L = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 40 * S, fill=(252, 250, 246))
    d.ellipse((30 * S, 45 * S, 130 * S, 145 * S), fill=(242, 160, 130))
    d.ellipse((62 * S, 62 * S, 98 * S, 98 * S), fill=(252, 250, 246)); d.chord((48 * S, 100 * S, 112 * S, 160 * S), 180, 360, fill=(252, 250, 246))
    d.text((160 * S, 40 * S), user, font=F(FIRA, 36), fill=(120, 110, 100))
    d.text((160 * S, 80 * S), typed, font=F(BEBAS, 86), fill=INK)
    if heart:
        hx, hy = w - 90 * S, 95 * S
        d.ellipse((hx - 30 * S, hy - 24 * S, hx, hy + 6 * S), fill=(230, 60, 80)); d.ellipse((hx, hy - 24 * S, hx + 30 * S, hy + 6 * S), fill=(230, 60, 80))
        d.polygon([(hx - 30 * S, hy - 4 * S), (hx + 30 * S, hy - 4 * S), (hx, hy + 34 * S)], fill=(230, 60, 80))
    return L


def dm_bubble(w):
    h = 170 * S
    L = Image.new("RGBA", (w, h + 30 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((0, 0, w - 1, h), 50 * S, fill=(80, 120, 240))
    d.polygon([(w - 120 * S, h - 4 * S), (w - 60 * S, h - 4 * S), (w - 50 * S, h + 28 * S)], fill=(80, 120, 240))
    # paper-plane icon
    px, py = 60 * S, 50 * S
    d.polygon([(px, py + 40 * S), (px + 80 * S, py), (px + 55 * S, py + 75 * S), (px + 40 * S, py + 45 * S)], fill=(255, 255, 255))
    d.text((170 * S, 45 * S), "Tarifin DM'de!", font=F(FIRA, 52), fill=(255, 255, 255))
    return L


def guide_card(w, tilt=-4):
    """ücretsiz 'Evde 5 Kokteyl' rehberinin kapağı + '5 TARİF' rozeti (DM balonu yerine; Enes 5 Aralık: 'DM' yazma)"""
    cv = Image.open("/home/claude/book/assets/rehber_kapak.jpg").convert("RGBA")
    h = int(cv.height * w / cv.width)
    L = Image.new("RGBA", (w + 90 * S, h + 90 * S), (0, 0, 0, 0))
    L.alpha_composite(cv.resize((w, h), Image.LANCZOS), (0, 60 * S))
    d = ImageDraw.Draw(L); R = 82 * S; cx, cy = w - 10 * S, 80 * S
    d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=(246, 196, 84), outline=INK, width=4 * S)
    for t, fs, yy in (("ÜCRETSİZ", 38, -50), ("5 TARİF", 52, -10)):
        f = F(BEBAS, fs); d.text((cx - d.textlength(t, font=f) / 2, cy + yy * S), t, font=f, fill=INK)
    return L.rotate(tilt, expand=True, resample=Image.BICUBIC)


def tarif_page(pal, out, num="8/8"):
    """'Yorumlara TARİF yaz' karuselinin son sayfası: yorum kartı + otomatik DM balonu"""
    P = PALETTES[pal]; GOLD = (246, 196, 84)
    img = bg(P, 808)
    sunburst(img, 540 * S, 760 * S, 600 * S, GOLD, alpha=30)
    head(img, P, "TARİF", num)
    d = ImageDraw.Draw(img)
    t1 = "ÜCRETSİZ 5 YENİ TARİF İÇİN"; f1 = F(BEBAS, 104)
    while d.textlength(t1, font=f1) > W - 2 * MX - 20 * S: f1 = F(BEBAS, f1.size // S - 4)
    d.text((MX, 150 * S), t1, font=f1, fill=P["text"])
    t2 = "YORUMLARA TARİF YAZ!"; f2 = F(BEBAS, 140)
    while d.textlength(t2, font=f2) > W - 2 * MX - 40 * S: f2 = F(BEBAS, f2.size // S - 4)
    w2 = d.textlength(t2, font=f2)
    d.rounded_rectangle((MX - 16 * S, 262 * S, MX + w2 + 22 * S, 262 * S + f2.size * 1.06), 18 * S, fill=GOLD)
    d.text((MX, 262 * S), t2, font=f2, fill=INK)
    c = comment_card(760 * S).rotate(-3, expand=True, resample=Image.BICUBIC)
    shadowed(img, c, 120 * S, 500 * S, op=150)
    b = guide_card(330 * S)
    shadowed(img, b, 560 * S, 640 * S, op=150)
    d = ImageDraw.Draw(img)
    # curved arrow from comment to DM
    pts = [(330 * S + 200 * S * math.sin(t / 10 * math.pi / 2), (720 + t * 14) * S) for t in range(11)]
    d.line(pts, fill=GOLD, width=10 * S, joint="curve")
    ex, ey = pts[-1]
    d.polygon([(ex - 26 * S, ey - 10 * S), (ex + 26 * S, ey - 10 * S), (ex, ey + 30 * S)], fill=GOLD)
    body(img, P, [("Evde yapabileceğin 5 yeni tarif, ücretsiz:", 0), ("yorumlara TARİF yaz, göndereyim.", 1)], 1110 * S, 50)
    save(img, out)
