from exkit import *
META = dict(zh="锣", en="gong", category="props", mount="floor", tags=["锣", "铜锣", "乐器", "gong"], locked="Hung on two cords.", params=dict(diameter=L(600, 200, 1500, "直径", "diameter"), clearance=L(450, 100, 1200, "离地", "clearance"), frame=L(60, 30, 120, "架料", "frame size"), material=M("wood_dark"), metal=M("brass", "锣面", "gong")), presets={"standard": {}, "large": dict(diameter=1100, clearance=350)})
def build(m, p):
    r, f = p.diameter/2, p.frame; W = r+140; H = p.clearance+p.diameter+180; zc = p.clearance+r; g = Model(); g.lathe([(r, 0), (r, 40), (r-15, 52), (r*.35, 56), (r*.3, 70), (r*.12, 78)], mat=p.metal, name="gong", n=40); m.place(g, 0, 26, zc, 0, None, 90)
    for s in (-1, 1): m.box(s*W, 0, 0, f*1.2, 480, f, p.material, "frame/foot"); m.box(s*W, 0, f, f, f, H-f, p.material, "frame/post"); m.rod((s*r*.5, 5, zc+r*.84), (s*r*.5, 0, H), 5, "rope", "cords/cord", 8)
    m.box(0, 0, H, 2*W+240, f, f, p.material, "frame/beam"); m.box(0, 0, 120, 2*W-f, f*.7, f*.7, p.material, "frame/rail")
