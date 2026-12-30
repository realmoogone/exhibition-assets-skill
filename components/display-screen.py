from exkit import *
META = dict(zh="显示屏", en="display screen", category="media", mount="wall", tags=["电视", "显示器", "屏幕", "壁挂", "TV", "monitor"], locked="16:9.", params=dict(inches=N(55, 19, 110, "尺寸（英寸）", "diagonal in inches"), portrait=B(False, "竖屏", "portrait"), bezel=L(10, 2, 40, "边框", "bezel"), thickness=L(45, 15, 120, "厚", "thickness"), gap=L(30, 10, 400, "离墙", "wall gap")), presets={"tv-55": {}, "portrait-43": dict(inches=43, portrait=True), "tv-85": dict(inches=85)})
def build(m, p):
    D = p.inches*25.4; w, h = D*.8716, D*.4903
    if p.portrait: w, h = h, w
    b = p.bezel; y = -p.gap-p.thickness/2; m.box(0, y, -h/2-b, w+2*b, p.thickness, h+2*b, "metal_black", "body"); m.box(0, -p.gap-p.thickness-1, -h/2, w, 2, h, "screen", "screen"); m.box(0, -p.gap/2, -120, 300, p.gap, 240, "metal", "bracket"); m.info["screen_mm"] = [round(w), round(h)]
