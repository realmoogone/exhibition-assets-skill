from exkit import *

META = dict(
    zh="实验台", en="laboratory bench", category="lab", mount="floor",
    tags=["实验台", "实验室", "操作台", "通风", "教学", "lab bench"],
    locked="Cupboards repeat; reagent shelf is optional.",
    params=dict(
        length=L(2400, 1200, 6000, "长", "length"),
        depth=L(750, 600, 1500, "深", "depth"),
        height=L(850, 700, 950, "台面高", "worktop height"),
        modules=N(4, 1, 12, "柜数", "cupboards"),
        shelf=B(True, "试剂架", "reagent shelf"),
        sink=B(True, "水槽", "sink"),
        glassware=B(True, "摆放器皿", "with glassware"),
        material=M("white"),
    ),
    presets={"equipped": {}, "plain": dict(shelf=False, sink=False, glassware=False), "island": dict(depth=1500, length=3600, modules=6)},
)

def build(m, p):
    W, D, H = p.length, p.depth, p.height; w = W/p.modules; m.box(0, 30, 0, W-40, D-100, 100, "dark", "plinth"); m.box(0, 10, 100, W-20, D-40, H-130, p.material, "carcass"); sx = W/2-330
    if p.sink: a, b = sx, -20; m.prism([(-W/2, -D/2), (W/2, -D/2), (W/2, D/2), (-W/2, D/2)], H-30, H, "dark", "worktop", "xy", [rrect(400, 340, 30, 4, a, b)]); m.prism(rrect(400, 340, 30, 4, a, b), H-29, H-25, "metal", "sink/bowl"); m.tube([(sx, 190, H), (sx, 190, H+260), (sx, 150, H+310), (sx, 90, H+310), (sx, 60, H+270)], 11, "metal", "sink/tap")
    else: m.box(0, 0, H-30, W, D, 30, "dark", "worktop")
    for i in range(p.modules): x = -W/2+w*(i+.5); m.box(x, -D/2+1+10, 110, w-8, 18, H-300, p.material, "doors/door"); m.box(x, -D/2+11, H-182, w-8, 18, 144, p.material, "doors/drawer"); m.box(x, -D/2-8, H-110, 120, 12, 12, "metal", "doors/pull"); m.box(x+w*.36, -D/2-8, H*.5, 12, 12, 120, "metal", "doors/handle")
    top = H
    if p.shelf:
        L_ = W-(760 if p.sink else 40); x0 = -(W-L_)/2+(20 if not p.sink else 20); y = D/2-130 if D < 1200 else 0
        for x in (x0-L_/2+20, x0+L_/2-20): m.box(x, y, H, 30, 200, 620, "metal", "shelf/post")
        for z in (H+280, H+590): m.box(x0, y, z, L_-70, 220, 18, "glass", "shelf/shelf")
        if p.glassware: [m.place(m.sub("lab-glassware", type=t, height=h), x0-L_*.36+L_*.18*i, y, H+298, 0, "glassware") for i, (t, h) in enumerate((("bottle", 180), ("bottle", 140), ("erlenmeyer", 160), ("bottle", 180), ("cylinder", 240)))]
    if p.glassware: [m.place(m.sub("lab-glassware", type=t, height=h), -W*.36+260*i, -D*.2, H, 0, "glassware") for i, (t, h) in enumerate((("beaker", 150), ("round", 200), ("tubes", 150)))]
