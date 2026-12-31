import math
from exkit import *

META = dict(
    zh="酿酒罐", en="brewing tank", category="props", mount="floor",
    tags=["酿酒设备", "发酵罐", "啤酒厂", "工厂", "储罐", "反应釜", "brewing", "tank", "fermenter"],
    locked="Cone, dome and legs follow the diameter.",
    params=dict(
        diameter=L(1200, 300, 3500, "直径", "diameter"),
        height=L(3000, 800, 8000, "总高", "overall height"),
        count=N(1, 1, 8, "数量", "tanks"),
        type=E("fermenter", ["fermenter", "kettle"], "类型", "type"),
        material=M("metal"),
    ),
    presets={"fermenter": {}, "kettle": dict(type="kettle", material="brass", height=2600, diameter=1600), "row": dict(count=4)},
)

def build(m, p):
    r, H = p.diameter/2, p.height; leg = H*.16; q = Model(); cone = min(r*1.1, H*.25); dome = min(r*.4, H*.1); top = H-dome-r*.12
    if top-leg-cone < H*.15: raise ValueError("tank too low for its diameter")
    if p.type == "fermenter": q.lathe([(r*.08, leg), (r, leg+cone), (r, top), (r*.75, top+dome*.6), (r*.2, top+dome)], mat=p.material, name="shell", n=40); q.lathe([(r*.2, top+dome), (r*.24, top+dome+r*.03), (r*.2, top+dome+r*.12)], mat="metal", name="manway", n=24)
    else: q.lathe([(r*.3, leg), (r*.8, leg+cone*.25), (r, leg+cone*.6), (r, top-r*.35), (r*.9, top-r*.15), (r*.5, top+dome*.2), (r*.16, top+dome*.55), (r*.12, H)], mat=p.material, name="shell", n=40)
    for z in (leg+cone+r*.1, (leg+cone+top)/2, top-r*.45): q.lathe([(r*1.001, z), (r*1.02, z+r*.02), (r*1.02, z+r*.05), (r*1.001, z+r*.07)], mat="metal", name="bands", n=40)
    for i in range(4): a = math.pi/4+math.pi/2*i; q.rod((r*.9*math.cos(a), r*.9*math.sin(a), 0), (r*.9*math.cos(a), r*.9*math.sin(a), leg+cone*1.05), r*.05, "metal", "legs/leg"); q.cyl(r*.9*math.cos(a), r*.9*math.sin(a), 0, r*.11, r*.03, "metal", "legs/foot")
    q.rod((0, 0, leg*.55), (0, 0, leg+cone*.1), r*.06, "metal", "pipes/drain"); q.tube([(0, 0, leg*.6), (0, -r*1.1, leg*.6), (0, -r*1.15, leg*.8), (0, -r*1.15, top-r*.5), (0, -r*.95, top-r*.4)], r*.03, "metal", "pipes/pipe", 10); q.rod((r*.35, -r*.92, leg+cone+r*.9), (r*.38, -r*1.03, leg+cone+r*.9), r*.14, "glass", "gauges/window", 20); q.rod((-r*.35, -r*.92, leg+cone+r*.9), (-r*.38, -r*1.03, leg+cone+r*.9), r*.1, "paper", "gauges/dial", 20)
    for i in range(p.count): m.place(q, (i-(p.count-1)/2)*p.diameter*1.45, 0, 0, 0, "tank")
