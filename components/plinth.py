from exkit import *
META = dict(zh="展台", en="display plinth", category="display", mount="floor",
    tags=["展台", "展座", "底座", "基座", "plinth", "pedestal", "base"], locked="Square edges, recessed toe-kick, flat top.",
    params=dict(width=L(500, 150, 4000, "宽", "width"), depth=L(500, 150, 4000, "深", "depth"), height=L(900, 50, 2400, "高", "height"),
        toe=L(50, 0, 200, "踢脚高，0 为无", "toe-kick height, 0 for none"), toe_recess=L(30, 5, 100, "踢脚内退", "toe-kick recess"),
        cover=L(0, 0, 1500, "玻璃罩高，0 为无", "glass cover height, 0 for none"), material=M("white")),
    presets={"small": {}, "island": dict(width=2400, depth=1200, height=450), "with-cover": dict(cover=500, height=950)})
def build(m, p):
    if p.toe >= p.height: raise ValueError("toe must be lower than height")
    if p.toe:
        if min(p.width, p.depth) <= 2*p.toe_recess: raise ValueError("toe_recess is too deep for this footprint")
        m.box(0, 0, 0, p.width-2*p.toe_recess, p.depth-2*p.toe_recess, p.toe, "dark", "toe")
    m.box(0, 0, p.toe, p.width, p.depth, p.height-p.toe, p.material, "body")
    if p.cover:
        w, d, t, i = p.width, p.depth, 8, 15
        with m.group("cover"):
            m.box(0, -d/2+i+t/2, p.height, w-2*i, t, p.cover-t, "glass", "front"); m.box(0, d/2-i-t/2, p.height, w-2*i, t, p.cover-t, "glass", "back")
            for s in (-1, 1): m.box(s*(w/2-i-t/2), 0, p.height, t, d-2*i-2*t, p.cover-t, "glass", "side")
            m.box(0, 0, p.height+p.cover-t, w-2*i, d-2*i, t, "glass", "top")
