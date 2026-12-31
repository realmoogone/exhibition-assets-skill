from exkit import *

META = dict(
    zh="砖雕门头", en="carved brick doorway", category="heritage", mount="floor",
    tags=["门头", "砖雕", "苏式", "徽派", "垂花门", "大门", "石库门", "马头墙", "入口", "brick gate", "doorway"],
    locked="Brick piers, lintel courses and roof keep fixed proportions; door follows the opening.",
    params=dict(
        opening=L(1600, 900, 4000, "门洞宽", "opening width"),
        height=L(2500, 1900, 4500, "门洞高", "opening height"),
        pier=L(520, 240, 1200, "砖垛宽", "pier width"),
        depth=L(700, 300, 1600, "墙厚", "depth"),
        cap=E("roof", ["roof", "stepped", "flat"], "顶：瓦檐、马头、平", "top"),
        steps=N(3, 0, 7, "踏步数", "steps"),
        lanterns=B(True, "灯笼", "lanterns"),
        drums=B(True, "抱鼓石", "drum stones"),
        walls=L(0, 0, 6000, "两侧墙长", "side wall length"),
        material=M("grey", "砖", "brick"),
        door=M("wood_dark", "门", "door"),
    ),
    presets={"suzhou": {}, "stepped": dict(cap="stepped", steps=1, drums=False, material="white"), "with-walls": dict(walls=2400, opening=1800), "plain": dict(cap="flat", lanterns=False, drums=False, steps=1), "red": dict(door="red", opening=2200, height=2900)},
)

def build(m, p):
    W, H, q, D = p.opening, p.height, p.pier, p.depth; T = W+2*q; z = p.steps*150
    if z: m.box(0, 0, 0, T+400, D+400, z, "stone", "steps/landing"); [m.box(0, -D/2-200-300*(p.steps-i-.5), 0, W+q, 300, 150*(i+1)-20*(i+1 == p.steps), "stone", "steps/step") for i in range(p.steps-1)]
    for i in (-1, 1): x = i*(W+q)/2; m.box(x, 0, z, q+80, D+80, 420, "stone", "piers/plinth"); m.box(x, 0, z+420, q, D, H-420, p.material, "piers/pier"); m.box(x, 0, z+H, q+60, D+60, 90, p.material, "piers/cap")
    m.box(0, 0, z+H, W-60, D-60, 90, p.material, "lintel/course"); h = 460; y = z+H+90; m.box(0, 0, y, T, D, h, p.material, "lintel/wall"); m.box(0, -D/2-15, y+60, W*.62, 30, h-120, "white", "lintel/plaque"); [m.box(s*(W*.31+q*.5), -D/2-12, y+90, q*.72, 24, h-180, "stone", "lintel/carving") for s in (-1, 1)]; y += h
    for k in range(3): m.box(0, 0, y, T+60+110*k, D+60+110*k, 70, p.material, "cornice/course"); y += 70
    for x in spread(max(3, round(T/260)), -T/2+60, T/2-60): m.box(x, -D/2-165, y-70-110, 90, 90, 110, p.material, "cornice/dentil")
    if p.cap == "roof": m.place(m.sub("hip-roof", length=T+900, depth=max(1200, D+900), rise=max(420, (D+900)*.42), lift=260, tile=190), 0, 0, y, 0, "roof")
    elif p.cap == "stepped":
        for k, (a, b, e) in enumerate(((.5, 900, 0), (.8, 450, 1))):
            for s in ((0,) if k == 0 else (-1, 1)): w = T*.5 if k == 0 else T*.27; x = s*T*.385; m.box(x, 0, y, w, D*.6, b, "white", "parapet/wall"); m.place(m.sub("tile-roof", length=max(400, w+160), span=max(400, D*.6+240), pitch=26, tile=150), x, 0, y+b, 0, "parapet/coping")
    else: m.box(0, 0, y, T+420, D+420, 120, "stone", "coping")
    m.box(0, D*.1, z, W, 160, 90, "stone", "door/sill")
    for i in (-1, 1): m.box(i*(W/2-45), D*.1, z+90, 90, 140, H-90, p.door, "door/jamb"); w = W/2-94; m.box(i*(w/2+3), D*.1, z+95, w, 55, H-190, p.door, "door/leaf"); m.lathe([(46, 0), (40, 14), (16, 20), (12, 34)], 0, 0, "brass", "door/knob", 14); t = m.parts[-1]; t.verts = [(i*110+a, D*.1-27-e, z+H*.48+b) for a, b, e in t.verts]; t.arcs = []; t.orient()
    m.box(0, D*.1, z+H-90, W-180, 140, 90, p.door, "door/head")
    if p.drums:
        for i in (-1, 1): x = i*(W/2+q*.5); m.box(x, -D/2-250, z*.999 if z else 0, 200, 420, 200, "stone", "drums/base"); m.prism(circle(200, 20, -D/2-260, z+390), x-75, x+75, "stone", "drums/drum", "yz")
    if p.lanterns: [m.place(m.sub("paper-lantern", diameter=280, height=300), i*(W/2+q*.5), -D/2-330, y-170, 0, "lanterns") for i in (-1, 1)]
    if p.walls: [m.box(i*(T/2+p.walls/2), 0, 0, p.walls, min(300, D*.6), z+H-200, "white", "walls/wall") or m.place(m.sub("tile-roof", length=max(400, p.walls), span=max(400, min(300, D*.6)+260), pitch=28, tile=170, ridge_ends=False), i*(T/2+p.walls/2), 0, z+H-200, 0, "walls/coping") for i in (-1, 1)]
