"""Sağlıklı İçecekler Reels 1 (ÖRNEK, neon stil, 21 Aralık): '1 SAATTEN UZUN TERLİYORSAN SU YETMEZ' — evde sporcu içeceği.
Tarif (ölçüsüz): bir bardak portakal suyu + bir bardak su + bir tutam tuz. Hesap (Python): ~400 ml, ~21 g karbonhidrat, ~260 mg sodyum
-> 250 ml başına ~13 g karb, ~160 mg sodyum; Alberta Health Services aralığında (8-20 g karb, 100-210 mg sodyum / 250 ml).
Kaynaklar: Alberta Health Services 'Hydration for Activity' (ev yapımı narenciye sporcu içeceği; 1 saatten kısa / az terleten aktivitede
su en iyisi); Coaching Association of Canada 'Sensible Sports Drink' (meyve suyu + hindistan cevizi suyu + tutam tuz, 45-60 dk üstü);
ACSM 2007 Exercise and Fluid Replacement."""
from si_base import *
OUT = sys.argv[1] if len(sys.argv) > 1 else 'reel1.mp4'; ONLY = [float(a) for a in sys.argv[2:]]
OJ = (246, 152, 40); MIX = (250, 184, 90); LOGO = logo('profil_8.png', 330)
SC = [(0, 4.5), (4.5, 9.5), (9.5, 13.5), (13.5, 18), (18, 24), (24, 28)]


def frame(fi):
    t = fi / FPS; sc, lt = scene_of(SC, t); img = bg(t); d = ImageDraw.Draw(img); bob = 8 * math.sin(t * 3.2); watch(img, t)
    if sc == 0:
        slide(img, 190, '1 SAATTEN UZUN', 120, DG, lt, 0, -1); slide(img, 330, 'TERLİYORSAN', 120, DG, lt, .15, 1)
        sh = 12 * math.sin(t * 40) if .9 < lt < 1.2 else 0
        L = tl('SU YETMEZ!', A(150), NE, DG); L = L.rotate(-3 + 2 * math.sin(t * 6), expand=True, resample=Image.BICUBIC)
        if lt > .5: paste_c(img, L, PX + sh, 600)
        glass(d, PX, 1620, 420, 640, .85, MIX, t, ice=3)
        for i in range(4):
            u = (t * .9 + i * .25) % 1; x = PX - 290 + i * 190 + (60 if i > 1 else 0)
            d.ellipse((x - 14, 900 + 260 * u - 20, x + 14, 900 + 260 * u + 20), fill=(190, 226, 244), outline=DG, width=5)
        return punch(img, lt)
    if sc in (1, 2, 3): progress(img, sc, ease(lt / (SC[sc][1] - SC[sc][0] - .3)))
    if sc == 1:
        badge(img, 1, 'BİR BARDAK', 'PORTAKAL SUYU', lt); board(d, PX, 1700)
        if lt < .9:
            paste_c(img, orange_whole().rotate(4 * math.sin(lt * 6), expand=True), PX, 1520); ky = -200 + 260 * ease(lt / .9)
            paste_c(img, knife(), PX + 20, 1300 + ky)
        elif lt < 1.9:
            k = ease((lt - .9) / .4); h = orange_half()
            paste_c(img, h, PX - 160 * k, 1540); paste_c(img, h, PX + 160 * k, 1540)
        else:
            u = ease((lt - 2.0) / 2.6); glass(d, PX, 1660, 400, 600, .45 * u, OJ, t)
            g = .5 + .5 * math.sin(lt * 10); h = orange_half().rotate(180).resize((240, int(240 * (1 - .18 * g))))
            paste_c(img, h, PX, 840 + 10 * g); rr = random.Random(int(lt * 8))
            for i in range(6):
                p = (lt * 2.2 + i / 6) % 1; x = PX - 40 + rr.uniform(0, 80); y = 980 + 300 * p
                d.ellipse((x - 10, y - 14, x + 10, y + 14), fill=OJ, outline=DG, width=4)
    elif sc == 2:
        badge(img, 2, 'ÜSTÜNE', 'BİR BARDAK SU', lt)
        u = ease((lt - .6) / 1.3); col = tuple(int(a + (b - a) * u) for a, b in zip(OJ, MIX))
        glass(d, PX, 1660, 400, 600, .45 + .4 * u, col, t); pour(img, lt, (PX, 1080))
    elif sc == 3:
        badge(img, 3, 'BİR TUTAM TUZ AT,', 'KARIŞTIR', lt); glass(d, PX, 1660, 400, 600, .85, MIX, t)
        if lt < 2.0:
            rr = random.Random(7)
            for i in range(40):
                p = (lt * 1.4 + rr.random()) % 1; x = PX + rr.uniform(-40, 40); y = 700 + 420 * p * p
                d.rectangle((x, y, x + 9, y + 9), fill=WH, outline=DG)
        else:
            a = 14 * math.sin((lt - 2) * 7); spoon(img, PX + 70 * math.sin((lt - 2) * 7), 1240, a)
    elif sc == 4:
        slide(img, 190, 'NEDEN?', 190, DG, lt, 0, -1)
        glass(d, PX, 1000 + bob, 300, 460, .85, MIX, t, ice=2)
        if lt > .4:
            k = ease((lt - .4) / .3); d.rounded_rectangle((50, 1110 + 60 * (1 - k), RW - 50, 1730), 40, fill=DG)
        lines(img, 1170, ['Portakal suyu şeker verir,', 'uzun antrenmanda enerji olur.', 'Tuz, terle kaybettiğin tuzu', 'yerine koyar.', '1 saatten kısa antrenmanda', 'su yeter.'], lt, .7, .75, 56, 88)
    else:
        k = back(lt / .4); L = LOGO.resize((max(1, int(LOGO.width * k)), max(1, int(LOGO.height * k))))
        paste_c(img, L.rotate(4 * math.sin(t * 2), expand=True, resample=Image.BICUBIC), PX, 850 + bob)
        slide(img, 180, 'KAYDET,', 190, DG, lt, 0, 1); slide(img, 400, 'ANTRENMANA GÖTÜR.', 120, DG, lt, .25, -1)
        pop(img, 1230, 'TAKİP ET', 150, NE, lt, .8, box=DG); pop(img, 1440, 'HER GÜN BİR İÇECEK', 100, DG, lt, 1.3)
        for i in range(3):
            x = (lt * 220 + i * 420) % (RW + 300) - 150; glass(d, x, 1860, 150, 220, .85, MIX, t + i)
    return punch(img, lt)


go(frame, SC, 'reel1_frames', OUT, ONLY, [('buz', 0, .2, .5, .5), ('dokme', 1, 2.1, 2.2, .45), ('dokme_kavanoz', 2, .5, 1.4, .6), ('buz', 4, .3, .5, .4)])
