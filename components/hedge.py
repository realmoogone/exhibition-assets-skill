import math, random
from exkit import *
from exkit.forms import leafy

META = dict(
    zh="绿篱", en="hedge", category="plant", mount="floor",
    tags=["绿篱", "灌木", "花坛", "草坪", "景观", "绿植墙", "hedge", "shrub"],
    locked="Clipped shape with real leaves in three repeated patches; planter box is optional.",
    params=dict(
        length=L(2000, 300, 12000, "长", "length"),
        width=L(450, 150, 2000, "宽", "width"),
        height=L(900, 150, 3500, "高", "height"),
        box=L(0, 0, 800, "花箱高，0 为无", "planter box height, 0 for none"),
        seed=N(1, 0, 9999, "随机种子", "random seed"),
        material=M("leaf"),
    ),
    presets={"hedge": {}, "planter": dict(box=400, height=800), "tall": dict(height=2200, width=600), "lawn-strip": dict(height=150, width=1500)},
)

def build(m, p):
    g = random.Random(p.seed); W, D, H, z = p.length, p.width, p.height, p.box
    if z >= H: raise ValueError("planter box must be lower than the overall height")
    if z:
        t = 30; n = max(1, round(z/140)); h = z/n
        for i in range(n):
            for s in (-1, 1): m.box(0, s*(D/2-t/2), i*h, W, t, h-3, "wood", "box/board"); m.box(s*(W/2-t/2), 0, i*h, t, D-2*t, h-3, "wood", "box/board")
        m.box(0, 0, 0, W-2*t, D-2*t, z*.9, "soil", "soil"); W -= 2*t+20; D -= 2*t+20; z *= .85
    h = H-z; r = max(45, min(260, math.sqrt((2*W*h+2*D*h+W*D)/44)/2)); s = r*.42; e = min(r*.3, D*.12, h*.2); w, d, c = W-2*e, D-2*e, h-e; b = r*.34
    m.loft([[(x*k, y*k, zz) for x, y in rrect(max(20, w-2*b), max(20, d-2*b), min(w, d)*.18, 3)] for k, zz in ((.96, z), (1, z+c*.2), (1, z+max(c*.3, (c-b)*.88)), (.95, z+max(c*.4, c-b)))], "#33502a" if p.material == "leaf" else p.material, "core"); m.parts[-1].edge = 0
    Q = [leafy(g, r*1.05, 46, s*1.15, p.material, b*1.3) for _ in range(3)]
    for q in Q: q.parts[0].draw = False
    k = 0
    for u, v, f in ((w, c, lambda a, b: (a, -d/2, z+b, 0, 90)), (w, c, lambda a, b: (a, d/2, z+b, 180, 90)), (d, c, lambda a, b: (w/2, a, z+b, 90, 90)), (d, c, lambda a, b: (-w/2, a, z+b, -90, 90)), (w, d, lambda a, b: (a, b-d/2, z+c*.95, 0, 0))):
        nu, nv = max(1, round(u/(2*r))), max(1, round(v/(2*r)))
        for i in range(nu):
            for j in range(nv): x, y, zz, rot, tilt = f(-u/2+(i+.5)*u/nu, (j+.5)*v/nv); m.place(Q[k % 3], x, y, zz, rot, "leaves", tilt); k += 1
    lo, hi = m.bbox(); f = (H-z)/(hi[2]-z); T = p.length/max(p.length, hi[0]-lo[0]), p.width/max(p.width, hi[1]-lo[1])
    for q in m.parts:
        if q.name == "leaves/leaves": q.verts = [(x*T[0], y*T[1], z+max(0, a-z)*f if a > z else max(a, z if p.box else 0)) for x, y, a in q.verts]
