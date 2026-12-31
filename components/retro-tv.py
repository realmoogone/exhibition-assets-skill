from exkit import *

META = dict(
    zh="老式电视机", en="retro television", category="props", mount="floor",
    tags=["老电视", "复古", "电视机", "七十年代", "八十年代", "怀旧", "年代展", "retro tv"],
    locked="Cabinet, tube and controls scale together; legs can be left off.",
    params=dict(
        width=L(700, 250, 2500, "宽", "width"),
        legs=B(True, "木脚", "legs"),
        antenna=B(True, "天线", "antenna"),
        material=M("wood"),
    ),
    presets={"on-legs": {}, "table-top": dict(legs=False), "white": dict(material="white"), "photo-prop": dict(width=2000, antenna=False)},
)

def build(m, p):
    W = p.width; H, D = W*.68, W*.55; z = W*.52 if p.legs else W*.025; m.prism([(x, y+z+H/2) for x, y in rrect(W, H, W*.05, 4)], -D/2, D/2, p.material, "cabinet/body", "xz"); m.box(0, D/2, z+H*.12, W*.7, D*.2, H*.72, "dark", "cabinet/back"); sw = W*.68; x = -W*.12
    m.prism([(a+x, b+z+H/2) for a, b in rrect(sw+W*.05, H*.86, W*.09, 5)], -D/2-W*.015, -D/2, "metal", "screen/bezel", "xz"); m.loft([[(a+x, -D/2-W*.015-e, b+z+H/2) for a, b in rrect(sw*k, H*.78*k, W*.08*k, 5)] for k, e in ((1, 0), (.93, W*.018), (.7, W*.032), (.3, W*.038))], "screen", "screen/tube")
    for i, r in ((0, .045), (1, .045)): m.rod((W*.38, -D/2-W*.045, z+H*(.8-.2*i)), (W*.38, -D/2, z+H*(.8-.2*i)), W*r, "metal_black", "controls/knob", 20); m.box(W*.38, -D/2-W*.047, z+H*(.8-.2*i)-W*.035, W*.012, W*.01, W*.07, "metal", "controls/mark")
    [m.box(W*.38, -D/2-W*.004, z+H*(.12+.055*i), W*.15, W*.008, H*.022, "dark", "controls/grille") for i in range(6)]
    if p.legs: [m.rod((i*W*.42, j*D*.42, 0), (i*W*.33, j*D*.3, z), W*.014, p.material, "legs/leg", 12, r2=W*.024) for i in (-1, 1) for j in (-1, 1)]; m.box(0, 0, z-W*.03, W*.78, D*.75, W*.03, p.material, "legs/frame")
    else: [m.cyl(i*W*.38, j*D*.36, 0, W*.025, z, "dark", "feet/foot") for i in (-1, 1) for j in (-1, 1)]
    if p.antenna: m.lathe([(W*.09, z+H-2), (W*.07, z+H+W*.035), (W*.02, z+H+W*.05)], mat="dark", name="antenna/base"); [m.rod((0, 0, z+H+W*.03), (i*W*.3, 0, z+H+W*.48), W*.004, "metal", "antenna/rod", 6) for i in (-1, 1)]
