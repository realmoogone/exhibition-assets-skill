from exkit import *
from exkit.forms import outline

META = dict(
    zh="立体字", en="block letters", category="signage", mount="floor",
    tags=["立体字", "发光字", "标题字", "logo", "展览标题", "前言", "letters", "3d text", "sign"],
    locked="Built-in block alphabet, A to Z and 0 to 9.",
    params=dict(
        text=E("EXHIBITION", ["EXHIBITION", "MUSEUM", "GALLERY", "WELCOME", "OPEN", "ART"], "文字", "text"),
        height=L(600, 60, 3000, "字高", "letter height"),
        depth=L(120, 10, 800, "字厚", "letter depth"),
        stroke=N(20, 10, 26, "笔画占字高百分比", "stroke percent"),
        plinth=B(False, "底座", "plinth"),
        material=M("red"),
    ),
    presets={"exhibition": {}, "museum": dict(text="MUSEUM", material="white", plinth=True), "art": dict(text="ART", height=1800, depth=500), "open": dict(text="OPEN", material="light")},
)

def build(m, p):
    G = {"A": "11111 10001 11111 10001 10001", "B": "11110 10010 11111 10001 11111", "E": "11111 10000 11110 10000 11111", "G": "11111 10000 10111 10001 11111", "H": "10001 10001 11111 10001 10001", "I": "1 1 1 1 1", "L": "1000 1000 1000 1000 1111", "R": "11111 10001 11111 10010 10011", "T": "11111 00100 00100 00100 00100", "S": "11111 10000 11111 00001 11111", "M": "1111111 1001001 1001001 1001001 1001001", "O": "11111 10001 10001 10001 11111", "N": "11111 10001 10001 10001 10001", "U": "10001 10001 10001 10001 11111", "W": "1001001 1001001 1001001 1001001 1111111", "C": "11111 10000 10000 10000 11111", "P": "11111 10001 11111 10000 10000", "Y": "10001 10001 11111 00100 00100", "X": "10001 01010 00100 01010 10001", "2": "11111 00001 11111 10000 11111", "0": "11111 10001 10001 10001 11111", "7": "11111 00001 00001 00001 00001"}
    h = p.height; s = h*p.stroke/100; g = (h-3*s)/2; z0 = 60 if p.plinth else 0; hs = [s, g, s, g, s]; tw = []
    for c in p.text: n = len(G[c].split()[0]); tw.append(n)
    wd = lambda n: [s if k % 3 == 0 or n < 6 and k in (0, n-1) or n == 5 and k == 2 else g*.42 for k in range(n)] if n == 7 else ([s] if n == 1 else [s if k in (0, n-1) else (h*.62-2*s)/(n-2) for k in range(n)]); total = sum(sum(wd(n)) for n in tw)+s*.9*(len(tw)-1); x = -total/2
    for c, n in zip(p.text, tw):
        w = wd(n); R = G[c].split(); X = [x+sum(w[:k]) for k in range(n+1)]; Z = [z0+sum(hs[:k]) for k in range(6)]; x += sum(w)+s*.9; b = X[-1]-X[0]; a = X[0]
        if c == "N": L = [[(a, z0), (a+s, z0), (a+s, z0+h-s*1.5), (a+b-s, z0), (a+b, z0), (a+b, z0+h), (a+b-s, z0+h), (a+b-s, z0+s*1.5), (a+s, z0+h), (a, z0+h)]]
        elif c == "X": q = s*1.15; e = z0+h/2; v = a+b/2; g_ = q*.5*h/b; L = [[(a, z0), (a+q, z0), (v, e-g_), (a+b-q, z0), (a+b, z0), (v+q*.5, e), (a+b, z0+h), (a+b-q, z0+h), (v, e+g_), (a+q, z0+h), (a, z0+h), (v-q*.5, e)]]
        else: L = [[(X[u], Z[v]) for u, v in l] for l in outline({(k, 4-r) for r in range(5) for k in range(n) if R[r][k] == "1"})]
        A = [abs(sum(u[0]*v[1]-v[0]*u[1] for u, v in zip(l, l[1:]+l[:1]))) for l in L]; o = A.index(max(A)); m.prism(L[o], -p.depth/2, p.depth/2, p.material, "letters/"+c, "xz", L[:o]+L[o+1:])
    if p.plinth: m.box(0, 0, 0, total+200, p.depth+160, 60, "dark", "plinth")
