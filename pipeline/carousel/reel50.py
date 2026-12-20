"""Reels 50 (20 Aralık 18:30, e-kitaplar %20, barmen notu): 'TEKİLAYI TUZ VE LİMONLA İÇME! MEKSİKALILAR YUDUM YUDUM İÇER.' (v2, Enes'in düzeltmesi)
Kaynak: vinepair.com/articles/never-salt-lime-tequila ('In Mexico today, Mexicans sip their tequila'; tuz-limon kötü tadı gizlemek içindi),
foxnews.com tequila-tips (sangrita: narenciye, acı sos, bazen domates; yudumlar arasında damağı temizler),
thedrinksbusiness.com/2015/03 (%100 agave etiketi, caballito, yudumlama). Ölçü YOK. Ses r50b (atempo 1.06)."""
from reel_base import *
from bold import art_bottle, art_wheel
from reel_glass import glass, spoon_layer, jug
from reel_party import squeeze_scene, LIME, LEMON
OUT = sys.argv[1] if len(sys.argv) > 1 else "reel50.mp4"; ONLY = [float(a) for a in sys.argv[2:]]
BG = (10, 70, 74); DISC = (18, 98, 98); ACC = (255, 196, 70); RED = (214, 34, 44)
TEQ = (236, 190, 96); SANG = (224, 74, 40); ORG = ((240, 140, 30), (250, 170, 60), (255, 214, 140))
BT = down(art_bottle(TEQ, glass=(226, 214, 170), label="TEKİLA", cap=(120, 70, 40), h=460)); BIG = down(art_bottle(TEQ, glass=(226, 214, 170), label="", cap=(120, 70, 40), h=1000, round_=False))
DOM = down(art_bottle((206, 40, 34), glass=(230, 120, 100), label="DOMATES", cap=(60, 130, 60), h=420)); ACI = down(art_bottle((200, 30, 24), glass=(210, 60, 50), label="ACI", cap=(40, 130, 60), h=300))
WL = down(art_wheel(*LEMON, r=90, seg=10, seed=4)); WO = down(art_wheel((220, 110, 20), (250, 160, 40), (255, 205, 110), r=90, seg=10, seed=3))


def agave(s=1.0):
    L = Image.new("RGBA", (420, 320), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for i, a in enumerate([-80, -62, -44, -26, -9, 9, 26, 44, 62, 80]):
        r = math.radians(a); n = 200 + 50 * math.cos(r); tx, ty = 210 + n * math.sin(r) * .95, 300 - n * math.cos(r); px, py = math.cos(r) * 22, math.sin(r) * 22
        d.polygon([(210 - px, 300 - py), (tx, ty), (210 + px, 300 + py)], fill=(96, 168, 140) if i % 2 else (64, 136, 116)); d.ellipse((tx - 5, ty - 5, tx + 5, ty + 5), fill=(60, 40, 30))
    return L.resize((int(420 * s), int(320 * s)), Image.LANCZOS)


AG = agave(); FL = floaters(50, 13, .4, .65)
SC = load_sc([(0, 3.73), (3.73, 7.29), (7.29, 12.44), (12.44, 15.44), (15.44, 18.09), (18.09, 27.14), (27.14, 34.7)])


def shot(level, t, col=TEQ, scale=1.0):
    """küçük, kalın dipli bardak (caballito)"""
    L = Image.new("RGBA", (260, 400), (0, 0, 0, 0)); d = ImageDraw.Draw(L); x0, x1, top, bot = 30, 230, 40, 370
    d.polygon([(x0, top), (x0 + 30, bot), (x1 - 30, bot), (x1, top)], fill=(236, 244, 246, 60))
    if level > .01:
        y = bot - 50 - 250 * level; w = 3 * math.sin(t * 7); k = (y - top) / (bot - top) * 30
        d.polygon([(x0 + k + 7, y + w), (x0 + 32, bot - 48), (x1 - 32, bot - 48), (x1 - k - 7, y - w)], fill=col); d.line([(x0 + k + 10, y + w), (x1 - k - 10, y - w)], fill=tuple(min(255, c + 40) for c in col), width=7)
    d.polygon([(x0 + 26, bot - 46), (x0 + 30, bot), (x1 - 30, bot), (x1 - 26, bot - 46)], fill=(240, 232, 216))
    d.line([(x0, top), (x0 + 30, bot), (x1 - 30, bot), (x1, top)], fill=CREAM, width=9); d.ellipse((x0, top - 13, x1, top + 13), outline=CREAM, width=7); d.line((x0 + 34, top + 34, x0 + 50, bot - 90), fill=(255, 255, 255, 160), width=9)
    return L.resize((int(260 * scale), int(400 * scale)), Image.LANCZOS)


def salt(t):
    L = Image.new("RGBA", (200, 280), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.polygon([(50, 90), (150, 90), (178, 268), (22, 268)], fill=(226, 236, 242)); d.rectangle((34, 180, 166, 262), fill=(255, 255, 255)); d.rounded_rectangle((44, 20, 156, 96), 30, fill=(170, 180, 192))
    f = B(56); d.text((100 - f.getlength("TUZ") / 2, 112), "TUZ", font=f, fill=INK); return L


def frame(fi):
    t = fi / FPS; sc, lt = scene_of(SC, t); img = backdrop(t, BG, DISC, FL, [AG, WL]); bob = 8 * math.sin(t * 3.2); d = ImageDraw.Draw(img)
    if sc == 0:
        paste_c(img, AG.resize((840, 640)), PX, 1330, shadow=False); paste_c(img, rot(shot(.8, t, scale=1.6), 4 * math.sin(t * 2.5)), PX, 1210 + bob)
        paste_c(img, rot(salt(t), 12 + 8 * math.sin(t * 4)), PX - 350, 1100); paste_c(img, rot(WL.resize((250, 250)), t * 40), PX + 350, 1100)
        d = ImageDraw.Draw(img)
        if t > .9: xmark(d, PX - 350, 1100, 120 * ease((t - .9) / .25))
        if t > 1.2: xmark(d, PX + 350, 1100, 120 * ease((t - 1.2) / .25))
        title(img, "TEKİLAYI TUZ VE LİMONLA"); hook_box(img, 330, "İÇME!", t, size=260); slide(img, 1660, "MEKSİKALILAR YUDUM YUDUM İÇER.", B(140), INK, t, 1.6, 1, box=ACC); return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. ETİKETTE BUNU ARA:", "%100 AGAVE", ACC, -1, 240); k = ease(lt / .5)
        paste_c(img, rot(BIG, 2 * math.sin(t * 3)), PX - 170 + (1 - k) * 800, 1210)
        pulse = 1 + .04 * math.sin(t * 8); R = Image.new("RGBA", (420, 300), (0, 0, 0, 0)); rd = ImageDraw.Draw(R)
        for i, (s, z) in enumerate((("%100", 130), ("AGAVE", 120))): f = B(z); rd.text((210 - f.getlength(s) / 2, 10 + i * 125), s, font=f, fill=INK)
        paste_c(img, R.resize((int(330 * pulse), int(236 * pulse))), PX - 170 + (1 - k) * 800, 1400, shadow=False)
        if lt > .7:  # büyüteç
            kk_ = ease((lt - .7) / .4); mx, my = PX + 240 + 700 * (1 - kk_) + 14 * math.sin(t * 3), 1180; M = Image.new("RGBA", (560, 700), (0, 0, 0, 0)); md = ImageDraw.Draw(M)
            md.line((380, 390, 500, 620), fill=(110, 66, 40), width=56); md.ellipse((20, 20, 460, 460), fill=(246, 234, 214), outline=(196, 204, 214), width=26); M.alpha_composite(AG.resize((250, 190)), (115, 55))
            for i, (s, z) in enumerate((("%100", 92), ("AGAVE", 92))): f = B(z); md.text((240 - f.getlength(s) / 2, 240 + i * 88), s, font=f, fill=INK)
            paste_c(img, M, mx + 20, my)
        if lt > 1.6: pop(img, 1770, "YAZMIYORSA KARIŞIKTIR", B(76), INK, lt, 1.6, box=CREAM)
    elif sc == 2:
        steps(img, lt, "2. YANINA HAZIRLA:", "SANGRİTA", ACC, 1, 230); q = min(1, lt / 4.2); c = tuple(int(a + (b - a) * ease((lt - 2.9) / .8)) for a, b in zip((250, 180, 70), SANG))
        paste_c(img, glass(.12 + .5 * q, c, 0, t, scale=1.5), PX, 1330)
        if lt < 2.0: squeeze_scene(img, lt, PX, 720, ORG, paste_c, target_y=1580)
        elif lt < 2.85: squeeze_scene(img, lt - 1.6, PX, 720, LIME, paste_c, target_y=1540)
        bottle_pour(img, DOM, (PX + 20, 860), lt - 2.75, t_in=0, t_tilt=.2, t_back=1.1, t_out=1.3, stream=((PX, 1180), (206, 40, 34)))
        if lt > 4.1:
            a = rot(ACI, 160 + 8 * math.sin(lt * 18)); paste_c(img, a, PX + 40, 850); u = (lt * 3) % 1; d = ImageDraw.Draw(img); d.ellipse((PX - 14, 1010 + 200 * u, PX + 14, 1044 + 200 * u), fill=(200, 24, 20))
        for k, (nm, t0) in enumerate((("PORTAKAL", 1.3), ("LAYM", 2.2), ("DOMATES", 2.9), ("ACI SOS", 4.2))):
            if lt > t0: label(img, (PX - 392, PX + 396, PX - 392, PX + 396)[k], (1180, 1180, 1330, 1330)[k] + int(60 * (1 - ease((lt - t0) / .25))), nm if nm != "LAYM" else "LIME", 56)
    elif sc == 3:
        steps(img, lt, "3. KÜÇÜK BARDAĞA DÖK:", "BUZ YOK, TUZ YOK.", ACC, -1, 190)
        paste_c(img, shot(.8 * ease((lt - .4) / 1.1), t, scale=1.8), PX, 1330 + bob * .3); bottle_pour(img, BT, (PX + 20, 850), lt, t_in=0, t_tilt=.2, t_back=1.5, t_out=1.75, stream=((PX, 1180), TEQ))
        if lt > 1.8: pop(img, 1780, "YUDUM YUDUM İÇ", B(90), INK, lt, 1.8, box=CREAM)
    elif sc == 4:
        steps(img, lt, "4. BİR YUDUM TEKİLA,", "BİR YUDUM SANGRİTA.", ACC, 1, 175); a = max(0, math.sin(min(1, lt / 1.2) * math.pi)); b = max(0, math.sin(min(1, max(0, lt - 1.2) / 1.2) * math.pi))
        paste_c(img, rot(shot(.8 - .25 * ease(lt / 1.2), t, scale=1.45), 30 * a), PX - 240, 1180 - 170 * a); paste_c(img, rot(shot(.8 - .25 * ease((lt - 1.2) / 1.2), t, SANG, 1.45), -30 * b), PX + 240, 1180 - 170 * b)
        label(img, PX - 240, 1500, "TEKİLA", 84); label(img, PX + 240, 1500, "SANGRİTA", 84)
    elif sc == 5:
        slide(img, 170, "NEDEN?", B(160), CREAM, lt, 0, -1); pop(img, 425, "İYİ TEKİLA TADILIR!", B(130), ACC, lt, .4, rot=-2, pulse=.02)
        paste_c(img, shot(.8, t, scale=.95), PX - 260, 830 + bob); paste_c(img, rot(WL.resize((130, 130)), t * 30), PX - 400, 780); paste_c(img, salt(t).resize((120, 168)), PX - 115, 890)
        paste_c(img, shot(.8, t, scale=.95), PX + 170, 830 - bob); paste_c(img, shot(.8, t + 1, SANG, .95), PX + 380, 830 + bob); d = ImageDraw.Draw(img)
        if lt > .9: xmark(d, PX - 260, 830, 120 * ease((lt - .9) / .25))
        if lt > 1.2: check(d, PX + 275, 860, 110)
        label(img, PX - 260, 1080, "TADI GİZLER"); label(img, PX + 275, 1080, "TADI AÇAR"); panel(img, lt, 1215, 1650, BG)
        fade_lines(img, 1260, ["Tuz ve limon, kötü tekilanın", "tadını gizlemek içindi.", "Sangrita ise damağını temizler,", "tekilanın tadı ortaya çıkar."], lt, 1.5, step=1.6, size=58, gap=84)
    else:
        cta_kitaplar(img, lt, ai=True); parade(img, lt, t, shot(.8, t, scale=.55))
    return punch(img, lt)


go(frame, SC, "reel50_frames", OUT, ONLY, [("kadeh", 0, .2, .4, .5), ("pop", 0, 1.0, .2, .5), ("pop", 0, 1.3, .2, .5), ("kadeh", 1, .5, .4, .4), ("dokme", 2, .6, 1.2, .4), ("dokme", 2, 2.9, .9, .6), ("plop", 2, 4.2, .3, .5), ("plop", 2, 4.6, .3, .5),
   ("dokme", 3, .4, 1.1, .7), ("kadeh", 4, 1.1, .3, .5), ("kadeh", 4, 2.2, .3, .5), ("serefe", 5, .9, .8, .5)])
