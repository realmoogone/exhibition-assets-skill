from exkit import *
META = dict(zh="中式条凳", en="trestle bench", category="seating", mount="floor", tags=["条凳", "板凳", "长凳", "中式", "民俗", "trestle"],
    locked="Splayed legs, cross rail between each pair.",
    params=dict(length=L(1100, 400, 2400, "长", "length"), depth=L(160, 120, 400, "凳面深", "seat depth"), height=L(460, 200, 520, "高", "height"), splay=L(70, 0, 140, "腿外撇", "leg splay"), material=M("wood_dark")),
    presets={"long": {}, "stool": dict(length=420, depth=260, height=420, splay=40), "low": dict(length=600, height=260, splay=40)})
def build(m, p):
    t = 40; z = p.height-t; m.box(0, 0, z, p.length, p.depth, t, p.material, "seat"); x = p.length/2-min(140, p.length*.18); y = p.depth/2-25
    for s in (-1, 1):
        with m.group("legs"):
            for k in (-1, 1): m.bar((s*(x+p.splay*.5), k*(y+p.splay), 0), (s*x, k*y, z), 42, 42, p.material, "leg", (0, 1, 0))
            f = .4; m.box(s*(x+p.splay*.5*(1-f)), 0, z*f-20, 26, 2*(y+p.splay*(1-f)), 40, p.material, "rail")
