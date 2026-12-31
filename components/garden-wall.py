import math
from exkit import *

META = dict(
    zh="中式景墙", en="chinese garden wall", category="heritage", mount="floor",
    tags=["围墙", "景墙", "瓦片墙", "花窗", "马头墙", "徽派", "garden wall"],
    locked="Coping follows the wall; windows are evenly spaced.",
    params=dict(
        length=L(6000, 1500, 12000, "长", "length"),
        height=L(2400, 1200, 5000, "高", "height"),
        thickness=L(240, 150, 600, "厚", "thickness"),
        windows=N(3, 0, 12, "漏窗数", "lattice windows"),
        window=L(700, 300, 1500, "窗宽", "window size"),
        shape=E("square", ["square", "round", "octagon"], "窗形", "window shape"),
        top=E("coping", ["coping", "stepped"], "墙头：瓦顶、马头墙", "top: coping or stepped gable"),
        base=L(300, 0, 800, "勒脚高", "plinth height"),
        material=M("white"),
    ),
    presets={"lattice": {}, "moon-windows": dict(shape="round", window=900), "octagon": dict(shape="octagon", windows=2), "horse-head": dict(top="stepped", windows=0, height=3600), "plain": dict(windows=0)},
)

def build(m, p):
    W, H, t = p.length, p.height, p.thickness; r = p.window/2; zc = max(p.base+r+150, min(H-r-250, 1500)); O = []
    if p.windows:
        if p.windows*(p.window+200) > W or zc+r+100 > H: raise ValueError("windows do not fit this wall")
        s = {"square": [(-r, -r), (r, -r), (r, r), (-r, r)], "round": circle(r, 32), "octagon": circle(r/math.cos(math.pi/8), 8, 0, 0, 22.5, 382.5)}[p.shape]; X = [-W/2+W*(k+.5)/p.windows for k in range(p.windows)]; O = [[(x+a, zc+b) for a, b in s] for x in X]
    steps = [(W/2, H)] if p.top == "coping" else [(W/2, H*.72), (W*.32, H*.86), (W*.15, H)]
    up = [(W/2, p.base), (-W/2, p.base)]+[(-steps[0][0], steps[0][1])]
    for (a, h), (b, g) in zip(steps, steps[1:]): up += [(-b, h), (-b, g)]
    R = [(-x, z) for x, z in up[2:]][::-1]; m.prism(up+R, -t/2, t/2, p.material, "wall", "xz", O)
    if p.base: m.box(0, 0, 0, W+40, t+60, p.base, "stone", "plinth")
    for o, x in zip(O, X if p.windows else ()):
        k = max(3, round(p.window/140))
        for i in range(1, k): v = -r+2*r*i/k; l = r if p.shape == "square" else math.sqrt(max(1, r*r-v*v)) if p.shape == "round" else min(r, r*1.414-abs(v)); m.box(x+v, 0, zc-l, 24, 40, 2*l, "tile", "lattice/upright"); [m.box(x+c, 0, zc+v-12, 2*r/k-24, 40, 24, "tile", "lattice/rail") for c in (-r+2*r*(j+.5)/k for j in range(k)) if abs(c)+r/k <= l+1]
    for i, (a, h) in enumerate(steps):
        b = steps[i+1][0] if i+1 < len(steps) else 0
        for s in ((-1, 1) if b else (0,)): m.place(m.sub("tile-roof", length=max(400, min(12000, (a-b if b else 2*a)+(160 if i == 0 or p.top == "stepped" else 0))), span=max(500, t+260), pitch=28, tile=160, ridge_ends=p.top == "stepped"), s*(a+b)/2, 0, h, 0, "coping")
