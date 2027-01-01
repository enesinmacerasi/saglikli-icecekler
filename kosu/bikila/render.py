"""Pace & Patience - Abebe Bikila (video agirlikli). Ignoramus uzun format (arsiv film, sinema bandi, yer/tarih etiketi, sik plan) + Berke yazi, turuncu.
python3 render.py out.mp4 | python3 render.py /tmp/x 1 5.4 ...   (test kareleri)"""
import os, sys, json, subprocess, numpy as np, cv2
from PIL import Image as PI, ImageDraw
import berke
HERE = os.path.dirname(os.path.abspath(__file__)); H_ = os.path.join(HERE, "ham"); C_ = os.path.join(HERE, "cache"); os.makedirs(C_, exist_ok=True)
W, H, FPS = 1080, 1920, 30
PH, PY = 1440, 230                     # goruntu penceresi (ust/alt sinema bandi)
LEAD = 0.15; END_EXTRA = 2.2
AL = json.load(open(os.path.join(HERE, "bikila_align.json"))); CFG = json.load(open(os.path.join(HERE, "bikila.json")))
TXT = " ".join(CFG["sahneler"]); WT = []; i = 0
for w in TXT.split(" "):
    WT.append((w, AL["character_start_times_seconds"][i] + LEAD, AL["character_end_times_seconds"][i + len(w) - 1] + LEAD)); i += len(w) + 1
def T(k): return WT[k][1]
VOICE_END = json.load(open(os.path.join(HERE, "bikila_sc.json")))[-1][1]
END = VOICE_END + END_EXTRA
B, HB, AY, AV, RO, AM = "bk_bikila1964.mpeg", "bk_habesistan.mp4", "bk_ayakkabi.mp4", "bk_avrupa.mp4", "bk_roma1960.mp4", "bk_ameliyat.mp4"
PX, MK = "bk_px_ciplak.mp4", "bk_mk_ayak.mp4"
# (baslangic kelimesi, kaynak, giris sn, x merkezi 0-1, kirp genisligi carpani, [hiz]) ; foto: ("f", dosya, (x,y,w)->(x,y,w))
SHOTS = json.load(open(os.path.join(HERE, "planlar.json")))
for s in SHOTS: s["t"] = 0.0 if s["k"] == 0 else T(s["k"]) + s.get("ofs", 0) - 0.06
for a, b in zip(SHOTS, SHOTS[1:] + [{"t": VOICE_END}]): a["d"] = b["t"] - a["t"]

def klip(s, n):
    """kaynagi 3:4 pencereye kirpip tek tona ceker; n kare dondurur (gri)."""
    f, t0, x, z, hiz = s["src"], s["in"], s.get("x", .5), s.get("z", 1.0), s.get("hiz", 1.0)
    key = f"{f}_{t0}_{x}_{z}_{s.get('y',.5)}_{hiz}_{n}.npy".replace("/", "_"); p = os.path.join(C_, key)
    if os.path.exists(p): return np.load(p, mmap_mode="r")
    pre = {B: "bwdif=1:1,crop=iw-40:ih-16,", RO: "crop=ih*4/3-50:ih-40,", HB: "crop=iw-30:ih-24,", AV: "crop=iw-44:ih-36,", AY: "crop=iw-20:ih-16,", AM: "crop=iw-36:ih-30,"}.get(f, "")
    sar = "scale=iw*sar:ih,setsar=1," 
    vf = f"{pre}{sar}setpts=PTS/{hiz},fps={FPS},hqdn3d=3:2:5:4,crop='min(iw,ih*3/4)/{z}':'min(ih,iw*4/3)/{z}':'(iw-ow)*{x}':'(ih-oh)*{s.get('y',.5)}',scale=594:792:flags=lanczos,format=gray"
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t0), "-t", str(n / FPS * hiz + .5), "-i", os.path.join(H_, f), "-vf", vf, "-frames:v", str(n), "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.uint8).reshape(-1, 792, 594).copy()
    if len(a) < n: a = np.concatenate([a, np.repeat(a[-1:], n - len(a), 0)])
    lo, hi = np.percentile(a[:: max(1, n // 8)], (1, 99)); a = np.clip((a.astype(np.float32) - lo) / max(hi - lo, 1), 0, 1) ** s.get("g", 1.12)
    a = (a * 235 + 6).astype(np.uint8); np.save(p, a); return a

def foto(name):
    im = cv2.imread(os.path.join(H_, name + ".jpg"), 0)
    im = cv2.createCLAHE(1.6, (6, 6)).apply(im); return im
FC = {}
def foto_kare(s, u):
    im = FC.setdefault(s["foto"], None)
    if im is None: im = FC[s["foto"]] = foto(s["foto"])
    a, b = s["a"], s["b"]; e = u * u * (3 - 2 * u) if s.get("yumusak", 1) else u
    x, y, w = [p + (q - p) * e for p, q in zip(a, b)]; ih, iw = im.shape; ww = w * iw; hh = ww * 4 / 3
    if hh > ih: hh = ih; ww = hh * 3 / 4
    x0 = min(max(x * iw - ww / 2, 0), iw - ww); y0 = min(max(y * ih - hh / 2, 0), ih - hh)
    M = np.array([[W / ww, 0, -x0 * W / ww], [0, PH / hh, -y0 * PH / hh]], np.float32)
    return cv2.warpAffine(im, M, (W, PH), flags=cv2.INTER_AREA if ww > W else cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)

yy, xx = np.mgrid[0:PH, 0:W].astype(np.float32)
VIG = np.clip(1.06 - .55 * (((xx / W - .5) / .78) ** 2 + ((yy / PH - .5) / .80) ** 2), .35, 1)
VIG *= 1 - .38 * np.clip((yy - 960) / 330, 0, 1)      # altyazi zemini
rng = np.random.default_rng(7); GR = [cv2.GaussianBlur(rng.normal(0, 1, (PH // 2, W // 2)).astype(np.float32), (0, 0), .8) for _ in range(8)]
GR = [cv2.resize(g, (W, PH)) * 9 for g in GR]
TON = np.array([.93, .985, 1.03], np.float32)          # hafif sicak film tonu (BGR)

def zoom(g, z, blur=0):
    if z > 1.0005:
        w, h = g.shape[1], g.shape[0]; M = np.array([[z, 0, (1 - z) * w / 2], [0, z, (1 - z) * h / 2]], np.float32); g = cv2.warpAffine(g, M, (w, h), flags=cv2.INTER_LINEAR)
    if blur > .4: g = cv2.GaussianBlur(g, (0, 0), blur)
    return g

KL = {}
def ham_kare(i, t):
    s = SHOTS[i]; lt = t - s["t"]; u = min(max(lt / s["d"], 0), 1)
    if "foto" in s: return foto_kare(s, u)
    n = int(s["d"] * FPS) + 4
    if i not in KL:
        for k in [k for k in KL if k < i - 1]: KL.pop(k)
        KL[i] = klip(s, n)
    g = np.array(KL[i][min(int(lt * FPS + .5), n - 1)])
    g = cv2.resize(g, (W, PH), interpolation=cv2.INTER_CUBIC)
    g = cv2.addWeighted(g, 1.45, cv2.GaussianBlur(g, (0, 0), 3.2), -.45, 0)
    return g

def isle(g, n):
    f = g.astype(np.float32) * VIG * (1 + .018 * np.sin(n * 2.1) + .012 * np.sin(n * 5.3)) + GR[n % 8]
    return f

# isim: kosan adamin arkasinda
MASKS = None; IS = next(i for i, s in enumerate(SHOTS) if s.get("isim"))
def maskeler():
    global MASKS
    p = os.path.join(C_, f"isim_maske_{SHOTS[IS]['in']}_{SHOTS[IS].get('x')}.npy")
    if os.path.exists(p): MASKS = np.load(p); return
    from rembg import remove, new_session
    ses = new_session("u2net_human_seg"); s = SHOTS[IS]; n = int(s["d"] * FPS) + 4; a = klip(s, n); out = []
    for g in a: out.append(np.array(remove(PI.fromarray(cv2.cvtColor(np.array(g), cv2.COLOR_GRAY2RGB)), session=ses, only_mask=True)))
    m = np.stack(out).astype(np.float32); m[1:-1] = (m[:-2] + 2 * m[1:-1] + m[2:]) / 4; MASKS = m.astype(np.uint8); np.save(p, MASKS)
def _yaz(d, txt, k, x, y, gen, t):
    f = berke.font(200, 900); px = int(200 * gen / sum(f.getlength(c) - 6 for c in txt)); f = berke.font(px, 900)
    for j, c in enumerate(txt):
        u = min(1, max(0, (t - T(k) + .05 - j * .04) / .3)); e = 1 - (1 - u) ** 3
        if u > 0: d.text((x, y + (1 - e) * 110), c, font=f, fill=int(255 * min(1, u * 2)), anchor="ls")
        x += f.getlength(c) - px * .03
def isim_katman(t, on):
    L = PI.new("L", (W, PH), 0); d = ImageDraw.Draw(L)
    if on: _yaz(d, "BİKİLA", 15, 60, 1010, 980, t)        # gogsunde, onunde
    else: _yaz(d, "ABEBE", 14, 560, 440, 465, t)          # yuzunun arkasindan cikar
    return np.array(L).astype(np.float32) / 255

# altyazi
YAZ = {"Kırk": "42", "beş": None}
W2 = [(w, a, b) for w, a, b in WT]
def birlestir(i, j, txt): W2[i] = (txt, W2[i][1], W2[j][2]); [W2.__setitem__(q, None) for q in range(i + 1, j + 1)]
birlestir(39, 41, "42 kilometreyi"); birlestir(47 + 1, 50, "500 metre")
W3 = [w for w in W2 if w]
def parcala():
    res, buf = [], []
    for w in W3:
        buf.append(w)
        if w[0][-1] in ".!?," or len(buf) >= 3: res.append(buf); buf = []
    out = []
    for i, b in enumerate(res):
        t1 = res[i + 1][0][1] if i + 1 < len(res) else VOICE_END
        ws = [x[0] for x in b]; k = (len(ws) + 1) // 2
        out.append((" ".join(ws[:k]) + "|" + " ".join(ws[k:]), b[0][1] - .04, t1 - .04))
    return out
CAP = [(np.array(berke.ifade(t, 1440, px=62)), a, b) for t, a, b in parcala()]
VUR = [(["çıplak", "ayakla"], [T(28), T(29)], T(31) - .1, 640), (["dünya", "rekoru"], [T(69), T(70)], T(72) - .1, 1230),
       (["4 dakikadan", "fazla"], [T(86), T(88)], T(91) - .1, 1230), (["mesele", "ayakkabı", "değilmiş"], [T(105), T(106), T(107)], VOICE_END, 1230)]
ET = [("ROMA · 1960", 19, 31), ("TOKYO · 1964", 0, 13), ("TOKYO · 1964", 72, 98), ("ROMA", 39, 55), ("ETİYOPYA · 1935–36", 55, 64), ("ROMA · 1960", 64, 72)]
def etiket(txt, t, t0, t1):
    n = int((t - t0) / .045) + 1; s = txt[:n]; f = berke.font(40, 600); iz = 12
    w = sum(f.getlength(c) + iz for c in txt) - iz; L = PI.new("RGBA", (W, PY)); d = ImageDraw.Draw(L); x = (W - w) / 2; a = int(255 * min(1, max(0, (t1 - t) / .25)))
    for c in s: d.text((x, 150), c, font=f, fill=(255, 255, 255, a)); x += f.getlength(c) + iz
    return np.array(L)
def paste(fr, L, y0=0):
    al = L[..., 3:4].astype(np.float32) / 255; h = L.shape[0]; r = fr[y0:y0 + h].astype(np.float32); fr[y0:y0 + h] = (r * (1 - al) + L[..., :3][..., ::-1] * al).astype(np.uint8); return fr

LOGO = cv2.imread("/mnt/user-data/uploads/496cdd36-image.png")
def son():
    g = LOGO.max(2); ys, xs = np.where(g > 40); c = LOGO[max(ys.min() - 20, 0):ys.max() + 20, max(xs.min() - 20, 0):xs.max() + 20]; lw = 720; lh = int(c.shape[0] * lw / c.shape[1]); c = cv2.resize(c, (lw, lh), interpolation=cv2.INTER_AREA)
    fr = np.full((H, W, 3), 11, np.uint8); y = 860 - lh // 2; x = (W - lw) // 2; fr[y:y + lh, x:x + lw] = np.maximum(fr[y:y + lh, x:x + lw], c)
    return paste(fr, np.array(berke.ifade("Kaydet ve|takip etmeyi unutma", y + lh + 150, px=58)))
SON = son()

def frame(t):
    n = int(t * FPS + .5)
    if t >= VOICE_END:
        u = min(1, (t - VOICE_END) / .25); return (SON * u + np.full_like(SON, 11) * (1 - u)).astype(np.uint8)
    i = max(k for k, s in enumerate(SHOTS) if s["t"] <= t + 1e-6); s = SHOTS[i]; lt = t - s["t"]; u = lt / s["d"]
    g = ham_kare(i, t); z = 1 if "foto" in s else 1 + .05 * u; e = 0
    if i and lt < .2: q = 1 - lt / .2; e = q ** 3; z += .16 * e            # ice cek
    kal = s["d"] - lt
    if kal < .1 and i + 1 < len(SHOTS): z += .10 * (1 - kal / .1) ** 2
    f = isle(zoom(g, z, 9 * e), n); f = np.clip(f, 0, 255)[..., None] * TON
    if s.get("isim"):
        if MASKS is None: maskeler()
        m = zoom(cv2.resize(MASKS[min(int(lt * FPS + .5), len(MASKS) - 1)], (W, PH), interpolation=cv2.INTER_CUBIC), z).astype(np.float32) / 255
        m = np.clip((m - .25) / .5, 0, 1); a = np.maximum(zoom(isim_katman(t, 0), 1 + .05 * u) * (1 - m), zoom(isim_katman(t, 1), 1 + .05 * u))[..., None]
        gl = cv2.GaussianBlur(np.roll(m, (8, 14), (0, 1)), (0, 0), 20); k = np.clip(.98 - .4 * gl + (GR[n % 8] / 160), .3, 1.1)[..., None]
        f = f * (1 - a) + np.array(berke.SARI[::-1], np.float32) * k * a
    fr = np.full((H, W, 3), 8, np.uint8); fr[PY:PY + PH] = np.clip(f, 0, 255).astype(np.uint8)
    for txt, k0, k1 in ET:
        a = .1 if k0 == 0 else T(k0); b = T(k1) - .1
        if a <= t < b: paste(fr, etiket(txt, t, a, b))
    v = [m for m in VUR if m[1][0] - .03 <= t < m[2]]
    if v: l, st, en, y = v[0]; return paste(fr, np.array(berke.vurgu(l, y, t + .05, st, px=132)))
    for L, a, b in CAP:
        if a <= t < b:
            if s.get("isim") and t >= T(14) - .1: return fr
            return paste(fr, L)
    return fr

if __name__ == "__main__":
    if len(sys.argv) > 2:
        for t in sys.argv[2:]: cv2.imwrite(f"{sys.argv[1]}_{t}.png", frame(float(t)))
    else:
        N = int(END * FPS); p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-maxrate", "9M", "-bufsize", "18M", "-pix_fmt", "yuv420p", sys.argv[1]], stdin=subprocess.PIPE)
        for n in range(N): p.stdin.write(frame(n / FPS).tobytes())
        p.stdin.close(); p.wait(); print("ok", N / FPS)
