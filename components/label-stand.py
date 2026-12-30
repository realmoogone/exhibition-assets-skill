import math
from exkit import *
META = dict(zh="说明牌", en="label stand", category="signage", mount="floor", tags=["说明牌", "展签", "标识", "解说牌", "label", "caption stand"], locked="Reading face tilted, base plate kept low.", params=dict(width=L(420, 150, 1200, "牌宽", "panel width"), panel=L(297, 100, 800, "牌高", "panel height"), height=L(950, 500, 1300, "前沿高", "front edge height"), tilt=N(35, 0, 75, "倾角（度，0 为水平）", "tilt in degrees, 0 is flat"), posts=N(1, 1, 2, "立杆数", "posts"), material=M("metal_black"), face=M("white", "牌面", "face")), presets={"a3": {}, "wide": dict(width=900, posts=2), "upright": dict(tilt=70, height=1100)})
def build(m, p):
    a = math.radians(p.tilt); w = p.width; hy = p.panel*math.cos(a)/2; hz = p.panel*math.sin(a)/2; b = min(w*.8, 420); m.box(0, 0, 0, b if p.posts == 1 else w*.9, 260, 8, p.material, "base")
    for x in ([0] if p.posts == 1 else [-w*.35, w*.35]): m.box(x, 0, 8, 40, 20, p.height+hz-8-14, p.material, "post")
    c = Model(); c.box(0, 0, 0, w, p.panel, 10, p.material, "tray"); c.box(0, 0, 10, w-10, p.panel-10, 3, p.face, "face"); m.place(c, 0, 0, p.height+hz, 0, None, p.tilt)
