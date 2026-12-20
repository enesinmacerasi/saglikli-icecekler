"""SIRALAMA #44 (TARİF, 18 Aralık 12:30): KREMALI KOKTEYLLER: EN HAFİFTEN EN SERTE. Son: TARIF5_komur.
Hesap (posted.json rankings; paylaşımda ölçü YOK): Irish Coffee IBA 50 viski + 120 kahve + 50 krema -> 20/220 = %9,1 (#36) ·
Piña Colada IBA 50 rom + 30 hindistan cevizi kreması + 50 ananas, blender x1.27 -> %12,1 (#39) · Buzlu Baileys: Baileys Original %17,
buzlu bardak +%10 -> %15,5 · White Russian IBA 50 votka + 20 kahve likörü + ~30 krema x1.20 -> %20,0 (#33). Kanca 20,0/9,1 = 2,2.
Grasshopper (krem likör ABV'si %20-25 oynar, Piña Colada ile çakışır) ve Brandy Alexander (IBA/Difford's arası %16-21, Baileys ve
White Russian ile çakışır) belirsiz olduğu için konmadı: 4 kokteyl, 4. sayfada 'neden bu kadar fark' kutusu (rk_rom düzeni)."""
import os, shutil
import kk_kisa as K; K.setup("tarif")
import kk
from kk_formats import *
from bold import art_rocks
from kk5 import art_hurricane
from kk8 import art_irish
from rk_votka import art_white_russian
OUT = "/home/claude/kk-gorseller/kremalilar-hafiften-serte/v1/"
os.makedirs(OUT, exist_ok=True)
kk.TOTAL = 5

g = [art_irish(), art_hurricane(), art_rocks((222, 196, 156)), art_white_russian()]
names = ["IRISH COFFEE", "PIÑA COLADA", "BUZLU BAILEYS", "WHITE RUSSIAN"]


def why_box(out, top0=770):
    from PIL import ImageFont
    img = Image.open(out).convert("RGBA"); d = ImageDraw.Draw(img)
    k = img.width / 1080; mx = 60 * k; top = top0 * k
    d.line((mx, top - 30 * k, img.width - mx, top - 30 * k), fill=BAR_BG, width=int(4 * k))
    d.rounded_rectangle((mx, top, img.width - mx, top + 440 * k), int(30 * k), fill=(236, 224, 200))
    d.text((mx + 50 * k, top + 40 * k), "NEDEN BU KADAR FARK?", font=ImageFont.truetype(BEBAS, int(92 * k)), fill=ACC)
    fn = ImageFont.truetype(FIRA, int(40 * k))
    txt = ("Irish Coffee'de viski bol sıcak kahveyle, Piña Colada'da rom ananas suyuyla seyrelir. Baileys zaten hafif bir krema likörü. "
           "White Russian'da ise votka var; kahve likörü ve krema tadı yumuşatır, alkolü değil.")
    for j, ln in enumerate(wrap(d, txt, fn, img.width - 2 * mx - 100 * k)[:6]):
        d.text((mx + 50 * k, top + (160 + j * 56) * k), ln, font=fn, fill=INKd)
    img.convert("RGB").save(out, quality=92)


def why_page(out):
    img = paper_bg(24); kk.header(img, PAPER, 4, "NEDEN?"); d = ImageDraw.Draw(img)
    d.rounded_rectangle((MX, 180 * S, W - MX, 640 * S), 30 * S, fill=(236, 224, 200))
    d.text((MX + 50 * S, 220 * S), "NEDEN BU KADAR FARK?", font=F(BEBAS, 92), fill=ACC)
    fn = F(FIRA, 40)
    txt = ("Irish Coffee'de viski bol sıcak kahveyle, Piña Colada'da rom ananas suyuyla seyrelir. Baileys zaten hafif bir krema likörü. "
           "White Russian'da ise votka var; kahve likörü ve krema tadı yumuşatır, alkolü değil.")
    for j, ln in enumerate(wrap(d, txt, fn, W - 2 * MX - 100 * S)[:6]):
        d.text((MX + 50 * S, (340 + j * 56) * S), ln, font=fn, fill=INKd)
    vals = ["%9", "%12", "%15", "%20"]
    for i, (gl, v) in enumerate(zip(g, vals)):
        x = 60 + 960 / 4 * (i + .5)
        cutout(img, gl, x, 1150, 220, 380 + i * 30)
        d = ImageDraw.Draw(img)
        ctext(d, x * S, 1170 * S, v, F(BEBAS, 80), ACC)
    d.line((50 * S, 1160 * S, W - 50 * S, 1160 * S), fill=INKd, width=4 * S)
    save(img, out)


if __name__ == "__main__":
    rank_cover("KREMALI KOKTEYLLER:", "EN HAFİFTEN EN SERTE", "hepsi yumuşacık: bardakta ne kadar alkol var?",
               "MASUM WHITE RUSSIAN, IRISH COFFEE'NİN 2 KATINDAN SERT.", g, names, OUT + "01.jpg", series=44, extra_w=60)
    M = 25.0
    rows = [(1, g[0], "IRISH COFFEE", "YAKLAŞIK %9 ALKOL", 9.1 / M, "Sıcak kahve, esmer şeker, İrlanda viskisi; üstte krema. Viski kahveyle seyrelir."),
            (2, g[1], "PIÑA COLADA", "YAKLAŞIK %12 ALKOL", 12.1 / M, "Rom, hindistan cevizi kreması ve ananas suyu; buzla blenderda çekilir. Tatil tadında, hafif."),
            (3, g[2], "BUZLU BAILEYS", "YAKLAŞIK %15 ALKOL", 15.5 / M, "Krema likörü, buzlu bardakta sek. Kendisi zaten hafif bir likör, buz biraz daha yumuşatır."),
            (4, g[3], "WHITE RUSSIAN", "YAKLAŞIK %20 ALKOL", 20.0 / M, "Votka ve kahve likörü, üstüne krema; buzlu bardakta. Krema tadı yumuşatır, alkolü değil.")]
    rank_page(2, rows[0:2], OUT + "02.jpg")
    rank_page(3, rows[2:4], OUT + "03.jpg")
    why_page(OUT + "04.jpg")
    os.chdir(OUT); K.finish("komur", "tarif", "RK"); shutil.move("RK_05.jpg", "05.jpg")
    print("ok")
