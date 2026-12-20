"""Whiskey Sour (bordo, #13): cover + pages 2-8."""
from kk5 import *
P = PALETTES["bordo"]
# ---- cover ----
img = bg(P, 91)
backdrop_wheel(img, ORANGE_D, (255, 236, 200), ORANGE, ORANGE_L, cx=900, cy=1000, R=410, n=9)
k = .78
g = art_sour(k)
sh = Image.new("RGBA", g.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 160), (0, 0), g); sh = sh.filter(ImageFilter.GaussianBlur(16 * S))
gx, gy = 230, 560
img.alpha_composite(sh, ((gx + 16) * S, (gy + 22) * S)); img.alpha_composite(g, (gx * S, gy * S))
d = ImageDraw.Draw(img)
# flying foam flecks + motion lines: foam spilling over
for (x, y, r) in [(gx + 700 * k, gy + 120 * k, 14), (gx + 740 * k, gy + 190 * k, 10), (gx + 40 * k, gy + 90 * k, 12), (gx + 10 * k, gy + 160 * k, 8)]:
    d.ellipse(((x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S), fill=FOAM)
motion(d, int(gx + 690 * k), int(gy + 300 * k), P["emph_text"], angs=(-0.4, 0.1, 0.6))
bubble_emoji(img, "BEN WHISKEY SOUR.", "İÇİMDE ÇİĞ", "YUMURTA VAR", (150, 90, 30), (170, 50, 50), "😱", tilt=2)
cover_footer(img, P, 13, "WHISKEY SOUR")
save_cover(img, "WS_01.jpg")
# ---- pages 2-6 ----
CREAMD = (240, 226, 200); CORAL = (242, 160, 130); GOLD = (230, 180, 90)
pages = [
    (2, "PARÇA 1/3 · BOURBON", ["İLK PARÇAM:", "BOURBON."], art_bottle((196, 120, 40), glass=(220, 176, 116), label="BOURBON", cap=(40, 30, 26), round_=True, h=600), (540, 715), -8, (690, 715), CREAMD,
     [("Çoğunlukla mısırdan yapılan bi Amerikan viskisi.", 0), ("Bana vanilyalı bi sıcaklık verir; bulamazsan başka bi viski de olur.", 1)]),
    (3, "PARÇA 2/3 · LİMON", ["İKİNCİ PARÇAM:", "LİMON."], art_wheel(LEMON_D, LEMON, LEMON_L, pith=(250, 244, 214), seg=9), (560, 715), 10, (660, 715), GOLD,
     [("Adımdaki 'sour', yani ekşi, ondan gelir.", 0), ("Taze sık; şişe limon suyunun tadı bende hemen belli olur.", 1)]),
    (4, "PARÇA 3/3 · YUMURTA AKI", ["ÜÇÜNCÜ PARÇAM:", "YUMURTA AKI."], art_egg(), (540, 715), 0, (690, 715), CORAL,
     [("Çiğ kullanılır, o yüzden taze olsun.", 0), ("İsteğe bağlı ama farkı büyük.", 1)]),
    (5, None, ["1870,", "WISCONSIN."], art_paper("PLAIN DEALER", "1870", "WHISKEY SOUR"), (540, 720), -4, (700, 715), CREAMD,
     [("Çoğu kaynağa göre adımın geçtiği en eski yazı: 1870, bi Wisconsin gazetesi.", 0), ("Viski, limon, şeker: ekşi ve dengeli bi üçlü.", 1)]),
    (6, None, ["TAT DEĞİL,", "KÖPÜK VERİR."], art_shake_scene(), (540, 715), 0, (690, 715), GOLD,
     [("Yumurta akıyla yapılan hâlime bazen 'Boston Sour' denir.", 0), ("Sertçe çalkalanınca tadını hissetmezsin; geriye ipeksi bi köpük kalır.", 1)]),
]
run_pages(P, "WS", pages)
recipe_page(P, "bordo", "WHISKEY SOUR", ["Bourbon viski", "Taze limon suyu", "Şeker şurubu", "Yumurta akı (isteğe bağlı)", "Portakal dilimi ve kiraz (süs)"],
            "Yumurta akıyla önce buzsuz çalkala,", "sonra buzla tekrar: köpük daha yoğun olur.", "WS_07.jpg", "WS_08.jpg")
print("ok")
