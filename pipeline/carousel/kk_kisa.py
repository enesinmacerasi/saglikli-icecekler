"""KISA DÜZEN (Enes, 6 Aralık): TARİF ve KİTAP karuseli 5 sayfa.
TARİF: 1 kapak · 2 malzemeler (3 parça tek sayfada) · 3 hikâye (kapaktaki zıtlığın cevabı) · 4 tarif kartı · 5 TARIF5_<palet>_05.jpg
KİTAP: 1-4 aynı · 5 TEK satış sayfası: ya KK5_<palet>_05.jpg (e-kitaplar + %20; yapay zeka gününde KK5AI_) ya YB5_<palet>_05.jpg
(Kalabalığa Kokteyl). İkisi AYNI postta olmaz (Enes). Yapay zeka günü -> kitaplar, diğer KİTAP karuselleri -> yilbasi.
Hazır son sayfalar: kalabaliga-kokteyl/kisa/. Yeniden üretmek: python3 kk_kisa.py
Kullanım:  import kk_kisa as K; K.setup("tarif"|"kitap")  # kk.TOTAL'ı ayarlar
           K.parts_page(P, [(art, "PROSECCO", "kuru olanı seç; ..."), ...], "HG_02.jpg")
           K.story_page(P, ["EZME,", "ŞAPLAK AT."], art, [(metin, 0), (vurgu, 1)], "HG_03.jpg")
           recipe_page(P, pal, ad, malzemeler, not1, not2, "HG_04.jpg", idx=4)
           K.finish(pal, "kitap", "HG", ai=True)  # son sayfaları kopyalar
"""
import os, shutil, sys
import kk
from bold import *

REPO = "/home/claude/kk-gorseller/kalabaliga-kokteyl/kisa/"
DISC_COLS = [(242, 140, 110), (246, 196, 84), (236, 226, 200)]


def setup(kind):
    kk.TOTAL = 5


def wrap(d, text, f, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) > maxw and cur:
            lines.append(cur); cur = w
        else:
            cur = t
    if cur: lines.append(cur)
    return lines


def parts_page(P, parts, out, title=("İÇİMDE", "ÜÇ PARÇA VAR."), seed=70):
    """2. sayfa: 3 malzeme tek sayfada; her satırda renkli daire + çizim, sağda ad + kısa not"""
    img = bg(P, seed)
    header(img, P, 2, "MALZEMELER")
    d = ImageDraw.Draw(img)
    f = F(BEBAS, 132)
    for i, ln in enumerate(title):
        d.text((MX, (150 + i * 128) * S), ln, font=f, fill=P["emph_text"] if i == len(title) - 1 else P["text"])
    fn, fb = F(BEBAS, 70), F(FIRA, 38)
    for i, (art, name, note) in enumerate(parts):
        cy = (585 + i * 268) * S; cx = 190 * S
        disc(img, P, cx, cy, 112 * S, 255, DISC_COLS[i % 3])
        place(img, art, cx, cy, 0, True, 250, 230)
        d = ImageDraw.Draw(img)
        tx = 350 * S
        fn_ = fn
        while d.textlength(name, font=fn_) > W - MX - tx: fn_ = F(BEBAS, fn_.size // S - 4)
        d.text((tx, cy - 100 * S), name, font=fn_, fill=P["text"])
        for j, ln in enumerate(wrap(d, note, fb, W - MX - tx)[:3]):
            d.text((tx, cy - 18 * S + j * 50 * S), ln, font=fb, fill=P["text"])
    save(img, out)


def story_page(P, big, art, parts, out, disc_col=(236, 226, 200), rot=0, idx=3):
    img = bold_page(P, idx, None, big, art, (540, 715), rot, (700, 715), parts, 74, disc_col)
    save(img, out)


def finish(pal, kind, prefix, ai=False, son=None):
    """Enes, 6 Aralık: KİTAP karuselinde e-kitaplar (%20) ile Kalabalığa Kokteyl AYNI postta olmaz.
    son="kitaplar": 5. sayfa e-kitaplar + %20 (yapay zeka gününde KK5AI_) · son="yilbasi": 5. sayfa Kalabalığa Kokteyl.
    Varsayılan: yapay zeka günü -> kitaplar, diğer günler -> yilbasi (KİTAP karuselleri gün gün dönüşümlü olur)."""
    if kind == "tarif":
        shutil.copy(REPO + f"TARIF5_{pal}_05.jpg", f"{prefix}_05.jpg")
        return
    son = son or ("kitaplar" if ai else "yilbasi")
    if son == "kitaplar":
        shutil.copy(REPO + (f"KK5AI_{pal}_05.jpg" if ai else f"KK5_{pal}_05.jpg"), f"{prefix}_05.jpg")
    else:
        shutil.copy(REPO + f"YB5_{pal}_05.jpg", f"{prefix}_05.jpg")


def build_endings(out=REPO):
    """kısa düzenin hazır son sayfaları"""
    import kk_yilbasi as Y
    os.makedirs(out, exist_ok=True)
    for pal in ("bordo", "komur"):
        Y.tarif_page(pal, out + f"TARIF5_{pal}_05.jpg", num="5/5")
        Y.promo_page(pal, out + f"YB5_{pal}_05.jpg", num="5/5")
        kk.TOTAL = 5; kk.BOOKS_IDX = 5
        for ai in (False, True):
            kk.AI_LINE = ai
            tag = "KK5AI" if ai else "KK5"
            kk.render(pal, "_tmp_" + tag)
            shutil.move(f"_tmp_{tag}_08.jpg", out + f"{tag}_{pal}_05.jpg")
            for i in range(1, 8):
                p = f"_tmp_{tag}_0{i}.jpg"
                if os.path.exists(p): os.remove(p)
        kk.AI_LINE = False; kk.BOOKS_IDX = None; kk.TOTAL = 8


if __name__ == "__main__":
    build_endings()
    print("ok")
