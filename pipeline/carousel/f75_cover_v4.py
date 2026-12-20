"""French 75 (bordo, #9) – sadeleştirilmiş kapak v4."""
from kk4 import *
P = PALETTES["bordo"]
CH = (240, 214, 130)
img = bg(P, 91)
# calmer backdrop: one lemon wheel, lower and further right
backdrop_wheel(img, LEMON_D, (250, 244, 214), LEMON, LEMON_L, cx=900, cy=1080, R=360, n=8, alpha=1.0)
g = art_flute(CH, k=1.0, twist=False)
g = g.resize((int(g.width * .7), int(g.height * .7)), Image.LANCZOS)
sh = Image.new("RGBA", g.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 150), (0, 0), g); sh = sh.filter(ImageFilter.GaussianBlur(16 * S))
gx, gy = 380 * S, 610 * S
img.alpha_composite(sh, (gx + 16 * S, gy + 22 * S)); img.alpha_composite(g, (gx, gy))
rimx, rimy = 380 + 230 * .7, 610 + 120 * .7
d = ImageDraw.Draw(img)
# lemon peel being twisted over the rim, oil mist falling in
pl = Image.new("RGBA", img.size, (0, 0, 0, 0)); pd = ImageDraw.Draw(pl)
px, py = rimx + 150, rimy - 10
pd.rounded_rectangle(((px - 95) * S, (py - 30) * S, (px + 95) * S, (py + 30) * S), 30 * S, fill=LEMON_D)
pd.rounded_rectangle(((px - 85) * S, (py - 20) * S, (px + 85) * S, (py + 20) * S), 22 * S, fill=LEMON)
pl = pl.rotate(-28, center=(px * S, py * S), resample=Image.BICUBIC)
psh = Image.new("RGBA", img.size, (0, 0, 0, 0)); psh.paste((0, 0, 0, 140), (0, 0), pl); psh = psh.filter(ImageFilter.GaussianBlur(10 * S))
img.alpha_composite(psh, (10 * S, 14 * S)); img.alpha_composite(pl)
d = ImageDraw.Draw(img)
for (x, y, r) in [(rimx + 70, rimy - 10, 8), (rimx + 40, rimy + 5, 6), (rimx + 95, rimy + 15, 6), (rimx + 55, rimy - 35, 5)]:
    d.ellipse(((x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S), fill=(255, 238, 150))
motion(d, int(px + 115), int(py + 20), P["emph_text"], angs=(-0.5, 0.0, 0.5))
bubble(img, "BEN FRENCH 75.", "BENİ BİR SAVAŞ TOPUNA", "BENZETTİLER.", (150, 90, 30), (170, 50, 50), tilt=2)
cover_footer(img, P, 9, "FRENCH 75")
save_cover(img, "F75_01_v4.jpg")
print("ok")
