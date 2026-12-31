import math, random
from exkit import *

META = dict(
    zh="齿轮墙", en="meshing gear wall", category="set", mount="wall",
    tags=["齿轮组", "工业风", "蒸汽朋克", "机械", "工业革命", "墙饰", "gears", "steampunk"],
    locked="Pitch circles touch and teeth interlock; every gear shares one tooth size.",
    params=dict(
        length=L(3000, 800, 10000, "长", "length"),
        height=L(1800, 600, 4000, "高", "height"),
        module=L(26, 8, 60, "模数", "tooth module"),
        depth=L(60, 15, 300, "厚", "thickness"),
        seed=N(1, 0, 9999, "随机种子", "random seed"),
        material=M("metal"),
        accent=M("brass", "点缀", "accent"),
    ),
    presets={"wall": {}, "small": dict(length=1200, height=900, module=14, depth=30), "dark": dict(material="dark", seed=5), "dense": dict(module=16, length=3600)},
)

def build(m, p):
    g = random.Random(p.seed); M_ = p.module; L, H = p.length, p.height; G = []; y = -p.depth*.8
    def add(x, z, n, a): G.append((x, z, n, a))
    n0 = max(12, min(40, int(H*.42/M_))); add(-L/2+M_*(n0+2)/2+L*.04, H*.5, n0, 0.)
    for _ in range(900):
        if len(G) >= 26: break
        x, z, n, a = G[g.randrange(len(G))]; k = g.choice([c for c in (12, 14, 16, 18, 20, 24, 28, 32, 36, 40) if c <= max(12, n0)]); d = M_*(n+k)/2; b = g.uniform(0, 2*math.pi); u, v = x+d*math.cos(b), z+d*math.sin(b); r = M_*(k+2)/2
        if abs(u)+r > L/2 or z*0+v-r < 0 or v+r > H: continue
        if any(math.hypot(u-c, v-e) < M_*(k+q+4.4)/2 for c, e, q, f in G if (c, e) != (x, z)): continue
        add(u, v, k, b+math.pi+math.pi/k-(a-b)*0-((b-a)*n/k % (2*math.pi/k))*-1)
    def gear(x, z, n, a, i):
        rp = M_*n/2; ro, ri = rp+M_*.95, rp-M_*1.15; P = []
        for t in range(n):
            for r, o in ((ri, -.36), (ro, -.13), (ro, .13), (ri, .36)): e = a+2*math.pi*(t+o)/n; P.append((x+r*math.cos(e), z+r*math.sin(e)))
        m_ = p.accent if i % 4 == 1 else p.material; hub = max(M_*1.6, rp*.24); q = ri-M_*1.4; w = p.depth*(.8 if i % 2 else 1); holes = []
        if q > hub*1.9:
            s = 5 if n < 28 else 6; f = .32
            for t in range(s): c = a+2*math.pi*(t+.5)/s; h = math.pi/s-f*hub/q; h2 = math.pi/s-f; holes.append([(x+q*math.cos(c-h+2*h*j/6), z+q*math.sin(c-h+2*h*j/6)) for j in range(7)]+[(x+hub*1.25*math.cos(c+h2-2*h2*j/3), z+hub*1.25*math.sin(c+h2-2*h2*j/3)) for j in range(4)])
        m.prism(P, y-w/2, y+w/2, m_, "gears/gear", "xz", holes); m.rod((x, y-p.depth*.85, z), (x, 0, z), hub*.55, "dark", "axles/axle", 20)
    for i, (x, z, n, a) in enumerate(G): gear(x, z, n, a, i)
    m.box(-L/2+20, -4, 0, 40, 8, H, "dark", "frame/edge"); m.box(L/2-20, -4, 0, 40, 8, H, "dark", "frame/edge"); [m.box(0, -4, z, L-80, 8, 40, "dark", "frame/edge") for z in (0, H-40)]; m.info["gears"] = len(G)
