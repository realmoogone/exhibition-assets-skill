from exkit import *
META = dict(zh="餐椅", en="dining chair", category="seating", mount="floor", tags=["椅子", "餐椅", "座椅", "靠背椅", "扶手椅", "chair"],
    locked="Raked back, tapered legs, generic joinery. Not based on any named design.",
    params=dict(width=L(480, 380, 700, "宽", "width"), depth=L(500, 400, 700, "深", "depth"), seat_height=L(450, 380, 520, "座高", "seat height"), height=L(820, 650, 1200, "总高", "overall height"),
        back=E("panel", ["panel", "slats", "ladder", "upholstered"], "靠背样式", "back style"), arms=B(False, "扶手", "armrests"), cushion=B(True, "坐垫", "seat pad"), material=M("wood"), fabric=M("fabric", "布料", "upholstery")),
    presets={"panel": {}, "arm": dict(arms=True, width=560, back="upholstered"), "slat-high": dict(back="slats", height=1000), "ladder": dict(back="ladder", height=900, cushion=False)})
def build(m, p):
    if p.height < p.seat_height+200: raise ValueError("height must be at least seat_height + 200")
    w, d, s = p.width, p.depth, p.seat_height; x, y = w/2-22, d/2-22; pad = 45 if p.cushion else 0; f = s-pad; rake = (p.height-s)*.16
    with m.group("frame"):
        for k in (-1, 1):
            m.loft([[(k*x+i*a, -y+j*a, z) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for a, z in ((13, 0), (19, f-20))], p.material, "front-leg")
            m.loft([[(k*x+i*15, yy+j*a, z) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for a, yy, z in ((13, y+30, 0), (19, y, f), (12, y+rake, p.height-(30 if p.back == "upholstered" else 0)))], p.material, "back-leg")
            m.box(k*x, 0, f-75, 20, 2*y-38, 50, p.material, "side-rail")
        for k in (-1, 1): m.box(0, k*y, f-75, 2*x-38, 20, 50, p.material, "rail")
        m.prism([(-w/2, -d/2), (w/2, -d/2), (w/2, y-20), (-w/2, y-20)], f-20, f, p.material, "seat")
    if pad: m.cushion(0, -10, f, w-20, d-70, pad, p.fabric, "pad", 22)
    at = lambda z: y+rake*(z-f)/(p.height-f)
    with m.group("back"):
        z0, z1 = s+(p.height-s)*.45, p.height-15; W = 2*x-30
        if p.back in ("panel", "upholstered"):
            t = 9 if p.back == "panel" else 24; z0 = z0 if p.back == "panel" else s+90; z1 = z1 if p.back == "panel" else p.height
            m.loft([[(-W/2, at(z)-t, z), (W/2, at(z)-t, z), (W/2, at(z)+t, z), (-W/2, at(z)+t, z)] for z in (z0, z1)], p.material if p.back == "panel" else p.fabric, "panel")
        else:
            bars = (s+60, z1) if p.back == "slats" else spread(4, s+100, z1)
            for z in bars: m.box(0, at(z-20), z-40, W, 20, 40, p.material, "crossbar")
            if p.back == "slats":
                for u in spread(max(3, int(W/75)), -W/2+45, W/2-45): m.bar((u, at(s+60), s+60), (u, at(z1-40), z1-40), 24, 12, p.material, "slat", (0, 1, 0))
    if p.arms:
        with m.group("arms"):
            for k in (-1, 1): m.box(k*x, 10, s+190, 44, 2*y+at(s+200)-y, 24, p.material, "arm"); m.box(k*x, -y+20, f-10, 28, 28, s+200-f, p.material, "post")
