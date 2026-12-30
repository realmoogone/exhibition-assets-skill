import math
from exkit import *
META = dict(zh="折屏", en="folding screen", category="partition", mount="floor", tags=["屏风", "折屏", "中式", "folding screen"], locked="Zigzag plan.", params=dict(panels=N(4, 2, 12, "扇数", "panels"), panel_width=L(500, 250, 1200, "单扇宽", "panel width"), height=L(1800, 900, 3000, "高", "height"), fold=N(25, 0, 60, "折角（度）", "fold angle in degrees"), frame=L(35, 15, 100, "框宽", "frame width"), infill=M("paper", "屏心", "infill"), material=M("wood_dark")), presets={"four-fold": {}, "six-fold": dict(panels=6, panel_width=420), "fabric": dict(infill="fabric_warm", frame=20)})
def build(m, p):
    w, f = p.panel_width, p.frame; a = math.radians(p.fold); dx = w*math.cos(a); dy = w*math.sin(a)
    c = Model(); c.prism([(-w/2+3, 0), (w/2-3, 0), (w/2-3, p.height), (-w/2+3, p.height)], -12, 12, p.material, "frame", "xz", [[(-w/2+f, 120), (w/2-f, 120), (w/2-f, p.height-f), (-w/2+f, p.height-f)]]); c.box(0, 0, 120, w-2*f, 8, p.height-f-120, p.infill, "infill")
    for i in range(p.panels): m.place(c, (i-(p.panels-1)/2)*dx, 0, 0, p.fold*(1 if i % 2 else -1), f"panel-{i+1}")
