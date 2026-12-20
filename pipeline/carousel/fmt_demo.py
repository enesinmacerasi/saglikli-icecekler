"""Yeni karusel formatları için örnek kapaklar (yayın için değil): VS, SIRALAMA, DERGİ KAPAĞI."""
import math, random
from kk8 import *
from kk4 import art_wineglass
from kk5 import art_martini, art_shaker
from mj_art import art_highball
from kk7 import art_peel
LORA = "/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf"
LORA_I = "/usr/share/fonts/truetype/google-fonts/Lora-Italic-Variable.ttf"
RED = (214, 58, 48); GREEN = (96, 170, 70)


def fit(layer, maxw, maxh):
    k = min(maxw * S / layer.width, maxh * S / layer.height)
    return layer.resize((int(layer.width * k), int(layer.height * k)), Image.LANCZOS)


def ctext(d, cx, y, t, f, col):
    d.text((cx - d.textlength(t, font=f) / 2, y), t, font=f, fill=col)


# ---------- A) VS: yanlış vs doğru (barmen notu) ----------
def demo_vs():
    P = PALETTES["komur"]
    img = bg(P, 501); d = ImageDraw.Draw(img)
    # left half slightly lighter
    d.rectangle((0, 380 * S, W // 2, H), fill=(44, 40, 36))
    f = F(BEBAS, 120)
    d.text((MX, 120 * S), "MARTINI:", font=f, fill=P["text"])
    d.text((MX, 240 * S), "SALLAMA, KARIŞTIR.", font=f, fill=P["emph_text"])
    a = fit(art_shaker(), 300, 520); b = fit(art_martini(), 380, 520)
    img.alpha_composite(a, (int(270 * S - a.width / 2), int(470 * S)))
    img.alpha_composite(b, (int(810 * S - b.width / 2), int(470 * S)))
    d = ImageDraw.Draw(img)
    # red X / green check
    d.line((150 * S, 560 * S, 390 * S, 900 * S), fill=RED, width=26 * S); d.line((390 * S, 560 * S, 150 * S, 900 * S), fill=RED, width=26 * S)
    d.line((700 * S, 760 * S, 780 * S, 850 * S), fill=GREEN, width=26 * S); d.line((780 * S, 850 * S, 960 * S, 620 * S), fill=GREEN, width=26 * S)
    # VS badge
    d.ellipse((470 * S, 650 * S, 610 * S, 790 * S), fill=CREAM, outline=INK, width=6 * S)
    ctext(d, 540 * S, 672 * S, "VS", F(BEBAS, 90), INK)
    fl = F(BEBAS, 64)
    ctext(d, 270 * S, 1010 * S, "SALLANMIŞ", fl, CREAM); ctext(d, 810 * S, 1010 * S, "KARIŞTIRILMIŞ", fl, CREAM)
    fs = F(FIRA, 34)
    ctext(d, 270 * S, 1085 * S, "bulanık, sulanmış", fs, (230, 160, 150)); ctext(d, 810 * S, 1085 * S, "berrak, ipeksi", fs, (190, 230, 150))
    d.rectangle((0, 1190 * S, W, H), fill=(18, 16, 14))
    kk.wordmark(img, MX, 1215 * S, 100 * S, *P["logo"])
    fk = F(FIRA, 32); d.text((W - MX - d.textlength("neden? kaydır →", font=fk), 1250 * S), "neden? kaydır →", font=fk, fill=P["num"])
    save_cover(img, "/tmp/claude-0/fmt_A_vs.jpg")


# ---------- B) SIRALAMA: kesilmiş nesneler, açık zemin ----------
def demo_rank():
    BG = (246, 238, 222); INKd = (40, 30, 26)
    img = Image.new("RGBA", (W, H), BG + (255,)); d = ImageDraw.Draw(img)
    rr = random.Random(3)
    for _ in range(900):  # paper grain
        x, y = rr.uniform(0, W), rr.uniform(0, H)
        d.point((x, y), fill=(232, 222, 204))
    f = F(BEBAS, 128)
    ctext(d, W / 2, 90 * S, "KOKTEYLLER:", f, INKd)
    ctext(d, W / 2, 210 * S, "EN HAFİFTEN EN SERTE", F(BEBAS, 110), (178, 40, 48))
    ctext(d, W / 2, 335 * S, "aynı bardakta ne kadar alkol var?", F(FIRA, 38), (110, 96, 84))
    glasses = [art_wineglass((244, 110, 30), orange=True, ice=True), art_highball(), art_flute((240, 214, 130), twist=False),
               art_coupe((236, 220, 150)), art_rocks((176, 96, 36), peel=True), art_martini()]
    xs = [110, 280, 450, 620, 790, 960]
    for i, (g, x) in enumerate(zip(glasses, xs)):
        L = fit(g, 170, 420)
        L = outline_layer(L, (255, 255, 255), 9)
        y = 1180 * S - L.height
        sh = Image.new("RGBA", L.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 90), (0, 0), L); sh = sh.filter(ImageFilter.GaussianBlur(10 * S))
        img.alpha_composite(sh, (int(x * S - L.width / 2 + 10 * S), int(y + 14 * S)))
        img.alpha_composite(L, (int(x * S - L.width / 2), int(y)))
        d = ImageDraw.Draw(img)
        ctext(d, x * S, y - 70 * S, str(i + 1), F(BEBAS, 64), INKd)
    d.line((60 * S, 1190 * S, W - 60 * S, 1190 * S), fill=INKd, width=4 * S)
    ctext(d, W / 2, 1220 * S, "SPRITZ · MOJITO · KIR ROYALE · DAIQUIRI · OLD FASHIONED · MARTINI", F(BEBAS, 36), INKd)
    kk.wordmark(img, 60 * S, H - 80 * S, 60 * S, INKd, (178, 40, 48))
    fk = F(FIRA, 30); d.text((W - 60 * S - d.textlength("kaydır →", font=fk), H - 60 * S), "kaydır →", font=fk, fill=(178, 40, 48))
    save_cover(img, "/tmp/claude-0/fmt_B_rank.jpg")


# ---------- C) DERGİ KAPAĞI: tarihî hikâye ----------
def demo_mag():
    P = PALETTES["bordo"]
    img = bg(P, 601)
    backdrop_wheel(img, OR_RIND, OR_PITH, ORANGE, ORANGE_L, cx=820, cy=860, R=430, n=10)
    d = ImageDraw.Draw(img)
    mast = "KONUŞAN KOKTEYL"; fm = F(BEBAS, 168)
    ctext(d, W / 2, 40 * S, mast, fm, CREAM)
    d.line((MX, 225 * S, W - MX, 225 * S), fill=CREAM, width=3 * S)
    fs = F(FIRA, 28)
    d.text((MX, 236 * S), "SAYI 27", font=fs, fill=CREAM)
    t = "ARALIK 2026"; d.text((W - MX - d.textlength(t, font=fs), 236 * S), t, font=fs, fill=CREAM)
    import sc_art
    g = fit(sc_art.glass(), 600, 600)
    img.alpha_composite(g, (int(400 * S), int(640 * S)))
    d = ImageDraw.Draw(img)
    # cover lines
    d.rounded_rectangle((MX, 300 * S, MX + 190 * S, 345 * S), 8 * S, fill=(214, 58, 48))
    d.text((MX + 16 * S, 302 * S), "ÖZEL DOSYA", font=F(BEBAS, 40), fill=CREAM)
    d.text((MX, 360 * S), "Sidecar", font=F(LORA, 110), fill=CREAM)
    d.text((MX, 490 * S), "adını bir motosiklet", font=F(LORA_I, 52), fill=CREAM)
    d.text((MX, 550 * S), "sepetinden aldı", font=F(LORA_I, 52), fill=CREAM)
    # bottom band
    d.rectangle((0, 1180 * S, W, H), fill=(30, 10, 14))
    d.text((MX, 1205 * S), "AYRICA:", font=F(BEBAS, 44), fill=P["emph_text"])
    d.text((MX + 150 * S, 1210 * S), "Şeker kenar neden sadece dışa sürülür?", font=F(FIRA, 36), fill=CREAM)
    fk = F(FIRA, 30); d.text((W - MX - d.textlength("kaydır →", font=fk), 1275 * S), "kaydır →", font=fk, fill=P["emph_text"])
    save_cover(img, "/tmp/claude-0/fmt_C_mag.jpg")


if __name__ == "__main__":
    demo_vs(); demo_rank(); demo_mag()
