import math, random
from exkit import *

META = dict(
    zh="树桩凳", en="tree stump stool", category="seating", mount="floor",
    tags=["树桩", "木墩", "原木凳", "边几", "自然", "露营", "stump", "stool"],
    locked="Ridged bark comes from the seed; top stays flat, with growth rings and drying cracks.",
    params=dict(
        diameter=L(340, 150, 900, "直径", "diameter"),
        height=L(420, 150, 900, "高", "height"),
        roots=B(False, "根脚", "root flare"),
        seed=N(1, 0, 9999, "随机种子", "random seed"),
        material=M("wood"),
    ),
    presets={"log": {}, "roots": dict(roots=True, height=450), "low-table": dict(diameter=700, height=320, seed=4)},
)

def build(m, p):
    g = random.Random(p.seed); pi = math.pi; n = 84; r, H = p.diameter/2, p.height; o = p.seed; f = .42 if p.roots else .07; ph = [g.uniform(0, 6) for _ in range(6)]
    base = lambda a: 1+.045*math.sin(3*a+o)+.022*math.sin(7*a+2*o)
    def bark(k, z, foot):      # deep vertical furrows that wander as they climb
        R = []
        for i in range(n): a = 2*pi*i/n; t = z/H; w = a*14+1.3*math.sin(3.1*t+ph[0]+2*a)+ph[1]; v = a*23+1.1*math.sin(5*t+ph[2]); d = .034*abs(math.sin(w))**.7+.016*abs(math.sin(v)); q = r*k*(base(a)+foot*max(0, math.sin(4*a+o))**2-d*(1-.5*foot)); R.append((q*math.cos(a), q*math.sin(a), z))
        return R
    L = [(1.03, 0, f), (1.0, .06, f*.75), (.985, .14, f*.48), (.965, .26, f*.22), (.955, .40, f*.07), (.95, .56, 0), (.955, .72, 0), (.965, .88, 0), (.965, .975, 0), (.93, 1, 0)]; m.loft([bark(k, H*z, q) for k, z, q in L], "wood_dark", "bark"); m.parts[-1].grain = (0, 0, 1); m.parts[-1].edge = 0
    top = lambda k, z: [(r*k*base(2*pi*i/42)*math.cos(2*pi*i/42), r*k*base(2*pi*i/42)*math.sin(2*pi*i/42), z) for i in range(42)]; m.loft([top(.885, H-3), top(.885, H+2), top(.87, H+3)], p.material, "top"); m.parts[-1].grain = (1, .2, 0)
    for k in (.80, .69, .57, .44, .31, .18, .07): m.prism([(x, y) for x, y, _ in top(k+.006, 0)], H+3, H+3.4, "wood_dark", "rings/ring", "xy", [[(x, y) for x, y, _ in top(k-.006, 0)]] if k > .1 else [])
    for a, l in ((ph[3], .74), (ph[3]+2.3, .5), (ph[3]+4.1, .62)): c, s = math.cos(a), math.sin(a); u = r*.09; e = r*l+u; w = r*.017; m.prism([(u*c, u*s), ((u+e)/2.4*c+w*s*.5, (u+e)/2.4*s-w*c*.5), (e*c+w*s, e*s-w*c), (e*c-w*s, e*s+w*c), ((u+e)/2.4*c-w*s*.5, (u+e)/2.4*s+w*c*.5)], H+3, H+3.7, "dark", "top/crack")
