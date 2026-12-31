import math
from exkit import *

META = dict(
    zh="展示人台", en="display mannequin", category="display", mount="floor",
    tags=["人台", "模特", "服装", "服饰展", "民族服饰", "mannequin", "dress form"],
    locked="Abstract torso with no head detail.",
    params=dict(
        height=L(1650, 600, 2200, "高", "height"),
        type=E("torso", ["torso", "head", "full"], "类型", "type"),
        arms=B(False, "手臂", "arms"),
        stand=E("round", ["round", "tripod"], "底座", "base"),
        material=M("paper"),
    ),
    presets={"dress-form": {}, "with-head": dict(type="head", arms=True), "full": dict(type="full", arms=True, material="white"), "tripod": dict(stand="tripod")},
)

def build(m, p):
    h = p.height; e = lambda x, y, a, b, z: [(x+a*h*math.cos(2*math.pi*k/28), y+b*h*math.sin(2*math.pi*k/28), z*h) for k in range(28)]
    m.loft([e(0, 0, *v) for v in ((.09, .06, .47), (.105, .075, .5), (.1, .07, .55), (.075, .055, .63), (.09, .066, .7), (.1, .066, .76), (.108, .055, .81), (.06, .042, .835), (.034, .034, .85), (.031, .032, .875))], p.material, "torso")
    if p.type != "torso": m.loft([e(0, -.005, *v) for v in ((.025, .03, .875), (.038, .046, .9), (.046, .055, .94), (.04, .048, .98), (.012, .015, 1))], p.material, "head")
    else: m.lathe([(h*.033, h*.875), (h*.033, h*.882), (h*.01, h*.89), (h*.014, h*.905), (1, h*.915)], mat="wood_dark", name="cap", n=20)
    if p.arms: [m.tube([(s*h*.1, 0, h*.795), (s*h*.135, 0, h*.7), (s*h*.145, -h*.01, h*.62), (s*h*.14, -h*.035, h*.5), (s*h*.135, -h*.045, h*.455)], h*.026, p.material, "arms/arm", 12, r2=h*.013) for s in (-1, 1)]
    if p.type == "full": [(m.tube([(s*h*.05, 0, h*.5), (s*h*.052, -h*.004, h*.28), (s*h*.055, h*.006, h*.045)], h*.045, p.material, "legs/leg", 14, r2=h*.02), m.prism([(s*h*.055+x*h, y*h) for x, y in ((-.02, .02), (-.026, -.05), (-.015, -.085), (.015, -.085), (.026, -.05), (.02, .02))], 12, h*.035, p.material, "legs/foot")) for s in (-1, 1)]; m.box(0, -h*.02, 0, h*.3, h*.3, 12, "glass", "base")
    else:
        m.rod((0, 0, h*.05 if p.stand == "tripod" else 14), (0, 0, h*.48), h*.012, "metal", "stand/pole")
        if p.stand == "round": m.lathe([(h*.12, 0), (h*.12, 8), (h*.02, 24)], mat="metal", name="stand/base", n=36)
        else: [m.tube([(0, 0, h*.16), (h*.09*math.cos(a), h*.09*math.sin(a), h*.1), (h*.16*math.cos(a), h*.16*math.sin(a), 0)], h*.011, "wood_dark", "stand/leg", 10) for a in (2*math.pi*i/3+math.pi/2 for i in range(3))]
