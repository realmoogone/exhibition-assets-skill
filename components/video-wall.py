import math
from exkit import *
META = dict(zh="拼接屏 / LED 屏", en="video wall", category="media", mount="floor", tags=["拼接屏", "LED屏", "大屏", "弧形屏", "video wall", "LED"], locked="Same cabinet size throughout; a curve is made of flat cabinets.", params=dict(columns=N(6, 1, 40, "列数", "columns"), rows=N(4, 1, 16, "行数", "rows"), cabinet_width=L(640, 250, 1920, "单屏宽", "cabinet width"), cabinet_height=L(480, 250, 1200, "单屏高", "cabinet height"), sill=L(400, 0, 1500, "离地高", "height above floor"), arc=N(0, -180, 180, "弧度（度，正为内凹）", "arc in degrees, positive is concave"), frame=B(True, "背架", "support frame")), presets={"led": {}, "lcd-3x3": dict(columns=3, rows=3, cabinet_width=1210, cabinet_height=681, sill=600), "curved": dict(columns=12, arc=90)})
def build(m, p):
    n = p.columns; w, h = p.cabinet_width, p.cabinet_height; H = p.rows*h; st = math.radians(p.arc)/n; pos = []; x = y = 0; a = math.radians(p.arc)/2-st/2
    for i in range(n): pos.append((x+w/2*math.cos(a), y+w/2*math.sin(a), a)); x += w*math.cos(a); y += w*math.sin(a); a -= st
    ym = (min(q[1] for q in pos)+max(q[1] for q in pos))/2; s = -1
    for i, (cx, cy, a) in enumerate(pos):
        c = Model()
        for r in range(p.rows): c.box(0, 40, p.sill+r*h, w-2, 76, h-2, "dark", "cabinet"); c.box(0, 0, p.sill+r*h+1, w-3, 4, h-4, "screen", "screen")
        if p.sill: c.box(0, 60, 0, w-1, 60, p.sill-1, "metal_black", "skirt")
        if p.frame: c.box(0, 110, 0, 50, 60, p.sill+H, "metal", "post"); c.box(0, 300, 0, 50, 320, 40, "metal", "foot"); c.bar((0, 440, 20), (0, 140, p.sill+H*.6), 40, 40, "metal", "stay")
        m.place(c, cx-x/2, cy-ym, 0, math.degrees(a), f"column-{i+1}")
    if not p.sill and not p.frame: pass
    m.info["screen_mm"] = [n*w, H]; m.info["area_m2"] = round(n*w*H/1e6, 2)
