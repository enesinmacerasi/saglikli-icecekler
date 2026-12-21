"""Sağlıklı İçecekler Reels 1 (ÖRNEK, 21 Aralık): '1 SAATTEN UZUN TERLİYORSAN SADECE SU YETMEZ' — evde sporcu içeceği.
Tarif (ölçüsüz): bir bardak portakal suyu + bir bardak su + bir tutam tuz. Hesap (Python): ~400 ml, ~21 g karbonhidrat, ~260 mg sodyum
-> 250 ml başına ~13 g karb, ~160 mg sodyum; Alberta Health Services aralığı içinde (8-20 g karb, 100-210 mg sodyum / 250 ml).
Kaynaklar: Alberta Health Services 'Hydration for Activity' (ev yapımı narenciye sporcu içeceği; 1 saatten kısa / az terleten
aktivitede su en iyisi); Coaching Association of Canada 'Sensible Sports Drink' (meyve suyu + su/hindistan cevizi suyu + tutam tuz,
45-60 dk üstü aktivite); ACSM 2007 Exercise and Fluid Replacement (ter ve elektrolit kaybı, kişiye göre değişir)."""
from reel_base import *
from bold import art_bottle
from reel_glass import glass, spoon_layer
from reel_party import cut_scene, squeeze_scene
OUT = sys.argv[1] if len(sys.argv) > 1 else "reel1.mp4"; ONLY = [float(a) for a in sys.argv[2:]]
BG = (22, 48, 31); DISC = (34, 70, 44); ACC = (200, 245, 96)
ORG = ((240, 140, 30), (250, 170, 60), (255, 214, 140)); OJ = (246, 152, 40); MIX = (250, 184, 90)
WB = down(art_bottle((170, 214, 236), glass=(200, 228, 240), label="SU", cap=(40, 110, 160), h=460))
LOGO = Image.open("profil_8.png").convert("RGBA").resize((360, 360))
m = Image.new("L", (360, 360), 0); ImageDraw.Draw(m).ellipse((0, 0, 359, 359), fill=255); LOGO.putalpha(m)
def dot(col, r=34):
    L = Image.new("RGBA", (2 * r + 8, 2 * r + 8), (0, 0, 0, 0)); ImageDraw.Draw(L).ellipse((4, 4, 2 * r + 4, 2 * r + 4), fill=col); return L
FL = floaters(101, 14, .5, .9); ARTS = [dot(ORG[1]), dot((236, 244, 246)), dot(ACC, 24)]
SC = load_sc([(0, 4.5), (4.5, 9), (9, 13), (13, 17.5), (17.5, 23.5), (23.5, 28)])


def salt(d, cx, top, lt, n=40):
    rr = random.Random(7)
    for i in range(n):
        p = (lt * 1.4 + rr.random()) % 1; x = cx + rr.uniform(-40, 40) + 20 * p; y = top + 380 * p * p
        d.rectangle((x, y, x + 7, y + 7), fill=(255, 255, 255))


def frame(fi):
    t = fi / FPS; sc, lt = scene_of(SC, t); img = backdrop(t, BG, DISC, FL, ARTS); d = ImageDraw.Draw(img); bob = 8 * math.sin(t * 3.2)
    if sc == 0:
        paste_c(img, rot(glass(.85, MIX, 3, t, scale=1.45, tall=True), 2 * math.sin(t * 2.5)), PX, 1180 + bob)
        rr = random.Random(int(t * 3))
        for i in range(5):
            u = (t * .7 + i * .2) % 1; x = PX - 260 + i * 130; d.ellipse((x - 10, 700 + 300 * u - 14, x + 10, 700 + 300 * u + 14), fill=(180, 220, 240))
        title(img, "1 SAATTEN UZUN TERLİYORSAN", size=130); hook_box(img, 330, "SADECE SU YETMEZ!", t, size=140, fill=ACC, col=INK)
        slide(img, 600, "EVDE 3 MALZEMEYLE YAP.", B(110), CREAM, lt, .5, 1)
        return punch(img, lt)
    if sc == 1:
        steps(img, lt, "1. BİR BARDAK", "PORTAKAL SUYU", ACC, -1, 170)
        if lt < 1.9: cut_scene(img, lt, PX, 1150, ORG, paste_c, t_cut=.35)
        else:
            u = ease((lt - 2.1) / 2.2); paste_c(img, glass(.45 * u, OJ, 0, t, scale=1.3, tall=True), PX, 1330)
            squeeze_scene(img, lt - 1.9, PX + 10, 720, ORG, paste_c, target_y=1250)
    elif sc == 2:
        steps(img, lt, "2. ÜSTÜNE BİR BARDAK", "SU EKLE", ACC, 1, 190)
        u = ease((lt - .6) / 1.2); col = tuple(int(a + (b - a) * u) for a, b in zip(OJ, MIX))
        paste_c(img, glass(.45 + .4 * u, col, 0, t, scale=1.3, tall=True), PX, 1330)
        bottle_pour(img, WB, (PX + 30, 930), lt, t_in=0, t_tilt=.25, t_back=1.8, t_out=2.1, stream=((PX, 1150), (190, 226, 244)))
    elif sc == 3:
        steps(img, lt, "3. BİR TUTAM TUZ AT,", "KARIŞTIR", ACC, -1, 200)
        paste_c(img, glass(.85, MIX, 0, t, scale=1.3, tall=True), PX, 1330)
        if lt < 2.0:
            salt(d, PX, 640, lt)
        else:
            a = 14 * math.sin((lt - 2) * 7); paste_c(img, rot(spoon_layer(0).resize((110, 640)), a), PX + 80 * math.sin((lt - 2) * 7), 1020, shadow=False)
    elif sc == 4:
        slide(img, 170, "NEDEN?", B(190), ACC, lt, 0, -1)
        paste_c(img, glass(.85, MIX, 3, t, scale=1.0, tall=True), PX, 760 + bob)
        panel(img, lt, 1130, 1700, BG, d0=.4)
        fade_lines(img, 1185, ["Portakal suyu şeker verir,", "uzun antrenmanda enerji olur.", "Tuz, terle kaybettiğin tuzu", "yerine koyar.", "1 saatten kısa antrenmanda", "su yeter."], lt, .7, step=.8, size=62, gap=86)
    else:
        img.alpha_composite(rot(LOGO, 4 * math.sin(t * 2)), (int(PX - 185), 560 + int(bob)))
        slide(img, 170, "KAYDET,", B(190), ACC, lt, 0, 1); slide(img, 360, "ANTRENMANA GÖTÜR.", B(130), CREAM, lt, .3, -1)
        pop(img, 1100, "TAKİP ET", B(150), INK, lt, .9, box=ACC)
        pop(img, 1290, "HER GÜN BİR İÇECEK", B(100), CREAM, lt, 1.4)
        parade(img, lt, t, glass(.85, MIX, 2, t, scale=.45, tall=True))
    return punch(img, lt)


go(frame, SC, "reel1_frames", OUT, ONLY, [("buz", 0, .2, .5, .5), ("dokme", 1, 2.1, 2.0, .45), ("dokme_kavanoz", 2, .5, 1.4, .6), ("buz", 4, .3, .5, .4)])
