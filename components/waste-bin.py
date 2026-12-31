from exkit import *

META = dict(
    zh="垃圾桶", en="recycling bins", category="props", mount="floor",
    tags=["垃圾桶", "分类垃圾桶", "果皮箱", "公共设施", "bin", "trash", "recycling"],
    locked="Compartments share one body.",
    params=dict(
        compartments=N(2, 1, 5, "分类数", "compartments"),
        width=L(400, 200, 700, "单格宽", "compartment width"),
        height=L(1000, 300, 1400, "高", "height"),
        depth=L(400, 200, 600, "深", "depth"),
        type=E("station", ["station", "round"], "形式", "type"),
        material=M("metal"),
    ),
    presets={"station": {}, "four": dict(compartments=4), "round": dict(type="round", compartments=1, height=700)},
)

def build(m, p):
    C = ["#2f6db0", "#3d8b4f", "#b03a2e", "#6b6b6b", "#c9992b"]; w = p.width; n = p.compartments; W = n*w; H, D = p.height, p.depth
    for i in range(n):
        x = (i-(n-1)/2)*(w if p.type == "station" else w+60)
        if p.type == "station": m.box(x, 0, 60, w-4, D, H*.72-60, p.material, "bodies/body"); m.box(x, 0, H*.72, w-4, D, H*.28-30, C[i], "bodies/hood"); m.box(x, -D/2-2, H*.77, w*.6, 6, H*.13, "dark", "bodies/slot"); m.box(x, -D/2-3, H*.35, w*.36, 4, w*.36, C[i], "bodies/panel")
        else: r = w/2; m.lathe([(r*.9, 0), (r, 20), (r, H*.8), (r*.98, H*.8)], x, 0, p.material, "bodies/body", 36); m.lathe([(r, H*.8), (r, H*.88), (r*.6, H), (r*.45, H), (r*.45, H*.9)], x, 0, C[i], "bodies/lid", 36)
    if p.type == "station": m.box(0, 0, 0, W-40, D-40, 60, "dark", "plinth"); m.box(0, 0, H-30, W+10, D+10, 30, p.material, "top")
