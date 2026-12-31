import math
from exkit import *

META = dict(
    zh="帐篷", en="tent", category="outdoor", mount="floor",
    tags=["帐篷", "露营", "户外", "天幕", "探险", "考察", "tent", "camping"],
    locked="Fabric is one closed skin.",
    params=dict(
        width=L(2200, 800, 6000, "宽", "width"),
        length=L(2800, 800, 9000, "长", "length"),
        height=L(1800, 600, 4500, "高", "height"),
        type=E("ridge", ["ridge", "dome", "bell"], "形式", "type"),
        open=B(True, "门帘打开", "open door"),
        material=M("fabric_warm"),
    ),
    presets={"ridge": {}, "dome": dict(type="dome", height=1300, material="#d9772b"), "bell": dict(type="bell", width=4000, height=2700, material="paper"), "expedition": dict(length=5000, height=2400, width=3200)},
)

def build(m, p):
    W, D, H = p.width, p.length, p.height; t = 14
    if p.type == "ridge":
        a = math.atan2(H, W/2); o = t/math.sin(a); i = t/math.cos(a) if a < 1.5 else t; m.prism([(-W/2, 0), (0, H), (W/2, 0), (W/2-o, 0), (0, H-i), (-W/2+o, 0)][::-1], -D/2, D/2, p.material, "skin", "xz"); m.prism([(W/2-o-2, 0), (0, H-i-2), (-W/2+o+2, 0)], D/2-t, D/2, p.material, "back", "xz")
        for s in (-1, 1): e = W/2-o-4; P = [(s*e, 0), (0, H-i-4), (s*e*.55, 0)] if p.open else [(s*e, 0), (0, H-i-4), (s*2, 0)]; m.prism(P[::s], -D/2, -D/2+t, p.material, "flaps/flap", "xz")
        [m.rod((0, y, 0), (0, y, H-i-6), 16, "wood", "poles/pole") for y in (-D/2+60, D/2-60)]
        for y in (-1, 1): [m.rod((x*W*.25, y*D*.5, H*.5), (x*W*.75, y*D*.62, 0), 4, "rope", "ropes/rope", 6) for x in (-1, 1)]
    elif p.type == "bell":
        n = 16; q = lambda r, z: [(r*W/2*math.cos(2*math.pi*(k+.5)/n), r*D/2*math.sin(2*math.pi*(k+.5)/n), z) for k in range(n)]; m.loft([q(1, 0), q(1, H*.24), q(.5, H*.55), q(.03, H), q(.02, H-30), q(.48, H*.54), q(.985, H*.23), q(.985, 0)], p.material, "skin", closed=True); m.parts[-1].crease = .9999; m.rod((0, 0, 0), (0, 0, H-40), 30, "wood", "pole")
        if p.open: m.prism([(-W*.11, 0), (W*.11, 0), (0, H*.5)], -D/2-6, -D/2+20, "dark", "door", "xz")
        for k in range(0, n, 2): a = 2*math.pi*(k+.5)/n; m.rod((W/2*math.cos(a), D/2*math.sin(a), H*.24), (W*.68*math.cos(a), D*.68*math.sin(a), 0), 4, "rope", "ropes/rope", 6)
    else:
        n = 24; q = lambda e, k=1: [(k*W/2*math.cos(e)*math.cos(2*math.pi*j/n), k*D/2*math.cos(e)*math.sin(2*math.pi*j/n), max(0, k*H*math.sin(e))) for j in range(n)]; E_ = [math.pi/2*j/8 for j in range(8)]+[1.55]; m.loft([q(e) for e in E_]+[q(e, .985) for e in E_[::-1]], p.material, "skin", closed=True); [m.tube([(s*W*.505*math.cos(a)*.707, D*.505*math.cos(a)*.707, H*1.005*math.sin(a)) for a in (math.pi*j/20 for j in range(21))], 9, "metal", "poles/pole", 8) for s in (-1, 1)]
        if p.open: m.prism([(x*W*.2, z*H*.6) for x, z in ((-1, 0), (1, 0), (.9, .6), (.5, .95), (0, 1), (-.5, .95), (-.9, .6))], -D/2-8, -D/2*.8, "dark", "door", "xz")
