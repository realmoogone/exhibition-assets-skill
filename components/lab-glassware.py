from exkit import *

META = dict(
    zh="实验室玻璃器皿", en="laboratory glassware", category="lab", mount="surface",
    tags=["烧杯", "试剂瓶", "锥形瓶", "试管", "实验室", "化学", "beaker", "flask", "test tube"],
    locked="Wall thickness 2 mm; liquid level is a percentage.",
    params=dict(
        type=E("beaker", ["beaker", "erlenmeyer", "round", "bottle", "tubes", "cylinder"], "器皿", "vessel"),
        height=L(150, 40, 1500, "高", "height"),
        fill=N(40, 0, 80, "液面百分比", "fill percent"),
        liquid=M("#3b7bbf", "液体", "liquid"),
    ),
    presets={"beaker": {}, "erlenmeyer": dict(type="erlenmeyer", liquid="#c94f3d"), "round": dict(type="round", height=200, liquid="#4f9a5b"), "bottle": dict(type="bottle", height=180, liquid="#8a5a2b"), "tubes": dict(type="tubes", liquid="#d9a13b"), "cylinder": dict(type="cylinder", height=300)},
)

def build(m, p):
    h = p.height; t = max(1.2, h*.012); f = p.fill/100
    S = {"beaker": [(.34, 0), (.36, .02), (.36, .97), (.39, 1)], "erlenmeyer": [(.36, 0), (.39, .04), (.15, .68), (.15, .96), (.17, 1)], "round": [(.12, 0), (.27, .06), (.37, .25), (.36, .42), (.25, .58), (.12, .66), (.11, .96), (.13, 1)], "bottle": [(.24, 0), (.26, .03), (.26, .58), (.12, .74), (.12, .84)], "cylinder": [(.09, .03), (.09, .97), (.11, 1)]}
    def vessel(P, x=0, y=0, z=0, n="vessel"):
        O = [(r*h, z+e*h) for r, e in P]; m.lathe(O+[(max(1, r-t), e if i else e) for i, (r, e) in enumerate(O[:0:-1])]+[(max(1, O[0][0]-t), O[0][1]+t)], x, y, "glass", n, 32)
        if f:
            top = P[0][1]+(P[-1][1]-P[0][1])*f; Q = [(P[0][0], P[0][1]+t/h)]
            for (a, b), (c, d) in zip(P, P[1:]):
                if d < top: Q.append((c, max(d, P[0][1]+t/h+.001)))
                elif b < top: Q.append((a+(c-a)*(top-b)/(d-b), top)); break
            m.lathe([(max(.5, r*h-t-.4), z+e*h+.2) for r, e in Q], x, y, p.liquid, "liquid", 32)
    if p.type == "tubes":
        W = h*1.5; d = h*.36; [m.box(0, 0, z*h, W, d, h*.05, "wood", "rack/shelf") for z in (0,)]
        X = spread(6, -W/2+W/12, W/2-W/12); m.prism([(-W/2, -d/2), (W/2, -d/2), (W/2, d/2), (-W/2, d/2)], h*.6, h*.65, "wood", "rack/top", "xy", [circle(h*.075, 20, x, 0) for x in X]); [m.box(i*(W/2-h*.025), 0, h*.05, h*.05, d, h*.55, "wood", "rack/end") for i in (-1, 1)]
        for x in X: vessel([(.02, .055), (.055, .08), (.065, .13), (.065, .96), (.075, 1)], x, 0, 0, "tubes/tube")
    else:
        vessel(S[p.type])
        if p.type == "bottle": m.cyl(0, 0, h*.8+h*.04, h*.14, h*.16, "dark", "cap")
        if p.type == "cylinder": m.lathe([(h*.17, 0), (h*.17, h*.02), (h*.1, h*.03)], mat="glass", name="foot", n=6)
        if p.type in ("beaker", "cylinder"): r = (.36 if p.type == "beaker" else .09)*h; [m.box(0, -r-.4, h*e, r*(.5 if i % 2 else .8), 1.6, h*.006, "paper", "marks/mark") for i, e in enumerate((.2, .3, .4, .5, .6, .7, .8))]
