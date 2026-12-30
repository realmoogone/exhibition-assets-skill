from exkit import *
META = dict(zh="吧椅", en="bar stool", category="seating", mount="floor", tags=["吧椅", "吧凳", "高脚凳", "酒吧", "bar stool", "counter stool"],
    locked="Foot rest 420 mm below the seat.", params=dict(seat_height=L(750, 600, 850, "座高", "seat height"), width=L(420, 320, 560, "宽", "width"), back=L(220, 0, 450, "靠背高，0 为无", "back height, 0 for none"), base=E("frame", ["frame", "pedestal"], "底座", "base"), material=M("metal_black", "框架材质", "frame material"), fabric=M("leather", "座面", "seat material")),
    presets={"low-back": {}, "backless": dict(back=0), "pedestal": dict(base="pedestal", back=180), "counter": dict(seat_height=650)})
def build(m, p):
    w, s = p.width, p.seat_height; m.cushion(0, 0, s-60, w, w, 60, p.fabric, "seat", 20); z = s-60; y = w/2-20
    if p.base == "frame":
        with m.group("frame"):
            for i in (-1, 1):
                for j in (-1, 1): m.rod((i*(y+25), j*(y+25), 0), (i*y, j*y, z), 10, p.material, "leg")
            q = y+25*(1-(s-420)/z) if s > 420 else y
            for a, b in (((-q, -q), (q, -q)), ((q, -q), (q, q)), ((q, q), (-q, q)), ((-q, q), (-q, -q))): m.rod((*a, max(120, s-420)), (*b, max(120, s-420)), 8, p.material, "foot-rail")
    else:
        m.lathe([(w*.5, 0), (w*.5, 10), (w*.3, 18), (28, 30)], mat=p.material, name="base", n=36); m.cyl(0, 0, 30, 24, z-30, p.material, "column")
        m.tube([(x, yy-30, s-420) for x, yy in circle(130, 28)], 9, p.material, "foot-ring", 8, closed=True); m.rod((0, 0, s-420), (0, -160, s-420), 8, p.material, "foot-arm")
    if p.back:
        with m.group("back"):
            for i in (-1, 1): m.rod((i*(w/2-60), y, s-40), (i*(w/2-60), y+p.back*.15, s+p.back-20), 9, p.material, "post")
            a = [(-w/2+10, y-10), (w/2-10, y-10), (w/2-10, y+20), (-w/2+10, y+20)]; k = p.back*.15; z0 = s+max(30, p.back-160)
            m.loft([[(x, yy+k*(zz-s)/p.back, zz) for x, yy in a] for zz in (z0, s+p.back)], p.fabric, "pad")
