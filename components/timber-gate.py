import math
from exkit import *

META = dict(
    zh="中式大门", en="timber gatehouse", category="heritage", mount="floor",
    tags=["中式大门", "门头", "门楼", "垂花门", "苏式", "徽派", "寺庙山门", "gatehouse", "chinese gate"],
    locked="Doors, studs and roof follow the opening. Not a survey of a real gate.",
    params=dict(
        opening=L(2400, 1200, 6000, "门洞宽", "opening width"),
        height=L(3000, 2200, 6000, "檐柱高", "column height"),
        depth=L(1600, 600, 4000, "进深", "depth"),
        walls=L(1200, 0, 6000, "两侧墙长", "side wall length"),
        studs=N(5, 0, 9, "门钉路数", "door stud rows"),
        drums=B(True, "门枕石", "drum stones"),
        eaves=E("straight", ["straight", "upturned"], "屋檐：平直、起翘", "eaves"),
        open=N(0, 0, 90, "开启角（度）", "door angle in degrees"),
        wall=M("white", "墙", "wall"),
        material=M("wood_dark"),
    ),
    presets={"courtyard": {}, "village": dict(walls=600, studs=0, wall="grey"), "grand": dict(opening=3600, height=4200, depth=2600, studs=9, material="red"), "open": dict(open=80), "pavilion-gate": dict(walls=0), "upturned": dict(eaves="upturned"), "temple": dict(eaves="upturned", material="red", wall="#c9a24a", opening=3200, height=3600, depth=2400, studs=7)},
)

def build(m, p):
    W, H, D = p.opening, p.height, p.depth; c = max(140, W*.07)
    for i in (-1, 1):
        for j in (-1, 1): x, y = i*(W/2+c/2), j*(D/2-c/2); m.cyl(x, y, 0, c*.85, 100, "stone", "plinths/plinth"); m.cyl(x, y, 100, c/2, H-100, p.material, "columns/column")
        m.box(i*(W/2+c/2), 0, H-c*1.3, c*.7, D-2*c, c*1.1, p.material, "beams/side")
        if p.walls: m.box(i*(W/2+c+p.walls/2), 0, 0, p.walls, 300, H-300, p.wall, "walls/wall"); m.place(m.sub("tile-roof", length=max(400, p.walls), span=600, pitch=28, ridge_ends=False), i*(W/2+c+p.walls/2), 0, H-300, 0, "walls/coping")
        if p.drums: m.box(i*(W/2-60), -D*.18-260, 0, 200, 420, 180, "stone", "drums/base"); m.prism(circle(190, 24, -D*.18-280, 365), i*(W/2-60)-80, i*(W/2-60)+80, "stone", "drums/drum", "yz")
    for j in (-1, 1): m.box(0, j*(D/2-c/2), H-c*1.3, W, c*.7, c*1.1, p.material, "beams/front")
    hd = H-c*1.3-500; m.box(0, 0, hd, W, 90, 500, p.material, "lintel"); m.box(0, -60, hd+90, W*.42, 30, 320, "wood", "plaque")
    for i in (-1, 1):
        q = Model(); w = W/2-4; q.box(-i*w/2, 0, 0, w, 60, hd-12, p.material, "leaf"); q.tube([(-i*(w-130)+60*math.sin(a), -44, hd*.48+60*math.cos(a)) for a in (2*math.pi*k/16 for k in range(16))], 8, "brass", "ring", 8, closed=True)
        for r in range(p.studs):
            for s in range(5): q.lathe([(28, 0), (20, 14), (1, 20)], 0, 0, "brass", "studs/stud", 10); t = q.parts[-1]; t.verts = [(-i*(w*(s+.7)/5.6)+v[0], -30-v[2], hd*(r+.7)/(p.studs+.4)+v[1]) for v in t.verts]; t.arcs = []; t.orient()
        m.place(q, i*(W/2-2), 0, 6, -i*p.open, "doors")
    T = m.sub("hip-roof", length=max(W+2*c+1100, D+1200), depth=D+1200, rise=(D+1200)*.42, lift=380, tile=220) if p.eaves == "upturned" else m.sub("tile-roof", length=min(12000, W+2*c+900), span=D+1000, pitch=30, overhang=300); m.place(T, 0, 0, H-c*.2, 0, "roof")
