import math
from exkit import *
from exkit.forms import curve

META = dict(
    zh="茶壶", en="teapot", category="props", mount="surface",
    tags=["茶壶", "紫砂", "茶具", "茶", "陶瓷", "teapot"],
    locked="Spout tip is level with the rim.",
    params=dict(
        width=L(150, 60, 1200, "壶身直径", "body diameter"),
        height=L(100, 40, 900, "壶身高", "body height"),
        handle=E("side", ["side", "top"], "壶把：侧把、提梁", "handle: side or overhead"),
        cups=N(0, 0, 8, "茶杯数", "cups"),
        tray=B(False, "茶盘", "tray"),
        material=M("ceramic"),
    ),
    presets={"side": {}, "overhead": dict(handle="top", height=120), "set": dict(cups=4, tray=True), "giant": dict(width=900, height=650)},
)

def build(m, p):
    r, h = p.width/2, p.height; z = 18 if p.tray else 0; f = lambda P: [(a*r, z+b*h) for a, b in P]
    m.lathe(f([(.56, 0), (.58, .02), (.58, .055)]+curve([(.64, .075), (.86, .2), (.985, .38), (1, .5), (.95, .66), (.78, .83), (.60, .925)], 3)+[(.605, .95), (.605, .985), (.58, 1)]), mat=p.material, name="body", n=40)
    m.lathe(f([(.55, 1), (.575, 1.01), (.575, 1.035)]+curve([(.54, 1.055), (.36, 1.12), (.16, 1.155), (.085, 1.175), (.08, 1.2), (.15, 1.25), (.16, 1.29), (.11, 1.33), (.03, 1.345)], 3)), mat=p.material, name="lid", n=32)
    S_ = curve([(-r*.74, 0, z+h*.30), (-r*1.08, 0, z+h*.40), (-r*1.30, 0, z+h*.62), (-r*1.44, 0, z+h*.86), (-r*1.64, 0, z+h*1.0)], 4); a, b = min(r*.23, h*.30), min(r*.085, h*.11); N_ = len(S_); R = [b+(a-b)*(1-i/(N_-1))**1.5 for i in range(N_)]; n = 16; rings = []
    for i, c in enumerate(S_):
        u, v = S_[max(0, i-1)], S_[min(N_-1, i+1)]; dx, dz = v[0]-u[0], v[2]-u[2]; l = math.hypot(dx, dz); nx, nz = -dz/l, dx/l; q = R[i]; rings.append([(c[0]+nx*q*math.cos(w), q*math.sin(w), c[2]+nz*q*math.cos(w)) for w in (2*math.pi*j/n for j in range(n))])
    c = S_[-1]; rings += [[tuple(c[k]+(v[k]-c[k])*.72 for k in range(3)) for v in rings[-1]], [tuple(c[k]+(v[k]-c[k])*.7+(r*.10 if k == 0 else -h*.07 if k == 2 else 0) for k in range(3)) for v in rings[-1]]]; m.loft(rings, p.material, "spout")
    if p.handle == "side": P = curve([(r*.80, 0, z+h*.80), (r*1.08, 0, z+h*.93), (r*1.40, 0, z+h*.90), (r*1.56, 0, z+h*.68), (r*1.47, 0, z+h*.42), (r*1.22, 0, z+h*.27), (r*.90, 0, z+h*.27)], 4)
    else: P = [(r*.80*math.cos(a), 0, z+h*.80+h*1.0*math.sin(a)) for a in (math.pi*k/22 for k in range(23))]
    m.tube(P, min(r*.085, h*.11) if p.handle == "side" else r*.07, p.material, "handle", 14)
    S = max(38, r*.42)
    for i in range(p.cups): x = (i-(p.cups-1)/2)*S*2.5; y = -r-S*1.7; m.lathe([(S*.42, z), (S*.44, z+S*.08)]+[(a*S, z+b*S) for a, b in curve([(.5, .1), (.78, .32), (.92, .66), (.97, .92)], 3)]+[(S*.93, z+S*.92)]+[(a*S, z+b*S) for a, b in curve([(.87, .66), (.72, .36), (.4, .18)], 3)], x, y, p.material, "cups/cup", 28); m.cyl(x, y, z+S*.62, S*.84, S*.06, "#8a5a24", "cups/tea", n=28)
    if p.tray:
        W = max(r*3.8, p.cups*S*2.5+S); D = r*2+S*4.4; k = max(6, round(W/45)); q = W/k; m.prism([(a, b-S*.9) for a, b in rrect(W, D, 14)], 0, 9, "bamboo", "tray/base")
        [m.box(-W/2+(i+.5)*q, -S*.9, 9, q-5, D-24, 9, "bamboo", "tray/slat") for i in range(k)]; [m.box(0, -S*.9+s*(D/2-6), 9, W-28, 12, 14, "bamboo", "tray/edge") for s in (-1, 1)]
