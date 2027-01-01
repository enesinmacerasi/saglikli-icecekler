"""Pace & Patience - Boston 1967 hikaye Reels'i (Berke yazi stili, turuncu).
Kullanim: python3 render.py cikti.mp4 [kareler...]  (kareler verilirse sadece o saniyelerin PNG'leri)
Marka: siyah zemin, beyaz Anton, turuncu italik serif vurgu (#ff6a1a)."""
import json, sys, os, subprocess
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
LEAD = 0.15
HERE = os.path.dirname(os.path.abspath(__file__))
ANTON = "/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf"
SERIF_I = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Italic.ttf"
BLACK, WHITE, ORANGE = (11, 11, 11), (255, 255, 255), (255, 106, 26)

SC = json.load(open(os.path.join(HERE, "boston_sc.json")))
AL = json.load(open(os.path.join(HERE, "boston_align.json")))
TOTAL = SC[-1][1] if isinstance(SC[-1], list) else None


def font(p, s): return ImageFont.truetype(p, s)


# ---------- kelime zamanlari (altyazi) ----------
def words():
    ch, st, en = AL["characters"], AL["character_start_times_seconds"], AL["character_end_times_seconds"]
    out, cur, t0 = [], "", None
    for c, a, b in zip(ch, st, en):
        if c.isspace():
            if cur: out.append((cur, t0 + LEAD, b + LEAD)); cur = ""
        else:
            if not cur: t0 = a
            cur += c; t1 = b
    if cur: out.append((cur, t0 + LEAD, t1 + LEAD))
    return out


WORDS = words()


def chunks():
    """3-4 kelimelik altyazi parcalari, cumle sonunda bolunur."""
    res, buf = [], []
    for w in WORDS:
        buf.append(w)
        if w[0][-1] in ".!?" or (len(buf) >= 2 and w[0][-1] == ",") or len(buf) >= 4:
            res.append(buf); buf = []
    if buf: res.append(buf)
    out = []
    for i, b in enumerate(res):
        t0 = b[0][1]; t1 = res[i + 1][0][1] if i + 1 < len(res) else b[-1][2] + 0.6
        out.append((" ".join(x[0] for x in b), t0, t1))
    return out


import berke
from PIL import Image as PImage
ORANGE_B = berke.SARI

# ekranda gercek yazilis (ses fonetik okuyor)
YAZ = {"Katrin": "Kathrine", "Svitzır.": "Switzer.", "Cok": "Jock", "Sempıl": "Semple", "Sempıl'e": "Semple'a"}
def merge(ws, i, j, txt):
    return ws[:i] + [(txt, ws[i][1], ws[j][2])] + ws[j + 1:]
_W = [(YAZ.get(w, w), a, b) for w, a, b in WORDS]
_W = merge(_W, 105, 108, "261"); _W = merge(_W, 37, 40, "261")
_W[[k for k, w in enumerate(_W) if w[0] == "Dört"][0]] = ("4",) + _W[[k for k, w in enumerate(_W) if w[0] == "Dört"][0]][1:]
WORDS = [w if w[0] != "yirmi" else ("20",) + w[1:] for w in _W]

# anahtar anlar (Berke vurgu, turuncu): (satirlar, satir baslangiclari, bitis, y)
T = {w: None for w in []}
def wt(word, n=1):
    c = 0
    for w in WORDS:
        if w[0].strip(".,") == word:
            c += 1
            if c == n: return w[1]
    raise KeyError(word)
VURGU = [
    (["yarıştan", "atmaya", "çalıştılar"], [wt("yarıştan"), wt("atmaya"), wt("çalıştılar")], SC[0][1], 900),
    (["sadece", "erkeklere", "açık"], [wt("sadece", 2), wt("erkeklere"), wt("açık")], SC[2][1], 900),
    (["K. V.", "SWITZER"], [wt("baş"), wt("harflerini")], SC[3][0] + 2.9, 900),
    (["261"], [wt("261")], wt("yarışa"), 900),
    (["4 saat", "20 dakika"], [wt("4"), wt("20")], wt("bitiş"), 900),
    (["1972"], [wt("Beş")], wt("kadınlara"), 900),
    (["261"], [wt("261", 2)], wt("bugün"), 900),
]

def chunks():
    """2-4 kelimelik Berke ifade parcalari, cumle sonunda bolunur."""
    res, buf = [], []
    for w in WORDS:
        buf.append(w)
        if w[0][-1] in ".!?" or (len(buf) >= 2 and w[0][-1] == ",") or len(buf) >= 3:
            res.append(buf); buf = []
    if buf: res.append(buf)
    out = []
    for i, b in enumerate(res):
        t0 = b[0][1]; t1 = res[i + 1][0][1] if i + 1 < len(res) else b[-1][2] + 0.6
        ws = [x[0].rstrip(".,") for x in b]
        k = (len(ws) + 1) // 2
        out.append((" ".join(ws[:k]) + "|" + " ".join(ws[k:]), t0, t1))
    return out

CH = chunks()
CAP_Y = 1420
CAPS = [(np.array(berke.ifade(t, CAP_Y, px=60)), a, b) for t, a, b in CH]
LABEL = np.array(berke.ifade("Boston|1967", 300, px=46))

# ---------- gorseller ----------
def load(name):
    p = os.path.join(HERE, "foto", name)
    im = cv2.imread(p)
    if im is None:   # fotograf yoksa gri yer tutucu
        im = np.full((1381, 2503, 3), 60, np.uint8)
        cv2.putText(im, name, (80, 700), cv2.FONT_HERSHEY_SIMPLEX, 3, (200, 200, 200), 6)
    g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
    g = cv2.createCLAHE(2.0, (8, 8)).apply(g)
    return cv2.cvtColor(g, cv2.COLOR_GRAY2BGR)


TRIP = load("switzer1967.jpg")
th, tw = TRIP.shape[:2]
# ucluden paneller (oranlar genislige gore)
P1 = TRIP[:, : int(tw * 0.333)]
P2 = TRIP[:, int(tw * 0.335): int(tw * 0.667)]
P3 = TRIP[:, int(tw * 0.669):]
SEMPLE = load("pp_semple1974.jpg")
BURF = load("pp_burfoot1968.jpg")
FIN = load("pp_finish1966.jpg")
SW11 = load("pp_switzer2011.jpg")
LOGO = cv2.resize(cv2.imread("/mnt/user-data/uploads/496cdd36-image.png"), (W, W), interpolation=cv2.INTER_AREA)


def kenburns(img, t, d, box0, box1):
    """img icinde box0'dan box1'e (x,y,w orani 0-1) yumusak zoom, 9:16 kirpar."""
    h, w = img.shape[:2]; u = min(1, max(0, t / d)); u = u * u * (3 - 2 * u)
    bx = [a + (b - a) * u for a, b in zip(box0, box1)]
    cw = bx[2] * w; chh = cw * H / W
    if chh > h: chh = h; cw = chh * W / H
    cx = bx[0] * w; cy = bx[1] * h
    x0 = min(max(cx - cw / 2, 0), w - cw); y0 = min(max(cy - chh / 2, 0), h - chh)
    M = np.array([[W / cw, 0, -x0 * W / cw], [0, H / chh, -y0 * H / chh]], np.float32)
    return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)


def grade(fr):
    # siyah marka dunyasina uyan hafif vinyet + koyulastirma
    yy, xx = np.mgrid[0:H, 0:W]
    return fr


VIG = None


def vignette(fr):
    global VIG
    if VIG is None:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 1.6)) ** 2)
        VIG = np.clip(1.15 - 0.55 * r ** 2, 0.35, 1)[..., None].astype(np.float32)
    return (fr.astype(np.float32) * VIG).astype(np.uint8)


END_EXTRA = 2.2   # ses bittikten sonra logo

def endcard():
    """Reels guvenli alanina gore: logo ust-orta (UI'dan uzak), altinda Berke ifade CTA."""
    g = LOGO.max(axis=2); ys, xs = np.where(g > 40)
    crop = LOGO[max(ys.min() - 20, 0): ys.max() + 20, max(xs.min() - 20, 0): xs.max() + 20]
    lw = 720; lh = int(crop.shape[0] * lw / crop.shape[1])
    crop = cv2.resize(crop, (lw, lh), interpolation=cv2.INTER_AREA)
    fr = np.full((H, W, 3), 11, np.uint8)
    y0 = 860 - lh // 2; x0 = (W - lw) // 2
    fr[y0:y0 + lh, x0:x0 + lw] = np.maximum(fr[y0:y0 + lh, x0:x0 + lw], crop)
    fr = paste(fr, np.array(berke.ifade("Kaydet ve|takip etmeyi unutma", y0 + lh + 150, px=58)))
    return fr

BOT = None
def bottom_dark(fr):
    """altyazi bolgesini hafif koyulastir (okunurluk)."""
    global BOT
    if BOT is None:
        yy = np.arange(H, dtype=np.float32)[:, None, None]
        BOT = np.clip(1 - 0.5 * np.clip((yy - 1150) / 500, 0, 1), 0.5, 1)
        mid = np.exp(-((yy - 900) / 260) ** 2) * 0.25
        BOT = (BOT * (1 - mid)).astype(np.float32)
    return (fr.astype(np.float32) * BOT).astype(np.uint8)

# ---------- sahneler ----------
def S(i): return SC[i]


# ---------- isim: fotografin icinde (Kathrine'in arkasinda / onunde) ----------
MASK3 = cv2.imread(os.path.join(HERE, "foto", "p3_maske.png"), 0)
K3 = 3   # yazi katmani fotograf koordinatinda 3 kat cozunurlukte cizilir
B_ISIM = ((0.575, 0.0, 0.80), (0.560, 0.0, 0.73))   # cy=0 -> ust kenara yasli

def _harfler(txt, x0, x1, y, alttan):
    """x0-x1 arasina (foto px) sigan Inter Black harfler; [(maske, harf sirasi)]."""
    f = berke.font(200, 900); iz = -4
    w = sum(f.getlength(c) + iz for c in txt) - iz
    px = int(200 * (x1 - x0) * K3 / w); f = berke.font(px, 900); iz = -px * 0.02
    return f, px, iz, txt, x0 * K3, y * K3, alttan

def isim_katman(h, t, basla, adim=0.045, sure=0.34):
    f, px, iz, txt, x, y, alttan = h
    hh, ww = MASK3.shape
    L = PImage.new("L", (ww * K3, 420 * K3 if y < 400 * K3 else hh * K3), 0); d = ImageDraw.Draw(L)
    for k, c in enumerate(txt):
        u = min(1, max(0, (t - basla - k * adim) / sure)); e = 1 - (1 - u) ** 3
        if u > 0:
            G = d if u == 1 else d
            G.text((x, y + (1 - e) * alttan * K3), c, font=f, fill=int(255 * min(1, u * 2.2)), anchor="ls")
        x += f.getlength(c) + iz
    out = np.zeros((hh * K3, ww * K3), np.uint8); A = np.array(L); out[:A.shape[0]] = A
    return out

H_AD = _harfler("KATHRINE", 205, 735, 203, 95)     # basin arkasinda, sac harflerin altini orter
H_SOY = _harfler("SWITZER", 215, 725, 715, 60)     # bel hizasinda, onunde
T_AD, T_SOY = wt("Kathrine"), wt("Switzer")

def isim_sahne(lt, d, t):
    h, w = P3.shape[:2]; b0, b1 = B_ISIM
    fr = kenburns(P3, lt, d, b0, b1)
    def esle(m):   # katmani ayni kamera hareketiyle ekrana tasi
        return kenburns(m, lt, d, b0, b1).astype(np.float32) / 255
    kisi = esle(MASK3)
    ad = esle(isim_katman(H_AD, t, T_AD)) * (1 - kisi)
    soy = esle(isim_katman(H_SOY, t, T_SOY))
    lum = cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255
    col = np.array(ORANGE_B[::-1], np.float32)
    out = fr.astype(np.float32)
    # arkadaki yazi: fotograf dokusu + kisinin yaziya dusen golgesi
    golge = cv2.GaussianBlur(np.roll(kisi, (10, 12), (0, 1)), (0, 0), 16)
    doku = lum - cv2.GaussianBlur(lum, (0, 0), 14)
    k1 = np.clip(0.97 + 0.7 * doku - 0.45 * golge, 0.25, 1.15)
    # ondeki yazi: kumasin isigi yaziya gecer
    k2 = np.clip(0.55 + 0.75 * cv2.GaussianBlur(lum, (0, 0), 3) + 0.6 * doku, 0.45, 1.15)
    for a, k in ((ad, k1), (soy, k2)):
        out = out * (1 - a[..., None]) + np.clip(col * k[..., None], 0, 255) * a[..., None]
    return out.astype(np.uint8)


def scene(i, t):
    a, b = S(i); d = b - a; lt = t - a
    if i == 0:  fr = kenburns(P2, lt, d, (0.50, 0.42, 0.95), (0.48, 0.40, 0.62))   # kanca: yakalama ani
    elif i == 1: fr = isim_sahne(lt, d, t)   # Kathrine + isim
    elif i == 2: fr = kenburns(BURF, lt, d, (0.35, 0.45, 0.85), (0.27, 0.42, 0.62))    # Boston, erkek kosucular
    elif i == 3: fr = kenburns(P1, lt, d, (0.20, 0.50, 0.42), (0.20, 0.45, 0.32))  # kayit: numara
    elif i == 4: fr = kenburns(P3, lt, d, (0.62, 0.38, 0.45), (0.62, 0.36, 0.30))  # 261
    elif i == 5: fr = kenburns(SEMPLE, lt, d, (0.40, 0.50, 0.85), (0.30, 0.45, 0.62))  # Jock Semple
    elif i == 6: fr = kenburns(P2, lt, d, (0.45, 0.40, 0.55), (0.42, 0.36, 0.40))  # numarayi sokme
    elif i == 7: fr = kenburns(P3, lt, d, (0.40, 0.40, 0.70), (0.30, 0.42, 0.55))  # Tom omuz
    elif i == 8: fr = kenburns(FIN, lt, d, (0.42, 0.70, 0.40), (0.40, 0.72, 0.28))   # bitis cizgisi
    elif i == 9: fr = kenburns(TRIP, lt, d, (0.50, 0.50, 0.50), (0.50, 0.50, 0.62))  # gazeteler
    elif i == 10: fr = kenburns(FIN, lt, d, (0.40, 0.45, 0.55), (0.60, 0.40, 0.55))    # Boston Maratonu
    elif t < b: fr = kenburns(SW11, lt, d, (0.45, 0.42, 1.0), (0.40, 0.35, 0.78))      # bugun
    else: return C_END.copy()
    return bottom_dark(vignette(fr))


def paste(fr, L, y0=0):
    al = L[..., 3:4].astype(np.float32) / 255; h = L.shape[0]
    roi = fr[y0:y0 + h].astype(np.float32)
    fr[y0:y0 + h] = (roi * (1 - al) + L[..., :3][..., ::-1] * al).astype(np.uint8)
    return fr


C_END = endcard()


def overlay(fr, t):
    v = [m for m in VURGU if m[1][0] <= t < m[2]]
    if v:
        lines, starts, end, y = v[0]
        return paste(fr, np.array(berke.vurgu(lines, y, t, starts, px=150 if len(lines[0]) <= 4 else None)))
    for img, a, b in CAPS:
        if a <= t < b:
            if abs(a - SC[1][0]) < 0.5 and b > T_SOY: return fr   # ismi fotografin icindeki yazi soyluyor
            return paste(fr, img)
    return fr


def frame(t):
    i = max(k for k in range(len(SC)) if SC[k][0] <= t)
    i = min(i, len(SC) - 1)
    fr = scene(i, t)
    # sahne gecisi: 6 karelik siyahtan acilis
    a = SC[i][0]
    if i > 0 and t - a < 0.2: fr = (fr.astype(np.float32) * (0.35 + 0.65 * (t - a) / 0.2)).astype(np.uint8)
    if t < SC[-1][1]: fr = overlay(fr, t)
    if i == 0 and t < SC[0][1]: fr = paste(fr, LABEL)
    if t >= SC[-1][1] and t - SC[-1][1] < 0.2: fr = (fr.astype(np.float32) * (0.35 + 0.65 * (t - SC[-1][1]) / 0.2)).astype(np.uint8)
    return fr


if __name__ == "__main__":
    out = sys.argv[1]; dur = SC[-1][1] + END_EXTRA
    if len(sys.argv) > 2:
        for s in sys.argv[2:]:
            cv2.imwrite(f"{out}_{s}.png", frame(float(s)))
        sys.exit()
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    n = int(dur * FPS)
    for k in range(n):
        ff.stdin.write(cv2.cvtColor(frame(k / FPS), cv2.COLOR_BGR2RGB).tobytes())
    ff.stdin.close(); ff.wait(); print("BITTI", out, n / FPS)
