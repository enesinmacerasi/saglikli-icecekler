"""Story image 1080x1920 from a carousel cover: python3 story.py <cover.jpg> <palette> <out.jpg>"""
import sys, math
from kk import *
from PIL import ImageFilter

SW, SH = 1080 * S, 1920 * S


def story(cover_path, pal, out):
    P = PALETTES[pal]
    img = Image.new("RGB", (SW, SH), P["bg"])
    grain(img, [gr(P["bg"], -7), gr(P["bg"], 7)], seed=91)
    img = img.convert("RGBA")
    d = ImageDraw.Draw(img)
    # header
    wordmark(img, 70 * S, 90 * S, 150 * S, *P["logo"])
    f = F(BEBAS, 64)
    t = "YENİ HİKÂYE" if cover_path not in ("-", "frame") else "YENİ GÖNDERİ"
    d.text((SW - 70 * S - d.textlength(t, font=f), 110 * S), t, font=f, fill=P["num"])
    if cover_path in ("-", "frame"):
        # empty frame: Enes adds the feed post itself as a sticker ("Gönderiyi story'ne ekle")
        d = ImageDraw.Draw(img)
        fx0, fy0, fx1, fy1 = 120 * S, 250 * S, SW - 120 * S, 250 * S + int((SW - 240 * S) * 1.25)
        d.rounded_rectangle((fx0 + 16 * S, fy0 + 22 * S, fx1 + 16 * S, fy1 + 22 * S), 30 * S, fill=P["shadow"])
        d.rounded_rectangle((fx0, fy0, fx1, fy1), 30 * S, fill=gr(P["bg"], 14))
        # dashed outline
        dash, gap = 34 * S, 20 * S
        def dashed(x0, y0, x1, y1):
            L = math.hypot(x1 - x0, y1 - y0); n = int(L // (dash + gap))
            for i in range(n + 1):
                t0 = i * (dash + gap) / L; t1 = min(1, t0 + dash / L)
                d.line((x0 + (x1 - x0) * t0, y0 + (y1 - y0) * t0, x0 + (x1 - x0) * t1, y0 + (y1 - y0) * t1), fill=P["text"], width=5 * S)
        r = 30 * S
        dashed(fx0 + r, fy0, fx1 - r, fy0); dashed(fx0 + r, fy1, fx1 - r, fy1)
        dashed(fx0, fy0 + r, fx0, fy1 - r); dashed(fx1, fy0 + r, fx1, fy1 - r)
        # accent corner brackets
        k = 90 * S
        for (cx, cy, sx, sy) in [(fx0, fy0, 1, 1), (fx1, fy0, -1, 1), (fx0, fy1, 1, -1), (fx1, fy1, -1, -1)]:
            d.line((cx, cy, cx + sx * k, cy), fill=P["emph_text"], width=12 * S)
            d.line((cx, cy, cx, cy + sy * k), fill=P["emph_text"], width=12 * S)
        fh = F(BEBAS, 54); t = "GÖNDERİYİ BURAYA YERLEŞTİR"
        d.text(((SW - d.textlength(t, font=fh)) / 2, (fy0 + fy1) / 2 - 30 * S), t, font=fh, fill=gr(P["bg"], 45))
    else:
        cv = Image.open(cover_path).convert("RGBA")
        cw = 840 * S; cv = cv.resize((cw, int(cv.height * cw / cv.width)), Image.LANCZOS)
        pad = 40 * S
        card = Image.new("RGBA", (cv.width + 2 * pad, cv.height + 2 * pad), (0, 0, 0, 0))
        card.paste(cv, (pad, pad))
        card = card.rotate(-3, expand=True, resample=Image.BICUBIC)
        sh = Image.new("RGBA", card.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 150), (0, 0), card)
        sh = sh.filter(ImageFilter.GaussianBlur(26 * S))
        x = (SW - card.width) // 2; y = 230 * S
        img.alpha_composite(sh, (x + 18 * S, y + 30 * S)); img.alpha_composite(card, (x, y))
    d = ImageDraw.Draw(img)
    # offer band
    by = 1350 * S
    d.rounded_rectangle((70 * S, by, SW - 70 * S, by + 210 * S), 36 * S, fill=P["emph_text"])
    f1 = F(BEBAS, 76); f2 = F(BEBAS, 46)
    t1 = "E-KİTAPLAR %20 İNDİRİMDE"
    d.text(((SW - d.textlength(t1, font=f1)) / 2, by + 28 * S), t1, font=f1, fill=(34, 24, 20))
    a = "LANSMANA ÖZEL"
    d.text(((SW - d.textlength(a, font=f2)) / 2, by + 120 * S), a, font=f2, fill=(34, 24, 20))
    # link sticker spot
    ly = 1600 * S
    d.rounded_rectangle((270 * S, ly, SW - 270 * S, ly + 120 * S), 60 * S, outline=P["text"], width=4 * S)
    f3 = F(BEBAS, 48); t = "LİNKE DOKUN ↓"
    t = "LİNK BURADA"
    d.text(((SW - d.textlength(t, font=f3)) / 2, ly + 34 * S), t, font=f3, fill=P["text"])
    img.convert("RGB").resize((1080, 1920), Image.LANCZOS).save(out, quality=92)


if __name__ == "__main__":
    story(sys.argv[1], sys.argv[2], sys.argv[3])
    print("ok")
