from exkit import *

META = dict(
    zh="茶席", en="tea table set", category="set", mount="floor",
    tags=["茶室", "茶席", "茶桌", "禅意", "侘寂", "新中式", "会客", "tea room"],
    locked="Table, seats and tea ware scale together.",
    params=dict(
        length=L(1800, 1200, 3600, "桌长", "table length"),
        seats=N(4, 1, 8, "座位数", "seats"),
        low=B(False, "榻榻米低席", "low seating"),
        ware=B(True, "茶具", "tea ware"),
        branch=B(True, "插花", "vase"),
        material=M("wood_dark"),
    ),
    presets={"set": {}, "low": dict(low=True), "long": dict(length=3200, seats=6), "bare": dict(ware=False, branch=False)},
)

def build(m, p):
    H = 360 if p.low else 730; D = 800; m.place(m.sub("altar-table", length=p.length, depth=D, height=H, ends=False, panels=False, material=p.material), 0, 0, 0, 0, "table"); front = (p.seats+1)//2
    for i in range(p.seats):
        f = i < front; n = front if f else p.seats-front; x = ((i if f else i-front)-(n-1)/2)*min(700, p.length/max(1, n)); y = (-1 if f else 1)*(D/2+230)
        if p.low: m.cushion(x, y, 0, 520, 520, 90, "fabric_warm", "seats/cushion", 35)
        else: m.place(m.sub("stool-round"), x, y, 0, 0, "seats")
    if p.ware: m.place(m.sub("teapot", cups=min(4, max(1, p.seats)), tray=True), 0, 0, H, 0, "ware")
    if p.branch: m.place(m.sub("vase", height=260, width=130, branches=2, branch_height=480), p.length*.38, 100, H, 0, "vase")
