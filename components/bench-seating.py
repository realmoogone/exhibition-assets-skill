from exkit import *

META = dict(
    zh="影院座椅", en="auditorium seating", category="seating", mount="floor",
    tags=["影院座椅", "报告厅", "礼堂椅", "剧场", "阶梯座位", "auditorium", "cinema seat"],
    locked="Rows step up evenly; seats share arms.",
    params=dict(
        seats=N(6, 1, 20, "每排座位", "seats per row"),
        rows=N(2, 1, 8, "排数", "rows"),
        pitch=L(560, 480, 750, "座距", "seat pitch"),
        row_depth=L(950, 800, 1400, "排距", "row depth"),
        rise=L(160, 0, 500, "每排升高", "rise per row"),
        material=M("red"),
    ),
    presets={"two-rows": {}, "single": dict(rows=1), "theatre": dict(rows=5, seats=10), "flat": dict(rise=0, material="fabric")},
)

def build(m, p):
    W = p.seats*p.pitch+60
    for r in range(p.rows):
        y = (r-(p.rows-1)/2)*p.row_depth; z = r*p.rise
        if z: m.box(0, y, 0, W+300, p.row_depth, z, "dark", "tiers/tier")
        for i in range(p.seats+1): x = (i-p.seats/2)*p.pitch; m.box(x, y+20, z, 50, 420, 600, "dark", "chairs/standard"); m.box(x, y-10, z+600, 60, 380, 35, "wood", "chairs/arm")
        for i in range(p.seats): x = (i-(p.seats-1)/2)*p.pitch; w = p.pitch-64; m.cushion(x, y-20, z+350, w, 470, 110, p.material, "chairs/seat", 35); q = Model(); q.cushion(0, 0, 0, w, 90, 560, p.material, "back", 30); m.place(q, x, y+215, z+430, 0, "chairs", -10)
