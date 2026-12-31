from exkit import *

META = dict(
    zh="阁楼 / 塔", en="storeyed tower", category="heritage", mount="floor",
    tags=["阁楼", "楼阁", "塔", "古塔", "望楼", "宝塔", "古建", "pagoda", "tower"],
    locked="Every storey steps in evenly; roofs follow each storey.",
    params=dict(
        width=L(5000, 1800, 12000, "底层面宽", "ground width"),
        tiers=N(3, 1, 9, "层数", "storeys"),
        storey=L(3000, 1800, 5000, "底层层高", "ground storey height"),
        taper=N(14, 0, 25, "每层收分百分比", "step-in per storey in percent"),
        base=L(500, 0, 1500, "台基高", "base height"),
        material=M("red"),
    ),
    presets={"three-storey": {}, "belvedere": dict(tiers=2, width=6000), "five-storey": dict(tiers=5, width=4600, taper=10), "dark": dict(tiers=3, material="wood_dark")},
)

def build(m, p):
    z = p.base
    if (p.tiers-1)*p.taper > 78: raise ValueError("too many storeys for this step-in; lower taper or tiers")
    if z: m.box(0, 0, 0, p.width+1600, p.width+1600, z*.55, "stone", "base/lower"); m.box(0, 0, z*.55, p.width+900, p.width+900, z*.45, "stone", "base/upper")
    for i in range(p.tiers):
        k = 1-p.taper*i/100; w = p.width*k; h = p.storey*(k*.6+.4); c = max(120, w*.055); last = i == p.tiers-1; e = (w-c)/2; o = max(1200, w*1.42)
        with m.group(f"storey-{i+1}"):
            m.box(0, 0, z-(4 if z else 0), w-c*1.2, w-c*1.2, h+8, "white", "wall")
            for r in range(4):
                q = Model()
                for x in spread(4, -e, e)[:-1]: q.cyl(x, -e, 0, c/2, h, p.material, "column", n=12)
                q.box(0, -e, h-c*1.6, w-c*2, c*.5, c*1.4, p.material, "beam"); q.box(0, -e+c*.1, 0, (w-c)/3-c, c*.5, h*.72, "wood_dark", "door"); [q.box(s*(w-c)/3, -e+c*.1, h*.3, (w-c)/3-c*1.6, c*.5, h*.36, "wood_dark", "window") for s in (-1, 1)]
                if i: q.box(0, -e-c*1.6, h*.26, w+c*2.2, c*.3, c*.3, p.material, "rail"); [q.box(x, -e-c*1.6, 0, c*.25, c*.25, h*.26, p.material, "baluster") for x in spread(7, -w/2-c, w/2+c)]
                m.place(q, 0, 0, z, 90*r)
            m.box(0, 0, z+h, w+c, w+c, 150, "wood", "brackets"); R = o*(.34 if last else .3); m.place(m.sub("hip-roof", length=o, depth=o, rise=R, lift=o*.07, tile=max(200, min(800, o/10)), ridge=last), 0, 0, z+h+100, 0, "roof"); z += h+100+R*.42
