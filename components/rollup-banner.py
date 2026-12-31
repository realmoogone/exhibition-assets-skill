from exkit import *

META = dict(
    zh="易拉宝", en="roll-up banner", category="signage", mount="floor",
    tags=["易拉宝", "展架", "海报架", "X展架", "展会", "banner", "roll-up"],
    locked="Print area equals width by height.",
    params=dict(
        width=L(800, 400, 2000, "画面宽", "print width"),
        height=L(2000, 800, 3000, "画面高", "print height"),
        type=E("rollup", ["rollup", "x-stand", "frame"], "形式", "type"),
        double=B(False, "双面", "double sided"),
        material=M("paper", "画面", "print"),
    ),
    presets={"rollup": {}, "x-stand": dict(type="x-stand", height=1800), "frame": dict(type="frame", width=1000), "double": dict(double=True)},
)

def build(m, p):
    W, H = p.width, p.height
    if p.type == "rollup":
        m.prism([(-90, 0), (90, 0), (90, 50), (55, 85), (-55, 85), (-90, 50)], -W/2-15, W/2+15, "metal", "base", "yz"); [m.box(0, y, 85, W, 2, H, p.material, "print") for y in ((-20, 20) if p.double else (0,))]; m.box(0, 0, 85+H, W+10, 50 if p.double else 26, 24, "metal", "top rail"); m.rod((0, 40 if not p.double else 0, 85), (0, 16 if not p.double else 0, 85+H), 8, "metal", "pole")
    elif p.type == "x-stand":
        for s in (-1, 1): m.rod((s*W*.46, -8, 40+H*.02), (-s*W*.46, 8*s, 40+H*.98), 7, "metal_black", "frame/arm"); m.rod((s*W*.34, -120, 0), (0, 14, 40+H*.45), 9, "metal_black", "frame/leg")
        m.rod((0, 420, 0), (0, 14, 40+H*.45), 9, "metal_black", "frame/leg"); m.box(0, -24, 40, W, 2, H, p.material, "print")
        if p.double: m.box(0, 30, 40, W, 2, H, p.material, "print")
    else:
        for x in (-W/2-15, W/2+15): m.box(x, 0, 30, 30, 30, H+30, "metal_black", "frame/post"); m.box(x, 0, 0, 60, 460, 30, "metal_black", "frame/foot")
        for z in (30, 60+H-30): m.box(0, 0, z, W, 30, 30, "metal_black", "frame/rail")
        for y in ((-8, 8) if p.double else (0,)): m.box(0, y, 60, W, 4, H-30, p.material, "print")
