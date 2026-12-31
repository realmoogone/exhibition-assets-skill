import math
from exkit import *

META = dict(
    zh="茅草屋", en="thatched hut", category="heritage", mount="floor",
    tags=["茅草屋", "原始人", "史前", "考古", "聚落", "窝棚", "hut", "neolithic"],
    locked="Round plan; a schematic reconstruction, not a dated find.",
    params=dict(
        diameter=L(4000, 1800, 9000, "直径", "diameter"),
        wall=L(1300, 300, 2500, "墙高", "wall height"),
        roof=L(2400, 800, 5000, "屋顶高", "roof height"),
        layers=N(4, 1, 9, "草层数", "thatch layers"),
        door=L(900, 500, 1600, "门宽", "door width"),
        cutaway=B(False, "剖开展示", "cutaway"),
        material=M("bamboo"),
    ),
    presets={"round": {}, "cutaway": dict(cutaway=True), "low": dict(wall=500, roof=2600), "layered": dict(layers=7)},
)

def build(m, p):
    R = p.diameter/2; e = 260 if p.cutaway else 360; g = math.degrees(p.door/2/R); a0, a1 = -90+g, (170 if p.cutaway else 270-g); O = circle(R, 40, 0, 0, a0, a1); I = circle(R-140, 40, 0, 0, a0, a1); m.prism(O+I[::-1], 0, p.wall, "soil", "wall")
    k = 10
    for i in range(k+1): a = math.radians(a0+(a1-a0)*i/k); m.rod((R*.98*math.cos(a), R*.98*math.sin(a), 0), (R*.98*math.cos(a), R*.98*math.sin(a), p.wall+80), 45, "wood_dark", "posts/post", 10)
    z0, z1 = p.wall-100, p.wall+p.roof; r0 = R+450; n = 36
    for l in range(p.layers):
        f, h = 1-l/p.layers, 1-(l+1.25)/p.layers; h = max(.03, h); q = lambda r, z: [(r*math.cos(math.radians(a)), r*math.sin(math.radians(a)), z) for a in (-90+(270 if p.cutaway else 360)*i/(n-1 if p.cutaway else n) for i in range(n))]
        A = [(r0*f+50, z0+(z1-z0)*(1-f)), (r0*h, z0+(z1-z0)*(1-h)), (max(10, r0*h-60), z0+(z1-z0)*(1-h)-50), (r0*f-40, z0+(z1-z0)*(1-f)-50)]
        if p.cutaway: m.loft([[(r*math.cos(math.radians(a)), r*math.sin(math.radians(a)), z) for r, z in A] for a in (-90+270*i/35 for i in range(36))], p.material, "roof/thatch")
        else: m.loft([q(*a) for a in A], p.material, "roof/thatch", closed=True)
    m.rod((0, 0, 0), (0, 0, z1+150), 70, "wood_dark", "posts/centre", 12)
    for i in range(8): a = 2*math.pi*i/8; m.rod((r0*.9*math.cos(a), r0*.9*math.sin(a), z0-60), (75*math.cos(a), 75*math.sin(a), z1-230), 28, "wood_dark", "roof/rafter", 8)
