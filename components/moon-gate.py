import math
from exkit import *
META = dict(zh="月洞门", en="moon gate", category="heritage", mount="floor", tags=["月洞门", "景门", "中式", "园林", "圆门", "拱门", "moon gate"], locked="Trim follows the opening.", params=dict(width=L(3600, 1800, 12000, "墙宽", "wall width"), height=L(3000, 2200, 6000, "墙高", "wall height"), opening=L(2100, 1400, 4000, "洞径", "opening diameter"), shape=E("moon", ["moon", "octagon", "arch", "vase"], "洞形", "opening shape"), thickness=L(300, 100, 800, "墙厚", "thickness"), trim=L(80, 30, 200, "门套宽", "trim width"), coping=B(True, "瓦顶", "tiled coping"), material=M("white")), presets={"moon": {}, "octagon": dict(shape="octagon"), "arch": dict(shape="arch", opening=1500, height=3200), "vase": dict(shape="vase", opening=1500, height=3200)})
def build(m, p):
    r = p.opening/2; t = p.trim
    def shp(o):
        q = r+o
        if p.shape == "moon": c = r*.9; e = math.asin(c/q); return [(q*math.cos(a), c+q*math.sin(a)) for a in (-e+(math.pi+2*e)*k/48 for k in range(49))]
        if p.shape == "octagon": k = q*math.tan(math.pi/8); c = r; return [(q-(0 if o == 0 else 0), 0)]+[(q, c+k), (k, c+q), (-k, c+q), (-q, c+k)]+[(-q, 0)]
        if p.shape == "arch": return [(q, 0)]+[(q*math.cos(math.pi*k/24), 1500+q*math.sin(math.pi*k/24)) for k in range(25)]+[(-q, 0)]
        R = [(.62, 0), (.8, .18), (.98, .42), (1, .62), (.9, .82), (.62, .98), (.42, 1.06), (.42, 1.14), (.55, 1.2)]; Q = [(r*a+o, 2200*b) for a, b in R]; Q[-1] = (Q[-1][0], 2200*1.2+o); return Q+[(-a, b) for a, b in Q[::-1]]
    I, T = shp(0), shp(t); H = p.height; W = p.width/2
    if max(a for a, _ in T)+100 > W or max(b for _, b in T)+100 > H: raise ValueError("opening too large for this wall")
    m.prism([T[-1], (-W, 0), (-W, H), (W, H), (W, 0)]+T[:-1], -p.thickness/2, p.thickness/2, p.material, "wall", "xz"); m.prism(T+I[::-1], -p.thickness/2-20, p.thickness/2+20, "stone", "trim", "xz")
    if p.coping: m.place(m.sub("tile-roof", length=min(12000, p.width+200), span=max(500, p.thickness+300), pitch=28, style="gable", overhang=0, ridge_ends=False), 0, 0, H, 0, "coping")
