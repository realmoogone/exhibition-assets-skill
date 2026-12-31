import math
from exkit import *

META = dict(
    zh="地球仪", en="globe", category="props", mount="floor",
    tags=["地球仪", "地理", "教育", "科普", "航海", "globe", "earth"],
    locked="Axis tilts 23.5 degrees; plain sphere with parallels and meridians.",
    params=dict(
        diameter=L(300, 100, 3000, "球径", "sphere diameter"),
        stand=E("desk", ["desk", "floor"], "支架", "stand"),
        meridians=N(8, 0, 24, "经线数", "meridians"),
        parallels=N(5, 0, 11, "纬线数", "parallels"),
        material=M("#4a7fa8", "球面", "sphere"),
        frame=M("brass", "支架", "frame"),
    ),
    presets={"desk": {}, "floor": dict(stand="floor", diameter=450, frame="wood_dark"), "giant": dict(stand="desk", diameter=1800), "plain": dict(meridians=0, parallels=0)},
)

def build(m, p):
    R = p.diameter/2; t = math.radians(23.5); zc = R*1.32 if p.stand == "desk" else max(R*1.4, 850)
    rot = lambda v: (v[0]*math.cos(t)+v[2]*math.sin(t), v[1], -v[0]*math.sin(t)+v[2]*math.cos(t)+zc)
    S = Model(); S.lathe([(max(.5, R*math.sin(math.pi*i/18)), -R*math.cos(math.pi*i/18)) for i in range(19)], mat=p.material, name="sphere", n=36); q = S.parts[0]; q.verts = [rot(v) for v in q.verts]; q.arcs = []; m.parts.append(q)
    w = R*.006
    for i in range(p.parallels): e = math.pi*(i+1)/(p.parallels+1); m.tube([rot((R*math.sin(e)*math.cos(a), R*math.sin(e)*math.sin(a), R*math.cos(e))) for a in (2*math.pi*k/36 for k in range(36))], w, "paper", "grid/parallel", 3, closed=True)
    for i in range(p.meridians): b = 2*math.pi*i/p.meridians+.2; m.tube([rot((R*math.sin(e)*math.cos(b), R*math.sin(e)*math.sin(b), R*math.cos(e))) for e in (math.pi*(k+.6)/18.2 for k in range(18))], w, "paper", "grid/meridian", 3)
    r = R*1.1; m.tube([rot((-r*math.sin(e), 0, -r*math.cos(e))) for e in (math.pi*k/20 for k in range(21))], R*.03, p.frame, "frame/arc", 10); m.rod(rot((0, 0, -r)), rot((0, 0, -R*.98)), R*.025, p.frame, "frame/pin", 8); m.rod(rot((0, 0, R*.98)), rot((0, 0, r)), R*.025, p.frame, "frame/pin", 8)
    x0 = -r*math.sin(math.radians(35))*0
    if p.stand == "desk": m.lathe([(R*.55, 0), (R*.55, R*.05), (R*.2, R*.1), (R*.06, zc-r+R*.01)], mat=p.frame, name="frame/foot", n=36)
    else:
        m.cyl(0, 0, zc-r-R*.25, R*.12, R*.26, p.frame, "frame/hub")
        for i in range(3): a = 2*math.pi*i/3+math.pi/2; m.tube([(0, 0, zc-r-R*.15), (R*.7*math.cos(a), R*.7*math.sin(a), (zc-r)*.55), (R*.95*math.cos(a), R*.95*math.sin(a), 0)], R*.05, p.frame, "frame/leg", 10)
