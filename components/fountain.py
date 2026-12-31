import math
from exkit import *

META = dict(
    zh="水景喷泉", en="fountain", category="outdoor", mount="floor",
    tags=["喷泉", "水景", "水池", "跌水", "庭院", "广场", "fountain"],
    locked="Bowls shrink evenly upwards.",
    params=dict(
        diameter=L(2400, 500, 8000, "水池直径", "basin diameter"),
        height=L(1800, 300, 5000, "高", "height"),
        tiers=N(2, 0, 4, "层数", "tiers"),
        jets=N(0, 0, 24, "喷柱数", "jets"),
        material=M("stone"),
    ),
    presets={"tiered": {}, "basin": dict(tiers=0, height=450, jets=12), "single": dict(tiers=1, height=1200)},
)

def build(m, p):
    R, H = p.diameter/2, p.height; h0 = min(450, H*.35, R*.6) if p.tiers else H; t = min(120, R*.1); m.lathe([(R, 0), (R, h0*.8), (R*1.04, h0*.82), (R*1.04, h0), (R-t, h0), (R-t, h0*.25)], mat=p.material, name="basin", n=48); m.cyl(0, 0, h0*.25, R-t-1, h0*.55, "glass", "water", n=48); z = h0*.25-5; T = H-h0
    for i in range(p.tiers): q = R*.52*(1-i/(p.tiers+.6)); a = h0+T*(i+.72)/p.tiers; m.lathe([(R*.13*(1-.18*i), z), (R*.07*(1-.18*i), z+(a-z)*.25), (R*.09*(1-.18*i), a-T*.1/p.tiers), (q, a), (q*1.02, a+T*.06/p.tiers), (q*.94, a+T*.06/p.tiers), (R*.1*(1-.18*i), a+T*.0/p.tiers)], mat=p.material, name="tiers/bowl", n=36); z = a
    if p.tiers: m.lathe([(R*.05, z), (R*.06, z+(H-z)*.4), (R*.03, z+(H-z)*.8), (1, H)], mat=p.material, name="tiers/finial", n=20)
    for i in range(p.jets): a = 2*math.pi*i/p.jets; m.tube([((R-t)*k*math.cos(a), (R-t)*k*math.sin(a), h0*.8+R*.5*e) for k, e in ((.85, 0), (.7, .7), (.5, .95), (.3, .7), (.15, .05))], max(4, R*.008), "glass", "jets/jet", 8)
