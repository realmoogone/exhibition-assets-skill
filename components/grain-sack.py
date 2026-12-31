import math, random
from exkit import *
from exkit.forms import settle

META = dict(
    zh="麻袋", en="sack", category="props", mount="floor",
    tags=["麻袋", "粮食", "码头", "仓库", "货物", "sack", "bag"],
    locked="Filled, slumped and tied at both ends; stacks in a pyramid.",
    params=dict(
        width=L(800, 200, 1500, "袋长", "sack length"),
        depth=L(450, 120, 900, "袋宽", "sack width"),
        height=L(230, 60, 500, "袋厚", "sack thickness"),
        base=N(1, 1, 6, "底层数量", "sacks in bottom row"),
        layers=N(1, 1, 6, "层数", "layers"),
        seed=N(1, 0, 9999, "随机种子", "random seed"),
        material=M("fabric_warm"),
    ),
    presets={"single": {}, "pile": dict(base=4, layers=3), "row": dict(base=5), "small": dict(width=400, depth=260, height=140, base=3, layers=2)},
)

def build(m, p):
    g = random.Random(p.seed); W, D, H = p.width, p.depth, p.height; cos, sin, pi = math.cos, math.sin, math.pi; Q = []
    for v in range(3):      # three sacks, turned and repeated
        a0, a1, a2 = (g.uniform(0, 6) for _ in range(3)); q = Model(); R = []; T = (-.5, -.485, -.455, -.41, -.33, -.2, -.05, .1, .24, .35, .42, .46, .487, .5); n = 20
        for t in T:
            e = abs(2*t); w = (1-e**5.5)**.45*.93+.07 if e < 1 else .07; h = (1-e**3.2)**.62*.93+.07 if e < 1 else .07; k = e**7; ring = []
            for j in range(n):
                u = 2*pi*j/n; c, s = cos(u), sin(u); c = math.copysign(abs(c)**.82, c); s = math.copysign(abs(s)**.86, s); f = 1+.11*k*cos(5*u+a0)+.022*sin(3*u+9*t+a1)+.018*sin(2*u-14*t+a2)
                z = s*H/2*h*f; z = max(z, -H/2*.80*min(1, h*1.6)) if s < 0 else z*(1+.05*sin(7*t+a0)); ring.append((t*W*.94, c*D/2*w*f*(1.03 if s < 0 else 1), z))
            R.append(ring)
        for i, r in enumerate(R):      # the filled middle rests on the floor, the tied ends lift a little
            lo = min(z for _, _, z in r); L = H*.05*abs(2*T[i])**6; R[i] = [(x, y, z-lo+L) for x, y, z in r]
        q.loft(R, p.material, "sack"); q.parts[-1].grain = (1, 0, 0)
        for s, r in ((-1, R[0]), (1, R[-1])):
            cy, cz = sum(y for _, y, _ in r)/n, sum(z for _, _, z in r)/n; x = s*W*.47; a, b = D*.055, H*.07; o = lambda f, d, dz=0: [(x+s*d, cy+f*a*cos(2*pi*j/14)*(1+.2*cos(4*2*pi*j/14)*(d > 8)), cz+dz+f*b*.9*sin(2*pi*j/14)) for j in range(14)]
            q.loft([o(1, -W*.004), o(1.0, W*.006), o(1.7, W*.02, H*.02), o(2.3, W*.032, H*.05)], p.material, "tuft"); q.tube([(x+s*W*.004, cy+a*1.15*cos(2*pi*j/14), cz+b*1.1*sin(2*pi*j/14)) for j in range(14)], max(2.5, H*.014), "wood_light", "tie", 6, closed=True)
        Q.append(q)
    c = 0
    for l in range(min(p.layers, p.base)):
        for i in range(p.base-l): y = (i-(p.base-l-1)/2)*D*.98; m.place(Q[c % 3], g.uniform(-.04, .04)*W, y, l*H*.80, 180*(c % 2)+g.uniform(-3, 3), "sacks"); c += 1
    settle(m)
