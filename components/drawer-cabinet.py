from exkit import *

META = dict(
    zh="抽屉展柜", en="specimen drawer cabinet", category="display", mount="floor",
    tags=["抽屉柜", "标本柜", "档案柜", "中药柜", "互动抽屉", "展柜", "drawer", "cabinet", "archive"],
    locked="Equal drawers with a label holder on each.",
    params=dict(
        columns=N(5, 1, 16, "列数", "columns"),
        rows=N(6, 1, 14, "行数", "rows"),
        drawer_width=L(320, 120, 900, "单抽宽", "drawer width"),
        drawer_height=L(160, 60, 400, "单抽高", "drawer height"),
        depth=L(500, 200, 1000, "深", "depth"),
        base=L(100, 0, 600, "底高", "base height"),
        open=N(0, 0, 80, "首列拉开百分比", "first column pull-out percent"),
        material=M("wood_dark"),
    ),
    presets={"medicine": {}, "plan-chest": dict(columns=1, rows=8, drawer_width=900, drawer_height=80, depth=700), "open": dict(open=60, rows=5), "low": dict(rows=3, columns=6, base=300)},
)

def build(m, p):
    t = 18; w, h = p.drawer_width, p.drawer_height; W = p.columns*(w+t)+t; H = p.rows*(h+t)+t; z = p.base
    if z: m.box(0, 10, 0, W-40, p.depth-40, z, "dark", "base")
    for i in range(p.columns+1): m.box(-W/2+t/2+i*(w+t), 0, z, t, p.depth, H, p.material, "carcass/upright")
    for i in range(p.columns):
        x = -W/2+t+w/2+i*(w+t); [m.box(x, 0, z+r*(h+t), w, p.depth, t, p.material, "carcass/rail") for r in range(p.rows+1)]
        for r in range(p.rows): y = -(p.depth*.9*p.open/100*(r+1)/p.rows if i == 0 else 0); b = z+t+r*(h+t); m.box(x, -p.depth/2+10+y, b+2, w-6, 20, h-4, p.material, "drawers/front"); m.box(x, -p.depth/2-3+y, b+h*.52, min(90, w*.5), 6, h*.26, "paper", "drawers/label"); m.lathe([(8, 0), (6, 10), (12, 18), (1, 24)], 0, 0, "brass", "drawers/knob", 12); q = m.parts[-1]; q.verts = [(x+a, -p.depth/2+y-c, b+h*.3+d) for a, d, c in q.verts]; q.arcs = []; q.orient(); (m.box(x, y-10, b+4, w-30, p.depth-40, h*.6, "wood_light", "drawers/box") if i == 0 or p.columns*p.rows < 40 else None)
    m.box(0, p.depth/2+4, z, W, 8, H, p.material, "carcass/back")
