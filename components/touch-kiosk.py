import math
from exkit import *
META = dict(zh="触摸一体机", en="touch kiosk", category="media", mount="floor", tags=["触摸屏", "一体机", "查询机", "互动", "kiosk", "touch screen"], locked="16:9 screen; size follows the diagonal.", params=dict(inches=N(43, 15, 86, "屏幕尺寸（英寸）", "screen diagonal in inches"), style=E("console", ["console", "portrait", "table"], "形式", "form"), height=L(950, 700, 1300, "操作高度", "operating height"), tilt=N(30, 0, 60, "倾角（度）", "tilt in degrees"), material=M("white")), presets={"console": {}, "portrait": dict(style="portrait", inches=55), "table": dict(style="table", inches=65, height=800)})
def build(m, p):
    D = p.inches*25.4; a, b = D*.8716, D*.4903; f = 40
    if p.style == "portrait":
        m.box(0, 0, 0, b+2*f+100, 420, 20, "metal_black", "base"); m.box(0, 0, 20, b+2*f, 90, a+2*f+300, p.material, "body"); m.box(0, -47, 20+300+f, b, 6, a, "screen", "screen"); return
    if p.style == "table": m.box(0, 0, 0, a*.6, b*.5, p.height-90, "dark", "pedestal"); m.box(0, 0, p.height-90, a+2*f, b+2*f, 88, p.material, "body"); m.box(0, 0, p.height-2, a, b, 4, "screen", "screen"); return
    t = math.radians(p.tilt); h = (b+2*f)*math.sin(t); c = Model(); c.box(0, 0, 0, a+2*f, b+2*f, 70, p.material, "body"); c.box(0, 0, 70, a, b, 4, "screen", "screen"); m.place(c, 0, 0, p.height+h/2-60, 0, None, p.tilt)
    m.box(0, 0, 0, a*.7, 420, 15, "metal_black", "base"); m.box(0, 20, 15, a*.4, 120, p.height+h/2-75+15, p.material, "stem")
