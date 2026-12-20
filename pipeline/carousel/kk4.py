"""New flat illustrations (2026-11-30): Aperol Spritz, Manhattan, Tom Collins."""
from kk3 import *
from mj_art import draw_leaf

ORANGE = (240, 120, 30); ORANGE_L = (255, 186, 90); ORANGE_D = (200, 80, 20)
LEMON = (250, 214, 70); LEMON_L = (255, 238, 150); LEMON_D = (214, 160, 30)
CHERRY = (190, 20, 40); CHERRY_H = (250, 120, 120)


def rot_pts(pts, cx, cy, a):
    ca, sa = math.cos(a), math.sin(a)
    return [(cx + (x - cx) * ca - (y - cy) * sa, cy + (x - cx) * sa + (y - cy) * ca) for x, y in pts]


def cherry(d, x, y, r, stem=True, s=S):
    if stem:
        d.line([(x, y - r * .6), (x + r * .5, y - r * 2.0), (x + r * 1.1, y - r * 2.6)], fill=(90, 60, 30), width=max(3, int(r * .16)), joint="curve")
    d.ellipse((x - r, y - r, x + r, y + r), fill=CHERRY)
    d.ellipse((x - r * .55, y - r * .6, x - r * .1, y - r * .2), fill=CHERRY_H)


def art_wineglass(liquid=(244, 110, 30), k=1.0, orange=True, ice=True):
    """balloon wine glass, full of orange spritz, ice, bubbles, orange slice"""
    s = S * k; L = Image.new("RGBA", (int(720 * s), int(1000 * s)), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    cx, top = 360 * s, 120 * s
    bowl = (cx - 290 * s, top - 40 * s, cx + 290 * s, top + 560 * s)
    # liquid fills the bowl from y=top+60
    mask = Image.new("L", L.size, 0); md = ImageDraw.Draw(mask)
    md.ellipse(bowl, fill=255); md.rectangle((0, 0, L.width, top + 70 * s), fill=0)
    liq = Image.new("RGBA", L.size, liquid + (255,))
    L.paste(liq, (0, 0), mask)
    d = ImageDraw.Draw(L)
    d.ellipse((cx - 262 * s, top + 40 * s, cx + 262 * s, top + 100 * s), fill=tuple(min(255, c + 40) for c in liquid))
    rr = random.Random(12)
    if ice:
        for (x, y, a) in [(-120, 190, .3), (60, 170, -.4), (150, 290, .5), (-40, 330, -.2), (-170, 330, .7)]:
            r = 62 * s
            pts = [(cx + x * s + r * math.cos(a + i * math.pi / 2), top + y * s + r * math.sin(a + i * math.pi / 2)) for i in range(4)]
            d.polygon(pts, fill=(255, 196, 140)); d.line(pts + [pts[0]], fill=(255, 226, 190), width=int(5 * s))
    if orange:
        w = art_wheel(ORANGE_D, ORANGE, ORANGE_L, pith=(255, 236, 200), r=int(150 * k), seg=9, seed=4)
        w = w.rotate(-12, expand=True)
        L.alpha_composite(w, (int(cx + 10 * s), int(top + 150 * s)))
        d = ImageDraw.Draw(L)
    for _ in range(70):
        x = rr.uniform(cx - 220 * s, cx + 220 * s); y = rr.uniform(top + 120 * s, top + 500 * s); r = rr.uniform(3, 8) * s
        if (x - cx) ** 2 / (270 * s) ** 2 + (y - top - 260 * s) ** 2 / (290 * s) ** 2 < 1:
            d.ellipse((x - r, y - r, x + r, y + r), outline=(255, 236, 200), width=int(2 * s))
    d.ellipse(bowl, outline=CREAM, width=int(11 * s))
    # cut the top of the outline to make an open rim
    d.rectangle((cx - 300 * s, top - 50 * s, cx + 300 * s, top + 20 * s), fill=(0, 0, 0, 0))
    d.ellipse((cx - 236 * s, top - 6 * s, cx + 236 * s, top + 46 * s), outline=CREAM, width=int(8 * s))
    d.line((cx, top + 555 * s, cx, top + 790 * s), fill=CREAM, width=int(16 * s))
    d.ellipse((cx - 170 * s, top + 770 * s, cx + 170 * s, top + 820 * s), fill=CREAM)
    d.arc((cx - 250 * s, top + 40 * s, cx + 150 * s, top + 520 * s), 150, 200, fill=(255, 250, 240), width=int(14 * s))
    return L


def art_bubbly(label="PROSECCO", h=700, glass=(60, 110, 70), foil=(240, 140, 50)):
    s = S; L = Image.new("RGBA", (int(320 * s), int((h + 40) * s)), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    cx = 160 * s; top = 20 * s; H_ = h * s
    d.rectangle((cx - 42 * s, top + 40 * s, cx + 42 * s, top + H_ * .4), fill=glass)
    d.polygon([(cx - 42 * s, top + H_ * .35), (cx - 130 * s, top + H_ * .52), (cx + 130 * s, top + H_ * .52), (cx + 42 * s, top + H_ * .35)], fill=glass)
    d.rounded_rectangle((cx - 130 * s, top + H_ * .5, cx + 130 * s, top + H_), 30 * s, fill=glass)
    d.polygon([(cx - 48 * s, top), (cx + 48 * s, top), (cx + 52 * s, top + H_ * .3), (cx - 52 * s, top + H_ * .3)], fill=foil)
    d.rounded_rectangle((cx - 115 * s, top + H_ * .62, cx + 115 * s, top + H_ * .82), 14 * s, fill=CREAM)
    f = F(BEBAS, 60)
    while d.textlength(label, font=f) > 175 * s: f = F(BEBAS, f.size // S - 4)
    tw = d.textlength(label, font=f)
    d.text((cx - tw / 2, top + H_ * .66), label, font=f, fill=INK)
    d.line((cx - 90 * s, top + H_ * .55, cx - 90 * s, top + H_ * .95), fill=(140, 190, 150), width=int(14 * s))
    return L


def art_siphon(jet=True):
    """soda siphon spraying a jet"""
    L = Image.new("RGBA", (900 * S, 820 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    bx0, bx1, by0, by1 = 140 * S, 400 * S, 260 * S, 800 * S
    d.rounded_rectangle((bx0, by0, bx1, by1), 60 * S, fill=(90, 150, 200))
    for i in range(6):
        y = by0 + (60 + i * 80) * S
        d.line((bx0 + 20 * S, y, bx1 - 20 * S, y), fill=(120, 180, 226), width=8 * S)
    d.rounded_rectangle((bx0 + 30 * S, by0 + 130 * S, bx0 + 60 * S, by1 - 60 * S), 14 * S, fill=(200, 230, 250))
    # metal head
    d.rounded_rectangle((170 * S, 130 * S, 370 * S, 280 * S), 30 * S, fill=(196, 200, 206))
    d.polygon([(360 * S, 170 * S), (560 * S, 150 * S), (570 * S, 190 * S), (360 * S, 220 * S)], fill=(170, 176, 182))  # spout
    d.polygon([(220 * S, 130 * S), (420 * S, 40 * S), (440 * S, 80 * S), (250 * S, 150 * S)], fill=(150, 156, 162))  # lever
    d.ellipse((240 * S, 160 * S, 300 * S, 220 * S), fill=(230, 232, 236))
    if jet:
        for j, (w, c) in enumerate([(26, (220, 240, 255)), (10, (255, 255, 255))]):
            d.line([(570 * S, 172 * S), (680 * S, 190 * S), (780 * S, 240 * S), (860 * S, 330 * S)], fill=c, width=w * S, joint="curve")
        rr = random.Random(3)
        for _ in range(16):
            x = rr.uniform(620, 880); y = rr.uniform(150, 380); r = rr.uniform(6, 13)
            d.ellipse(((x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S), fill=(220, 240, 255))
    return L


def art_soldier_cap():
    """19th-century Austrian-style shako cap + wine glass"""
    L = Image.new("RGBA", (900 * S, 760 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.polygon([(130 * S, 160 * S), (470 * S, 130 * S), (500 * S, 560 * S), (110 * S, 590 * S)], fill=(236, 230, 214))  # shako body (white)
    d.polygon([(110 * S, 520 * S), (500 * S, 490 * S), (500 * S, 560 * S), (110 * S, 590 * S)], fill=(40, 40, 46))  # band
    d.polygon([(130 * S, 160 * S), (470 * S, 130 * S), (474 * S, 190 * S), (128 * S, 220 * S)], fill=(40, 40, 46))  # top band
    d.chord((60 * S, 520 * S, 360 * S, 700 * S), 0, 180, fill=(30, 30, 34))  # visor
    d.ellipse((240 * S, 280 * S, 360 * S, 400 * S), fill=(230, 180, 60))  # badge
    d.ellipse((270 * S, 310 * S, 330 * S, 370 * S), fill=(200, 140, 40))
    d.rounded_rectangle((275 * S, 70 * S, 325 * S, 150 * S), 20 * S, fill=(214, 60, 50))  # pompom
    # wine glass of red wine with water splash
    cx, top = 700 * S, 300 * S
    d.chord((cx - 140 * S, top - 120 * S, cx + 140 * S, top + 200 * S), 0, 180, fill=(170, 40, 60))
    d.arc((cx - 140 * S, top - 120 * S, cx + 140 * S, top + 200 * S), 0, 180, fill=CREAM, width=9 * S)
    d.line((cx - 140 * S, top + 40 * S, cx - 150 * S, top - 80 * S), fill=CREAM, width=9 * S)
    d.line((cx + 140 * S, top + 40 * S, cx + 150 * S, top - 80 * S), fill=CREAM, width=9 * S)
    d.ellipse((cx - 140 * S, top + 20 * S, cx + 140 * S, top + 60 * S), fill=(200, 70, 90))
    d.line((cx, top + 200 * S, cx, top + 380 * S), fill=CREAM, width=14 * S)
    d.ellipse((cx - 110 * S, top + 365 * S, cx + 110 * S, top + 400 * S), fill=CREAM)
    for (x, y, r) in [(cx - 20 * S, top - 40 * S, 14), (cx + 30 * S, top - 90 * S, 11), (cx - 50 * S, top - 120 * S, 9), (cx + 10 * S, top - 160 * S, 8)]:
        d.ellipse((x - r * S, y - r * S, x + r * S, y + r * S), fill=(200, 230, 255))
    return L


def art_coupe_cherry(liquid=(170, 60, 30), k=1.0):
    L = art_coupe(liquid, k=k)
    d = ImageDraw.Draw(L); s = S * k
    cx, top = L.width / 2, 120 * s
    d.line((cx + 60 * s, top - 150 * s, cx - 40 * s, top + 120 * s), fill=(200, 170, 110), width=int(9 * s))  # pick
    cherry(d, cx + 20 * s, top - 20 * s, 54 * s, stem=False)
    return L


def art_calendar(day="30", month="KASIM", year="1874", note="İNGİLTERE"):
    L = Image.new("RGBA", (720 * S, 800 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((60 * S, 80 * S, 660 * S, 760 * S), 40 * S, fill=CREAM)
    d.rounded_rectangle((60 * S, 80 * S, 660 * S, 260 * S), 40 * S, fill=(196, 60, 50))
    d.rectangle((60 * S, 200 * S, 660 * S, 260 * S), fill=(196, 60, 50))
    for x in (200, 520):
        d.rounded_rectangle(((x - 20) * S, 40 * S, (x + 20) * S, 130 * S), 14 * S, fill=(90, 80, 74))
    f = F(BEBAS, 110); t = f"{month} {year}"; tw = d.textlength(t, font=f)
    d.text((360 * S - tw / 2, 125 * S), t, font=f, fill=CREAM)
    f2 = F(BEBAS, 330); tw = d.textlength(day, font=f2)
    d.text((360 * S - tw / 2, 270 * S), day, font=f2, fill=INK)
    f3 = F(BEBAS, 64); tw = d.textlength(note, font=f3)
    d.rounded_rectangle((360 * S - tw / 2 - 24 * S, 620 * S, 360 * S + tw / 2 + 24 * S, 710 * S), 20 * S, fill=(40, 70, 110))
    d.text((360 * S - tw / 2, 630 * S), note, font=f3, fill=CREAM)
    return L


def art_invite(l1="MANHATTAN CLUB", l2="NEW YORK", year="1874"):
    """banquet invitation card with a coupe"""
    L = Image.new("RGBA", (860 * S, 760 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    card = [(80 * S, 120 * S), (780 * S, 80 * S), (800 * S, 640 * S), (100 * S, 680 * S)]
    d.polygon(card, fill=(242, 232, 210))
    inner = [(120 * S, 160 * S), (740 * S, 124 * S), (758 * S, 600 * S), (138 * S, 636 * S)]
    d.line(inner + [inner[0]], fill=(200, 150, 60), width=8 * S)
    tl = Image.new("RGBA", L.size, (0, 0, 0, 0)); td = ImageDraw.Draw(tl)
    f0 = F(BEBAS, 70); t0 = "DAVET"; tw = td.textlength(t0, font=f0)
    td.text((440 * S - tw / 2, 190 * S), t0, font=f0, fill=(170, 50, 50))
    f = F(BEBAS, 96); tw = td.textlength(l1, font=f)
    td.text((440 * S - tw / 2, 270 * S), l1, font=f, fill=INK)
    f2 = F(BEBAS, 70); t2 = f"{l2} · {year}"; tw = td.textlength(t2, font=f2)
    td.text((440 * S - tw / 2, 390 * S), t2, font=f2, fill=(110, 28, 38))
    tl = tl.rotate(3, center=(440 * S, 360 * S), resample=Image.BICUBIC)
    L.alpha_composite(tl)
    g = art_coupe_cherry(k=.42)
    L.alpha_composite(g, (int(560 * S), int(420 * S)))
    return L


def art_paper(mast="THE DAILY", year="1874", head="TOM COLLINS?"):
    L = Image.new("RGBA", (760 * S, 820 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rectangle((40 * S, 40 * S, 720 * S, 780 * S), fill=(242, 234, 214))
    d.rectangle((40 * S, 40 * S, 720 * S, 780 * S), outline=INK, width=6 * S)
    f = F(BEBAS, 92); tw = d.textlength(mast, font=f)
    d.text((380 * S - tw / 2, 70 * S), mast, font=f, fill=INK)
    d.line((80 * S, 190 * S, 680 * S, 190 * S), fill=INK, width=6 * S)
    f2 = F(BEBAS, 150); tw = d.textlength(year, font=f2)
    d.text((380 * S - tw / 2, 205 * S), year, font=f2, fill=(170, 50, 50))
    f3 = F(BEBAS, 70)
    while d.textlength(head, font=f3) > 560 * S: f3 = F(BEBAS, f3.size // S - 4)
    tw = d.textlength(head, font=f3)
    d.rectangle((380 * S - tw / 2 - 20 * S, 395 * S, 380 * S + tw / 2 + 20 * S, 480 * S), fill=(255, 200, 90))
    d.text((380 * S - tw / 2, 400 * S), head, font=f3, fill=INK)
    for i in range(7):
        y = (520 + i * 34) * S
        d.line((80 * S, y, (680 if i % 3 else 520) * S, y), fill=(120, 110, 100), width=10 * S)
    return L


def art_wanted(name="TOM COLLINS"):
    """'wanted' poster with an empty silhouette and a big question mark"""
    L = Image.new("RGBA", (700 * S, 860 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.polygon([(60 * S, 60 * S), (640 * S, 40 * S), (660 * S, 820 * S), (40 * S, 800 * S)], fill=(236, 214, 170))
    f = F(BEBAS, 120); t = "ARANIYOR"; tw = d.textlength(t, font=f)
    d.text((350 * S - tw / 2, 80 * S), t, font=f, fill=(150, 40, 30))
    d.rectangle((130 * S, 230 * S, 570 * S, 600 * S), fill=(210, 186, 140))
    d.ellipse((270 * S, 270 * S, 430 * S, 430 * S), fill=(70, 60, 56))
    d.chord((190 * S, 420 * S, 510 * S, 700 * S), 180, 360, fill=(70, 60, 56))
    d.rectangle((130 * S, 600 * S, 570 * S, 620 * S), fill=(236, 214, 170))
    fq = F(BEBAS, 220); tw = d.textlength("?", font=fq)
    d.text((350 * S - tw / 2, 270 * S), "?", font=fq, fill=(250, 214, 70))
    f2 = F(BEBAS, 92); tw = d.textlength(name, font=f2)
    d.text((350 * S - tw / 2, 650 * S), name, font=f2, fill=INK)
    # pins
    for (x, y) in [(90, 80), (610, 64), (620, 790), (70, 770)]:
        d.ellipse(((x - 16) * S, (y - 16) * S, (x + 16) * S, (y + 16) * S), fill=(196, 60, 50))
    return L


def art_collins(k=1.0, lemon=True):
    """tall collins glass, pale lemon fizz, ice, bubbles, lemon wheel + cherry"""
    s = S * k; L_ = Image.new("RGBA", (int(600 * s), int(940 * s)), (0, 0, 0, 0)); d = ImageDraw.Draw(L_)
    x0, x1, top, bot = 100 * s, 460 * s, 180 * s, 900 * s
    lt = top + 60 * s
    liquid = (236, 222, 120)
    d.rectangle((x0 + 12 * s, lt, x1 - 12 * s, bot - 30 * s), fill=liquid)
    rr = random.Random(9)
    for (cx, cy) in [(200, 330), (340, 310), (260, 470), (370, 540), (190, 620), (320, 700)]:
        a = rr.uniform(-.4, .4); r = 62 * s
        pts = [(cx * s + r * math.cos(a + i * math.pi / 2), cy * s + r * math.sin(a + i * math.pi / 2)) for i in range(4)]
        d.polygon(pts, fill=(255, 250, 222)); d.line(pts + [pts[0]], fill=(255, 255, 255), width=int(5 * s))
    for _ in range(70):
        x = rr.uniform(x0 + 30 * s, x1 - 30 * s); y = rr.uniform(lt + 20 * s, bot - 50 * s); r = rr.uniform(3, 8) * s
        d.ellipse((x - r, y - r, x + r, y + r), outline=(255, 255, 255), width=int(2 * s))
    if lemon:
        w = art_wheel(LEMON_D, LEMON, LEMON_L, pith=(250, 244, 214), r=int(110 * k), seg=9, seed=6)
        L_.alpha_composite(w.rotate(-15, expand=True), (int(330 * s), int(40 * s)))
        d = ImageDraw.Draw(L_)
        cherry(d, 180 * s, 150 * s, 44 * s, s=s)
    d.line([(x0, top), (x0 + 12 * s, bot), (x1 - 12 * s, bot), (x1, top)], fill=CREAM, width=int(11 * s))
    d.rectangle((x0 + 12 * s, bot - 34 * s, x1 - 12 * s, bot), fill=(240, 228, 210))
    d.ellipse((x0, top - 22 * s, x1, top + 22 * s), outline=CREAM, width=int(8 * s))
    d.line((x0 + 40 * s, top + 60 * s, x0 + 52 * s, bot - 120 * s), fill=(255, 255, 250), width=int(12 * s))
    return L_


def art_syrup():
    """sugar cubes + small syrup bottle"""
    L = Image.new("RGBA", (860 * S, 700 * S), (0, 0, 0, 0))
    b = art_bottle((250, 246, 230), glass=(214, 226, 230), label="ŞURUP", h=560, cap=(196, 60, 50), round_=True)
    L.alpha_composite(b, (60 * S, 60 * S))
    sg = art_sugar(3, 170)
    L.alpha_composite(sg, (L.width - sg.width - 20 * S, L.height - sg.height - 10 * S))
    return L


def lemon_half(d, cx, cy, r, ang=0):
    d.ellipse((cx - r, cy - r * .62, cx + r, cy + r * .62), fill=LEMON_D)
    d.ellipse((cx - r * .9, cy - r * .54, cx + r * .9, cy + r * .54), fill=(250, 244, 214))
    d.ellipse((cx - r * .82, cy - r * .48, cx + r * .82, cy + r * .48), fill=LEMON)
    for i in range(8):
        a = i * math.pi / 4
        d.line((cx, cy, cx + r * .8 * math.cos(a), cy + r * .46 * math.sin(a)), fill=LEMON_L, width=int(6 * S))
