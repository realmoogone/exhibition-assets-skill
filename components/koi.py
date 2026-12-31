import math
from exkit import *
from exkit.forms import settle, leaf

META = dict(
    zh="锦鲤", en="school of koi", category="props", mount="floor",
    tags=["鲤鱼", "锦鲤", "鱼", "水景", "吊饰", "雕塑", "新中式", "koi", "fish"],
    locked="One low-poly fish in three bends, repeated around a loose ring.",
    params=dict(
        length=L(600, 100, 2500, "鱼长", "fish length"),
        count=N(5, 1, 24, "数量", "count"),
        spread=L(1600, 200, 8000, "散布直径", "spread diameter"),
        height=L(0, 0, 4000, "离地高", "height above floor"),
        material=M("red"),
    ),
    presets={"school": {}, "single": dict(count=1), "wall-of-fish": dict(count=16, spread=3500, material="white"), "flying": dict(height=1800, count=9, spread=2600)},
)

def build(m, p):
    L = p.length; Q = []
    for b in (-.5, .15, .6):
        q = Model(); C = [(.5-t, b*.16*math.sin(3.6*t)*(t+.15)) for t in (0, .1, .25, .42, .6, .76, .88)]; R = [(.012, .02), (.05, .06), (.085, .1), (.085, .105), (.058, .075), (.03, .042), (.016, .03)]; S = []
        for (x, y), (w, h) in zip(C, R): S.append([(x*L, (y+w*math.cos(a))*L, (.12+h*math.sin(a))*L) for a in (2*math.pi*k/10 for k in range(10))])
        q.loft(S, p.material, "body"); x, y = C[-1]; e = L*.006
        q.prism([((x+.02)*L, .12*L), ((x-.17)*L, .235*L), ((x-.11)*L, .12*L), ((x-.16)*L, .015*L)], y*L-e/2, y*L+e/2, "paper", "tail", "xz"); q.prism([(.24*L, .215*L), (.12*L, .29*L), (-.08*L, .235*L), (-.1*L, .19*L)], (C[3][1])*L-e/2, (C[3][1])*L+e/2, "paper", "dorsal", "xz")
        for s in (-1, 1): leaf(q, (.24*L, (C[2][1]+s*.07)*L, .08*L), (-.7, s, -.25), L*.16, L*.09, 0, "paper", "fin", (.35, .9, 1, .5, 0), .08); q.cyl(.4*L, 0, 0, L*.011, L*.006, "dark", "eye", n=8); t = q.parts[-1]; t.verts = [(vx, (C[1][1]+s*.046)*L+s*(vz-L*.003), vy+.145*L) for vx, vy, vz in t.verts]; t.arcs = []; t.orient()
        Q.append(q)
    r = p.spread/2
    for i in range(p.count): a = 2.4*i; k = 0 if p.count == 1 else math.sqrt((i+.5)/p.count); m.place(Q[i % 3], r*k*math.cos(a), r*k*math.sin(a), p.height+(L*.35*(i % 3) if p.height else 0), math.degrees(a)+90, "fish")
    if not p.height: settle(m)
    else: m.info["floating"] = True
