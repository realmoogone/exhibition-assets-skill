import math, random
from exkit import *
from exkit.forms import exact

META = dict(
    zh="抽象雕塑", en="abstract sculpture", category="props", mount="floor",
    tags=["雕塑", "抽象", "摆件", "户外雕塑", "艺术装置", "小品", "sculpture", "art"],
    locked="Original generated forms.",
    params=dict(
        form=E("ring", ["ring", "twist", "stack", "knot"], "造型", "form"),
        height=L(2000, 200, 8000, "高", "height"),
        steps=N(12, 3, 40, "段数", "steps"),
        base=B(True, "底座", "base"),
        material=M("white"),
    ),
    presets={"ring": {}, "twist": dict(form="twist"), "stones": dict(form="stack", steps=6, material="stone"), "knot": dict(form="knot", material="brass")},
)

def build(m, p):
    h = p.height; b = h*.12 if p.base else 0; T = h-b
    if b: m.box(0, 0, 0, h*.42, h*.42, b, "dark", "base")
    if p.form == "ring":
        R = T*.4; n = 48; S = []
        for i in range(n): a = 2*math.pi*i/n; w = T*(.05+.05*(1-math.sin(a))/2); t = a/2*2; c = (R*math.cos(a), 0, 0); d = (math.cos(a), math.sin(a)); S.append([(d[0]*(R+u*math.cos(t)*w-v*math.sin(t)*w*1.4), u*math.sin(t)*w+v*math.cos(t)*w*1.4, b+R+T*.1-T*.0+d[1]*(R+u*math.cos(t)*w-v*math.sin(t)*w*1.4)) for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
        lo = min(v[2] for s in S for v in s); S = [[(x, y, z-lo+b) for x, y, z in s] for s in S]; m.loft(S, p.material, "ring", closed=True); exact(m)
    elif p.form == "twist":
        for i in range(p.steps): k = i/p.steps; w = T*(.24-.1*math.sin(math.pi*k)); q = Model(); q.box(0, 0, 0, w, w*.5, T/p.steps, p.material, "slab"); m.place(q, 0, 0, b+T*k, 150*k, "slabs")
    elif p.form == "stack":
        g = random.Random(5); z = b; W = [(.62**(i*.45))*g.uniform(.85, 1.1) for i in range(p.steps)]; u = T/sum(W)
        for w in W: s = w*u; r = max(s*1.05, T*.05); m.lathe([(r*.45, z), (r*.85, z+s*.2), (r, z+s*.5), (r*.82, z+s*.82), (r*.42, z+s)], g.uniform(-.1, .1)*s, g.uniform(-.1, .1)*s, p.material, "stones/stone", 20); z += s
    else:
        R = T*.155; P = [(R*(math.sin(t)+2*math.sin(2*t)), R*.8*-math.sin(3*t), R*(math.cos(t)-2*math.cos(2*t))) for t in (2*math.pi*i/72 for i in range(72))]; r = T*.045; lo = min(q[2] for q in P)-r*1.02; m.tube([(x, y, z-lo+b) for x, y, z in P], r, p.material, "knot", 14, closed=True)
