from exkit import *
META = dict(zh="沿墙通柜", en="wall showcase", category="display", mount="floor", tags=["展柜", "通柜", "沿墙柜", "大通柜", "壁柜", "showcase", "wall case"], locked="Continuous glass front, joints line up with the bays.",
    params=dict(bays=N(3, 1, 20, "跨数", "bays"), bay_width=L(1500, 800, 3000, "单跨宽", "bay width"), depth=L(900, 400, 2000, "深", "depth"), height=L(3000, 2000, 5000, "总高", "overall height"), sill=L(600, 100, 1100, "台面高", "deck height"), head=L(500, 150, 1200, "上檐高", "head height"), step=L(0, 0, 500, "内部台阶高，0 为无", "inner step height, 0 for none"), material=M("dark", "柜体", "body"), lining=M("fabric_warm", "背板布", "lining")),
    presets={"standard": {}, "scroll": dict(bays=5, depth=700, sill=800), "deep": dict(depth=1600, step=250, sill=300)})
def build(m, p):
    W = p.bays*p.bay_width; d = p.depth; z0, z1 = p.sill, p.height-p.head
    if z1-z0 < 700: raise ValueError("less than 700 mm of glass; change height, sill or head")
    m.box(0, 20, 0, W-40, d-40, 100, "dark", "toe"); m.box(0, 0, 100, W, d, z0-100, p.material, "base"); m.box(0, 0, z1, W, d, p.head, p.material, "head")
    m.box(0, d/2-20, z0, W-80, 40, z1-z0, p.lining, "back"); m.box(0, -5, z0, W-80, d-90, 15, p.lining, "deck")
    for s in (-1, 1): m.box(s*(W/2-20), 0, z0, 40, d, z1-z0, p.material, "side")
    if p.step: m.box(0, d/2-40-(d-120)*.25, z0+15, W-80, (d-120)*.5, p.step, p.lining, "step")
    for i in range(p.bays): m.box(-W/2+(i+.5)*p.bay_width, -d/2+20, z0-3, min(p.bay_width-6, (W-86)/p.bays), 12, z1-z0+6, "glass", "glass/pane")
    m.box(0, -d/2+90, z1-12, W-120, 60, 12, "light", "light")
