"""(13 Aralık, Enes: 4-5 gün kolalı paylaşım yok -> Cuba Libre çıkarıldı, 4 kokteyl.) SIRALAMA #39 (TARİF, 13 Aralık 12:30): ROMLU KOKTEYLLER: EN HAFİFTEN EN SERTE. Son: TARIF5_bordo.
Hesap (posted.json rankings kaydında da; paylaşımda ölçü YOK): rom %40, curaçao %30-40; buzlu bardakta hazırlanan +%10 su,
çalkalanan (ve blenderda buzla çekilen) +%27. IBA (iba-world.com, 12 Aralık):
Cuba Libre 50 rom + 120 kola + 10 lime x1.10 -> 20/198 = %10,1 · Piña Colada 50 rom + 30 hindistan cevizi kreması + 50 ananas, blender x1.27 -> 20/165 = %12,1
(blender suyu +%50 olsa bile %10,3 > Cuba Libre) · Dark 'n' Stormy 60 rom + 100 zencefilli gazoz x1.10 -> 24/176 = %13,6
Mai Tai 30+30 rom + 15 curaçao + 15 orgeat + 30 lime + 7,5 şurup x1.27 -> 30/162 = %18,5 (curaçao %30: %17,6)
Daiquiri 60 rom + 20 lime + 2 bar kaşığı şeker x1.27 -> %21-22 (10 ml şurupla %21,0). Daiquiri / Cuba Libre = 2,1.
Mojito (sodası IBA'da ölçüsüz, %9-14 arası oynar) ve Old Cuban (%13,7; Dark 'n' Stormy ile çakışır) belirsiz olduğu için konmadı: 5 kokteyl."""
import os, shutil
import kk_kisa as K; K.setup("tarif")
import kk
from kk_formats import *
from bold import art_coupe
from kk3 import art_maitai
from kk5 import art_hurricane
from kk6 import art_cola_glass
from kk8 import art_dns
OUT = "/home/claude/kk-gorseller/romlular-hafiften-serte/v1/"
os.makedirs(OUT, exist_ok=True)
kk.TOTAL = 5

g = [art_hurricane(), art_dns(), art_maitai(), art_coupe((236, 232, 180))]
names = ["PIÑA COLADA", "DARK 'N' STORMY", "MAI TAI", "DAIQUIRI"]


def why_box(out, top0=770):
    from PIL import ImageFont
    img = Image.open(out).convert("RGBA"); d = ImageDraw.Draw(img)
    k = img.width / 1080; mx = 60 * k; top = top0 * k
    d.line((mx, top - 30 * k, img.width - mx, top - 30 * k), fill=BAR_BG, width=int(4 * k))
    d.rounded_rectangle((mx, top, img.width - mx, top + 440 * k), int(30 * k), fill=(236, 224, 200))
    d.text((mx + 50 * k, top + 40 * k), "NEDEN BU KADAR FARK?", font=ImageFont.truetype(BEBAS, int(92 * k)), fill=ACC)
    fn = ImageFont.truetype(FIRA, int(40 * k))
    txt = ("Uzun bardaktakiler zencefilli gazoz, ananas suyu ya da hindistan cevizi kremasıyla iyice seyrelir. "
           "Daiquiri'de sadece rom, lime ve şeker var: kadeh küçük ama seyreltecek gazoz ya da meyve suyu yok.")
    for j, ln in enumerate(wrap(d, txt, fn, img.width - 2 * mx - 100 * k)[:6]):
        d.text((mx + 50 * k, top + (160 + j * 56) * k), ln, font=fn, fill=INKd)
    img.convert("RGB").save(out, quality=92)


def why_page(out):
    img = paper_bg(24); kk.header(img, PAPER, 4, "NEDEN?"); d = ImageDraw.Draw(img)
    d.rounded_rectangle((MX, 180 * S, W - MX, 640 * S), 30 * S, fill=(236, 224, 200))
    d.text((MX + 50 * S, 220 * S), "NEDEN BU KADAR FARK?", font=F(BEBAS, 92), fill=ACC)
    fn = F(FIRA, 40)
    txt = ("Uzun bardaktakiler zencefilli gazoz, ananas suyu ya da hindistan cevizi kremasıyla iyice seyrelir. "
           "Daiquiri'de sadece rom, lime ve şeker var: kadeh küçük ama seyreltecek gazoz ya da meyve suyu yok.")
    for j, ln in enumerate(wrap(d, txt, fn, W - 2 * MX - 100 * S)[:6]):
        d.text((MX + 50 * S, (340 + j * 56) * S), ln, font=fn, fill=INKd)
    vals = ["%12", "%14", "%18", "%21"]
    for i, (gl, v) in enumerate(zip(g, vals)):
        x = 60 + 960 / 4 * (i + .5)
        cutout(img, gl, x, 1150, 220, 380 + i * 30)
        d = ImageDraw.Draw(img)
        ctext(d, x * S, 1170 * S, v, F(BEBAS, 80), ACC)
    d.line((50 * S, 1160 * S, W - 50 * S, 1160 * S), fill=INKd, width=4 * S)
    save(img, out)


if __name__ == "__main__":
    rank_cover("ROMLU KOKTEYLLER:", "EN HAFİFTEN EN SERTE", "aynı rom, bambaşka sonuç: bardakta ne kadar alkol var?",
               "MASUM MAI TAI, DARK 'N' STORMY'DEN SERT.", g, names, OUT + "01.jpg", series=39, extra_w=60)
    M = 25.0
    rows = [(1, g[0], "PIÑA COLADA", "YAKLAŞIK %12 ALKOL", 12.1 / M, "Rom, hindistan cevizi kreması ve ananas suyu; buzla blenderda çekilir. Listenin en hafifi."),
            (2, g[1], "DARK 'N' STORMY", "YAKLAŞIK %14 ALKOL", 13.6 / M, "Koyu rom ve zencefilli gazoz. Rom en son, üstte bulut gibi durur."),
            (3, g[2], "MAI TAI", "YAKLAŞIK %18 ALKOL", 18.5 / M, "İki çeşit rom, portakal likörü, badem şurubu ve lime. Masum görünür, değildir."),
            (4, g[3], "DAIQUIRI", "YAKLAŞIK %21 ALKOL", 21.0 / M, "Sadece rom, lime ve şeker; buzla çalkalanır. Küçük kadeh, en sert yudum.")]
    rank_page(2, rows[0:2], OUT + "02.jpg")
    rank_page(3, rows[2:4], OUT + "03.jpg")
    why_page(OUT + "04.jpg")
    os.chdir(OUT); K.finish("bordo", "tarif", "RK"); shutil.move("RK_05.jpg", "05.jpg")
    print("ok")
