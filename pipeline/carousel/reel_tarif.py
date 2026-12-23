"""Sağlıklı İçecekler blender tarifi şablonu (24 Aralık). Kullanım: REEL_SC=<ad>_sc.json python3 reel_tarif.py <shake|kakao> cikti.mp4 [ONLY...]
Kaynaklar betiklerin üstünde değil, tarif sözlüğünde (KAYNAK) ve kayit.json'da."""
from si_base import *
import json
V = sys.argv[1]; OUT = sys.argv[2]; ONLY = [float(a) for a in sys.argv[3:]]
SEZ = '/home/claude/si/pipeline/seslendirme/'
SC = [tuple(x) for x in json.load(open(os.environ.get('REEL_SC', SEZ + V + '_sc.json')))]
cfg = json.load(open(SEZ + V + '.json')); al = json.load(open(SEZ + V + '_align.json'))
full = ' '.join(cfg['sahneler']); AMA = al['character_start_times_seconds'][full.index('Ama ')] + .15 - SC[4][0]
LOGO = logo('profil_8.png', 330); MILK = (250, 250, 244); BAN = banana(.8)
T = {
 'shake': dict(h1='ANTRENMANDAN 1 SAAT ÖNCE', h2='BUNU İÇ!', mix=(200, 156, 110), s1=("BLENDER'A", 'BİR MUZ AT'),
      s2=('BİR BARDAK SÜT,', 'BİR FİNCAN SOĞUK KAHVE'), s3=('BİRKAÇ BUZ EKLE,', 'ÇEK'),
      neden=['Kahvedeki kafein antrenmanı', 'daha kolay hissettirir,', 'muz da enerji verir.'],
      sinir=['Ama fazlası fayda etmez,', 'akşam içersen uykunu kaçırabilir.'], cta='ANTRENMANDAN ÖNCE DENE.'),
 'kakao': dict(h1='ANTRENMANDAN SONRA', h2='KAKAOLU SÜT İÇ!', mix=(150, 96, 62), s1=("BLENDER'A", 'İKİ BARDAK SÜT'),
      s2=('BİR MUZ VE', 'BİRAZ KAKAO EKLE'), s3=('VARSA BİR ÖLÇEK', 'PROTEİN TOZU, ÇEK'),
      neden=['Süt ve protein tozu kas için,', 'muz enerjiyi geri doldurur,', 'süt kaybettiğin sıvıyı verir.'],
      sinir=['Ama bu uzun, ağır antrenman için.', 'Kısa yürüyüşten sonra gerek yok.'], cta='ANTRENMANDAN SONRA İÇ.'),
}[V]
MIX = T['mix']


def lerp(a, b, u): return tuple(int(x + (y - x) * u) for x, y in zip(a, b))


def frame(fi):
    t = fi / FPS; sc, lt = scene_of(SC, t); img = bg(t); d = ImageDraw.Draw(img); bob = 8 * math.sin(t * 3.2); D = SC[sc][1] - SC[sc][0]
    if sc == 0:
        slide(img, 190, T['h1'], 104, DG, lt, 0, -1)
        sh = 12 * math.sin(t * 40) if .8 < lt < 1.1 else 0
        L = tl(T['h2'], A(130), NE, DG).rotate(-3 + 2 * math.sin(t * 6), expand=True, resample=Image.BICUBIC)
        if lt > .4: paste_c(img, L, PX + sh, 470)
        glass(d, PX, 1640 + bob, 420, 640, .85, MIX, t, ice=2 if V == 'shake' else 0, foam=lerp(MIX, WH, .5))
        return punch(img, lt)
    if sc == 1:
        badge(img, 1, *T['s1'], lt)
        if V == 'shake':
            u = min(1, max(0, (lt - .2) / .7)); items = [(BAN.rotate(-20 + 60 * u, expand=True), 0, 120 + 600 * (1 - u) ** 2)]
            blender(img, PX, 1800, 0, MIX, t, items=items)
        else:
            u = ease((lt - .3) / max(.5, D - .5)); blender(img, PX, 1800, .4 * u, MILK, t)
            tilt_pour(img, carton(), (PX + 40, 820), lt, .25, D - .2, MILK, to=(PX + 10, 1500 - 200 * u))
    elif sc == 2:
        badge(img, 2, *T['s2'], lt)
        if V == 'shake':
            h = D / 2; u = ease(lt / (D - .2)); col = lerp(MILK, MIX, ease((lt - h) / h))
            blender(img, PX, 1800, .25 + .4 * u, col, t, items=[(BAN.rotate(40, expand=True), 0, 110)])
            tilt_pour(img, carton(), (PX + 40, 820), lt, .2, h - .1, MILK, to=(PX + 10, 1400))
            tilt_pour(img, cup(), (PX + 40, 820), lt, h + .1, D - .15, (90, 56, 34), ang=100, to=(PX + 10, 1350))
        else:
            h = D / 2; u = ease((lt - h) / h)
            blender(img, PX, 1800, .4 + .05 * u, lerp(MILK, MIX, u * .6), t, items=[(BAN.rotate(30, expand=True), 0, 110 + 500 * (1 - min(1, lt / .6)) ** 2)])
            tilt_pour(img, jar((120, 70, 40), 'KAKAO'), (PX + 40, 820), lt, h, D - .1, (110, 66, 40), ang=120, to=(PX + 10, 1300))
    elif sc == 3:
        badge(img, 3, *T['s3'], lt); h = min(1.0, D * .45); spin = lt > h
        if V == 'shake':
            blender(img, PX, 1800, .7, MIX, t, spin=spin, items=[] if spin else [(BAN.rotate(40, expand=True), 0, 110)])
            if not spin:
                for i in range(3):
                    y = 700 + 900 * min(1, ease((lt - i * .15) / .5)); x = PX - 80 + i * 80
                    d.rounded_rectangle((x - 40, y - 40, x + 40, y + 40), 12, fill=(225, 240, 248), outline=DG, width=8)
        else:
            blender(img, PX, 1800, .5, lerp(MILK, MIX, .6), t, spin=spin, items=[] if spin else [(BAN.rotate(30, expand=True), 0, 110)])
            if not spin: tilt_pour(img, jar((40, 40, 40), 'PROTEİN', NE), (PX + 40, 820), lt, .1, h - .05, (238, 226, 205), ang=130, to=(PX + 10, 1250))
    elif sc == 4:
        slide(img, 170, 'NEDEN?', 170, DG, lt, 0, -1); glass(d, PX, 1000 + bob, 280, 420, .86, MIX, t, foam=lerp(MIX, WH, .5))
        if lt > .3:
            k = ease((lt - .3) / .3); d.rounded_rectangle((50, 1050 + 60 * (1 - k), RW - 50, 1800), 40, fill=DG)
        lines(img, 1100, T['neden'], lt, .5, .8, 54, 82)
        lines(img, 1430, T['sinir'], lt, max(2.6, AMA), .9, 54, 86, col=(255, 214, 120))
    else:
        k = back(lt / .4); L = LOGO.resize((max(1, int(LOGO.width * k)), max(1, int(LOGO.height * k))))
        paste_c(img, L.rotate(4 * math.sin(t * 2), expand=True, resample=Image.BICUBIC), PX, 850 + bob)
        slide(img, 180, 'KAYDET,', 190, DG, lt, 0, 1); slide(img, 400, T['cta'], 110, DG, lt, .25, -1)
        pop(img, 1230, 'TAKİP ET', 150, NE, lt, .8, box=DG); pop(img, 1440, 'HER GÜN BİR İÇECEK', 100, DG, lt, 1.3)
        for i in range(3):
            x = (lt * 220 + i * 420) % (RW + 300) - 150; glass(d, x, 1860, 150, 220, .85, MIX, t + i)
    return punch(img, lt)


cues = [('buz', 0, .2, .5, .35), ('dokme', 2, .3, 1.2, .4), ('calkalama', 3, min(1.0, (SC[3][1] - SC[3][0]) * .45), 1.2, .45)]
if V == 'shake': cues += [('buz', 3, .1, .5, .4)]
else: cues += [('dokme', 1, .4, 1.2, .4)]
go(frame, SC, f'reel_{V}_frames', OUT, ONLY, cues)
