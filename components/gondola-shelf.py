from exkit import *
META = dict(zh="超市货架", en="gondola shelf", category="storage", mount="floor", tags=["超市货架", "商品货架", "文创货架", "gondola", "retail"], locked="Sloped brackets, price rail on each shelf.",
    params=dict(bays=N(2, 1, 12, "跨数", "bays"), bay_width=L(900, 600, 1200, "单跨宽", "bay width"), height=L(1500, 900, 2400, "高", "height"), depth=L(400, 250, 600, "单面深", "depth per side"), shelves=N(4, 2, 8, "层数", "shelves"), double=B(True, "双面", "double sided"), header=B(False, "顶部灯箱", "header sign"), material=M("white")), presets={"double": {}, "wall": dict(double=False, height=2100, shelves=5, header=True), "low": dict(height=1200, shelves=3)})
def build(m, p):
    W = p.bays*p.bay_width
    with m.group("frame"):
        for x in spread(p.bays+1, -W/2, W/2): m.box(x, 0, 0, 30, 50, p.height, "grey", "post")
        for i in range(p.bays): m.box(-W/2+(i+.5)*p.bay_width, 0, 120, p.bay_width-30, 16, p.height-130, p.material, "back")
    for s in ((-1, 1) if p.double else (-1,)):
        with m.group("shelves"):
            for i in range(p.bays):
                x = -W/2+(i+.5)*p.bay_width; m.box(x, s*(25+p.depth/2), 0, p.bay_width-4, p.depth, 120, p.material, "base")
                for k, z in enumerate(spread(p.shelves, 120, p.height-250)[1:]):
                    D = p.depth*.85; m.box(x, s*(25+D/2), z, p.bay_width-34, D, 20, p.material, "shelf"); m.box(x, s*(25+D+4), z-14, p.bay_width-34, 8, 38, "red", "price-rail")
    if p.header: m.box(0, 0 if p.double else -60, p.height, W, 120, 250, "light", "header")
