import math, random
from exkit import *
from exkit.geom import cross, dot, norm
META = dict(zh="景石", en="landscape rock", category="outdoor", mount="floor", tags=["石头", "景石", "假山", "太湖石", "枯山水", "碎石", "rock", "boulder"], locked="Shape comes from the seed; flat underside.", params=dict(width=L(1200, 100, 6000, "宽", "width"), depth=L(800, 100, 6000, "深", "depth"), height=L(900, 60, 6000, "高", "height"), rough=N(35, 0, 60, "粗糙度百分比", "roughness percent"), detail=N(3, 1, 4, "细分级", "detail level"), seed=N(1, 0, 9999, "随机种子", "random seed"), material=M("stone")), presets={"boulder": {}, "standing": dict(width=700, depth=500, height=2000, seed=7), "flat": dict(height=250, width=1500, seed=3), "smooth": dict(rough=10)})
def build(m, p):
    g = (1+5**.5)/2; V = [norm(v) for v in ((-1, g, 0), (1, g, 0), (-1, -g, 0), (1, -g, 0), (0, -1, g), (0, 1, g), (0, -1, -g), (0, 1, -g), (g, 0, -1), (g, 0, 1), (-g, 0, -1), (-g, 0, 1))]; F = [(0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11), (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6), (7, 1, 8), (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9), (4, 9, 5), (2, 4, 11), (6, 2, 10), (8, 6, 7), (9, 8, 1)]
    for _ in range(p.detail):
        C = {}; N_ = []
        def mid(a, b):
            k = (min(a, b), max(a, b))
            if k not in C: V.append(norm(tuple((x+y)/2 for x, y in zip(V[a], V[b])))); C[k] = len(V)-1
            return C[k]
        for a, b, c in F: x, y, z = mid(a, b), mid(b, c), mid(c, a); N_ += [(a, x, z), (b, y, x), (c, z, y), (x, y, z)]
        F = N_
    r = random.Random(p.seed); W = [(norm((r.gauss(0, 1), r.gauss(0, 1), r.gauss(0, 1))), r.uniform(1.5, 6), r.uniform(0, 6.28), 1/(i*.35+1)) for i in range(9)]; Q = [(norm((r.gauss(0, 1), r.gauss(0, 1), r.gauss(0, .7))), r.uniform(.70, .93)) for _ in range(13)]; f2 = [(norm((r.gauss(0, 1), r.gauss(0, 1), r.gauss(0, 1))), r.uniform(9, 17), r.uniform(0, 6)) for _ in range(6)]; k = p.rough/100
    P = []
    for v in V:
        q = 1+k*.35*sum(a*math.sin(f*dot(d, v)+o) for d, f, o, a in W)/2
        for d, c in Q:
            e = dot(d, v)*q
            if e > c: q *= 1-(1-c/e)*min(1, k*2.5)
        if p.detail > 2: q *= 1+k*.045*sum(1-2*abs(math.sin(f*dot(d, v)+o)) for d, f, o in f2)/2
        P.append((v[0]*q, v[1]*q, max(v[2]*q, -.55)))
    lo = [min(v[i] for v in P) for i in range(3)]; hi = [max(v[i] for v in P) for i in range(3)]; S = (p.width, p.depth, p.height); m.mesh([tuple(((v[i]-lo[i])/(hi[i]-lo[i])-(.5 if i < 2 else 0))*S[i] for i in range(3)) for v in P], F, p.material, "rock"); m.parts[-1].crease = .80
