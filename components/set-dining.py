import math
from exkit import *
META = dict(zh="餐桌椅组合", en="dining set", category="set", mount="floor", tags=["餐桌椅", "组合", "成套", "会议桌椅", "洽谈桌椅", "dining set", "meeting set"], locked="Chairs come from chair-dining and stay separate groups, so single chairs can be taken out.", params=dict(seats=N(6, 2, 20, "座位数", "seats"), round=B(False, "圆桌", "round table"), pitch=L(650, 550, 900, "单座占宽", "width per seat"), depth=L(850, 700, 1500, "桌深", "table depth"), tuck=L(150, 0, 350, "椅子推入量", "how far chairs tuck in"), back=E("panel", ["panel", "slats", "ladder", "upholstered"], "椅背", "chair back"), material=M("wood")), presets={"six": {}, "round-four": dict(seats=4, round=True), "meeting-twelve": dict(seats=12, depth=1200, back="upholstered"), "cafe-two": dict(seats=2, depth=700)})
def build(m, p):
    c = m.sub("chair-dining", back=p.back, material=p.material); n = p.seats
    if p.round:
        D = max(700, n*p.pitch/math.pi); 
        if D > 2400: raise ValueError("too many seats for a round table; the limit is a 2400 mm top")
        m.place(m.sub("table-round", diameter=D, top_material=p.material), 0, 0, 0, 0, "table"); R = D/2+250-p.tuck; [m.place(c, R*math.cos(a), R*math.sin(a), 0, math.degrees(a)-90, f"chair-{i+1}") for i, a in enumerate(2*math.pi*(i+.5)/n for i in range(n))]; return
    ends = 2 if n % 2 == 0 and n >= 6 else n % 2; k = (n-ends)//2; L = max(700, k*p.pitch+100); m.place(m.sub("table-rect", length=min(6000, L), depth=p.depth, top_material=p.material, overhang=min(80, L*.1)), 0, 0, 0, 0, "table"); j = 1
    for s in (-1, 1):
        for x in spread(k, -(k-1)*p.pitch/2, (k-1)*p.pitch/2) if k else []: m.place(c, x, s*(p.depth/2+250-p.tuck), 0, 0 if s > 0 else 180, f"chair-{j}"); j += 1
    for i in range(ends): s = (1, -1)[i]; m.place(c, s*(L/2+250-p.tuck), 0, 0, -90*s, f"chair-{j}"); j += 1
