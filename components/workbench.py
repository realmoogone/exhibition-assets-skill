from exkit import *

META = dict(
    zh="木工台", en="craftsman's workbench", category="table", mount="floor",
    tags=["木工台", "工作台", "工具", "工匠", "手作", "非遗", "锉刀", "workbench", "tools"],
    locked="Plank top on a braced frame; tools are optional.",
    params=dict(
        length=L(1800, 900, 4000, "长", "length"),
        depth=L(700, 400, 1200, "深", "depth"),
        height=L(850, 600, 1100, "高", "height"),
        vice=B(True, "台钳", "vice"),
        tools=B(True, "工具", "tools"),
        material=M("wood"),
    ),
    presets={"with-tools": {}, "plain": dict(tools=False, vice=False), "long": dict(length=2800, material="wood_dark")},
)

def build(m, p):
    L, D, H = p.length, p.depth, p.height; t = 60; s = 90; n = max(2, round(D/150)); w = D/n
    for i in range(n): m.box(0, -D/2+(i+.5)*w, H-t, L, w-3, t, p.material, "top/plank")
    for i in (-1, 1):
        for j in (-1, 1): m.box(i*(L/2-160), j*(D/2-s/2-20), 0, s, s, H-t, p.material, "frame/leg"); m.bar((i*(L/2-160-s/2), j*(D/2-s/2-20), H-t-260), (i*(L/2-420), j*(D/2-s/2-20), H-t-10), 45, 55, p.material, "frame/brace")
        m.box(i*(L/2-160), 0, 170, s*.7, D-2*s-40, s, p.material, "frame/end-rail"); m.box(i*(L/2-160), 0, H-t-s, s*.7, D-2*s-40, s, p.material, "frame/head-rail")
    m.box(0, 0, 170, L-320-s*.7, s*.8, s, p.material, "frame/stretcher"); m.box(0, 0, 260, L-380, D*.55, 25, p.material, "frame/shelf")
    if p.vice: m.box(-L*.3, -D/2-75, H-200, 260, 45, 195, "wood_light", "vice/jaw"); m.rod((-L*.3, -D/2-150, H-110), (-L*.3, -D/2, H-110), 16, "metal", "vice/screw"); m.rod((-L*.3-110, -D/2-140, H-110), (-L*.3+110, -D/2-140, H-110), 8, "wood_dark", "vice/handle")
    if p.tools:
        for i in range(4): x = L*(.02+.06*i); q = Model(); q.lathe([(9, 0), (15, 25), (13, 90), (9, 115)], mat="wood_dark", name="handle", n=12); q.box(0, 0, 113, 14+5*i, 4, 150, "metal", "blade"); m.place(q, x, -D*.05, H+15, 8*i-10, "tools", 90)
        m.box(L*.32, D*.12, H, 60, 240, 55, "wood_light", "tools/plane-body"); m.box(L*.32, D*.12-20, H+55, 26, 40, 55, "wood_dark", "tools/plane-iron"); m.bar((-L*.2, D*.2, H+12), (-L*.2+330, D*.12, H+12), 26, 24, "wood_dark", "tools/mallet-handle"); m.box(-L*.2-40, D*.21, H, 80, 150, 80, "wood_light", "tools/mallet-head")
