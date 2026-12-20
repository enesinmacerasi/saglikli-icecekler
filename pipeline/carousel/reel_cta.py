"""Reels kapanış sahnesi – yılbaşı kampanyası: gönderilerin final afişi (Enes: link yazısı değil afiş; süs değil okura fayda).
Kullanım: from reel_cta import cta_yilbasi; cta_yilbasi(img, lt)   (img 1080x1920 RGBA, lt = sahnenin başından beri saniye)"""
import math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from kk import BEBAS, FIRA

CREAM = (246, 234, 214); INK = (34, 24, 20); GOLD = (246, 196, 84); GREEN = (150, 196, 70)
URL = "shopier.com/konusankokteyller/53810127"
B = lambda s: ImageFont.truetype(BEBAS, s); FI = lambda s: ImageFont.truetype(FIRA, s)
_cv = Image.open("/home/claude/book/assets/cover_kalabalik.jpg").convert("RGBA")
_h = 760; _w = int(_cv.width * _h / _cv.height)
BOOK = Image.new("RGBA", (_w + 16, _h), (0, 0, 0, 0))
ImageDraw.Draw(BOOK).rectangle((0, 0, 16, _h), fill=(10, 46, 36))
BOOK.alpha_composite(_cv.resize((_w, _h), Image.LANCZOS), (16, 0))
BOOK = BOOK.rotate(-4, expand=True, resample=Image.BICUBIC)


def _tag(R=170):
    st = Image.new("RGBA", (2 * R + 20, 2 * R + 20), (0, 0, 0, 0)); sd = ImageDraw.Draw(st); c = st.width / 2
    sd.ellipse((c - R, c - R, c + R, c + R), fill=GREEN); sd.ellipse((c - R + 12, c - R + 12, c + R - 12, c + R - 12), outline=INK, width=4)
    k = R / 172
    for t, fs, yy in (("SADECE", 40, -100), ("49,90", 118, -62), ("TL", 56, 52)):
        f = B(int(fs * k)); sd.text((c - sd.textlength(t, font=f) / 2, c + yy * k), t, font=f, fill=INK)
    return st.rotate(12, expand=True, resample=Image.BICUBIC)


TAG = _tag()


def _ease(t): t = max(0, min(1, t)); return 1 - (1 - t) ** 3


def _ctext(d, y, t, f, col, maxw=1000):
    while d.textlength(t, font=f) > maxw: f = B(f.size - 4)
    d.text((540 - d.textlength(t, font=f) / 2, y), t, font=f, fill=col)


POSTER = Image.open("/home/claude/book/assets/afis_reels.jpg").convert("RGBA")
_pw = 940; _k = _pw / POSTER.width
POSTER = POSTER.resize((_pw, int(POSTER.height * _k)), Image.LANCZOS)
import kk_yilbasi as _Y
from kk import S as _S
_bk = _Y.book(420 * _S, 0); _bk = _bk.resize((int(_bk.width * _k / _S), int(_bk.height * _k / _S)), Image.LANCZOS)
_tg = _Y.price_tag(150); _tg = _tg.resize((int(_tg.width * _k / _S), int(_tg.height * _k / _S)), Image.LANCZOS)
_BKX, _BKY = 520 * _k, 455 * _k  # afişteki kitap yeri (poster koordinatı)
_TGX, _TGY = 300 * _k, 835 * _k


def cta_yilbasi(img, lt, ai=False):
    """Reels kapanışı = final afişi; kitap sağa sola kıpır kıpır sallanır, fiyat etiketi nabız gibi atar, alt bantta YENİ E-KİTAP.
    ai=True (her 4 paylaşımda bir): afişin üstünde '10 YILLIK BAR ŞEFİNDEN' (Enes, 7 Aralık: yapay zeka kısmı kaldırıldı)"""
    k = _ease(lt / .45)
    x0 = (1080 - _pw) // 2; y0 = int(250 + (1 - k) * 160)
    sh = Image.new("RGBA", POSTER.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, int(170 * k)), (0, 0), POSTER); sh = sh.filter(ImageFilter.GaussianBlur(24))
    p = POSTER.copy(); p.putalpha(int(255 * k))
    img.alpha_composite(sh, (x0 + 18, y0 + 26)); img.alpha_composite(p, (x0, y0))
    if lt > .3:
        ang = -6 + 5 * math.sin(2 * math.pi * 2.6 * lt)
        b = _bk.rotate(ang, expand=True, resample=Image.BICUBIC)
        cx, cy = x0 + _BKX + _bk.width / 2, y0 + _BKY + _bk.height / 2
        bs = Image.new("RGBA", b.size, (0, 0, 0, 0)); bs.paste((0, 0, 0, 170), (0, 0), b); bs = bs.filter(ImageFilter.GaussianBlur(16))
        img.alpha_composite(bs, (int(cx - b.width / 2 + 16), int(cy - b.height / 2 + 22)))
        img.alpha_composite(b, (int(cx - b.width / 2), int(cy - b.height / 2)))
        ks = 1 + .06 * math.sin(2 * math.pi * 1.6 * lt)
        t = _tg.resize((int(_tg.width * ks), int(_tg.height * ks)), Image.LANCZOS)
        tx, ty = x0 + _TGX + _tg.width / 2, y0 + _TGY + _tg.height / 2
        img.alpha_composite(t, (int(tx - t.width / 2), int(ty - t.height / 2)))
    if ai and lt > .5:
        d = ImageDraw.Draw(img); k = _ease((lt - .5) / .35)
        f1, f2 = B(78), FI(44)
        l1, l2 = "10 YILLIK BAR ŞEFİNDEN", ""  # Enes, 7 Aralık: Reels'te yapay zeka kısmı yok, sadece bar şefi
        w1 = d.textlength(l1, font=f1)
        d.rounded_rectangle((540 - w1 / 2 - 30, 148 - (1 - k) * 60, 540 + w1 / 2 + 30, 148 + 92 - (1 - k) * 60), 26, fill=GOLD)
        d.text((540 - w1 / 2, 156 - (1 - k) * 60), l1, font=f1, fill=INK)
        if l2:
            while d.textlength(l2, font=f2) > 1000: f2 = FI(f2.size - 2)
            d.text((540 - d.textlength(l2, font=f2) / 2, 1450), l2, font=f2, fill=CREAM)


_CMT = {}
def _comment(n):
    if n not in _CMT:
        c = _Y.comment_card(760 * _S, typed="TARİF"[:n] + ("|" if n < 5 else ""), heart=n >= 5)
        _CMT[n] = c.resize((c.width // _S, c.height // _S), Image.LANCZOS)
    return _CMT[n]


_GC = _Y.guide_card(380 * _S, tilt=0); _GC = _GC.resize((_GC.width // _S, _GC.height // _S), Image.LANCZOS)


def cta_tarif(img, lt):
    """'Yorumlara TARİF yaz' Reels kapanışı (Enes, 5 Aralık: DM kelimesi yok, '5 yeni tarif' vaadi):
    başlık, yorum kartına TARİF harf harf yazılır, ücretsiz rehber kapağı zıplayarak gelir ve sallanır"""
    d = ImageDraw.Draw(img)
    _ctext(d, 230, "ÜCRETSİZ 5 YENİ TARİF İÇİN", B(120), CREAM, maxw=960)
    t2 = "YORUMLARA TARİF YAZ!"; f2 = B(140)
    while d.textlength(t2, font=f2) > 960: f2 = B(f2.size - 4)
    w2 = d.textlength(t2, font=f2)
    d.rounded_rectangle((540 - w2 / 2 - 24, 360, 540 + w2 / 2 + 24, 360 + f2.size * 1.06), 22, fill=GOLD)
    d.text((540 - w2 / 2, 360), t2, font=f2, fill=INK)
    n = max(0, min(5, int((lt - .4) / .18)))
    c = _comment(n)
    img.alpha_composite(c, (int(540 - c.width / 2), 600))
    if lt > 1.5:
        k = _ease((lt - 1.5) / .35); ks = .5 + .5 * k
        g = _GC.resize((max(1, int(_GC.width * ks)), max(1, int(_GC.height * ks))), Image.LANCZOS)
        g = g.rotate(-4 + 4 * math.sin(2 * math.pi * 1.8 * lt), expand=True, resample=Image.BICUBIC)
        sh = Image.new("RGBA", g.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 160), (0, 0), g); sh = sh.filter(ImageFilter.GaussianBlur(16))
        cx, cy = 560, 1090 + 10 * math.sin(lt * 5)
        img.alpha_composite(sh, (int(cx - g.width / 2 + 14), int(cy - g.height / 2 + 20)))
        img.alpha_composite(g, (int(cx - g.width / 2), int(cy - g.height / 2)))
    if lt > 2.0:
        f = FI(52); ln = "Yaz, ücretsiz göndereyim."
        d = ImageDraw.Draw(img)
        d.text((540 - d.textlength(ln, font=f) / 2, 1400), ln, font=f, fill=CREAM)


# ---- %20 İNDİRİM BİTİŞİ (Enes, 16 Aralık: "son fırsatı kaçırma, son şu kadar gün"; bitiş 31 Aralık 23:59) ----
# Render komutunda REEL_DATE=YYYY-MM-DD (paylaşım günü) verilirse kapanışta ve rozette geri sayım çıkar; verilmezse eski görünüm.
import os, datetime
INDIRIM_SON = datetime.date(2026, 12, 31)


def indirim_kalan():
    """paylaşım gününe göre 'SON 15 GÜN' / 'SON GÜN'; REEL_DATE yoksa ya da kampanya bittiyse None"""
    v = os.environ.get("REEL_DATE")
    if not v: return None
    n = (INDIRIM_SON - datetime.date.fromisoformat(v)).days + 1
    if n < 1: return None
    return "SON GÜN" if n == 1 else f"SON {n} GÜN"


# ---- E-KİTAPLAR + LANSMANA ÖZEL %20 kapanışı (Enes, 12 Aralık: günde 2 Reels bu kapanışla) ----
_PST = {}


def _poster(ai):
    if ai not in _PST:
        f = f"/home/claude/kk-gorseller/kalabaliga-kokteyl/kisa/{'KK5AI' if ai else 'KK5'}_komur_05.jpg"
        p = Image.open(f).convert("RGBA").crop((0, 170, 1080, 1350))
        _PST[ai] = p.resize((980, int(1180 * 980 / 1080)), Image.LANCZOS)
    return _PST[ai]


def cta_kitaplar(img, lt, ai=False):
    """üstte LANSMANA ÖZEL %20 İNDİRİM etiketi (nabız), altında e-kitaplar afişi kayarak gelir, kıpırdar.
    ai=True (barmen notu / yapay zeka günü): afişin alt yazısı 'Tarifler, ölçüler ve bar sırları 10 yıllık bar şefinden.'"""
    k = _ease(lt / .45)
    y0 = int(330 + (1 - k) * 200 + 8 * math.sin(lt * 4))
    p = _poster(ai).copy(); p.putalpha(int(255 * k))
    p = p.rotate(1.2 * math.sin(lt * 3), expand=True, resample=Image.BICUBIC)
    img.alpha_composite(p, (int(540 - p.width / 2), int(y0)))
    d = ImageDraw.Draw(img)
    if lt > .3:
        t1 = "LANSMANA ÖZEL %20 İNDİRİM"
        f = B(int(96 * (1 + .05 * math.sin(2 * math.pi * 1.6 * lt)))); w = d.textlength(t1, font=f)
        d.rounded_rectangle((540 - w / 2 - 30, 160, 540 + w / 2 + 30, 160 + f.size * 1.1), 26, fill=GREEN)
        d.text((540 - w / 2, 166), t1, font=f, fill=INK)
    kal = indirim_kalan()
    if kal and lt > .8:  # geri sayım şeridi: kırmızı, eğik, nabız
        t3 = f"31 ARALIK'TA BİTİYOR · {kal}"; f3 = B(int(70 * (1 + .06 * math.sin(lt * 9)))); w3 = d.textlength(t3, font=f3)
        L = Image.new("RGBA", (int(w3 + 70), int(f3.size * 1.25)), (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
        ld.rounded_rectangle((0, 0, L.width - 1, L.height - 1), 24, fill=(214, 34, 44)); ld.text((35, 6), t3, font=f3, fill=CREAM)
        L = L.rotate(-2.5, expand=True, resample=Image.BICUBIC); kk3 = _ease((lt - .8) / .3)
        img.alpha_composite(L, (int(540 - L.width / 2 + (1 - kk3) * 700), 1420))
    if lt > 1.2:
        t2 = "LİNKİ PROFİLİN AÇIKLAMA KISMINDA"; f2 = B(64); w2 = d.textlength(t2, font=f2); kk_ = _ease((lt - 1.2) / .3)
        y = 1540 + (1 - kk_) * 80
        d.rounded_rectangle((540 - w2 / 2 - 34, y, 540 + w2 / 2 + 34, y + 96), 36, fill=CREAM)
        d.text((540 - w2 / 2, y + 14), t2, font=f2, fill=INK)


# ---- ERKEN KİTAP ROZETİ (Enes, 16 Aralık: "Kitap sat." Ortalama izlenme ~10 sn, kapanış afişini çoğu kişi görmüyor) ----
# Her KİTAP Reels'inde kitap ilk saniyelerde ve bilgi/neden sahnesinde de görünür: sol altta kapak + fiyat/indirim hapı.
# Kullanım: from reel_cta import book_badges;  frame() içinde punch'tan hemen önce (kanca sahnesinde de) book_badges(img, t, SC, "yilbasi"|"kitaplar")
_BADGE = {}


def _badge(kind):
    kal = indirim_kalan() if kind != "yilbasi" else None
    key = (kind, kal)
    if key in _BADGE: return _BADGE[key]
    A = "/home/claude/book/assets/"
    if kind == "yilbasi":
        covs = [Image.open(A + "cover_kalabalik.jpg").convert("RGBA")]
        l1, l2, col = "KALABALIĞA KOKTEYL", "50 PARTİ TARİFİ · 49,90 TL", GOLD
    else:
        covs = [Image.open(A + "cover_klasik.png").convert("RGBA"), Image.open(A + "cover_evde.png").convert("RGBA")]
        l1, l2, col = "E-KİTAPLAR", "LANSMANA ÖZEL %20 İNDİRİM", GREEN
        if kal: l1 = f"E-KİTAPLAR · %20'DE {kal}"
    H = 190
    cs = [c.resize((int(c.width * H / c.height), H), Image.LANCZOS) for c in covs]
    cw = cs[0].width + (len(cs) - 1) * 46
    f1, f2 = B(58), B(50)
    tw = int(max(_D_.textlength(l1, font=f1), _D_.textlength(l2, font=f2)))
    W = cw + tw + 90; L = Image.new("RGBA", (W, H + 70), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((cw // 2, 40, W - 1, H + 66), 30, fill=(20, 16, 14, 235), outline=col, width=5)
    for i, c in enumerate(reversed(cs)):
        L.alpha_composite(c.rotate(-6 + 6 * i, expand=True, resample=Image.BICUBIC), ((len(cs) - 1 - i) * 46, 0))
    d.text((cw + 50, 62), l1, font=f1, fill=CREAM); d.text((cw + 50, 62 + 70), l2, font=f2, fill=col)
    d.text((cw + 50, 62 + 128), "LİNK PROFİLDE", font=B(38), fill=(200, 190, 170))
    _BADGE[key] = L
    return L


_D_ = ImageDraw.Draw(Image.new("RGBA", (1, 1)))


def book_badge(img, lt, kind, dur=3.2, y=1395):
    """lt: rozet penceresinin başından beri sn; soldan kayarak gelir, hafif sallanır, dur sonunda kayıp çıkar"""
    if lt < 0 or lt > dur: return
    L = _badge(kind)
    k = _ease(lt / .35) * (1 - _ease((lt - dur + .35) / .35))
    x = int(24 - (1 - k) * (L.width + 40)); yy = int(y + 6 * math.sin(lt * 5))
    img.alpha_composite(L.rotate(1.5 * math.sin(lt * 3), expand=True, resample=Image.BICUBIC), (x, yy))


def book_badges(img, t, SC, kind, mid_scene=2):
    """kanca sahnesinde 0,6-3,8 sn ve videonun ortasındaki adım sahnesinin (varsayılan SC[2]) başında 3,2 sn rozet; kapanışta yok"""
    book_badge(img, t - .6, kind)
    book_badge(img, t - (SC[mid_scene][0] + .3), kind)
