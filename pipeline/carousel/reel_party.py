"""Reels 35-37 ortak çizimleri (16 Aralık): metal kova (buz + su + gömülü şişeler), buzluk, tuzluk, bira bardağı (köpüklü),
beyaz şarap kadehi (kabarcık, limon dilimi). Şişeler için reel_bar.bubbly(glass=..., label=...) kullanılır."""
import math, random
from PIL import Image, ImageDraw
from reelfx import CREAM, B, _D
from reel_glass import ice, lighter

WATER = (120, 180, 220)


def bucket(t=0.0, scale=1.0, water=1.0, n_ice=9, bottles=(), sink=1.0, salt=0.0):
    """metal kova; bottles: bubbly görselleri listesi (ağzı yukarı), sink 0 -> kova üstünde, 1 -> boyunlarına kadar gömülü"""
    W, H = 640, 900
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    top, bot = 480, 880
    if water > .01:  # kovanın içi (arka duvar + su yüzeyi)
        d.ellipse((60, top - 40, 580, top + 40), fill=(150, 158, 170))
    xs = [200, 320, 440][:len(bottles)] if len(bottles) < 3 else [190, 320, 450]
    for i, b in enumerate(bottles):
        bb = b.resize((int(b.width * .62), int(b.height * .62)), Image.LANCZOS)
        y = (top - bb.height - 40) + (bb.height * .62) * sink + 8 * math.sin(t * 4 + i)
        L.alpha_composite(bb, (int(xs[i] - bb.width / 2), int(y)))
    d = ImageDraw.Draw(L)
    if water > .01:
        lay = Image.new("RGBA", L.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        ld.ellipse((64, top - 34, 576, top + 34), fill=WATER + (int(170 * water),))
        L.alpha_composite(lay); d = ImageDraw.Draw(L)
        for k in range(3):  # dalga halkaları
            r = (t * 60 + k * 50) % 150
            d.arc((320 - 80 - r, top - 14 - r * .2, 320 + 80 + r, top + 14 + r * .2), 0, 360, fill=(220, 240, 255, max(0, 160 - int(r))), width=3)
    rr = random.Random(6)
    for i in range(n_ice):
        ice(d, 100 + i * 52, top - 6 + 10 * math.sin(t * 5 + i), 30, rr.uniform(0, 1.5))
    if salt > .01:
        rs = random.Random(8)
        for _ in range(int(80 * salt)):
            x = rs.uniform(90, 550); y = top + rs.uniform(-28, 28); d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=(255, 255, 255))
    d.polygon([(40, top), (600, top), (550, bot), (90, bot)], fill=(176, 186, 200))
    d.polygon([(70, top + 20), (112, top + 20), (134, bot - 20), (104, bot - 20)], fill=(222, 228, 236))
    d.line([(40, top), (600, top)], fill=(214, 220, 230), width=14)
    for s in (-1, 1):  # kulplar
        d.arc((320 + s * 280 - 50, top + 40, 320 + s * 280 + 50, top + 140), 90 if s > 0 else -90, 270 if s > 0 else 90, fill=(150, 160, 174), width=12)
    rf = random.Random(11)
    for _ in range(30):  # buğu
        x = rf.uniform(110, 530); y = rf.uniform(top + 40, bot - 30); r = rf.uniform(3, 6)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, 150))
    return L.resize((int(W * scale), int(H * scale)), Image.LANCZOS)


def freezer(t=0.0, scale=1.0, bottles=(), door=1.0):
    """buzluk çekmecesi: kar taneleri, içinde yatık şişeler; door 1 kapalı ön kapak yarı saydam"""
    L = Image.new("RGBA", (620, 520), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((10, 10, 610, 510), 34, fill=(196, 222, 236))
    d.rounded_rectangle((40, 60, 580, 480), 20, fill=(150, 196, 220))
    for i, b in enumerate(bottles):
        bb = b.resize((int(b.width * .42), int(b.height * .42)), Image.LANCZOS).rotate(90, expand=True, resample=Image.BICUBIC)
        L.alpha_composite(bb, (int(310 - bb.width / 2), int(150 + i * 110)))
    d = ImageDraw.Draw(L)
    rr = random.Random(int(t * 3))
    for _ in range(26):  # kar taneleri
        x, y = rr.uniform(50, 570), rr.uniform(70, 470); r = rr.uniform(4, 9)
        for a in range(3):
            an = a * math.pi / 3; d.line((x - r * math.cos(an), y - r * math.sin(an), x + r * math.cos(an), y + r * math.sin(an)), fill=(255, 255, 255), width=3)
    d.rounded_rectangle((200, 24, 420, 48), 12, fill=(120, 150, 170))
    return L.resize((int(L.width * scale), int(L.height * scale)), Image.LANCZOS)


def shaker(ang=0.0, scale=1.0):
    """tuzluk, delikli kapak aşağı bakınca ang=180"""
    L = Image.new("RGBA", (220, 360), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((40, 110, 180, 340), 30, fill=(236, 244, 248, 230), outline=CREAM, width=6)
    d.rounded_rectangle((52, 160, 168, 330), 20, fill=(255, 255, 255))
    d.rounded_rectangle((46, 50, 174, 120), 24, fill=(200, 206, 214))
    for x in (85, 110, 135):
        d.ellipse((x - 6, 70, x + 6, 82), fill=(90, 96, 104))
    f = B(56); d.text((110 - _D.textlength("TUZ", font=f) / 2, 210), "TUZ", font=f, fill=(60, 90, 140))
    R = L.rotate(ang, expand=True, resample=Image.BICUBIC)
    return R.resize((max(1, int(R.width * scale)), max(1, int(R.height * scale))), Image.LANCZOS)


BEER = (232, 160, 40)


def pint(level=0.0, foam=0.0, t=0.0, scale=1.2, bubbles=True):
    """uzun bira bardağı; foam 0..1 köpük kalınlığı"""
    L = Image.new("RGBA", (360, 640), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    x0, x1, top, bot = 50, 310, 60, 610
    hw = lambda y: (x1 - x0) / 2 - 30 * (y - top) / (bot - top)
    cx = (x0 + x1) / 2
    d.polygon([(x0, top), (cx - hw(bot), bot), (cx + hw(bot), bot), (x1, top)], fill=(236, 244, 246, 50))
    if level > .01:
        y = bot - 20 - (bot - top - 40) * level; w = 3 * math.sin(t * 7)
        d.polygon([(cx - hw(y) + 8, y + w), (cx + hw(y) - 8, y - w), (cx + hw(bot) - 10, bot - 16), (cx - hw(bot) + 10, bot - 16)], fill=BEER)
        if bubbles:
            rb = random.Random(int(t * 12))
            for _ in range(18):
                bx = cx + rb.uniform(-hw(bot) + 20, hw(bot) - 20); by = rb.uniform(y + 20, bot - 30); r = rb.uniform(3, 6)
                d.ellipse((bx - r, by - r, bx + r, by + r), outline=(255, 220, 150), width=2)
        if foam > .01:
            fh = 90 * foam; yy = y - fh
            d.rounded_rectangle((cx - hw(yy) + 6, yy, cx + hw(yy) - 6, y + 10), 26, fill=(255, 248, 232))
            for k in range(5):
                bx = cx - hw(yy) + 30 + k * (2 * hw(yy) - 60) / 4; d.ellipse((bx - 26, yy - 18 + 4 * math.sin(t * 5 + k), bx + 26, yy + 18), fill=(255, 248, 232))
    d.line([(x0, top), (cx - hw(bot), bot), (cx + hw(bot), bot), (x1, top)], fill=CREAM, width=9)
    d.ellipse((x0, top - 14, x1, top + 14), outline=CREAM, width=6)
    d.line((x0 + 34, top + 40, cx - hw(bot) + 30, bot - 60), fill=(255, 255, 255, 150), width=10)
    return L.resize((int(L.width * scale), int(L.height * scale)), Image.LANCZOS)


WHITE = (238, 222, 140)


def wglass(level=0.0, t=0.0, scale=1.3, bubbles=0.0, lemon=False, col=WHITE):
    """beyaz şarap kadehi; bubbles 0..1 soda kabarcıkları, lemon kenarda limon dilimi"""
    L = Image.new("RGBA", (400, 660), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    cx, top, bot = 200, 70, 380
    d.ellipse((cx - 140, top - 50, cx + 140, bot), fill=(236, 244, 246, 50))
    if level > .01:
        lay = Image.new("RGBA", L.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        ld.ellipse((cx - 140, top - 50, cx + 140, bot), fill=col)
        y = bot - (bot - top + 30) * level; w = 4 * math.sin(t * 6)
        ld.polygon([(0, 0), (400, 0), (400, y - w), (0, y + w)], fill=(0, 0, 0, 0))
        L.alpha_composite(lay); d = ImageDraw.Draw(L)
        d.line((cx - 130, y + w * .7, cx + 130, y - w * .7), fill=lighter(col, 30), width=6)
        if bubbles > .01:
            rb = random.Random(int(t * 14))
            for _ in range(int(26 * bubbles)):
                bx = cx + rb.uniform(-100, 100); by = rb.uniform(y + 14, bot - 30); r = rb.uniform(3, 7)
                d.ellipse((bx - r, by - r, bx + r, by + r), outline=(255, 255, 240), width=2)
    d.ellipse((cx - 140, top - 50, cx + 140, bot), outline=CREAM, width=8)
    d.rectangle((cx - 140, top - 54, cx + 140, top + 10), fill=(0, 0, 0, 0))
    d.line((cx - 118, top + 10, cx + 118, top + 10), fill=CREAM, width=6)
    d.rectangle((cx - 7, bot - 4, cx + 7, 610), fill=CREAM); d.ellipse((cx - 100, 600, cx + 100, 632), fill=CREAM)
    d.arc((cx - 110, top, cx + 110, bot - 20), 140, 190, fill=(255, 255, 255, 150), width=8)
    if lemon:  # lemon=True limon, ya da (kabuk, iç) renk çifti (portakal: ((246, 140, 30), (255, 200, 120)))
        rind, pulp = ((250, 220, 60), (255, 244, 170)) if lemon is True else lemon
        d.pieslice((cx + 60, top - 60, cx + 190, top + 70), 180, 360, fill=rind, outline=rind, width=6)
        d.pieslice((cx + 74, top - 46, cx + 176, top + 56), 180, 360, fill=pulp)
        for a in (200, 240, 280, 320):
            an = math.radians(a); d.line((cx + 125, top + 5, cx + 125 + 46 * math.cos(an), top + 5 + 46 * math.sin(an)), fill=rind, width=4)
    return L.resize((int(L.width * scale), int(L.height * scale)), Image.LANCZOS)


# ---- ELLE HAZIRLIK SAHNELERİ (Enes, 16 Aralık: "tuza bandırma, portakal kesme gibi animasyonlar daha çok izlenir"; 17 Aralık) ----
# cut_scene: kesme tahtasında meyveyi bıçakla ikiye kesme (dilimler ayrılır, damlalar sıçrar)
# squeeze_scene: el yarım meyveyi bir kabın üstünde sıkar (damlalar düşer)
SKIN = (232, 180, 140); SKIN_D = (200, 146, 108)
LEMON = ((246, 214, 40), (255, 240, 150), (255, 248, 196))
PEACH = ((236, 120, 70), (252, 190, 90), (255, 216, 140), (130, 70, 40))  # 4. renk çekirdek -> dilim çizgisi yok
LIME = ((96, 160, 40), (190, 226, 110), (220, 240, 160))


def board(scale=1.0):
    L = Image.new("RGBA", (760, 240), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((10, 30, 750, 230), 40, fill=(150, 98, 54))
    d.rounded_rectangle((10, 10, 750, 200), 40, fill=(196, 140, 84))
    for k in range(7):
        y = 40 + k * 22; d.arc((60 + k * 30, y - 20, 700 - k * 20, y + 30), 190, 350, fill=(176, 122, 70), width=3)
    d.ellipse((660, 60, 710, 110), fill=(150, 98, 54))
    return L.resize((int(L.width * scale), int(L.height * scale)), Image.LANCZOS)


def knife(scale=1.0):
    """yatay bıçak, ağız aşağıda; sağda sap"""
    L = Image.new("RGBA", (620, 140), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.polygon([(10, 60), (380, 30), (380, 100), (60, 96)], fill=(214, 222, 230))
    d.line((40, 92, 380, 98), fill=(255, 255, 255), width=5)
    d.rounded_rectangle((370, 22, 610, 108), 30, fill=(50, 36, 30))
    for x in (430, 490, 550): d.ellipse((x - 9, 56, x + 9, 74), fill=(200, 200, 206))
    return L.resize((int(L.width * scale), int(L.height * scale)), Image.LANCZOS)


def whole(col, r=120):
    rind, pulp = col[:2]
    L = Image.new("RGBA", (2 * r + 60, 2 * r), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    if len(col) > 3:  # çekirdekli meyve (şeftali): uçsuz, oluklu, sap ve yaprak
        d.ellipse((30, 10, 2 * r + 30, 2 * r - 10), fill=rind)
        d.chord((30, 10, 2 * r + 30, 2 * r - 10), 120, 300, fill=pulp)
        d.arc((r - 30, 14, r + 130, 2 * r - 14), 110, 250, fill=(206, 90, 60), width=7)
        d.polygon([(r + 30, 22), (r + 90, 0), (r + 130, 20), (r + 80, 40)], fill=(90, 150, 60))
        d.line((r + 30, 30, r + 34, 6), fill=(110, 70, 40), width=9)
        return L
    d.ellipse((30, 10, 2 * r + 30, 2 * r - 10), fill=rind)
    d.ellipse((4, r - 22, 44, r + 22), fill=rind); d.ellipse((2 * r + 16, r - 22, 2 * r + 56, r + 22), fill=rind)
    d.arc((70, 40, 2 * r - 10, 2 * r - 60), 200, 260, fill=(255, 255, 255, 170), width=12)
    return L


def half(col, r=110, ang=0.0):
    """kesit yüzü bize bakan yarım meyve (daire), dilim çizgili"""
    rind, pulp, light = col[:3]
    L = Image.new("RGBA", (2 * r + 8, 2 * r + 8), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    c = r + 4
    d.ellipse((c - r, c - r, c + r, c + r), fill=rind)
    d.ellipse((c - r + 12, c - r + 12, c + r - 12, c + r - 12), fill=light)
    d.ellipse((c - r + 22, c - r + 22, c + r - 22, c + r - 22), fill=pulp)
    if len(col) > 3:  # çekirdek
        d.ellipse((c - r + 8, c - r + 8, c + r - 8, c + r - 8), fill=pulp)
        d.ellipse((c - r * .62, c - r * .64, c + r * .62, c + r * .64), fill=(246, 150, 76))
        for k in range(16):
            a = k * 2 * math.pi / 16; d.line((c + r * .36 * math.cos(a), c + r * .36 * math.sin(a), c + r * .56 * math.cos(a), c + r * .56 * math.sin(a)), fill=(226, 90, 60), width=4)
        d.ellipse((c - r * .36, c - r * .4, c + r * .36, c + r * .4), fill=(226, 90, 60))
        d.ellipse((c - r * .28, c - r * .34, c + r * .28, c + r * .34), fill=col[3])
        d.arc((c - r * .16, c - r * .26, c + r * .1, c + r * .26), 100, 260, fill=(170, 104, 62), width=5)
        return L
    for k in range(9):
        a = ang + k * 2 * math.pi / 9
        d.line((c, c, c + (r - 22) * math.cos(a), c + (r - 22) * math.sin(a)), fill=light, width=6)
    d.ellipse((c - 10, c - 10, c + 10, c + 10), fill=light)
    return L


def hand(scale=1.0, grip=0.0):
    """yukarıdan sarkan yumruk (bilek üstte); grip 0..1 parmaklar sıkışır"""
    L = Image.new("RGBA", (340, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((110, 0, 240, 170), 50, fill=SKIN_D)                 # bilek
    d.rounded_rectangle((60, 120, 290, 300), 80, fill=SKIN)                  # avuç
    sq = 14 * grip
    for i in range(4):                                                        # parmaklar
        x = 78 + i * 52 + sq * (1.5 - i) * .6
        d.rounded_rectangle((x, 250 - sq, x + 50, 360 - sq), 25, fill=SKIN, outline=SKIN_D, width=4)
    d.rounded_rectangle((20, 170, 90, 300), 34, fill=SKIN, outline=SKIN_D, width=4)  # başparmak
    return L.resize((int(L.width * scale), int(L.height * scale)), Image.LANCZOS)


def _drops(d, cx, cy, lt, col, n=10, spread=260, seed=1, up=True):
    rr = random.Random(seed)
    for i in range(n):
        vx = rr.uniform(-1, 1) * spread; vy = (rr.uniform(-1.2, -.5) if up else rr.uniform(.1, .5)) * spread
        x = cx + vx * lt; y = cy + vy * lt + 900 * lt * lt; r = rr.uniform(6, 12) * max(0, 1 - lt * .8)
        if r > 1: d.ellipse((x - r, y - r * 1.3, x + r, y + r * 1.3), fill=col)


def cut_scene(img, lt, cx, cy, col, paste_c, t_cut=.5):
    """kesme tahtasında meyve; bıçak t_cut'ta iner, meyve iki yarıya ayrılır, damlalar sıçrar"""
    paste_c(img, board(1.1), cx, cy + 110)
    k = min(1, max(0, (lt - t_cut - .15) / .35)); k = 1 - (1 - k) ** 3
    if lt < t_cut + .15:
        paste_c(img, whole(col).rotate(4 * math.sin(lt * 6), expand=True), cx, cy - 30)
    else:
        h = half(col, 105)
        paste_c(img, h.rotate(10 * k, expand=True), cx - 150 * k - 10, cy - 40 - 30 * k)
        paste_c(img, h.rotate(-10 * k, expand=True), cx + 150 * k + 10, cy - 40 - 30 * k)
        d = ImageDraw.Draw(img)
        _drops(d, cx, cy - 60, min(.9, lt - t_cut - .15), col[1] + (255,), n=14, spread=380, seed=3)
    # bıçak: yukarıdan iner, keser, kalkar ve sağa çıkar
    if lt < t_cut: ky = -260 + 200 * (lt / t_cut)
    elif lt < t_cut + .15: ky = -60 + 140 * ((lt - t_cut) / .15)
    else: ky = 80 - 400 * min(1, (lt - t_cut - .15) / .5)
    kx = 0 if lt < t_cut + .3 else 600 * min(1, (lt - t_cut - .3) / .4)
    kn = knife(1.0).rotate(90, expand=True)
    if kx < 590: paste_c(img, kn, cx + 20 + kx, cy - 200 + ky)


def squeeze_scene(img, lt, cx, cy, col, paste_c, target_y=None, dur=1.6):
    """el yarım meyveyi (kesit aşağıda) sıkar; damlalar aşağı (target_y) düşer"""
    g = .5 + .5 * math.sin(lt * 10) if lt > .3 else 0
    y = cy + 10 * g
    h = half(col, 80).resize((170, 100))
    paste_c(img, h.rotate(180, expand=True), cx + 4 * g, y + 140, shadow=False)
    paste_c(img, hand(1.0, g).rotate(4 * g, expand=True), cx, y)
    if lt > .35:
        d = ImageDraw.Draw(img); ty = target_y or cy + 600
        rr = random.Random(int(lt * 8))
        for i in range(7):
            p = ((lt * 2.2 + i / 7) % 1)
            x = cx - 50 + rr.uniform(0, 100); yy = y + 190 + (ty - y - 190) * p
            d.ellipse((x - 9, yy - 13, x + 9, yy + 13), fill=col[1] + (240,))
