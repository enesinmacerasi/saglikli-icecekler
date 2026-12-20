"""YENİ KARUSEL FORMATLARI (Enes, 6 Aralık). Karusellerin ~%60'ı SIRALAMA, kalanı VS ve DERGİ KAPAĞI (+ ara ara klasik balonlu kapak).

1) SIRALAMA ("Kokteyller: en hafiften en serte" tipi) – açık krem zemin, kesilmiş (beyaz kenarlı) bardaklar, numaralı.
   5 sayfa: 1 rank_cover (6 bardak dizisi + zıtlık etiketi) · 2-4 rank_page (her sayfada 2 sıra: numara, bardak, ad, değer, çubuk, not)
            · 5 son sayfa (kk_kisa.finish: TARİF çağrısı / e-kitaplar / Kalabalığa Kokteyl).
2) VS ("SALLAMA, KARIŞTIR.") – vs_cover: solda yanlış (kırmızı çarpı), sağda doğru (yeşil tik). Barmen notu / yapay zeka günü.
   İç sayfalar kk_kisa (2 malzemeler, 3 neden, 4 tarif kartı, 5 son sayfa).
3) DERGİ KAPAĞI – mag_cover: "KONUŞAN KOKTEYL" başlığı, SAYI/AY, ÖZEL DOSYA, serif başlık + italik alt başlık, AYRICA bandı.
   Tarihî hikâye kancaları için. İç sayfalar kk_kisa.
Örnek: python3 kk_formats.py  (rank_demo, /tmp çıktıları)."""
import math, random
from kk8 import *
import kk

LORA = "/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf"
LORA_I = "/usr/share/fonts/truetype/google-fonts/Lora-Italic-Variable.ttf"
RED = (214, 58, 48); GREEN = (96, 170, 70)
PAPER = dict(bg=(246, 238, 222), text=(40, 30, 26), emph="color", emph_text=(178, 40, 48),
             num=(178, 40, 48), shadow=(200, 188, 166), logo=((40, 30, 26), (178, 40, 48)))
INKd = (40, 30, 26); ACC = (178, 40, 48); MUTE = (110, 96, 84)
BAR_BG = (226, 214, 192)


def fit(layer, maxw, maxh):
    k = min(maxw * S / layer.width, maxh * S / layer.height)
    return layer.resize((int(layer.width * k), int(layer.height * k)), Image.LANCZOS)


def ctext(d, cx, y, t, f, col):
    d.text((cx - d.textlength(t, font=f) / 2, y), t, font=f, fill=col)


def fitfont(d, t, path, size, maxw):
    f = F(path, size)
    while d.textlength(t, font=f) > maxw * S and size > 20:
        size -= 2; f = F(path, size)
    return f


def cutout(img, L, cx, bottom, maxw, maxh):
    """beyaz kenarlı, gölgeli 'kesilmiş nesne'; alt kenarı bottom'a oturur"""
    L = outline_layer(fit(L, maxw, maxh), (255, 255, 255), 9)
    x = int(cx * S - L.width / 2); y = int(bottom * S - L.height)
    sh = Image.new("RGBA", L.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 80), (0, 0), L); sh = sh.filter(ImageFilter.GaussianBlur(10 * S))
    img.alpha_composite(sh, (x + 10 * S, y + 14 * S)); img.alpha_composite(L, (x, y))
    return y / S


def paper_bg(seed=3):
    return bg(PAPER, seed)


def wrap(d, text, f, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) > maxw and cur: lines.append(cur); cur = w
        else: cur = t
    if cur: lines.append(cur)
    return lines


# ---------------- 1) SIRALAMA ----------------
def rank_cover(title1, title2, sub, hook, items, names, out, series=None, extra_w=30):
    """title1 'KOKTEYLLER:' · title2 'EN HAFİFTEN EN SERTE' · sub küçük açıklama · hook zıtlık etiketi (kırmızı kutu)
    items: 4-6 çizim (sıralı) · names: alt satırdaki adlar"""
    img = paper_bg(11); d = ImageDraw.Draw(img)
    ctext(d, W / 2, 80 * S, title1, fitfont(d, title1, BEBAS, 128, 930), INKd)
    ctext(d, W / 2, 200 * S, title2, fitfont(d, title2, BEBAS, 112, 960), ACC)
    ctext(d, W / 2, 326 * S, sub, fitfont(d, sub, FIRA, 38, 900), MUTE)
    # zıtlık etiketi: ±2° eğik kırmızı kutu
    fh = fitfont(d, hook, BEBAS, 64, 860)
    tw = d.textlength(hook, font=fh)
    tag = Image.new("RGBA", (int(tw + 80 * S), int(110 * S)), (0, 0, 0, 0)); td = ImageDraw.Draw(tag)
    td.rounded_rectangle((0, 0, tag.width - 1, tag.height - 1), 18 * S, fill=ACC)
    td.text((40 * S, 18 * S), hook, font=fh, fill=(255, 246, 232))
    tag = tag.rotate(-2, expand=True, resample=Image.BICUBIC)
    img.alpha_composite(tag, (int(W / 2 - tag.width / 2), int(395 * S)))
    d = ImageDraw.Draw(img)
    n = len(items); span = 960; x0 = 60 + span / n / 2
    for i, g in enumerate(items):
        x = x0 + i * span / n
        top = cutout(img, g, x, 1150, span / n + extra_w, 600)
        d = ImageDraw.Draw(img)
        ctext(d, x * S, (top - 78) * S, str(i + 1), F(BEBAS, 70), INKd)
    d.line((50 * S, 1160 * S, W - 50 * S, 1160 * S), fill=INKd, width=4 * S)
    t = " · ".join(names)
    ctext(d, W / 2, 1178 * S, t, fitfont(d, t, BEBAS, 40, 960), INKd)
    kk.wordmark(img, 60 * S, H - 100 * S, 70 * S, INKd, ACC)
    d = ImageDraw.Draw(img)
    if series:
        tg = f"KONUŞAN KOKTEYL #{series}"; ft = F(BEBAS, 36); d.text((W - 60 * S - d.textlength(tg, font=ft), 28 * S), tg, font=ft, fill=ACC)
    fk = F(FIRA, 32); d.text((W - 60 * S - d.textlength("kaydır →", font=fk), H - 70 * S), "kaydır →", font=fk, fill=ACC)
    save_cover(img, out)


def rank_page(idx, rows, out, label="SIRALAMA"):
    """rows: 2 öğe (no, çizim, AD, değer metni, oran 0-1, not)"""
    img = paper_bg(20 + idx)
    kk.header(img, PAPER, idx, label)
    d = ImageDraw.Draw(img)
    for j, (no, art, name, val, frac, note) in enumerate(rows):
        top = 190 + j * 560
        if j: d.line((MX, (top - 30) * S, W - MX, (top - 30) * S), fill=BAR_BG, width=4 * S)
        # big number
        d.ellipse((MX, (top + 10) * S, MX + 120 * S, (top + 130) * S), fill=ACC)
        ctext(d, MX + 60 * S, (top + 22) * S, str(no), F(BEBAS, 96), (255, 246, 232))
        cutout(img, art, 250 + 70, top + 480, 300, 440)
        d = ImageDraw.Draw(img)
        tx = 540
        d.text((tx * S, (top + 20) * S), name, font=fitfont(d, name, BEBAS, 96, W / S - tx - 75), fill=INKd)
        d.text((tx * S, (top + 120) * S), val, font=fitfont(d, val, BEBAS, 64, W / S - tx - 75), fill=ACC)
        # bar
        bx0, bx1, by = tx * S, W - MX, (top + 205) * S
        d.rounded_rectangle((bx0, by, bx1, by + 34 * S), 17 * S, fill=BAR_BG)
        d.rounded_rectangle((bx0, by, bx0 + max(34 * S, (bx1 - bx0) * frac), by + 34 * S), 17 * S, fill=ACC)
        fn = F(FIRA, 38)
        for k, ln in enumerate(wrap(d, note, fn, W - MX - tx * S)[:4]):
            d.text((tx * S, (top + 270 + k * 50) * S), ln, font=fn, fill=INKd)
    save(img, out)


# ---------------- 2) VS ----------------
def vs_cover(P, t1, t2, left, right, lname, rname, lnote, rnote, out, series=None, name=None):
    img = bg(P, 501); d = ImageDraw.Draw(img)
    d.rectangle((0, 380 * S, W // 2, 1190 * S), fill=gr(P["bg"], 16))
    f1 = fitfont(d, t1, BEBAS, 120, 930); f2 = fitfont(d, t2, BEBAS, 120, 930)
    d.text((MX, 120 * S), t1, font=f1, fill=P["text"]); d.text((MX, 240 * S), t2, font=f2, fill=P["emph_text"])
    a = fit(left, 330, 500); b = fit(right, 380, 500)
    img.alpha_composite(a, (int(270 * S - a.width / 2), int(960 * S - a.height)))
    img.alpha_composite(b, (int(810 * S - b.width / 2), int(960 * S - b.height)))
    d = ImageDraw.Draw(img)
    d.line((150 * S, 560 * S, 390 * S, 900 * S), fill=RED, width=26 * S); d.line((390 * S, 560 * S, 150 * S, 900 * S), fill=RED, width=26 * S)
    d.line((700 * S, 760 * S, 780 * S, 850 * S), fill=GREEN, width=26 * S); d.line((780 * S, 850 * S, 960 * S, 620 * S), fill=GREEN, width=26 * S)
    d.ellipse((470 * S, 650 * S, 610 * S, 790 * S), fill=CREAM, outline=INK, width=6 * S)
    ctext(d, 540 * S, 672 * S, "VS", F(BEBAS, 90), INK)
    ctext(d, 270 * S, 1000 * S, lname, fitfont(d, lname, BEBAS, 64, 480), CREAM)
    ctext(d, 810 * S, 1000 * S, rname, fitfont(d, rname, BEBAS, 64, 480), CREAM)
    ctext(d, 270 * S, 1078 * S, lnote, fitfont(d, lnote, FIRA, 34, 480), (230, 160, 150))
    ctext(d, 810 * S, 1078 * S, rnote, fitfont(d, rnote, FIRA, 34, 480), (190, 230, 150))
    d.rectangle((0, 1190 * S, W, H), fill=gr(P["bg"], -14))
    kk.wordmark(img, MX, 1215 * S, 100 * S, *P["logo"])
    d = ImageDraw.Draw(img)
    if series:
        tg = f"KONUŞAN KOKTEYL #{series}"; ft = F(BEBAS, 36); d.text((W - MX - d.textlength(tg, font=ft), 40 * S), tg, font=ft, fill=P["num"])
    fk = F(FIRA, 32); t = "neden? kaydır →"
    d.text((W - MX - d.textlength(t, font=fk), 1250 * S), t, font=fk, fill=P["num"])
    save_cover(img, out)


# ---------------- 3) DERGİ KAPAĞI ----------------
def mag_cover(P, issue, month, kicker, title, sub1, sub2, glass, backdrop, also, out):
    """backdrop(img) çağrılır (ör. lambda img: backdrop_wheel(...)); glass: dolu bardak çizimi"""
    img = bg(P, 601)
    if backdrop: backdrop(img)
    d = ImageDraw.Draw(img)
    ctext(d, W / 2, 40 * S, "KONUŞAN KOKTEYL", F(BEBAS, 168), CREAM)
    d.line((MX, 225 * S, W - MX, 225 * S), fill=CREAM, width=3 * S)
    fs = F(FIRA, 28)
    d.text((MX, 236 * S), f"SAYI {issue}", font=fs, fill=CREAM)
    d.text((W - MX - d.textlength(month, font=fs), 236 * S), month, font=fs, fill=CREAM)
    g = fit(glass, 600, 600)
    img.alpha_composite(g, (int(W - 60 * S - g.width), int(1160 * S - g.height)))
    d = ImageDraw.Draw(img)
    fk = F(BEBAS, 40); kw = d.textlength(kicker, font=fk)
    d.rounded_rectangle((MX, 300 * S, MX + kw + 32 * S, 345 * S), 8 * S, fill=RED)
    d.text((MX + 16 * S, 302 * S), kicker, font=fk, fill=CREAM)
    d.text((MX, 360 * S), title, font=fitfont(d, title, LORA, 110, 900), fill=CREAM)
    d.text((MX, 490 * S), sub1, font=fitfont(d, sub1, LORA_I, 52, 560), fill=CREAM)
    d.text((MX, 550 * S), sub2, font=fitfont(d, sub2, LORA_I, 52, 560), fill=CREAM)
    d.rectangle((0, 1180 * S, W, H), fill=gr(P["bg"], -40))
    d.text((MX, 1205 * S), "AYRICA:", font=F(BEBAS, 44), fill=P["emph_text"])
    d.text((MX + 150 * S, 1210 * S), also, font=fitfont(d, also, FIRA, 36, 780), fill=CREAM)
    fk = F(FIRA, 30); d.text((W - MX - d.textlength("kaydır →", font=fk), 1275 * S), "kaydır →", font=fk, fill=P["emph_text"])
    save_cover(img, out)


if __name__ == "__main__":  # şablon testi (yayın için değil; değerler ÖRNEK)
    from kk4 import art_wineglass
    from kk5 import art_martini
    from mj_art import art_highball
    gs = [art_wineglass(), art_highball(), art_flute((240, 214, 130), twist=False), art_coupe((236, 220, 150)),
          art_rocks((176, 96, 36), peel=True), art_martini()]
    rank_cover("KOKTEYLLER:", "EN HAFİFTEN EN SERTE", "aynı bardakta ne kadar alkol var?", "ÖRNEK ZITLIK ETİKETİ BURAYA",
               gs, ["SPRITZ", "MOJITO", "KIR ROYALE", "DAIQUIRI", "OLD FASHIONED", "MARTINI"], "/tmp/claude-0/RK_01.jpg", series=28)
    kk.TOTAL = 5
    rank_page(2, [(1, gs[0], "APEROL SPRITZ", "ÖRNEK DEĞER", .25, "Örnek not: neden bu sırada olduğu, bir iki cümle."),
                  (2, gs[1], "MOJITO", "ÖRNEK DEĞER", .4, "Örnek not: soda ve buz alkolü inceltir.")], "/tmp/claude-0/RK_02.jpg")
    print("ok")
