from exkit import *
META = dict(zh="会客沙发组合", en="lounge set", category="set", mount="floor", tags=["沙发组合", "会客", "洽谈区", "休息区", "成套", "lounge set"], locked="Built from sofa-modular, armchair-lounge and coffee-table; each stays a separate group.", params=dict(seats=N(3, 1, 6, "沙发座数", "sofa seats"), armchairs=N(2, 0, 3, "单椅数", "armchairs"), gap=L(400, 300, 900, "茶几间距", "gap to the table"), rug=B(True, "地毯", "rug"), plant=B(False, "盆栽", "plant"), fabric=M("fabric", "布料", "upholstery")), presets={"standard": {}, "small": dict(seats=2, armchairs=1), "vip": dict(seats=4, armchairs=3, plant=True, fabric="fabric_warm")})
def build(m, p):
    s = m.sub("sofa-modular", seats=p.seats, fabric=p.fabric); W = s.info["overall_width"] if "overall_width" in s.info else s.info["size_mm"][0]; T = min(2000, max(700, W*.55)); y = -450-p.gap-300; z = 10 if p.rug else 0
    if p.rug: R = W+600; m.box(0, y+100, 0, R, 2900+p.gap, 10, "fabric_warm", "rug")
    m.place(s, 0, 0, z, 0, "sofa"); m.place(m.sub("coffee-table", length=T), 0, y, z, 0, "coffee-table"); c = m.sub("armchair-lounge")
    for i, x in enumerate(spread(p.armchairs, -(p.armchairs-1)*425, (p.armchairs-1)*425) if p.armchairs else []): m.place(c, x, y-300-p.gap-390, z, 180, f"armchair-{i+1}")
    if p.plant: m.place(m.sub("planter", plant_height=1000), W/2+350, 100, 0, 0, "plant")
