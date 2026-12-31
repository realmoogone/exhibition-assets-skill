from exkit import *

META = dict(
    zh="藤面椅", en="cane-back chair", category="seating", mount="floor",
    tags=["藤面椅", "藤编椅", "中古", "餐椅", "咖啡馆", "侘寂", "cane chair", "rattan"],
    locked="Cane panel is a light lattice; joints keep their size.",
    params=dict(
        width=L(500, 400, 700, "宽", "width"),
        depth=L(520, 420, 750, "深", "depth"),
        seat=L(450, 380, 750, "座高", "seat height"),
        height=L(800, 650, 1200, "总高", "overall height"),
        arms=B(True, "扶手", "arms"),
        cane=N(9, 4, 16, "藤格数", "cane cells across"),
        material=M("wood"),
    ),
    presets={"with-arms": {}, "side": dict(arms=False), "dark": dict(material="wood_dark")},
)

def build(m, p):
    if p.height < p.seat+250: raise ValueError("height must be at least seat + 250")
    W, D, S, H = p.width, p.depth, p.seat, p.height; x, y = W/2-18, D/2-22; rk = (H-S)*.2
    for i in (-1, 1): m.rod((i*(x+14), -y-10, 0), (i*x, -y, S if not p.arms else S+200), 13, p.material, "frame/front-leg", 12, r2=17); m.tube([(i*(x+10), y+40, 0), (i*x, y, S), (i*x, y+rk, H-10)], 15, p.material, "frame/back-leg", 12); m.box(i*x, 0, S-52, 22, 2*y, 40, p.material, "frame/side-rail")
    for j in (-1, 1): m.box(0, j*y, S-52, 2*x, 22, 40, p.material, "frame/rail")
    m.prism(rrect(W-10, D-20, 40, 4), S-12, S+8, p.material, "seat/frame", "xy", [rrect(W-90, D-100, 26, 4)]); Q = lambda u, z: (u, y+rk*(z-S)/(H-10-S), z); z0, z1 = S+(H-S)*.32, H-22
    for z in (z0, z1): m.bar(Q(-x, z), Q(x, z), 20, 34, p.material, "back/rail")
    def cane(P, u0, u1, v0, v1, name):
        n = p.cane; k = max(2, round(n*(v1-v0)/(u1-u0)))
        for u in spread(n+1, u0, u1): m.bar(P(u, v0), P(u, v1), 5, 3, "#d9bd86", name, (0, 1, .01))
        for v in spread(k+1, v0, v1): m.bar(P(u0, v), P(u1, v), 2, 5, "#d9bd86", name)
    cane(Q, -x+14, x-14, z0+16, z1-16, "back/cane"); n = p.cane
    for u in spread(n+1, -W/2+52, W/2-52): m.box(u, 0, S-1, 5, D-100, 3, "#d9bd86", "seat/cane")
    for v in spread(n+1, -D/2+57, D/2-57): m.box(0, v, S-3.5, W-90, 5, 3, "#d9bd86", "seat/cane")
    if p.arms: [m.tube([(i*x, -y-22, S+205), (i*(x+4), -y*.2, S+215), (i*x, y+rk*.32, S+222)], 15, p.material, "arms/arm", 12) for i in (-1, 1)]
