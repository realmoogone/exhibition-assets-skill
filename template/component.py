from exkit import *

META = dict(
    zh="方凳", en="square stool", category="seating", mount="floor",   # mount: floor, surface, wall or ceiling
    tags=["凳子", "方凳", "stool"],
    locked="Seat is always 30 mm thick.",
    params=dict(
        width=L(360, 250, 600, "宽", "width"),             # L: length in mm (default, min, max)
        height=L(450, 300, 800, "高", "height"),
        rails=B(True, "横撑", "rails"),                    # B: on or off; N: whole number; E: choice
        material=M("wood"),                                # M: material name or #rrggbb
    ),
    presets={"standard": {}, "bar": dict(height=750, width=320)},
)

def build(m, p):
    z = p.height - 30
    m.box(0, 0, z, p.width, p.width, 30, p.material, "seat")   # x, y, bottom z, width, depth, height
    a = p.width/2 - 30
    for i in (-1, 1):
        for j in (-1, 1):
            m.box(i*a, j*a, 0, 36, 36, z, p.material, "legs/leg")
    if p.rails:
        for s in (-1, 1):
            m.box(0, s*a, z*.3, 2*a-36, 20, 36, p.material, "rails/rail")
