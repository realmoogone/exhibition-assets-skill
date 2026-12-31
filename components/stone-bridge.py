import math
from exkit import *

META = dict(
    zh="石拱桥", en="arched bridge", category="outdoor", mount="floor",
    tags=["石桥", "拱桥", "小桥", "庭院", "园林", "水乡", "bridge"],
    locked="Deck, arch and railings share one curve.",
    params=dict(
        length=L(5000, 1500, 12000, "长", "length"),
        width=L(1600, 600, 5000, "宽", "width"),
        rise=L(900, 200, 3000, "拱高", "rise"),
        arch=B(True, "桥洞", "arch opening"),
        rail=B(True, "栏杆", "railings"),
        material=M("stone"),
    ),
    presets={"garden": {}, "wooden": dict(material="red"), "flat": dict(rise=400, arch=False), "no-rail": dict(rail=False, length=3000)},
)

def build(m, p):
    L_, W, h = p.length, p.width, p.rise; n = 24; X = [-L_/2+L_*i/n for i in range(n+1)]; f = lambda x: 60+h*(1-(2*x/L_)**2)**1.0*(1 if abs(x) < L_/2 else 0); top = [(x, f(x)) for x in X]
    if p.arch:
        r = min(L_*.27, h*.95); O = [(r*math.cos(math.pi*i/20), max(0, r*math.sin(math.pi*i/20))*min(1, (h*.72)/r)) for i in range(21)]; m.prism([(L_/2, 0)]+top[::-1]+[(-L_/2, 0)]+O[::-1], -W/2, W/2, p.material, "deck", "xz")
    else: m.prism([(L_/2, 0)]+top[::-1]+[(-L_/2, 0)], -W/2, W/2, p.material, "deck", "xz")
    if p.rail:
        k = max(4, round(L_/800)); Q = [-L_/2+80+(L_-160)*i/k for i in range(k+1)]
        for y in (-W/2+70, W/2-70):
            [m.box(x, y, f(x)-30, 110, 110, 780, p.material, "rails/post") for x in Q]; [m.lathe([(40, f(x)+750), (62, f(x)+790), (50, f(x)+850), (1, f(x)+890)], x, y, p.material, "rails/finial", 14) for x in Q]
            for a, b in zip(Q, Q[1:]): u = (b-a); A, B_ = a+55, b-55; za, zb = f(a)+(f(b)-f(a))*55/u, f(a)+(f(b)-f(a))*(1-55/u); m.prism([(A, za+90), (B_, zb+90), (B_, zb+560), (A, za+560)], y-30, y+30, p.material, "rails/panel", "xz")
