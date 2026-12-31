from exkit import *

META = dict(
    zh="皮箱", en="vintage suitcase", category="props", mount="floor",
    tags=["皮箱", "行李箱", "复古", "旅行", "民国", "箱子", "suitcase", "luggage"],
    locked="Corners, straps and lock follow the case.",
    params=dict(
        width=L(650, 200, 1500, "宽", "width"),
        height=L(450, 150, 1000, "高", "height"),
        depth=L(200, 80, 600, "厚", "depth"),
        stack=N(1, 1, 5, "叠放数", "stacked cases"),
        straps=B(True, "皮带", "straps"),
        material=M("leather"),
    ),
    presets={"upright": {}, "stack": dict(stack=3), "trunk": dict(width=900, height=520, depth=480), "plain": dict(straps=False)},
)

def build(m, p):
    def case(w, h, d, flat):
        q = Model(); q.prism([(x, y+h/2) for x, y in rrect(w, h, 40, 4)], -d/2, d/2, p.material, "body", "xz"); q.prism([(x, y+h/2) for x, y in rrect(w+6, h+.0, 40, 4)], -d*.08, -d*.05, "brass", "rim", "xz")
        if p.straps: [q.prism([(x-22, 0.0), (x+22, 0.0), (x+22, h+5), (x-22, h+5)], -d/2-5, -d/2, "wood_dark", "straps/front", "xz") or q.box(x, 0, h, 44, d, 5, "wood_dark", "straps/top") for x in (-w*.3, w*.3)]
        q.tube([(-70, 0, h), (-62, 0, h+38), (62, 0, h+38), (70, 0, h)], 10, "wood_dark", "handle", 10); [q.box(s*w*.16, -d/2-6, h*.86, 40, 12, 26, "brass", "locks/lock") for s in (-1, 1)]; return q
    if p.stack == 1: m.place(case(p.width, p.height, p.depth, 0))
    else:
        z = 0
        for i in range(p.stack): k = .92**i; d = p.depth*k; e = 5 if p.straps else 6; q = case(p.width*k, p.height*k, d, 1); m.place(q, 0, -p.height*k/2, z+d/2, 0, "case", -90); z += d+6
        lo = m.bbox()[0]; c = Model(); c.parts, m.parts = m.parts, []; m.place(c, 0, 0, -lo[2])
