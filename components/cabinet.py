from exkit import *
META = dict(zh="柜子", en="cabinet", category="storage", mount="floor", tags=["柜子", "边柜", "储物柜", "文件柜", "衣柜", "电视柜", "斗柜", "cabinet", "sideboard"], locked="Full-overlay fronts with 3 mm gaps.",
    params=dict(width=L(1200, 300, 4800, "宽", "width"), depth=L(450, 250, 700, "深", "depth"), height=L(800, 300, 2700, "高", "height"), doors=N(3, 0, 12, "门扇数", "doors"), drawers=N(0, 0, 8, "抽屉层数", "drawer rows"), drawer_height=L(180, 100, 400, "抽屉高（有门时生效）", "drawer height, used when there are doors"), legs=L(80, 0, 250, "脚高", "leg height"), handle=E("bar", ["bar", "knob", "none"], "拉手", "handle"), material=M("wood"), front=M("wood", "门板", "fronts")),
    presets={"sideboard": {}, "chest": dict(doors=0, drawers=4, width=900, height=800), "wardrobe": dict(width=2000, depth=600, height=2400, doors=4, legs=60), "tv-unit": dict(width=2000, height=450, depth=400, doors=4), "file": dict(width=900, height=1800, doors=2, material="white", front="white")})
def build(m, p):
    H = p.height-p.legs; dz = p.drawers*p.drawer_height; n = max(1, p.doors)
    if not p.doors and not p.drawers: raise ValueError("give at least one door or drawer")
    if not p.doors: hd = H/p.drawers; dz = H
    else: hd = p.drawer_height
    if p.doors and H-dz < 150: raise ValueError("no room for doors under the drawers; lower drawers or drawer_height, or set doors=0")
    m.box(0, 10, p.legs, p.width, p.depth-20, H, p.material, "carcass"); w = p.width/n; y = -p.depth/2+10
    def handle(x, z, vertical):
        if p.handle == "knob": m.rod((x, y-10, z), (x, y-34, z), 10, "metal_black", "knob")
        elif p.handle == "bar": m.box(x, y-30, z-60 if vertical else z-5, 10 if vertical else 140, 10, 120 if vertical else 10, "metal_black", "handle"); [m.rod((x+a, y-10, z+b), (x+a, y-26, z+b), 4, "metal_black", "stud") for a, b in (((0, -45), (0, 45)) if vertical else ((-55, 0), (55, 0)))]
    with m.group("fronts"):
        for i in range(n):
            x = -p.width/2+(i+.5)*w
            for r in range(p.drawers): z = p.height-(r+1)*hd; m.box(x, y, z+1.5, w-3, 20, hd-3, p.front, "drawer"); handle(x, z+hd/2, False)
            if p.doors: h = H-dz; m.box(x, y, p.legs+1.5, w-3, 20, h-3, p.front, "door"); handle(x+(w/2-45)*(1 if i % 2 == 0 and i < n-1 else -1), p.legs+(h*.5 if h > 1200 else h-110 if h > 300 else h/2), True)
    if p.legs:
        for i in (-1, 1):
            for j in (-1, 1): m.box(i*(p.width/2-50), j*(p.depth/2-60), 0, 40, 40, p.legs, "metal_black", "legs/leg")
