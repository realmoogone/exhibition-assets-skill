from exkit import *

META = dict(
    zh="排箫", en="panpipes", category="instrument", mount="floor",
    tags=["排箫", "笙箫", "古代乐器", "竹管", "pan flute"],
    locked="Tubes step evenly and lean on two straps.",
    params=dict(
        pipes=N(12, 5, 24, "管数", "pipes"),
        height=L(320, 100, 1500, "最长管", "longest pipe"),
        diameter=L(18, 8, 60, "管径", "pipe diameter"),
        stand=B(True, "支架", "stand"),
        material=M("bamboo"),
    ),
    presets={"display": {}, "loose": dict(stand=False), "wall-size": dict(height=1200, pipes=18, diameter=45)},
)

def build(m, p):
    n, d, H = p.pipes, p.diameter, p.height; W = n*d; b = H*.1 if p.stand else 0
    for i in range(n): h = H*(1-.62*i/(n-1)); m.prism(circle(d/2-.2, 12, (i-(n-1)/2)*d, 0), b+H-h, b+H, p.material, "pipes/pipe", "xy", [circle(d*.36, 12, (i-(n-1)/2)*d, 0)])
    for z in (.12, .27): [m.box(0, s*(d/2+2), b+H*(1-z), W*1.01, 4, H*.045, "red", "straps/strap") for s in (-1, 1)]
    if p.stand: m.box(0, 0, 0, W*1.2, max(60, H*.35), b*.5, "wood_dark", "stand/base"); m.box(-W*.32, d/2+8, b*.5, d*.5, 8, H*.72, "wood_dark", "stand/post"); m.box(W*.32, d/2+8, b*.5, d*.5, 8, H*.8+b*.5-H*.04, "wood_dark", "stand/post"); m.box(-W*.32, 0, b*.5, W*.3, d*1.6, b*.5, "wood_dark", "stand/rest")
