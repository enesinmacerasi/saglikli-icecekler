"""Pace & Patience - Boston 1967 hikaye Reels'i.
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


CH = chunks()
FCAP = font(ANTON, 74)


def caption_img(text):
    text = text.replace("i", "İ").replace("ı", "I").upper()
    d = ImageDraw.Draw(Image.new("L", (1, 1)))
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=FCAP) > 900 and cur: lines.append(cur); cur = w
        else: cur = t
    lines.append(cur)
    lh = 92; im = Image.new("RGBA", (W, lh * len(lines) + 30), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
    for i, l in enumerate(lines):
        x = (W - dr.textlength(l, font=FCAP)) / 2
        dr.text((x, 10 + i * lh), l, font=FCAP, fill=WHITE, stroke_width=6, stroke_fill=(0, 0, 0))
    return np.array(im)


CAPS = [(caption_img(t), a, b) for t, a, b in CH]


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


# ---------- tipografik kartlar ----------
def card(lines, accent_idx=None):
    im = Image.new("RGB", (W, H), BLACK); d = ImageDraw.Draw(im)
    fs = [font(SERIF_I, s) if k == "serif" else font(ANTON, s) for _, s, k in lines]
    bbs = [d.textbbox((0, 0), t, font=f) for (t, _, _), f in zip(lines, fs)]
    gap = 34; tot = sum(b[3] - b[1] for b in bbs) + gap * (len(lines) - 1); y = (H - tot) / 2 - 80
    for (txt, size, kind), f, bb in zip(lines, fs, bbs):
        col = ORANGE if kind in ("serif", "orange") else WHITE
        x = (W - (bb[2] - bb[0])) / 2 - bb[0]
        d.text((x, y - bb[1]), txt, font=f, fill=col); y += bb[3] - bb[1] + gap
    return cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR)


C_FORM = card([("KAYIT FORMU", 60, "white"), ("K. V. SWITZER", 150, "white"), ("kadın mı, erkek mi?", 70, "serif")])
C_TIME = card([("BİTİŞ", 70, "white"), ("4:20", 330, "orange"), ("SAAT : DAKİKA", 50, "white")])
C_1972 = card([("BOSTON MARATONU", 70, "white"), ("1972", 300, "white"), ("kadınlara resmen açılıyor", 66, "serif")])
C_261 = card([("261", 520, "orange")])
C_END = card([("PACE", 190, "white"), ("&", 150, "serif"), ("PATIENCE", 160, "white")])
END_EXTRA = 1.6   # ses bittikten sonra logo karti


def label(fr, text):
    """Yer/tarih etiketi: ince turuncu cizgi + kucuk Anton."""
    im = Image.fromarray(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)); d = ImageDraw.Draw(im); f = font(ANTON, 54)
    x = 80; y = 230
    d.rectangle([x, y + 70, x + 90, y + 76], fill=ORANGE)
    d.text((x, y), text, font=f, fill=WHITE)
    return cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR)


# ---------- sahneler ----------
def S(i): return SC[i]


def scene(i, t):
    a, b = S(i); d = b - a; lt = t - a
    if i == 0:  fr = kenburns(P2, lt, d, (0.50, 0.42, 0.95), (0.48, 0.40, 0.62))   # kanca: yakalama ani
    elif i == 1: fr = kenburns(P3, lt, d, (0.62, 0.35, 0.55), (0.62, 0.30, 0.42))  # Katrin
    elif i == 2: fr = kenburns(P1, lt, d, (0.55, 0.45, 1.0), (0.60, 0.45, 0.85))   # erkek kosucular
    elif i == 3: fr = C_FORM.copy()
    elif i == 4: fr = kenburns(P3, lt, d, (0.62, 0.38, 0.45), (0.62, 0.36, 0.30))  # 261
    elif i == 5: fr = kenburns(P1, lt, d, (0.35, 0.40, 0.60), (0.33, 0.33, 0.42))  # Semple
    elif i == 6: fr = kenburns(P2, lt, d, (0.45, 0.40, 0.55), (0.42, 0.36, 0.40))  # numarayi sokme
    elif i == 7: fr = kenburns(P3, lt, d, (0.40, 0.40, 0.70), (0.30, 0.42, 0.55))  # Tom omuz
    elif i == 8: fr = C_TIME.copy()
    elif i == 9: fr = kenburns(TRIP, lt, d, (0.50, 0.50, 0.50), (0.50, 0.50, 0.62))  # gazeteler
    elif i == 10: fr = C_1972.copy()
    elif t < b: fr = C_261.copy()
    else: fr = C_END.copy()
    if i not in (3, 8, 10, 11):
        fr = vignette(fr)
    if i == 0 and lt < d: fr = label(fr, "BOSTON · 1967")
    return fr


def overlay(fr, t):
    for img, a, b in CAPS:
        if a <= t < b:
            h = img.shape[0]; y0 = 1380
            al = img[..., 3:4].astype(np.float32) / 255
            roi = fr[y0:y0 + h].astype(np.float32)
            fr[y0:y0 + h] = (roi * (1 - al) + img[..., :3][..., ::-1] * al).astype(np.uint8)
            break
    return fr


def frame(t):
    i = max(k for k in range(len(SC)) if SC[k][0] <= t)
    i = min(i, len(SC) - 1)
    fr = scene(i, t)
    # sahne gecisi: 6 karelik siyahtan acilis
    a = SC[i][0]
    if i > 0 and t - a < 0.2: fr = (fr.astype(np.float32) * (0.35 + 0.65 * (t - a) / 0.2)).astype(np.uint8)
    if t < SC[-1][1]: fr = overlay(fr, t)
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
