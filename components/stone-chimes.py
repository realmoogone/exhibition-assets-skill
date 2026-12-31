import math
from exkit import *
from exkit.forms import curve

META = dict(
    zh="编磬", en="stone chimes", category="instrument", mount="floor",
    tags=["编磬", "磬", "礼乐", "编钟", "出土文物", "古代乐器", "chimes"],
    locked="Bent stones with a real cord hole shrink evenly from left to right; lacquered frame with bronze fittings.",
    params=dict(
        stones=N(8, 1, 16, "每排磬数", "stones per row"),
        rows=N(2, 1, 3, "排数", "rows"),
        length=L(2600, 800, 6000, "架长", "frame length"),
        height=L(1700, 700, 3000, "架高", "frame height"),
        material=M("wood_red", "架", "frame"),
        stone=M("stone", "磬", "stones"),
    ),
    presets={"double": {}, "single": dict(rows=1, height=1100), "long": dict(stones=12, length=4200), "one": dict(stones=1, rows=1, length=900, height=1100)},
)

def build(m, p):
    W, H = p.length, p.height; s = 80; X = W/2-s/2; sq = lambda x, a, c, z: [(x-a, -c, z), (x+a, -c, z), (x+a, c, z), (x-a, c, z)]
    for i in (-1, 1):
        x = i*X; d = H*.17; m.loft([sq(x, s*.95, d, 0), sq(x, s*.95, d, 38), sq(x, s*.80, d*.92, 46), sq(x, s*.72, d*.62, 88), sq(x, s*.60, s*.62, 120)], "stone", "frame/foot"); m.box(x, 0, 120, s, s, H-124, p.material, "frame/post"); m.box(x, 0, 120, s+10, s+10, 60, "bronze", "frame/sleeve"); m.box(x, 0, H-52, s+10, s+10, 52, "bronze", "frame/sleeve")
        m.lathe([(s*.44, H), (s*.44, H+12), (s*.26, H+22), (s*.30, H+34), (s*.50, H+58), (s*.52, H+74), (s*.36, H+98), (s*.12, H+114), (1, H+120)], x, 0, "bronze", "frame/finial", 20)
    for r in range(p.rows):
        zt = 60+(H-60)*(r+1)/p.rows-150; m.box(0, 0, zt, W-2*s, 60, 90, p.material, "frame/beam"); m.box(0, -31.5, zt+12, W-2*s-60, 5, 9, "rope", "frame/line"); m.box(0, -31.5, zt+69, W-2*s-60, 5, 9, "rope", "frame/line"); w = (W-2*s)/p.stones
        for i in (-1, 1): m.box(i*(X+s/2+34), 0, zt+4, 68, 56, 82, p.material, "frame/beam-end"); m.box(i*(X+s/2+86), 0, zt-4, 36, 70, 98, "bronze", "frame/beam-cap")
        for i in range(p.stones):
            k = min(w*.90, (H-60)/p.rows*.95)*(1-.45*i/max(1, p.stones-1)); x = -W/2+s+w*(i+.5); t = zt-46; e = max(9, k*.055); hz = t-k*.085
            U = curve([(.36, -.500), (.20, -.335), (.03, -.270), (-.14, -.330), (-.30, -.520)], 4); O = [(0, 0), (-.30-.155, -.335)]+U[::-1]+[(.475, -.300)]
            m.prism([(x+(a)*k, t+b*k) for a, b in O], -e, e, p.stone, "stones/stone", "xz", [[(x+a, hz+b) for a, b in circle(max(k*.018, min(5, k*.032)), 12)]])
            c = max(1.5, k*.0085); m.tube([(x, y*(e+c+1), hz+v) for y, v in ((0, -c*.2), (-.9, 0), (-1, k*.03), (-1, max(k*.09, (zt-hz)*.7)), (0, zt-hz-c*.5), (1, max(k*.09, (zt-hz)*.7)), (1, k*.03), (.9, 0))], c, "rope", "stones/cord", 8, closed=True)
