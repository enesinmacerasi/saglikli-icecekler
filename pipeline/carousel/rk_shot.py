"""SIRALAMA #47 (TARİF, 21 Aralık 12:30): SHOT'LAR: EN HAFİFTEN EN SERTE. Son: TARIF5_bordo. Paylaşımda ölçü YOK.
Baileys %17, Jägermeister %35 (mashed.com/328925) · Kamikaze IBA eşit votka/triple sec/lime, çalkalanır x1.27 -> %21,0 (Difford's %22,06) ·
B-52 %25 (#36 hesabı) · Tekila %38-40 (karekod.org/blog/tekila-alkol-oranlari) · Sek rakı %45 (karekod.org/blog/raki-alkol-oranlari).
Kanca: rakı 45 > tekila 38-40."""
import os, shutil
import kk_kisa as K; K.setup("tarif")
import kk
from kk_formats import *
from rk_kahve import art_b52
OUT = "/home/claude/kk-gorseller/shotlar-hafiften-serte/v1/"
os.makedirs(OUT, exist_ok=True)
kk.TOTAL = 5
KAMI = (24 / (90 * 1.27)) * 100; assert 20.5 < KAMI < 21.5


def art_shot(col, garnish=None):
    """kalın dipli shot bardağı (art_b52 ile aynı gövde, tek renk)"""
    s = S; L = Image.new("RGBA", (int(520 * s), int(700 * s)), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    x0, x1, top, bot = 70 * s, 450 * s, 90 * s, 660 * s; yt, yb = top + 110 * s, bot - 60 * s
    k = lambda y: 40 * s * (y - top) / (bot - top) + 10 * s
    d.polygon([(x0 + k(yt), yt), (x1 - k(yt), yt), (x1 - k(yb), yb), (x0 + k(yb), yb)], fill=col)
    d.ellipse((x0 + k(yt), yt - 18 * s, x1 - k(yt), yt + 18 * s), fill=tuple(min(255, c + 30) for c in col))
    if garnish:
        from bold import art_wheel
        w = art_wheel(*garnish, r=90, seg=8, seed=3); L.alpha_composite(w.crop((0, 0, w.width, w.height // 2 + 4 * S)).rotate(-20, expand=True), (int(290 * s), int(10 * s))); d = ImageDraw.Draw(L)
    d.rectangle((x0 + 40 * s, bot - 60 * s, x1 - 40 * s, bot), fill=(240, 228, 210))
    d.line([(x0, top), (x0 + 40 * s, bot), (x1 - 40 * s, bot), (x1, top)], fill=CREAM, width=int(11 * s)); d.ellipse((x0, top - 24 * s, x1, top + 24 * s), outline=CREAM, width=int(9 * s))
    d.line((x0 + 50 * s, top + 60 * s, x0 + 70 * s, bot - 120 * s), fill=(255, 250, 240), width=int(12 * s))
    return L


g = [art_shot((214, 180, 140)), art_shot((214, 232, 160), ((70, 110, 35), (150, 196, 70), (205, 228, 140))), art_b52(), art_shot((70, 34, 18)), art_shot((232, 182, 84)), art_shot((218, 232, 238))]


def on_bar(a, abv, txt):
    """kapak: bardak, alkol oranı kadar yüksek kırmızı sütunun üstünde"""
    s = S; h = int(820 * s * abv / 45); L = Image.new("RGBA", (a.width, a.height + h - 30 * s), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rectangle((70 * s, a.height - 40 * s, 450 * s, L.height), fill=ACC); L.alpha_composite(a, (0, 0))
    f = F(BEBAS, 150); d = ImageDraw.Draw(L); w = d.textlength(txt, font=f); d.text((260 * s - w / 2, a.height + 20 * s), txt, font=f, fill=(255, 246, 232))
    return L


names = ["BAILEYS", "KAMIKAZE", "B-52", "JÄGERMEISTER", "TEKİLA", "SEK RAKI"]
if __name__ == "__main__":
    rank_cover("SHOT'LAR:", "EN HAFİFTEN EN SERTE", "aynı küçük bardak, bambaşka sertlik", "SEK RAKI, TEKİLADAN SERT.", [on_bar(a, v, x) for a, v, x in zip(g, (17, 21, 25, 35, 39, 45), ("%17", "%21", "%25", "%35", "%38+", "%45"))], names, OUT + "01.jpg", series=47, extra_w=45)
    M = 47.0
    rows = [(1, g[0], "BAILEYS", "YAKLAŞIK %17 ALKOL", 17 / M, "Krema ve İrlanda viskisi. Tatlı ve yumuşak ama şaraptan sert."),
            (2, g[1], "KAMIKAZE", "YAKLAŞIK %21 ALKOL", KAMI / M, "Votka, portakal likörü, lime; buzla çalkalanır. Eriyen buz hafifletir."),
            (3, g[2], "B-52", "YAKLAŞIK %25 ALKOL", 25 / M, "Üç likör kat kat: kahve, krema, portakal. Buz yok, su yok."),
            (4, g[3], "JÄGERMEISTER", "YAKLAŞIK %35 ALKOL", 35 / M, "Alman otlu likörü. Tatlı gelir ama tekilaya çok yakın."),
            (5, g[4], "TEKİLA", "YAKLAŞIK %38-40 ALKOL", 39 / M, "Çoğu şişe bu aralıkta. Listenin en serti sanılır ama değil."),
            (6, g[5], "SEK RAKI", "YAKLAŞIK %45 ALKOL", 45 / M, "Su koymadan içersen listenin en serti. Suyla içilmesi boşuna değil.")]
    rank_page(2, rows[0:2], OUT + "02.jpg"); rank_page(3, rows[2:4], OUT + "03.jpg"); rank_page(4, rows[4:6], OUT + "04.jpg")
    os.chdir(OUT); K.finish("bordo", "tarif", "RK"); shutil.move("RK_05.jpg", "05.jpg")
    print("ok")
