"""Yılbaşı kampanyası story'si (1080x1920): YENİ E-KİTAP ÇIKTI – Kalabalığa Kokteyl, 49,90 TL, LİNK BURADA alanı."""
import math, random, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from kk import BEBAS, FIRA, wordmark
from reel_cta import TAG, BOOK
W, H = 1080, 1920
PINE = (16, 66, 50); PINE_D = (10, 46, 36); GOLD = (246, 196, 84); RED = (204, 36, 48); CREAM = (246, 234, 214)
B = lambda s: ImageFont.truetype(BEBAS, s); FI = lambda s: ImageFont.truetype(FIRA, s)
img = Image.new("RGBA", (W, H), PINE + (255,))
v = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(v).ellipse((-400, 1100, W + 400, 2600), fill=PINE_D + (255,)); img.alpha_composite(v.filter(ImageFilter.GaussianBlur(140)))
d = ImageDraw.Draw(img, "RGBA"); rs = random.Random(8)
for _ in range(220):
    x, y, r = rs.uniform(0, W), rs.uniform(0, H), rs.uniform(2, 6); d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, rs.randint(50, 150)))
# string lights
pts = [(x, 40 + 16 * math.sin(x / W * math.pi * 3)) for x in range(-20, W + 21, 10)]
d.line(pts, fill=(30, 30, 26), width=5, joint="curve")
cols = [RED, GOLD, (90, 200, 120), (120, 170, 255), GOLD]
for i, x in enumerate(range(30, W, 95)):
    y = 40 + 16 * math.sin(x / W * math.pi * 3); c = cols[i % 5]
    d.ellipse((x - 34, y - 16, x + 34, y + 60), fill=c + (60,)); d.rectangle((x - 7, y, x + 7, y + 14), fill=(60, 60, 54))
    d.ellipse((x - 14, y + 12, x + 14, y + 50), fill=c); d.ellipse((x - 6, y + 18, x, y + 32), fill=(255, 255, 240))
wordmark(img, 80, 150, 110, CREAM, GOLD)
d = ImageDraw.Draw(img)
def ct(y, t, f, c):
    while d.textlength(t, font=f) > 960: f = B(f.size - 4)
    d.text((W / 2 - d.textlength(t, font=f) / 2, y), t, font=f, fill=c)
ct(300, "YENİ E-KİTAP", B(150), CREAM)
ct(450, "ÇIKTI!", B(190), GOLD)
bk = BOOK.resize((int(BOOK.width * .95), int(BOOK.height * .95)))
sh = Image.new("RGBA", bk.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 180), (0, 0), bk); sh = sh.filter(ImageFilter.GaussianBlur(24))
bx, by = 120, 680
img.alpha_composite(sh, (bx + 22, by + 30)); img.alpha_composite(bk, (bx, by))
img.alpha_composite(TAG, (W - TAG.width - 30, 1020))
d = ImageDraw.Draw(img)
ct(1420, "50 TARİF · HEPSİ 10 KİŞİLİK · YILBAŞINA ÖZEL", B(52), CREAM)
# LİNK BURADA area (dashed) for the link sticker
x0, y0, x1, y1 = 240, 1530, 840, 1680
for i in range(x0, x1, 34): d.line((i, y0, min(i + 18, x1), y0), fill=GOLD, width=6); d.line((i, y1, min(i + 18, x1), y1), fill=GOLD, width=6)
for j in range(y0, y1, 34): d.line((x0, j, x0, min(j + 18, y1)), fill=GOLD, width=6); d.line((x1, j, x1, min(j + 18, y1)), fill=GOLD, width=6)
ct(1572, "LİNK BURADA", B(80), GOLD)
d.polygon([(W / 2 - 28, 1495), (W / 2 + 28, 1495), (W / 2, 1522)], fill=GOLD)
img.convert("RGB").save(sys.argv[1] if len(sys.argv) > 1 else "story_yb.jpg", quality=93)
print("ok")
