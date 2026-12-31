from exkit import *

META = dict(
    zh="全息展柜", en="holographic display case", category="media", mount="floor",
    tags=["全息", "幻影成像", "展柜", "多媒体", "金字塔", "hologram", "pepper ghost"],
    locked="Reflecting planes stand at 45 degrees.",
    params=dict(
        width=L(1200, 400, 3000, "宽", "width"),
        height=L(2100, 900, 3500, "总高", "overall height"),
        base=L(850, 200, 1300, "台高", "base height"),
        sides=E("three", ["three", "four", "one"], "观看面", "viewing sides"),
        material=M("metal_black"),
    ),
    presets={"three-sided": {}, "pyramid": dict(sides="four", width=900), "front": dict(sides="one", width=1600)},
)

def build(m, p):
    W, H, b = p.width, p.height, p.base; top = max(120, H*.1); h = H-b-top
    if h < W*.3: raise ValueError("case too low for its width; raise it or narrow it")
    m.box(0, 0, 0, W-80, W-80, 80, "dark", "plinth"); m.box(0, 0, 80, W, W, b-80, p.material, "base"); m.box(0, 0, H-top, W, W, top, p.material, "head"); m.box(0, 0, H-top-8, W-120, W-120, 8, "screen", "screen"); v = min(h, W/2)*.94; e = W/2-30
    if p.sides == "one": m.prism([(-e, b+4), (-e+8, b+4), (min(e, -e+v*2)+0, b+4+min(h, 2*e)*.94), (min(e, -e+v*2)-8, b+4+min(h, 2*e)*.94)], -W/2+40, W/2-40, "glass", "mirror", "yz")
    else: q = lambda s, z: [(x*s, y*s, z) for x, y in ((-e, -e), (e, -e), (e, e), (-e, e))]; z1 = b+4; z2 = H-top-12; m.loft([q(.04, z1), q(min(1, (z2-z1)/e), z1+min(e, z2-z1)), q(min(1, (z2-z1)/e)-8/e, z1+min(e, z2-z1)), q(.02, z1+9)], "glass", "pyramid", closed=True)
    P = [(-1, -1), (1, -1), (1, 1), (-1, 1)]; [m.box(i*(W/2-15), j*(W/2-15), b, 30, 30, h, p.material, "frame/post") for i, j in P]
    if p.sides != "four": m.box(0, W/2-10, b, W-60, 20, h, p.material, "back")
    if p.sides == "one": [m.box(i*(W/2-10), 0, b, 20, W-60, h, p.material, "side") for i in (-1, 1)]
