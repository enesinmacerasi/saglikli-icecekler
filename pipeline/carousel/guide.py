"""Ücretsiz mini rehber: 'Evde 5 Kokteyl' (8 sayfa, 1080x1350, PDF). Yorumlara TARİF yazanlara DM'den gönderilir."""
import sys
from kk7 import *
from mj_art import art_highball

P = PALETTES["komur"]; PB = PALETTES["bordo"]
OUT = sys.argv[1] if len(sys.argv) > 1 else "Evde_5_Kokteyl.pdf"
pages = []


def text_lines(d, x, y, lines, f, col, lh=1.32, maxw=None):
    for ln in lines:
        d.text((x, y), ln, font=f, fill=col); y += int(f.size * lh)
    return y


def wrap(d, s, f, maxw):
    out, cur = [], ""
    for w in s.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) > maxw and cur: out.append(cur); cur = w
        else: cur = t
    if cur: out.append(cur)
    return out


def foot(img, Pp, n):
    d = ImageDraw.Draw(img); f = F(FIRA, 30)
    t = f"Konuşan Kokteyller · Evde 5 Kokteyl · {n}/8"
    d.text((W / 2 - d.textlength(t, font=f) / 2, H - 56 * S), t, font=f, fill=Pp["num"])


# 1 · kapak
img = bg(P, 201); d = ImageDraw.Draw(img)
wordmark(img, MX, 70 * S, 110 * S, *P["logo"])
d.text((MX, 250 * S), "ÜCRETSİZ MİNİ REHBER", font=F(BEBAS, 56), fill=P["num"])
d.text((MX, 320 * S), "EVDE", font=F(BEBAS, 230), fill=CREAM)
d.text((MX, 530 * S), "5 KOKTEYL", font=F(BEBAS, 230), fill=P["emph_text"])
d.text((MX, 770 * S), "Shaker yok, jigger yok.", font=F(FIRA, 50), fill=CREAM)
d.text((MX, 840 * S), "Kavanoz, shot bardağı ya da kaşık yeter.", font=F(FIRA, 50), fill=CREAM)
for i, (L, x, y) in enumerate([(art_coupe((226, 236, 176), k=.55, garnish="lime"), 70, 930), (art_sour(k=.5), 330, 900),
                              (art_rocks((176, 40, 34), k=.52, peel=True), 600, 960), (art_wineglass(k=.5), 820, 890)]):
    place(img, L, (x + L.width / S / 2) * S, (y + L.height / S / 2) * S, 0, maxw=330, maxh=360)
pages.append(img)

# 2 · yöntem ve ölçüler
img = bg(PB, 202); d = ImageDraw.Draw(img)
wordmark(img, MX, 58 * S, 88 * S, *PB["logo"])
d.text((MX, 170 * S), "KAVANOZ", font=F(BEBAS, 140), fill=CREAM)
d.text((MX, 300 * S), "YÖNTEMİ.", font=F(BEBAS, 140), fill=PB["emph_text"])
fb = F(FIRA, 44); y = 475 * S
steps = ["Kapaklı bi kavanozu buzla doldur.", "Shot bardağıyla ya da kaşıkla ölçüp ekle.", "Kapağı sıkıca kapat, 15 saniye sert salla.",
         "Çay süzgecinden bardağa süz."]
for i, s_ in enumerate(steps):
    d.ellipse((MX, y, MX + 64 * S, y + 64 * S), fill=PB["emph_text"])
    n = str(i + 1); fn = F(BEBAS, 52)
    d.text((MX + 32 * S - d.textlength(n, font=fn) / 2, y + 4 * S), n, font=fn, fill=INK)
    d.text((MX + 90 * S, y + 6 * S), s_, font=fb, fill=CREAM); y += 82 * S
y += 30 * S
d.text((MX, y), "MUTFAK ÖLÇÜLERİ", font=F(BEBAS, 64), fill=PB["emph_text"]); y += 90 * S
for a, b in [("1 shot bardağı", "≈ 45 ml = 3 kaşık"), ("Yarım shot", "≈ 1,5 kaşık"), ("1 kaşık", "1 yemek kaşığı ≈ 15 ml"), ("Şeker şurubu", "1 ölçü şeker + 1 ölçü sıcak su")]:
    d.text((MX, y), a, font=fb, fill=CREAM); d.text((MX + 330 * S, y), b, font=fb, fill=(236, 214, 196)); y += 66 * S
d.text((MX, y + 10 * S), "Shot bardakları 40-50 ml arası değişir; seninkini bi kez suyla ölç.", font=F(FIRA, 32), fill=PB["num"])
foot(img, PB, 2)
pages.append(img)

RECIPES = [
    ("DAIQUIRI", "Rom, lime, şeker. Üç malzeme, sıfır bahane.", art_coupe((226, 236, 176), garnish="lime"),
     [("Beyaz rom", "1 shot", "3 kaşık"), ("Taze lime suyu", "yarım shot", "1,5 kaşık"), ("Şeker şurubu", "1/3 shot", "1 kaşık")],
     ["Hepsini buzlu kavanoza koy.", "15 saniye sert salla.", "Süzgeçten soğuk bi kadehe süz."], "Kadehi önceden buzlukta 5 dakika beklet."),
    ("WHISKEY SOUR", "Ekşi, tatlı, yumuşak. Kışın en iyi arkadaşı.", art_sour(),
     [("Burbon", "1 shot", "3 kaşık"), ("Taze limon suyu", "yarım shot", "1,5 kaşık"), ("Şeker şurubu", "yarım shot", "1,5 kaşık"), ("Yumurta akı (isteğe)", "1 tane", "1 tane")],
     ["Yumurta akı varsa önce buzsuz 10 saniye salla.", "Sonra buz ekle, 15 saniye daha salla.", "Buzlu kısa bardağa süz."], "Limonu hep taze sık, hazırı tadı düzleştirir."),
    ("MOJITO", "Kavanoz bile gerekmez, her şey bardakta.", art_highball(),
     [("Beyaz rom", "1 shot", "3 kaşık"), ("Taze lime suyu", "yarım shot", "1,5 kaşık"), ("Nane yaprağı", "6 yaprak", "6 yaprak"), ("Şeker", "2 çay kaşığı", "2 çay kaşığı"), ("Soda", "üstüne", "üstüne")],
     ["Naneyi, şekeri ve lime suyunu bardağa koy.", "Kaşığın arkasıyla hafifçe bastır, ezme.", "Buz, rom ekle; sodayla tamamla, karıştır."], "Naneyi ezme, acılaşır."),
    ("NEGRONI", "Eşit ölçü, kolay ezber: 1-1-1.", art_rocks((176, 40, 34), peel=True),
     [("Cin", "1 shot", "3 kaşık"), ("Campari", "1 shot", "3 kaşık"), ("Tatlı vermut", "1 shot", "3 kaşık"), ("Portakal kabuğu", "1 parça", "1 parça")],
     ["Buzlu kısa bardağa üçünü de koy.", "Kaşıkla 20-30 saniye karıştır.", "Kabuğu üstüne sık, bardağa at."], "Çalkalama; karıştırınca ipek gibi kalır."),
    ("APEROL SPRITZ", "Ölçü yok, oran var: 3-2-1.", art_wineglass(),
     [("Prosecco", "3 shot", "3 ölçü"), ("Aperol", "2 shot", "2 ölçü"), ("Soda", "1 shot", "1 ölçü"), ("Portakal dilimi", "1 dilim", "1 dilim")],
     ["Büyük kadehi buzla doldur.", "Önce prosecco, sonra Aperol, en son soda.", "Bi kez karıştır, portakalı ekle."], "Prosecco soğuk olsun, gazı kaçmasın."),
]
for i, (name, tag, art, ings, steps, tip) in enumerate(RECIPES):
    Pp = P if i % 2 == 0 else PB
    img = bg(Pp, 210 + i); d = ImageDraw.Draw(img)
    wordmark(img, MX, 58 * S, 88 * S, *Pp["logo"])
    ft = F(BEBAS, 44); t = f"{i + 1}/5"
    d.text((W - MX - d.textlength(t, font=ft), 82 * S), t, font=ft, fill=Pp["num"])
    fn = F(BEBAS, 150)
    while d.textlength(name, font=fn) > 540 * S: fn = F(BEBAS, fn.size // S - 6)
    d.text((MX, 180 * S), name, font=fn, fill=Pp["emph_text"])
    yy = 180 * S + fn.size + 10 * S
    for ln in wrap(d, tag, F(FIRA, 40), 540 * S):
        d.text((MX, yy), ln, font=F(FIRA, 40), fill=CREAM); yy += 54 * S
    disc(img, Pp, 850 * S, 340 * S, 180 * S, 255, (236, 226, 200) if i % 2 == 0 else Pp["emph_text"])
    place(img, art, 850 * S, 350 * S, 0, maxw=300, maxh=340)
    d = ImageDraw.Draw(img)
    y = 560 * S
    d.text((MX, y), "MALZEMELER", font=F(BEBAS, 52), fill=Pp["emph_text"]); y += 70 * S
    fb = F(FIRA, 42); fh = F(BEBAS, 32); C1, C2 = 530 * S, 800 * S
    d.text((C1, y - 58 * S), "SHOT BARDAĞIYLA", font=fh, fill=Pp["num"]); d.text((C2, y - 58 * S), "YEMEK KAŞIĞIYLA", font=fh, fill=Pp["num"])
    fs_ = F(FIRA, 35)
    for nm, a, b in ings:
        d.ellipse((MX, y + 18 * S, MX + 16 * S, y + 34 * S), fill=Pp["emph_text"])
        d.text((MX + 36 * S, y), nm, font=fb, fill=CREAM)
        d.text((C1, y + 3 * S), a, font=fs_, fill=(236, 214, 196)); d.text((C2, y + 3 * S), b, font=fs_, fill=(236, 214, 196))
        y += 60 * S
    y += 20 * S
    d.text((MX, y), "YAPILIŞI", font=F(BEBAS, 52), fill=Pp["emph_text"]); y += 70 * S
    for j, st in enumerate(steps):
        for k_, ln in enumerate(wrap(d, f"{j + 1}. {st}", fb, W - 2 * MX)):
            d.text((MX + (36 * S if k_ else 0), y), ln, font=fb, fill=CREAM); y += 58 * S
    y += 16 * S
    fbr = F(BRUSH, 46)
    for ln in wrap(d, "Barmen notu: " + tip, fbr, W - 2 * MX):
        d.text((MX, y), ln, font=fbr, fill=Pp["num"]); y += 56 * S
    foot(img, Pp, i + 3)
    pages.append(img)

# 8 · kitaplar
img = bg(PB, 230); d = ImageDraw.Draw(img)
wordmark(img, MX, 58 * S, 88 * S, *PB["logo"])
d.text((MX, 170 * S), "BU 5'İ BAŞLANGIÇTI.", font=F(BEBAS, 104), fill=CREAM)
d.text((MX, 280 * S), "DEVAMI KİTAPTA.", font=F(BEBAS, 104), fill=PB["emph_text"])
for k_, (fn_, x, rot) in enumerate([("cover_klasik.png", 110, 4), ("cover_evde.png", 540, -4)]):
    c = Image.open("/home/claude/book/assets/" + fn_).convert("RGBA")
    c = c.resize((400 * S, int(400 * S * c.height / c.width)), Image.LANCZOS).rotate(rot, expand=True, resample=Image.BICUBIC)
    sh = Image.new("RGBA", c.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 150), (0, 0), c); sh = sh.filter(ImageFilter.GaussianBlur(14 * S))
    img.alpha_composite(sh, ((x + 14) * S, 430 * S)); img.alpha_composite(c, (x * S, 410 * S))
d = ImageDraw.Draw(img); y = 1020 * S
fb = F(FIRA, 40)
for ln in ["100 Klasik Kokteyl: ölçüler, yapılış, barmen notları.", "Evde Kokteyl: shaker'sız, jigger'sız ev rehberi."]:
    d.text((MX, y), ln, font=fb, fill=CREAM); y += 56 * S
d.text((MX, y + 10 * S), "shopier.com/konusankokteyller", font=F(FIRA, 50), fill=PB["emph_text"]); y += 84 * S
d.text((MX, y), "Lansmana özel %20 indirimli.", font=fb, fill=CREAM)
fs = F(FIRA, 26); t = "Tarifler 18 yaşından büyükler içindir. Alkollü içki içtiysen araç kullanma."
d.text((W / 2 - d.textlength(t, font=fs) / 2, H - 70 * S), t, font=fs, fill=(220, 190, 180))
pages.append(img)

rgb = [p.convert("RGB").resize((1080, 1350), Image.LANCZOS) for p in pages]
for i, p in enumerate(rgb): p.save(f"G_0{i + 1}.jpg", quality=90)
rgb[0].save(OUT, save_all=True, append_images=rgb[1:], resolution=150)
print("ok", OUT)
