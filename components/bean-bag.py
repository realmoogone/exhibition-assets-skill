import math
from exkit import *
from exkit.forms import curve

META = dict(
    zh="懒人沙发", en="bean bag", category="seating", mount="floor",
    tags=["懒人沙发", "豆袋", "沙发", "休闲", "儿童", "坐垫", "bean bag"],
    locked="Soft form; the dent follows the size.",
    params=dict(
        diameter=L(850, 400, 1600, "直径", "diameter"),
        height=L(700, 250, 1300, "高", "height"),
        type=E("seat", ["seat", "pouf"], "形式", "form"),
        material=M("fabric"),
    ),
    presets={"seat": {}, "pouf": dict(type="pouf", height=380), "kids": dict(diameter=600, height=480, material="#e0a030")},
)

def build(m, p):
    R, H = p.diameter/2, p.height; n = 32; P = [(.75, 0), (.95, .1), (1, .25), (.93, .45), (.75, .62)]+([(.55, .8), (.36, .93), (.12, 1)] if p.type == "seat" else [(.6, .82), (.35, .95), (.06, 1)])
    P = [(.62, 0)]+[(min(1, x), max(.004, z)) for x, z in curve(P, 3)]
    def ring(r, z): s = max(0, z-.42)/.58 if p.type == "seat" else 0; return [(R*r*math.cos(2*math.pi*k/n), R*r*math.sin(2*math.pi*k/n)*(1-.25*s)+R*.5*s, H*z*(1-.12*s*max(0, -math.sin(2*math.pi*k/n)))) for k in range(n)]
    m.loft([ring(r, z) for r, z in P], p.material, "body"); m.parts[-1].crease = -1; L_ = [ring(r*1.004, z) for r, z in P[2:-1]]; [m.tube([q[k] for q in L_], R*.009, p.material, "seams/seam", 6) for k in (2, 8, 14, 19, 24, 29)]; a, b = ring(*P[-1])[0], None; c = ring(P[-1][0], 1); x = sum(v[0] for v in c)/n; y = sum(v[1] for v in c)/n; m.tube([(x-R*.1, y, H*.97), (x, y, H*1.05), (x+R*.1, y, H*.97)], R*.018, p.material, "handle", 8)
