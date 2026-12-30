from exkit import *
META = dict(zh="办公工位", en="workstation cluster", category="table", mount="floor", tags=["工位", "办公桌", "屏风工位", "员工桌", "workstation", "desk cluster"], locked="Screens sit on the shared centre line.",
    params=dict(columns=N(2, 1, 8, "列数", "desks per row"), double=B(True, "双面对坐", "two facing rows"), desk_width=L(1400, 1000, 2000, "单桌宽", "desk width"), desk_depth=L(700, 550, 900, "单桌深", "desk depth"), height=L(740, 680, 1050, "桌高", "desk height"), screen=L(400, 0, 800, "屏风高，0 为无", "screen height, 0 for none"), monitors=B(True, "显示器", "monitors"), chairs=B(True, "椅子", "chairs"), top_material=M("wood_light", "台面", "top")),
    presets={"four-person": {}, "six-person": dict(columns=3), "single": dict(columns=1, double=False), "bare-row": dict(columns=4, double=False, chairs=False, monitors=False)})
def build(m, p):
    w, d, W = p.desk_width, p.desk_depth, p.desk_width*p.columns; rows = (-1, 1) if p.double else (-1,); g = 15
    chair = m.sub("office-chair") if p.chairs else None
    for r in rows:
        for i in range(p.columns):
            x = -W/2+(i+.5)*w; y = r*(d/2+g)
            with m.group("desks"): m.box(x, y, p.height-25, w-4, d, 25, p.top_material, "top"); m.box(x+r*(-w/2+230), y, 40, 380, d-160, p.height-140, "white", "drawers")
            if p.monitors:
                with m.group("monitors"): m.box(x, r*(g+170), p.height, 220, 160, 8, "metal", "foot"); m.box(x, r*(g+150), p.height+8, 40, 20, 200, "metal", "stem"); m.box(x, r*(g+172), p.height+120, 600, 24, 340, "screen", "screen")
            if chair: m.place(chair, x, r*(d+g+250), 0, 0 if r > 0 else 180, "chairs")
    with m.group("frame"):
        for x in spread(p.columns+1, -W/2+30, W/2-30):
            for r in rows:
                for y in (g+40, d+g-40): m.box(x, r*y, 0, 45, 45, p.height-25, "metal", "leg")
        for r in rows: m.box(0, r*(g+40), p.height-65, W-105, 30, 40, "metal", "beam")
    if p.screen:
        for i in range(p.columns): m.box(-W/2+(i+.5)*w, 0, p.height-25, w-8, 26, p.screen, "fabric", "screens/screen")
    m.info["desks"] = p.columns*len(rows)
