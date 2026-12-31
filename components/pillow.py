import math
from exkit import *
from exkit.forms import settle

META = dict(
    zh="抱枕", en="throw pillow", category="soft", mount="floor",
    tags=["抱枕", "枕头", "靠垫", "软装", "pillow", "cushion"],
    locked="Full in the middle, edges drawn in, piped seam all round.",
    params=dict(
        width=L(450, 200, 1000, "宽", "width"),
        height=L(450, 200, 1000, "高", "height"),
        thickness=L(150, 50, 400, "厚", "thickness"),
        lean=N(15, 0, 90, "后靠角", "lean in degrees"),
        count=N(1, 1, 6, "数量", "count"),
        fabric=M("fabric_warm"),
    ),
    presets={"single": {}, "row": dict(count=3), "flat": dict(lean=90), "lumbar": dict(width=600, height=320)},
)

def build(m, p):
    W, H, T = p.width/2, p.height/2, p.thickness/2; n = 10; q = Model(); G = [math.sin(math.pi/2*(-1+2*i/n))*.45+(-1+2*i/n)*.55 for i in range(n+1)]; V = []; at = {}; F = []
    def P(u, v, s):
        e = ((1-abs(u)**2.4)*(1-abs(v)**2.4))**.6 if max(abs(u), abs(v)) < 1 else 0; fold = .035*math.sin(9*(u+v)+s)*abs(u*v)**.6*(1-e)
        return (W*u*(1-.085*(1-v*v)*u*u), -s*T*(e+fold*(e > 0)), H*v*(1-.085*(1-u*u)*v*v))
    for s in (-1, 1):
        for i in range(n+1):
            for j in range(n+1): k = (i, j, 0 if i in (0, n) or j in (0, n) else s); at.setdefault(k, len(V)); at[k] == len(V) and V.append(P(G[i], G[j], s))
    K = lambda i, j, s: at[i, j, 0 if i in (0, n) or j in (0, n) else s]
    for s in (-1, 1):
        for i in range(n):
            for j in range(n): a, b, c, d = K(i, j, s), K(i+1, j, s), K(i+1, j+1, s), K(i, j+1, s); t = [(a, b, c), (a, c, d)] if (i < n/2) == (j < n/2) else [(a, b, d), (b, c, d)]; F += t if s > 0 else [x[::-1] for x in t]
    q.mesh(V, F, p.fabric, "pillow"); r = max(2.5, T*.045); E_ = [(i, 0) for i in range(n)]+[(n, j) for j in range(n)]+[(i, n) for i in range(n, 0, -1)]+[(0, j) for j in range(n, 0, -1)]; q.tube([V[K(i, j, 1)] for i, j in E_], r, p.fabric, "piping", 6, closed=True)
    for i in range(p.count): m.place(q, (i-(p.count-1)/2)*p.width*.98, 0, H, 0, "pillows", -p.lean)
    settle(m)
