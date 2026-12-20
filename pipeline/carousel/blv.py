"""Boulevardier (bordo, #21): cover + pages 2-8."""
from kk7 import *
P = PALETTES["bordo"]
# ---- cover ----
img = bg(P, 103)
backdrop_wheel(img, OR_RIND, OR_PITH, ORANGE, ORANGE_L, cx=860, cy=1000, R=410)
k = .86
g = art_blv(k=k)
gx, gy = 90, 620
put_cover_glass(img, g, gx, gy)
rimx, rimy = gx + 350 * k, gy + 110 * k
# orange peel being squeezed over the glass: folded peel + oil mist (mid-action)
pe = art_peel(1.0).rotate(-12, expand=True, resample=Image.BICUBIC)
px, py = int(rimx - 10), int(rimy - 145)
put_obj(img, pe, px, py)
d = ImageDraw.Draw(img)
rr = random.Random(8)
ox, oy = px + 150, py + 175
for i in range(34):
    a = rr.uniform(1.6, 2.5); r_ = rr.uniform(30, 170)
    x = ox + r_ * math.cos(a); y = oy + r_ * math.sin(a)
    r = rr.uniform(3, 7)
    d.ellipse(((x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S), fill=(255, 214, 120), outline=INK, width=2 * S)
motion(d, int(px + pe.width / S - 10), int(py + 110), INK, angs=(-0.3, 0.2, 0.7))
bubble(img, "BEN BOULEVARDIER.", "BENİ BARMEN DEĞİL,", "BİR DERGİ SAHİBİ İCAT ETTİ.", (150, 90, 30), (170, 50, 50), tilt=2)
cover_footer(img, P, 21, "BOULEVARDIER")
save_cover(img, "BLV_01.jpg")
# ---- pages 2-6 ----
CREAMD = (236, 226, 200); CORAL = P["emph_text"]; ORC = (250, 170, 60)
pages = [
    (2, "PARÇA 1/3 · BURBON", ["İLK PARÇAM:", "BURBON."], art_bottle((206, 120, 40), glass=(236, 222, 200), label="BURBON", cap=(30, 22, 18), h=640), (540, 715), -8, (690, 715), ORC,
     [("Çoğu mısırdan yapılan, vanilyalı bi Amerikan viskisi.", 0), ("Çavdar viskisiyle yaparsan daha baharatlı olurum.", 1)]),
    (3, "PARÇA 2/3 · CAMPARI", ["İKİNCİ PARÇAM:", "CAMPARI."], art_bottle((200, 30, 40), glass=(214, 224, 220), label="CAMPARI", cap=(40, 30, 26), h=640), (540, 715), 6, (660, 715), CREAMD,
     [("Kırmızı ve acı bi İtalyan likörü.", 0), ("Negroni'yle ortak noktamız o.", 1)]),
    (4, "PARÇA 3/3 · TATLI VERMUT", ["ÜÇÜNCÜ PARÇAM:", "TATLI VERMUT."], art_bottle((110, 40, 30), glass=(150, 110, 90), label="VERMUT", cap=(196, 160, 80), h=640), (540, 715), -5, (690, 715), CORAL,
     [("Otlarla tatlandırılmış bi şarap; Campari'nin acısını yumuşatır.", 0), ("Açtıktan sonra buzdolabında sakla.", 1)]),
    (5, None, ["PARİS, 1927.", "BİR DERGİ."], art_magazine(), (540, 720), -4, (700, 715), CREAMD,
     [("Erskine Gwynne, Paris'te yaşayan Amerikalı bi yazardı.", 0), ("\"Boulevardier\" adlı bi dergi çıkarıyordu.", 1)]),
    (6, None, ["ADIMI", "DERGİDEN ALDIM."], art_barbook(), (540, 715), 3, (690, 715), ORC,
     [("Barmen Harry MacElhone'un 1927'de çıkan kitabında beni Gwynne'in kokteyli diye yazdılar.", 0), ("Adımı da onun dergisinden aldım.", 1)]),
]
run_pages(P, "BLV", pages)
recipe_page(P, "bordo", "BOULEVARDIER", ["Burbon (ya da çavdar viskisi)", "Campari", "Tatlı vermut", "Buz", "Portakal kabuğu (süs)"],
            "Çalkalama; buzla 30 saniye karıştırıp taze buzlu", "bardağa süz, kabuğun yağını üstüne sık.", "BLV_07.jpg", "BLV_08.jpg")
print("ok")
