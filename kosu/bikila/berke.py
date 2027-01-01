# -*- coding: utf-8 -*-
"""Berke altyazi stili (2026-11-22 standart, tum Shorts + uzun video konseptleri).
ifade("kalin|ince", y)            -> 2-4 kelimelik beyaz ifade; '|' oncesi Bold, sonrasi Regular. Kutu yok, cok yumusak golge.
vurgu([satirlar], y, t, baslar)  -> anahtar an: BUYUK HARF, Black, limon sarisi, 2-3 satir ust uste; her satir kendi
                                    baslangicinda hafif yukselerek belirir. Yuz/goz hizasina yerlestirilir.
Ikisi de W x H seffaf RGBA katman dondurur (PIL). y = metin blogunun merkez y'si (piksel).
Bolunmus ekranda ifade: dikis yerinde, basin hemen ustunde; tam ekran B-roll'da: kadrajin ortasi."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os; FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts') + '/'
SARI = (255, 106, 26)          # Pace & Patience turuncusu (Berke sarisi yerine)
BEYAZ = (255, 255, 255)
_FC = {}

def font(px, agirlik):
    k = (px, agirlik)
    if k not in _FC:
        f = ImageFont.truetype(FD + 'Inter.ttf', px)
        try: f.set_variation_by_axes([32, agirlik])      # optik boyut 32 = Inter Display hissi
        except Exception: f.set_variation_by_name({400: 'Regular', 700: 'Bold', 900: 'Black'}.get(agirlik, 'Bold'))
        _FC[k] = f
    return _FC[k]

def buyuk(s):  # Turkce buyuk harf
    return s.replace('i', 'İ').replace('ı', 'I').upper()

def _parcalar_ciz(d, x, y, parcalar, iz):
    """parcalar: [(metin, font, renk)]; iz = harf araligi (negatif = sik)."""
    for metin, f, renk in parcalar:
        for ch in metin:
            d.text((x, y), ch, font=f, fill=renk)
            x += f.getlength(ch) + iz
    return x

def _genislik(parcalar, iz):
    return sum(f.getlength(ch) + iz for m, f, _ in parcalar for ch in m) - iz

def _golge(L, yaricap, guc):
    a = L.getchannel('A').filter(ImageFilter.GaussianBlur(yaricap)).point(lambda v: int(v * guc))
    g = Image.new('RGBA', L.size, (0, 0, 0, 0)); g.putalpha(a)
    return Image.alpha_composite(g, L)

def ifade(metin, y, W=1080, H=1920, px=None, alfa=1.0):
    """metin: 'bir süper|gücü vardı' -> 'bir süper' Bold, 'gücü vardı' Regular. '|' yoksa hepsi Bold."""
    px = px or int(W * 0.05)
    kalin, _, ince = metin.partition('|')
    fb, fr = font(px, 700), font(px, 400)
    iz = -px * 0.02
    p = [(kalin.strip(), fb, BEYAZ + (int(255 * alfa),))]
    if ince.strip(): p.append((' ' + ince.strip(), fr, BEYAZ + (int(255 * alfa),)))
    w = _genislik(p, iz)
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    _parcalar_ciz(d, (W - w) / 2, y - px * 0.6, p, iz)
    return _golge(L, max(2, px * 0.22), 0.45)

def vurgu(satirlar, y, t, baslar, W=1080, H=1920, px=None, sure=0.18):
    """satirlar: ['gerçekliği','çarpıtma','sahası']; baslar: her satirin gorunme zamani (sn); t: su anki zaman."""
    px = px or int(W * 0.115)
    f = font(px, 900); iz = -px * 0.01; lh = px * 1.02
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    y0 = y - lh * len(satirlar) / 2
    for i, (s, b) in enumerate(zip(satirlar, baslar)):
        u = (t - b) / sure
        if u <= 0: continue
        u = min(1.0, u); e = 1 - (1 - u) ** 3                 # ease-out
        s = buyuk(s); p = [(s, f, SARI + (int(255 * e),))]
        K = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        _parcalar_ciz(ImageDraw.Draw(K), (W - _genislik(p, iz)) / 2, y0 + i * lh + (1 - e) * px * 0.28 - px * 0.12, p, iz)
        L = Image.alpha_composite(L, K)
    return _golge(L, max(3, px * 0.12), 0.55)

if __name__ == '__main__':   # ornek kareler
    import sys
    kare = sys.argv[1] if len(sys.argv) > 1 else None
    taban = Image.open(kare).convert('RGBA').resize((1080, 1920)) if kare else Image.new('RGBA', (1080, 1920), (40, 44, 48, 255))
    a = Image.alpha_composite(taban, ifade('Ev gençlerini|anlamak kolay', 1010))
    a.convert('RGB').save('D:/ignoramus/kit/berke_ornek_ifade.jpg', quality=92)
    b = Image.alpha_composite(taban, vurgu(['ev', 'gençlerinin', 'psikolojisi'], 1250, 1.0, [0.0, 0.2, 0.4]))
    b.convert('RGB').save('D:/ignoramus/kit/berke_ornek_vurgu.jpg', quality=92)
    c = Image.alpha_composite(taban, vurgu(['ev', 'gençlerinin', 'psikolojisi'], 1250, 0.3, [0.0, 0.2, 0.4]))
    c.convert('RGB').save('D:/ignoramus/kit/berke_ornek_vurgu_gecis.jpg', quality=92)
    print('ok')
