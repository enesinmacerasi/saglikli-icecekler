from kk8 import *
from kk7 import art_peel
SIDE = (222, 140, 50); SIDE_L = (244, 176, 90)
SUGAR = (255, 253, 246)


def art_sidecar(k=1.0, peel=True):
    """coupe, amber sidecar, sugar on the OUTER rim only"""
    g = art_coupe(SIDE, k=k)
    s = S * k; d = ImageDraw.Draw(g)
    cx, top, rim = g.width / 2, 120 * s, 330 * s
    rr = random.Random(5)
    # sugar band on the outside of the rim
    for _ in range(420):
        a = rr.uniform(0, math.pi); x = cx + rim * math.cos(a) * rr.uniform(.97, 1.01)
        y = top + 36 * s * math.sin(a) + rr.uniform(0, 34) * s
        r = rr.uniform(3, 6) * s
        d.rectangle((x - r, y - r, x + r, y + r), fill=SUGAR)
    if peel:
        p = art_peel(k * .55).rotate(-20, expand=True, resample=Image.BICUBIC)
        g.alpha_composite(p, (int(cx + rim - p.width * .7), int(top - p.height * .55)))
    return g



def glass():
    return art_sidecar(1.0, peel=False)
