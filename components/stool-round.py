import math
from exkit import *
META = dict(zh="圆凳", en="round stool", category="seating", mount="floor", tags=["凳子", "圆凳", "板凳", "矮凳", "stool"],
    locked="Splayed round legs.", params=dict(diameter=L(360, 220, 600, "直径", "diameter"), height=L(450, 250, 800, "高", "height"), legs=N(4, 3, 6, "腿数", "number of legs"), splay=L(40, 0, 120, "腿外撇", "leg splay"), ring=B(False, "脚踏圈", "foot ring"), upholstered=B(False, "软包", "upholstered"), material=M("wood_light")),
    presets={"four-leg": {}, "three-leg": dict(legs=3), "soft": dict(upholstered=True, diameter=400), "counter": dict(height=650, ring=True)})
def build(m, p):
    t = 70 if p.upholstered else 32; r = p.diameter/2; z = p.height-t; R = r*.68
    m.lathe([(r-6, z), (r, z+6), (r, p.height-(22 if p.upholstered else 6)), (r-(22 if p.upholstered else 6), p.height)], mat="fabric" if p.upholstered else p.material, name="seat", n=36)
    with m.group("legs"):
        for i in range(p.legs):
            a = 2*math.pi*(i+.5)/p.legs; c, s = math.cos(a), math.sin(a); m.rod(((R+p.splay)*c, (R+p.splay)*s, 0), (R*c, R*s, z), 13, p.material, "leg", r2=18)
    if p.ring:
        q = R+p.splay*(1-.35); m.tube([(x, y, z*.35) for x, y in circle(q, 36)], 9, "metal", "ring", 8, closed=True)
