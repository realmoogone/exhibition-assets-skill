import math
from exkit import *

META = dict(
    zh="天平", en="balance scale", category="lab", mount="surface",
    tags=["天平", "天秤", "秤", "实验", "公平", "法律", "balance", "scale"],
    locked="Pans hang level at any beam angle.",
    params=dict(
        height=L(420, 150, 2500, "高", "height"),
        span=L(400, 150, 2500, "横梁长", "beam length"),
        tilt=N(0, -20, 20, "倾角（度）", "beam tilt"),
        material=M("brass"),
    ),
    presets={"level": {}, "tipped": dict(tilt=12), "giant": dict(height=1800, span=1700)},
)

def build(m, p):
    h, s = p.height, p.span; k = h/420; m.lathe([(90*k, 0), (90*k, 12*k), (50*k, 26*k), (16*k, 40*k), (10*k, 60*k), (10*k, h*.5), (16*k, h*.52), (9*k, h*.55), (8*k, h*.94), (14*k, h*.96), (1, h)], mat=p.material, name="column"); a = math.radians(p.tilt); zb = h*.92
    P = [(-s/2*math.cos(a), -s/2*math.sin(a)), (s/2*math.cos(a), s/2*math.sin(a))]; m.tube([(P[0][0], -12*k, zb+P[0][1]), (0, -12*k, zb+8*k), (P[1][0], -12*k, zb+P[1][1])], 6*k, p.material, "beam", 10, ); m.rod((0, -24*k, zb), (0, 12*k, zb), 9*k, p.material, "pivot")
    r = min(75*k, s*.21); drop = min(h*.6, zb-s/2*abs(math.sin(a))-60*k)
    for x, z in P:
        e = zb+z; b = e-drop; m.lathe([(r*.4, b), (r, b+14*k), (r-2*k, b+14*k), (r*.4, b+3*k)], x, -12*k, p.material, "pans/pan", 28)
        for i in range(3): c = 2*math.pi*i/3+.5; m.rod((x+(r-3*k)*math.cos(c), -12*k+(r-3*k)*math.sin(c), b+13*k), (x, -12*k, e), 1.2*k, p.material, "pans/chain", 6)
