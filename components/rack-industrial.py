from exkit import *
META = dict(zh="仓储货架", en="industrial rack", category="storage", mount="floor", tags=["货架", "仓储", "铁架", "工业风", "rack", "warehouse"], locked="Perforated-post look is simplified to plain posts; X-bracing on the ends.",
    params=dict(bays=N(2, 1, 12, "跨数", "bays"), levels=N(4, 2, 8, "层数", "levels"), bay_width=L(1200, 600, 2700, "单跨宽", "bay width"), depth=L(500, 300, 1200, "深", "depth"), height=L(2000, 900, 6000, "高", "height"), bracing=B(True, "侧拉杆", "end bracing"), post=M("metal_black", "立柱", "posts"), shelf=M("wood_light", "层板", "shelves")), presets={"standard": {}, "single": dict(bays=1), "warehouse": dict(bays=3, bay_width=2400, depth=1000, height=4000, levels=3)})
def build(m, p):
    W = p.bays*p.bay_width; xs = spread(p.bays+1, -W/2, W/2); y = p.depth/2-20
    with m.group("posts"):
        for x in xs:
            for s in (-1, 1): m.box(x, s*y, 0, 40, 40, p.height, p.post, "post")
            if p.bracing:
                k = max(1, round(p.height/900)); hz = (p.height-200)/k
                for i in range(k): m.bar((x, -y+20, 100+i*hz), (x, y-20, 100+(i+1)*hz), 8, 25, p.post, "brace"); m.bar((x, y-20, 100+i*hz), (x, -y+20, 100+(i+1)*hz), 8, 25, p.post, "brace")
    with m.group("shelves"):
        for z in spread(p.levels, 120, p.height-60):
            for i in range(p.bays):
                x = (xs[i]+xs[i+1])/2; m.box(x, 0, z, p.bay_width-44, p.depth-84, 20, p.shelf, "deck")
                for s in (-1, 1): m.box(x, s*y, z-40, p.bay_width-40, 30, 60, p.post, "beam")
