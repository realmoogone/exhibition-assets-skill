from exkit import *

META = dict(
    zh="条案", en="chinese long table", category="table", mount="floor",
    tags=["条案", "翘头案", "供桌", "画案", "中式家具", "玄关", "新中式", "茶桌", "altar table", "console"],
    locked="Everted ends are optional; proportions follow the length.",
    params=dict(
        length=L(1800, 700, 4000, "长", "length"),
        depth=L(420, 280, 1000, "深", "depth"),
        height=L(850, 300, 1100, "高", "height"),
        ends=B(True, "翘头", "everted ends"),
        panels=B(True, "侧板", "side panels"),
        drawers=N(0, 0, 5, "抽屉数", "drawers"),
        material=M("wood_dark"),
    ),
    presets={"scroll": {}, "painting-table": dict(depth=850, height=800, ends=False, panels=False), "drawers": dict(drawers=3, ends=False), "low": dict(height=350, length=1200, depth=600, ends=False)},
)

def build(m, p):
    W, D, H = p.length, p.depth, p.height; t = 45; m.box(0, 0, H-t, W, D, t, p.material, "top/board")
    if p.ends: [m.prism([(s*W/2, H), (s*(W/2-90), H), (s*(W/2-35), H+22), (s*(W/2+12), H+75), (s*(W/2+12), H+40)][::s], -D/2, D/2, p.material, "top/end", "xz") for s in (-1, 1)]
    x, y = W*.38, D/2-45; dh = 130 if p.drawers else 0; b = H-t-dh
    [m.box(i*x, j*y, 40, 55, 45, H-t-40, p.material, "legs/leg") for i in (-1, 1) for j in (-1, 1)]; [m.box(i*x, 0, 0, 75, D-20, 40, p.material, "legs/foot") for i in (-1, 1)]
    for j in (-1, 1):
        if dh: m.box(0, j*y, b, 2*x-55, 25, dh, p.material, "apron/rail")
        else: m.box(0, j*y, H-t-80, 2*x-55, 18, 80, p.material, "apron/rail")
        for s in (-1, 1): m.prism([(s*(x-27.5), b-(0 if dh else 80)), (s*(x-27.5-130), b-(0 if dh else 80)), (s*(x-27.5-60), b-(0 if dh else 80)-40), (s*(x-27.5), b-(0 if dh else 80)-120)][::s], j*y-9, j*y+9, p.material, "apron/spandrel", "xz")
    if p.panels and H > 500: z = b*.2; [m.prism([(-y+22, 40+z), (y-22, 40+z), (y-22, b-20), (-y+22, b-20)], i*x-8, i*x+8, p.material, "sides/panel", "yz", [[(-y+22+D*.12, z+40+b*.1), (y-22-D*.12, z+40+b*.1), (y-22-D*.12, b-20-b*.1), (-y+22+D*.12, b-20-b*.1)]]) for i in (-1, 1)]
    for i in range(p.drawers): w = (2*x-55)/p.drawers; q = -x+27.5+w*(i+.5); m.box(q, -y-15, b+8, w-14, 8, dh-16, p.material, "drawers/front"); m.box(q, -y-23, b+dh*.45, 60, 8, 10, "brass", "drawers/pull")
