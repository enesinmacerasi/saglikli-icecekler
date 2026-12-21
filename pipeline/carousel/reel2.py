"""Sağlıklı İçecekler Reels 2 (ÖRNEK, 21 Aralık): 'ANTRENMANDAN SONRA AYRANI KÜÇÜMSEME' — ev ayranı.
Tarif (ölçüsüz): yarım bardak yoğurt + yarım bardak soğuk su + bir tutam tuz, çırp.
İyi yanı: Maughan ve ark. 2016 (AJCN 103:717, içecek hidrasyon indeksi): 13 içecekte sudan anlamlı iyi tutulan yalnız ORS ve süt
(tam yağlı, yağsız); sporcu içeceği sudan farksız. Egzersiz sonrası sıvı kaybında süt, CE solüsyonu ve sudan iyi denge sağladı
(Br J Nutr 2016, 'metered intake of milk'). Ayran doğrudan test edilmedi -> 'ayran sütten yapılır, içinde tuz var' denir.
Sınırı: 200 ml hazır ayranda ~4 g protein (Sütaş/Eker etiketleri); ISSN 2017 antrenman sonrası 20-40 g önerir -> kas için yetmez.
Hazır ayranda 100 ml'de ~0,7-0,8 g tuz (Migros etiketleri) -> tansiyon/böbrek sorunu olan doktoruna sorsun (açıklamada)."""
from si_base import *
OUT = sys.argv[1] if len(sys.argv) > 1 else 'reel2.mp4'; ONLY = [float(a) for a in sys.argv[2:]]
AY = (255, 253, 245); EMP = (226, 238, 244); LOGO = logo('profil_8.png', 330)
SC = [(0, 4.5), (4.5, 8.5), (8.5, 12.5), (12.5, 17), (17, 24), (24, 28)]


def frame(fi):
    t = fi / FPS; sc, lt = scene_of(SC, t); img = bg(t); d = ImageDraw.Draw(img); bob = 8 * math.sin(t * 3.2)
    G = lambda lv, ice=0, foam=None, y=1660, w=400, h=600: glass(d, PX, y, w, h, lv, AY, t, ice, empty=EMP, foam=foam)
    if sc == 0:
        slide(img, 190, 'ANTRENMANDAN SONRA', 110, DG, lt, 0, -1)
        sh = 12 * math.sin(t * 40) if .9 < lt < 1.2 else 0
        L = tl('AYRANI KÜÇÜMSEME!', A(112), NE, DG); L = L.rotate(-3 + 2 * math.sin(t * 6), expand=True, resample=Image.BICUBIC)
        if lt > .45: paste_c(img, L, PX + sh, 470)
        G(.85, ice=2, foam=(240, 236, 222), y=1640 + bob)
        for i in range(4):
            u = (t * .9 + i * .25) % 1; x = PX - 290 + i * 190 + (60 if i > 1 else 0)
            d.ellipse((x - 14, 880 + 260 * u - 20, x + 14, 880 + 260 * u + 20), fill=(190, 226, 244), outline=DG, width=5)
        return punch(img, lt)
    if sc == 1:
        badge(img, 1, 'YARIM BARDAK', 'YOĞURT', lt); u = ease((lt - .5) / 1.8); G(.38 * u)
        a = 0 if lt < .3 else (95 * ease((lt - .3) / .3) if lt < 2.6 else 95 * (1 - ease((lt - 2.6) / .4)))
        if .6 < lt < 2.5: d.rounded_rectangle((PX + 4, 800, PX + 56, 1600 - 220 * u), 26, fill=AY, outline=DG, width=8)
        bowl(img, PX + 175, 790, a * .8)
    elif sc == 2:
        badge(img, 2, 'YARIM BARDAK', 'SOĞUK SU', lt); u = ease((lt - .6) / 1.2); G(.38 + .42 * u); pour(img, lt, (PX, 1080))
    elif sc == 3:
        badge(img, 3, 'BİR TUTAM TUZ AT,', 'ÇIRP', lt)
        if lt < 1.8:
            G(.8); rr = random.Random(7)
            for i in range(40):
                p = (lt * 1.4 + rr.random()) % 1; x = PX + rr.uniform(-40, 40); y = 700 + 420 * p * p
                d.rectangle((x, y, x + 9, y + 9), fill=WH, outline=DG)
        else:
            k = ease((lt - 1.8) / 1.5); G(.8 + .06 * k, foam=(240, 236, 222) if k > .3 else None)
            whisk(img, PX + 60 * math.sin((lt - 1.8) * 16), 1200, 10 * math.sin((lt - 1.8) * 16))
    elif sc == 4:
        slide(img, 170, 'NEDEN?', 170, DG, lt, 0, -1); G(.86, foam=(240, 236, 222), y=980 + bob, w=280, h=420)
        if lt > .4:
            k = ease((lt - .4) / .3); d.rounded_rectangle((50, 1050 + 60 * (1 - k), RW - 50, 1800), 40, fill=DG)
        lines(img, 1100, ['Süt, sudan daha iyi tutuluyor.', 'Ayran da sütten yapılır,', 'içindeki tuz terle', 'kaybettiğini yerine koyar.'], lt, .7, .7, 56, 84)
        lines(img, 1470, ['Ama proteini az.', 'Kas için yemeğin yanında iç.'], lt, 3.9, .8, 60, 90, col=(255, 214, 120))
    else:
        k = back(lt / .4); L = LOGO.resize((max(1, int(LOGO.width * k)), max(1, int(LOGO.height * k))))
        paste_c(img, L.rotate(4 * math.sin(t * 2), expand=True, resample=Image.BICUBIC), PX, 850 + bob)
        slide(img, 180, 'KAYDET,', 190, DG, lt, 0, 1); slide(img, 400, 'ANTRENMANDAN SONRA İÇ.', 110, DG, lt, .25, -1)
        pop(img, 1230, 'TAKİP ET', 150, NE, lt, .8, box=DG); pop(img, 1440, 'HER GÜN BİR İÇECEK', 100, DG, lt, 1.3)
        for i in range(3):
            x = (lt * 220 + i * 420) % (RW + 300) - 150; glass(d, x, 1860, 150, 220, .85, AY, t + i, empty=EMP)
    return punch(img, lt)


go(frame, SC, 'reel2_frames', OUT, ONLY, [('buz', 0, .2, .5, .4), ('dokme_kavanoz', 1, .6, 1.8, .55), ('dokme', 2, .5, 1.4, .45), ('calkalama', 3, 1.9, 1.5, .5)])
