import math
from exkit import *
META = dict(zh="镂空砖墙", en="breeze block wall", category="partition", mount="floor", tags=["镂空砖", "花砖", "水泥砖", "空心砖墙", "隔断", "breeze block"], locked="One block repeated; joints 8 mm.", params=dict(columns=N(10, 1, 60, "列数", "columns"), rows=N(8, 1, 30, "行数", "rows"), block=L(200, 100, 400, "砖边长", "block size"), depth=L(100, 50, 250, "厚", "depth"), rim=L(22, 8, 60, "边厚", "rim thickness"), pattern=E("circle", ["circle", "square", "diamond", "quarter", "cross"], "花型", "pattern"), material=M("concrete")), presets={"circle": {}, "diamond": dict(pattern="diamond"), "quarter": dict(pattern="quarter", material="white"), "terracotta-cross": dict(pattern="cross", material="brick")})
def build(m, p):
    b, r = p.block, p.rim; s = b/2-r
    if s < 20: raise ValueError("rim is too thick for this block size")
    if p.pattern == "circle": H = [circle(s, 24)]
    elif p.pattern == "square": H = [[(-s, -s), (s, -s), (s, s), (-s, s)]]
    elif p.pattern == "diamond": H = [[(0, -s), (s, 0), (0, s), (-s, 0)]]
    elif p.pattern == "quarter": g = r/2; H = [[(i*g, j*g), (i*s, j*g)]+[(i*(g+(s-g)*math.cos(t)), j*(g+(s-g)*math.sin(t))) for t in (math.pi/2*k/8 for k in range(1, 8))]+[(i*g, j*s)] for i in (-1, 1) for j in (-1, 1)]
    else: g = r/2; H = [[(i*g, j*g), (i*s, j*g), (i*s, j*s), (i*g, j*s)] for i in (-1, 1) for j in (-1, 1)]
    for j in range(p.rows):
        for i in range(p.columns):
            x, z = (i-(p.columns-1)/2)*(b+8), b/2+j*(b+8); f = lambda L: [(u+x, v+z) for u, v in L]; m.prism(f([(-b/2, -b/2), (b/2, -b/2), (b/2, b/2), (-b/2, b/2)]), -p.depth/2, p.depth/2, p.material, "blocks/block", "xz", [f(h) for h in H])
    m.info["blocks"] = p.columns*p.rows
