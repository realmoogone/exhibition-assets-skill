import math
from exkit import *

META = dict(
    zh="风管", en="air duct run", category="ceiling", mount="ceiling",
    tags=["风管", "空调管道", "工业风", "loft", "吊顶", "机电", "通风", "duct", "hvac"],
    locked="Hangers and diffusers are evenly spaced.",
    params=dict(
        length=L(4000, 800, 12000, "长", "length"),
        size=L(400, 120, 1200, "管径或管宽", "duct size"),
        shape=E("round", ["round", "rectangular"], "截面", "section"),
        drop=L(600, 100, 5000, "管顶距顶", "drop to duct top"),
        diffusers=N(3, 0, 12, "风口数", "diffusers"),
        branches=N(0, 0, 4, "支管数", "branches"),
        material=M("metal"),
    ),
    presets={"round": {}, "rectangular": dict(shape="rectangular", size=600), "branched": dict(branches=2, length=6000), "black": dict(material="metal_black", diffusers=5, length=7000)},
)

def build(m, p):
    W, s = p.length, p.size; h = s if p.shape == "round" else s*.55; z = -p.drop-h/2; rnd = p.shape == "round"
    def run(a, b, w, n): m.rod(a, b, w/2, p.material, n, 28) if rnd else m.bar(a, b, w, w*.55, p.material, n)
    run((-W/2, 0, z), (W/2, 0, z), s, "duct/main"); k = max(1, round(W/1200))
    for i in range(k+1): x = -W/2+20+(W-40)*i/k; m.rod((x-12, 0, z), (x+12, 0, z), s/2+14, p.material, "duct/joint", 28) if rnd else m.box(x, 0, z-h/2-12, 24, s+24, h+24, p.material, "duct/joint")
    for i in range(max(2, k)): x = -W*.42+W*.84*i/(max(2, k)-1); [m.rod((x, y*(s/2+22), z-(0 if rnd else h/2+16)), (x, y*(s/2+22), 0), 4, "metal", "hangers/rod", 6) for y in (-1, 1)]; m.box(x, 0, z-h/2-24, 40, s+60, 8, "metal", "hangers/strap") if not rnd else m.tube([(x, (s/2+18)*math.cos(a), z-(s/2+18)*math.sin(a)) for a in (math.pi*j/16 for j in range(17))], 5, "metal", "hangers/strap", 6)
    for i in range(p.diffusers): x = -W/2+W*(i+.5)/p.diffusers+(60 if p.diffusers % 2 == 0 else 60); w = min(300, s*.6); m.box(x, 0, z-h/2-30, w*1.4, w*.5, 60 if rnd else 30, "dark", "diffusers/grille"); [m.box(x, y, z-h/2-34, w*1.36, 5, 4, "metal", "diffusers/blade") for y in spread(4, -w*.18, w*.18)]
    for i in range(p.branches): x = -W/2+W*(i+1)/(p.branches+1); y = (-1 if i % 2 else 1); b = s*.6; run((x, 0, z), (x, y*(s/2+900), z), b, "branches/duct"); q = y*(s/2+900); m.rod((x, q-12, z), (x, q+12, z), b/2+12, p.material, "branches/joint", 28) if rnd else m.box(x, q, z-b*.275-10, b+20, 24, b*.55+20, p.material, "branches/joint")
