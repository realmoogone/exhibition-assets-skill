import math
from exkit import *
from exkit.forms import curve

META = dict(
    zh="灯泡", en="light bulb", category="lighting", mount="ceiling",
    tags=["灯泡", "白炽灯", "爱迪生", "工业灯", "钨丝灯", "bulb", "edison"],
    locked="Screw base and filament scale with the bulb.",
    params=dict(
        diameter=L(60, 25, 1000, "泡径", "bulb diameter"),
        shape=E("classic", ["classic", "globe", "tube", "pear"], "灯泡形状", "shape"),
        cord=L(150, 0, 5000, "吊线长", "cord length"),
        filament=B(True, "灯丝", "filament"),
    ),
    presets={"classic": {}, "globe": dict(shape="globe", diameter=95), "tube": dict(shape="tube", diameter=32), "pear": dict(shape="pear", diameter=64), "giant": dict(diameter=600, cord=1000)},
)

def build(m, p):
    d = p.diameter; r = d/2; S = {"classic": [(1, 0), (.95, .05), (1.62, .28), (2, .62), (1.95, .95), (1.5, 1.35), (.95, 1.75), (.8, 2)], "globe": [(1, 0), (.9, .09), (1.7, .4), (2, 1), (1.75, 1.5), (1.2, 1.85), (.75, 2.05)], "tube": [(1, 0), (1.05, .10), (1.65, .36), (1.95, .85), (2, 4.5), (1.7, 5), (1, 5.4)], "pear": [(1, 0), (.9, .1), (1.75, .5), (2, 1), (1.8, 1.6), (1.1, 2.6), (.75, 3)]}[p.shape]
    H = S[-1][1]*r; b = min(13.5, r*.42) if d < 150 else r*.42; z0 = -p.cord-b*3.6-H; P = [(max(.5, (0 if i == 0 else a)*r/2), z0+e*r) for i, (a, e) in enumerate(S)]; P = [(max(.4, a), e) for a, e in curve(P, 4)]
    m.lathe(P+[(max(.4, a-max(.6, r*.012)), e+(max(.6, r*.012) if i == len(P)-1 else 0)) for i, (a, e) in enumerate(P[::-1])], mat="glass", name="bulb", n=32); zt = z0+H
    m.lathe([q for i in range(5) for q in ((b, zt+b*.36*i), (b*1.03, zt+b*(.36*i+.09)), (b*1.1, zt+b*(.36*i+.18)), (b*1.03, zt+b*(.36*i+.27)))]+[(b, zt+b*1.8)], mat="metal", name="cap", n=20); m.lathe([(b*1.22, zt+b*1.8), (b*1.32, zt+b*1.85), (b*1.32, zt+b*2.6), (b*1.22, zt+b*2.75), (b*1.05, zt+b*3.05), (b*.55, zt+b*3.35), (b*.5, zt+b*3.6)], mat="dark", name="holder", n=24)
    if p.cord: m.cyl(0, 0, -p.cord, max(2.5, r*.02), p.cord, "metal_black", "cord", n=10)
    if p.filament: f = r*.45; m.cyl(0, 0, z0+H*.45, r*.05, H*.55, "glass", "stem", n=10); n = 6; m.tube([(f*math.cos(math.pi*i/n), f*math.sin(math.pi*i/n)*(1 if i % 2 else .6), z0+H*(.28 if i % 2 else .62)) for i in range(n+1)], max(.5, r*.014), "light", "filament", 6)
