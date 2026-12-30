from exkit import *
META = dict(zh="茶几", en="coffee table", category="table", mount="floor", tags=["茶几", "矮桌", "coffee table", "low table"], locked="Rounded-rectangle top.",
    params=dict(length=L(1200, 500, 2000, "长", "length"), depth=L(600, 350, 1200, "深", "depth"), height=L(380, 250, 500, "高", "height"), corner=L(60, 0, 600, "圆角半径", "corner radius"), shelf=B(True, "下层板", "lower shelf"), top_material=M("wood", "台面", "top"), leg_material=M("metal_black", "腿", "legs")),
    presets={"rounded": {}, "oval": dict(corner=300, shelf=False), "stone": dict(top_material="stone", length=1000, depth=1000), "glass": dict(top_material="glass")})
def build(m, p):
    c = min(p.corner, p.depth/2-1, p.length/2-1); m.prism(rrect(p.length, p.depth, c, 8), p.height-24, p.height, p.top_material, "top"); k = max(50, c*.45); x, y = p.length/2-k, p.depth/2-k
    with m.group("legs"):
        for i in (-1, 1):
            for j in (-1, 1): m.cyl(i*x, j*y, 0, 13, p.height-24, p.leg_material, "leg")
    if p.shelf: m.prism(rrect(2*x-10, 2*y-10, 15), p.height*.3, p.height*.3+15, p.leg_material, "shelf")
