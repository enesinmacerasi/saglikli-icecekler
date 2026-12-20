import math, random
from PIL import Image, ImageDraw, ImageFilter
from styles import F, BEBAS, wobble, sk_rect, sk_ellipse
from five import grain

FIRA = "/usr/share/fonts/truetype/google-fonts/ofl/firasans/FiraSans-Medium.ttf"
LN = Image.open("/home/claude/carousel/logo_navy.png")
LR = Image.open("/home/claude/carousel/logo_red.png")
CW, CH = 1480, 2100  # 148x210 mm @ 10px/mm
CREAM = (246, 234, 214)
LIME = (150, 196, 70)
CORAL = (242, 160, 130)


def wordmark(img, x, y, h, top, bot):
    w = int(LN.width * h / LN.height)
    img.paste(top, (x, y), LN.resize((w, h), Image.LANCZOS))
    img.paste(bot, (x, y), LR.resize((w, h), Image.LANCZOS))
    return w


def base(bg, seed):
    img = Image.new("RGB", (CW, CH), bg)
    random.seed(seed)
    d = ImageDraw.Draw(img)
    for _ in range(90000):
        d.point((random.randrange(CW), random.randrange(CH)),
                fill=tuple(max(0, min(255, c + random.choice([-8, 7]))) for c in bg))
    return img


def martini(d, cx, top, k, ink, olive):
    w, h = 360 * k, 260 * k
    wobble(d, [(cx - w / 2, top), (cx, top + h), (cx + w / 2, top)], ink, int(7 * k), passes=3, jitter=3)
    wobble(d, sk_ellipse(cx, top, w / 2, 26 * k, 50), ink, int(5 * k), passes=2, jitter=2)
    wobble(d, [(cx, top + h), (cx + 3, top + h + 230 * k)], ink, int(7 * k), passes=3, jitter=2)
    wobble(d, sk_ellipse(cx, top + h + 240 * k, 120 * k, 22 * k, 40), ink, int(6 * k), passes=2, jitter=2)
    # liquid hatching
    for i in range(16):
        yy = top + 40 * k + i * 11 * k
        half = (w / 2) * (1 - (yy - top) / h) - 14 * k
        if half > 8:
            wobble(d, [(cx - half, yy), (cx + half, yy + random.uniform(-4, 4))], ink, max(2, int(2 * k)), passes=1, jitter=2)
    # olive pick
    wobble(d, [(cx + 120 * k, top - 150 * k), (cx - 30 * k, top + 150 * k)], ink, int(5 * k), passes=2, jitter=2)
    d.ellipse((cx + 10 * k, top + 40 * k, cx + 80 * k, top + 100 * k), fill=olive)
    wobble(d, sk_ellipse(cx + 45 * k, top + 70 * k, 36 * k, 31 * k, 30), ink, int(4 * k), passes=2, jitter=2)


def jar(img, d, x0, top, k, ink, acc):
    w, h = 340 * k, 460 * k
    # lid
    wobble(d, sk_rect(x0 + 20 * k, top - 70 * k, x0 + w - 20 * k, top - 10 * k), ink, int(6 * k), closed=True, passes=3, jitter=3)
    for i in range(1, 6):
        xx = x0 + 20 * k + i * (w - 40 * k) / 6
        wobble(d, [(xx, top - 66 * k), (xx, top - 14 * k)], ink, max(2, int(3 * k)), passes=1, jitter=2)
    # body (rounded rect)
    pts = []
    r = 50 * k
    for a0, cxy in ((math.pi, (x0 + r, top + r)), (1.5 * math.pi, (x0 + w - r, top + r)), (0, (x0 + w - r, top + h - r)), (0.5 * math.pi, (x0 + r, top + h - r))):
        for i in range(10):
            a = a0 + i * (math.pi / 2) / 9
            pts.append((cxy[0] + math.cos(a) * r, cxy[1] + math.sin(a) * r))
    wobble(d, pts, ink, int(7 * k), closed=True, passes=3, jitter=3)
    # neck line
    wobble(d, [(x0 + 30 * k, top + 20 * k), (x0 + w - 30 * k, top + 20 * k)], ink, int(4 * k), passes=1, jitter=2)
    # ice cubes
    for (ox, oy, s) in [(40, 140, 120), (170, 110, 110), (90, 270, 115), (200, 250, 105)]:
        wobble(d, sk_rect(x0 + ox * k, top + oy * k, x0 + (ox + s) * k, top + (oy + s) * k, 6), ink, int(4 * k), closed=True, passes=2, jitter=2)
    # lemon wheel
    lx, ly, lr = x0 + 110 * k, top + 400 * k, 55 * k
    col = Image.new("RGBA", img.size, (0, 0, 0, 0))
    cd = ImageDraw.Draw(col)
    for i in range(14):
        a = i * 2 * math.pi / 14
        cd.line((lx, ly, lx + math.cos(a) * lr * .9, ly + math.sin(a) * lr * .9), fill=acc + (210,), width=int(9 * k))
    img.paste(col, (0, 0), col)
    wobble(d, sk_ellipse(lx, ly, lr, lr, 40), ink, int(4 * k), passes=2, jitter=2)
    # liquid level hatching
    for i in range(10):
        yy = top + 330 * k + i * 12 * k
        wobble(d, [(x0 + 20 * k, yy), (x0 + w - 20 * k, yy + random.uniform(-4, 4))], ink, max(2, int(2 * k)), passes=1, jitter=2)


def shot_glass(d, x0, top, k, ink):
    wobble(d, [(x0, top), (x0 + 20 * k, top + 170 * k), (x0 + 120 * k, top + 170 * k), (x0 + 140 * k, top)], ink, int(6 * k), passes=3, jitter=2)
    wobble(d, sk_ellipse(x0 + 70 * k, top, 70 * k, 14 * k, 30), ink, int(4 * k), passes=2, jitter=2)
    wobble(d, [(x0 + 16 * k, top + 140 * k), (x0 + 124 * k, top + 140 * k)], ink, int(5 * k), passes=2, jitter=2)


def spoon(d, x0, top, k, ink):
    wobble(d, [(x0, top), (x0 + 260 * k, top + 330 * k)], ink, int(6 * k), passes=3, jitter=2)
    wobble(d, sk_ellipse(x0 + 285 * k, top + 370 * k, 40 * k, 60 * k, 30), ink, int(5 * k), passes=3, jitter=2)


def cover_klasik(tag="E-KİTAP"):
    random.seed(3)
    bg = (110, 28, 38)
    img = base(bg, 1)
    d = ImageDraw.Draw(img)
    wordmark(img, 110, 110, 150, CREAM, CORAL)
    f = F(BEBAS, 520 / 2)  # F multiplies by S=2
    d.text((90, 290), "100", font=f, fill=CORAL)
    d.text((110, 830), "KLASİK", font=F(BEBAS, 100), fill=CREAM)
    d.text((110, 1020), "KOKTEYL", font=F(BEBAS, 100), fill=CREAM)
    d.line((115, 1245, 560, 1245), fill=CORAL, width=6)
    sub = F(FIRA, 21)
    d.text((115, 1280), "Bar arkasından: ölçüler,", font=sub, fill=(240, 214, 200))
    d.text((115, 1340), "yapılış ve bar sırları.", font=sub, fill=(240, 214, 200))
    martini(d, 1040, 1020, 1.35, CREAM, (150, 170, 70))
    d.text((110, 1930), "KONUŞAN KOKTEYLLER", font=F(BEBAS, 26), fill=CORAL)
    d.text((CW - 110 - d.textlength(tag, font=F(BEBAS, 26)), 1930), tag, font=F(BEBAS, 26), fill=(220, 170, 160))
    return img


def cover_evde(tag="E-KİTAP"):
    from five import sketch_mug
    random.seed(5)
    bg = (22, 23, 26)
    img = base(bg, 2)
    d = ImageDraw.Draw(img)
    wordmark(img, 110, 110, 150, CREAM, LIME)
    d.text((110, 330), "EVDE", font=F(BEBAS, 190), fill=CREAM)
    d.text((110, 680), "KOKTEYL", font=F(BEBAS, 190), fill=LIME)
    sub = F(FIRA, 21)
    for i, t in enumerate(["Shaker yok, jigger yok, sorun yok.", "Kavanozla, kaşıkla, mutfaktaki", "eşyalarla kokteyl + 20 bonus tarif."]):
        d.text((115, 1090 + i * 60), t, font=sub, fill=(205, 194, 176))
    rgba = img.convert("RGBA")
    sketch_mug(rgba, 1000, 1440, 0.68, CREAM, fill=(200, 110, 55, 170), lime=(150, 196, 70, 230), lw=6)
    img = rgba.convert("RGB")
    d = ImageDraw.Draw(img)
    d.text((110, 1930), "KONUŞAN KOKTEYLLER", font=F(BEBAS, 26), fill=LIME)
    d.text((CW - 110 - d.textlength(tag, font=F(BEBAS, 26)), 1930), tag, font=F(BEBAS, 26), fill=(150, 140, 125))
    return img


if __name__ == "__main__":
    a = cover_klasik(); a.save("/home/claude/book/assets/cover_klasik.png"); a.save("/mnt/user-data/outputs/Kapak_100_Klasik_Kokteyl.jpg", quality=95)
    b = cover_evde(); b.save("/home/claude/book/assets/cover_evde.png"); b.save("/mnt/user-data/outputs/Kapak_Evde_Kokteyl.jpg", quality=95)
    s = Image.new("RGB", (CW * 2 + 40, CH), "white"); s.paste(a, (0, 0)); s.paste(b, (CW + 40, 0))
    s.resize((s.width // 3, s.height // 3)).save("/home/claude/carousel/chk_covers.jpg")
    print("ok")
