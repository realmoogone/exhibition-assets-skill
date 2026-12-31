import math
from exkit import *

META = dict(
    zh="相机", en="camera", category="props", mount="surface",
    tags=["相机", "单反", "胶片", "摄影", "老相机", "camera", "photo"],
    locked="Generic body with no brand; lens length is adjustable.",
    params=dict(
        type=E("slr", ["slr", "rangefinder", "box"], "机型", "type"),
        width=L(140, 60, 1200, "机身宽", "body width"),
        lens=L(70, 10, 800, "镜头长", "lens length"),
        strap=B(False, "背带环", "strap lugs"),
        material=M("metal_black"),
    ),
    presets={"slr": {}, "rangefinder": dict(type="rangefinder", lens=35), "box": dict(type="box", width=160, lens=40, material="leather"), "telephoto": dict(lens=280), "giant": dict(width=1000, lens=500)},
)

def build(m, p):
    w = p.width; h = w*(.95 if p.type == "box" else .62); d = w*(.8 if p.type == "box" else .36); r = w*(.2 if p.type == "box" else .24)
    m.prism(rrect(w, d, w*.05, 5), 0, h, p.material, "body"); zc = h*(.55 if p.type == "box" else .46)
    def ring(a, b, q, mat, n): k = Model(); k.lathe([(q, 0), (q, b-a)], mat=mat, name=n, n=36); m.place(k, 0, -d/2-a, zc, 0, "lens", 90)
    L_ = p.lens; ring(0, L_*.35, r, "metal", "mount"); ring(L_*.35, L_*.85, r*.94, p.material, "barrel"); ring(L_*.85, L_, r, "dark", "hood"); ring(L_, L_+w*.004, r*.8, "screen", "glass")
    if p.type == "slr": m.loft([[(x*w, y*d, z) for x, y in ((-.17*s, -.5), (.17*s, -.5), (.17*s, .5), (-.17*s, .5))] for s, z in ((1, h), (.62, h*1.24))], p.material, "prism"); m.box(-w*.34, 0, h, w*.16, d*.5, h*.08, "metal", "dial"); m.box(-w*.38, -d/2-w*.05, 0, w*.2, w*.1, h*.94, p.material, "grip")
    elif p.type == "rangefinder": m.box(w*.2, 0, h, w*.4, d*.72, h*.09, "metal", "top"); m.box(w*.32, -d/2-w*.006, h*.8, w*.12, w*.012, h*.12, "screen", "finder"); m.box(0, -d/2-w*.006, h*.8, w*.08, w*.012, h*.1, "screen", "window")
    else: m.box(0, 0, h, w*.4, d*.16, h*.06, "leather", "handle"); m.box(w*.3, -d/2-w*.006, h*.86, w*.14, w*.012, h*.08, "screen", "finder")
    m.cyl(w*.36, 0, h, w*.07, h*.1, "metal", "shutter/dial")
    if p.strap:
        for i in (-1, 1): m.tube([(i*(w/2+w*.03), w*.04*math.cos(a), h*.8+w*.04*math.sin(a)) for a in (2*math.pi*k/14 for k in range(14))], w*.008, "metal", "strap/lug", 6, closed=True); m.rod((i*w*.48, 0, h*.8), (i*(w/2+w*.03), 0, h*.8), w*.012, "metal", "strap/pin", 8)
