import math
from exkit import *
from exkit.forms import leaf

META = dict(
    zh="花束瓶花", en="flowers in a vase", category="plant", mount="floor",
    tags=["花瓶", "花艺", "插花", "鲜花", "百合", "软装", "餐桌", "flower", "bouquet"],
    locked="Stems fan evenly from the neck; petals repeat.",
    params=dict(
        height=L(520, 150, 1500, "总高", "overall height"),
        stems=N(9, 1, 25, "枝数", "stems"),
        flower=E("lily", ["lily", "round", "tulip"], "花形", "flower"),
        vase=E("cylinder", ["cylinder", "bowl", "bottle"], "花器", "vase"),
        bloom=M("#e8b33a", "花色", "flower colour"),
        material=M("glass", "花器", "vase"),
    ),
    presets={"lilies": {}, "white-round": dict(flower="round", bloom="white", vase="bowl", material="white"), "tulips": dict(flower="tulip", bloom="#c9423a", stems=12), "single": dict(stems=1, vase="bottle", material="ceramic")},
)

def build(m, p):
    H = p.height; v = H*.42; r = H*{"cylinder": .11, "bowl": .19, "bottle": .1}[p.vase]; nr = r*{"cylinder": 1, "bowl": .55, "bottle": .32}[p.vase]; w = max(2, r*.06)
    O = {"cylinder": [(r, 0), (r, v)], "bowl": [(r*.55, 0), (r, v*.35), (r*.92, v*.65), (nr, v*.95), (nr*1.05, v)], "bottle": [(r*.7, 0), (r, v*.25), (r*.85, v*.5), (nr, v*.75), (nr*1.2, v)]}[p.vase]; m.lathe(O+[(max(1.5, q-w), z if i == 0 else max(w, z)) for i, (q, z) in enumerate(O[::-1])], mat=p.material, name="vase", n=28); F = Model(); s = H*.075
    if p.flower == "round": F.lathe([(s*.2, 0), (s*.85, s*.35), (s, s*.75), (s*.7, s*1.2), (s*.15, s*1.35)], mat=p.bloom, name="bloom", n=12)
    elif p.flower == "tulip": F.lathe([(s*.15, 0), (s*.6, s*.3), (s*.68, s*.9), (s*.42, s*1.6), (s*.1, s*1.45)], mat=p.bloom, name="bloom", n=6)
    else:
        for i in range(6): a = math.pi*i/3; leaf(F, (s*.1*math.cos(a), s*.1*math.sin(a), 0), (math.cos(a), math.sin(a), 1.1 if i % 2 else .75), s*1.7, s*.62, s*.35, p.bloom, "petal", (.35, .9, 1, .6, 0), .14)
        F.rod((0, 0, 0), (0, 0, s*1.1), s*.05, "brass", "stamen", 6)
    for i in range(p.stems):
        a = 2.4*i; t = math.sqrt((i+.5)/p.stems) if p.stems > 1 else 0; e = t*.62; x, y = math.cos(a), math.sin(a); L_ = (H-v)*(.86-.12*(i % 3))*(1-.25*t); q = nr*.6*t; tip = (x*(q+L_*math.sin(e)), y*(q+L_*math.sin(e)), v+L_*math.cos(e)); m.tube([(-x*r*.3*t, -y*r*.3*t, w*2), (x*q, y*q, v), tip], max(1.5, H*.004), "leaf", "stems/stem", 6); m.place(F, tip[0], tip[1], tip[2]-s*.1, math.degrees(a)+90, "flowers", 0 if not t else -math.degrees(e)*.8)
        if i % 2 == 0: c = (x*(q+L_*.35*math.sin(e)), y*(q+L_*.35*math.sin(e)), v+L_*.35*math.cos(e)); leaf(m, c, (math.cos(a+1), math.sin(a+1), .8), H*.17, H*.045, H*.03)
    z1 = m.bbox()[1][2]; k = (H-v)/(z1-v)
    for q in m.parts:
        if q.name != "vase": q.verts = [(x, y, v+(z-v)*k if z > v else z) for x, y, z in q.verts]; q.arcs = []
