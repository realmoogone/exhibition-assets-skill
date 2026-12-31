import math
from exkit import *

META = dict(
    zh="导视图标", en="wayfinding pictogram", category="signage", mount="wall",
    tags=["导视", "图标", "卫生间", "电梯", "楼梯", "无障碍", "箭头", "指示牌", "门牌", "pictogram", "restroom", "sign"],
    locked="Own drawing on a 100-unit grid; strokes scale with the size.",
    params=dict(
        symbol=E("arrow", ["arrow", "man", "woman", "restroom", "lift", "stairs", "wheelchair", "exit", "info", "no-photo", "cafe", "cloakroom"], "图标", "symbol"),
        size=L(200, 40, 2000, "高", "size"),
        depth=L(8, 1, 100, "厚", "depth"),
        rotate=N(0, 0, 315, "箭头旋转角", "arrow rotation in degrees"),
        plate=B(False, "底板", "back plate"),
        material=M("metal_black"),
    ),
    presets={"arrow": {}, "restroom": dict(symbol="restroom"), "man": dict(symbol="man"), "woman": dict(symbol="woman"), "wheelchair": dict(symbol="wheelchair", plate=True), "lift": dict(symbol="lift"), "stairs": dict(symbol="stairs"), "exit": dict(symbol="exit", plate=True, material="#1f7a4a"), "info": dict(symbol="info"), "no-photo": dict(symbol="no-photo"), "cafe": dict(symbol="cafe"), "cloakroom": dict(symbol="cloakroom")},
)

def build(m, p):
    k = p.size/100; y1 = -p.depth*(1.6 if p.plate else 0); y0 = y1-p.depth; ink = "white" if p.plate else p.material; S = []
    def poly(P, name="ink", holes=()): S.append(([(x*k, z*k) for x, z in P], name, [[(x*k, z*k) for x, z in h] for h in holes]))
    def disc(x, z, r, hole=0): poly(circle(r, 28, x, z), "ink", [circle(hole, 28, x, z)] if hole else ())
    def line(P, w):
        for i, ((ax, az), (bx, bz)) in enumerate(zip(P, P[1:])): l = math.dist((ax, az), (bx, bz)); nx, nz = -(bz-az)/l*w/2, (bx-ax)/l*w/2; e = w*.5 if i else 0; ux, uz = (bx-ax)/l*e, (bz-az)/l*e; poly([(ax-ux+nx, az-uz+nz), (ax-ux-nx, az-uz-nz), (bx-nx, bz-nz), (bx+nx, bz+nz)])
    def man(x): disc(x, 91, 8.5); poly([(x-15, 80), (x+15, 80), (x+19, 74), (x+19, 43), (x+12.5, 43), (x+12.5, 70), (x+11, 70), (x+11, 1), (x+1.5, 1), (x+1.5, 42), (x-1.5, 42), (x-1.5, 1), (x-11, 1), (x-11, 70), (x-12.5, 70), (x-12.5, 43), (x-19, 43), (x-19, 74)])
    def woman(x): disc(x, 91, 8.5); poly([(x-11, 80), (x+11, 80), (x+16, 75), (x+25, 47), (x+19, 45), (x+12, 66), (x+10.5, 66), (x+21, 30), (x+10, 30), (x+10, 1), (x+1.5, 1), (x+1.5, 30), (x-1.5, 30), (x-1.5, 1), (x-10, 1), (x-10, 30), (x-21, 30), (x-10.5, 66), (x-12, 66), (x-19, 45), (x-25, 47), (x-16, 75)])
    s = p.symbol
    if s == "arrow":
        a = math.radians(p.rotate); P = [(-46, 45), (22, 45), (-4, 71), (9, 84), (50, 50), (50, 50), (9, 16), (-4, 29), (22, 55-0), (-46, 55)]; P = [(-46, 44), (22, 44), (-3, 19), (6, 9), (47, 50), (6, 91), (-3, 81), (22, 56), (-46, 56)]; poly([(x*math.cos(a)-(z-50)*math.sin(a), 50+x*math.sin(a)+(z-50)*math.cos(a)) for x, z in P])
    elif s == "man": man(0)
    elif s == "woman": woman(0)
    elif s == "restroom": man(-30); woman(30); poly([(-1.5, 1), (1.5, 1), (1.5, 99), (-1.5, 99)])
    elif s == "lift": poly([(-36, 1), (36, 1), (36, 78), (-36, 78)], "ink", [[(-30, 7), (30, 7), (30, 72), (-30, 72)]]); poly([(-2, 7.5), (2, 7.5), (2, 71.5), (-2, 71.5)]); poly([(-22, 84), (-6, 84), (-14, 98)]); poly([(6, 98), (14, 84), (22, 98)])
    elif s == "stairs": poly([(-46, 6), (46, 6), (46, 70), (26, 70), (26, 54), (8, 54), (8, 38), (-10, 38), (-10, 22), (-28, 22), (-28, 16), (-46, 16)]); poly([(-44, 40), (-8, 74), (-16, 82), (10, 86), (6, 60), (-2, 68), (-38, 34)])
    elif s == "wheelchair":
        disc(-8, 92, 7.5); poly([(28*math.cos(e)-2, 29+28*math.sin(e)) for e in (math.radians(140+232*j/28) for j in range(29))]+[(20.5*math.cos(e)-2, 29+20.5*math.sin(e)) for e in (math.radians(372-232*j/28) for j in range(29))]); poly([(-13, 80), (-4, 80), (-1.5, 62), (18, 62), (18, 54), (0, 54), (1, 46), (24, 46), (34, 16), (43, 19), (47, 10), (28, 5), (17, 37), (-10, 37)])
    elif s == "exit": disc(14, 88, 8); line([(6, 74), (-6, 46), (10, 28), (6, 4)], 11); line([(-6, 46), (-18, 28), (-38, 26)], 10); line([(7, 72), (26, 58), (40, 66)], 7); line([(4, 73), (-16, 70), (-24, 54)], 7)
    elif s == "info": disc(0, 50, 48, 41); disc(0, 73, 6.5); poly([(-11, 56), (6, 56), (6, 26), (12, 26), (12, 20), (-12, 20), (-12, 26), (-6, 26), (-6, 50), (-11, 50)])
    elif s == "no-photo":
        disc(0, 50, 49, 42); poly([(-27, 32), (27, 32), (27, 62), (12, 62), (8, 69), (-8, 69), (-12, 62), (-27, 62)], "ink", [circle(10.5, 24, 0, 47)]); disc(0, 47, 6.5); a = math.pi/4; line([(-29.5, 79.5), (29.5, 20.5)], 6)
    elif s == "cafe": poly([(-34, 58), (22, 58), (22, 36), (12, 18), (-24, 18), (-34, 36)]); poly([(30+0, 52), (22.5, 52), (22.5, 46), (29, 46), (34, 41), (29, 34), (22.5, 34), (22.5, 28), (32, 28), (41, 41)][::-1]); poly([(-42, 6), (30, 6), (30, 12), (-42, 12)]); [line([(x, 66), (x+4, 76), (x-2, 84), (x+3, 94)], 4.5) for x in (-20, -6, 8)]
    else: line([(-4, 80), (2, 88), (9, 82), (0, 72), (0, 62)], 6); poly([(0, 65), (45, 32), (45, 24), (-45, 24), (-45, 32)], "ink", [[(0, 56), (34, 31), (-34, 31)]])
    for i, (P, name, h) in enumerate(S): m.prism(P, y0-(.06*(i % 2) if len(S) > 1 else 0), y1, ink, "symbol/"+name, "xz", h)
    if p.plate: a = p.size*.72; m.prism([(x, z+p.size/2) for x, z in rrect(2*a, 2*a, a*.18, 5)], y1, 0, p.material, "plate", "xz")
    lo = m.bbox()[0][2]
    for q in m.parts: q.verts = [(x, y, z-lo) for x, y, z in q.verts]
