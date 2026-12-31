import math, random
from exkit import *
from exkit.forms import leaf

META = dict(
    zh="大叶绿植", en="large-leaf houseplant", category="plant", mount="floor",
    tags=["绿植", "盆栽", "龟背竹", "琴叶榕", "散尾葵", "虎皮兰", "天堂鸟", "室内植物", "盆景", "houseplant", "potted plant"],
    locked="Leaves are light folded blades; three sizes repeat, so files stay small.",
    params=dict(
        type=E("broadleaf", ["broadleaf", "snake", "palm", "monstera", "fern"], "类型", "type"),
        height=L(1400, 250, 3500, "总高", "overall height"),
        pot=L(360, 100, 900, "盆径", "pot diameter"),
        stand=B(False, "花架", "plant stand"),
        leaves=N(18, 5, 40, "叶片数", "leaves"),
        seed=N(1, 0, 9999, "随机种子", "random seed"),
        material=M("white", "盆", "pot"),
    ),
    presets={"broadleaf": {}, "snake": dict(type="snake", height=900, stand=True, leaves=14), "palm": dict(type="palm", height=2000, leaves=12), "monstera": dict(type="monstera", height=1100, leaves=16, material="ceramic"), "fern": dict(type="fern", height=600, pot=280, leaves=22, material="dark")},
)

def build(m, p):
    g = random.Random(p.seed); d = p.pot; z = d*.45 if p.stand else 0; ph = d*.92; H = p.height
    if H < z+ph+80: raise ValueError("height must be larger than the pot and stand together")
    if p.stand: [m.box(d*.5*math.cos(a), d*.5*math.sin(a), 0, d*.07, d*.07, z+ph*.4, "wood", "stand/leg") for a in (math.pi/4+math.pi/2*k for k in range(4))]; m.box(0, 0, z-d*.07, d*.72, d*.06, d*.06, "wood", "stand/bar"); m.box(0, 0, z-d*.07, d*.06, d*.72, d*.06, "wood", "stand/bar")
    m.lathe([(d*.36, z), (d*.44, z+ph*.45), (d*.47, z+ph), (d*.42, z+ph), (d*.4, z+ph*.75)], mat=p.material, name="pot", n=28); m.cyl(0, 0, z+ph*.8, d*.405, ph*.08, "soil", "soil", n=28); b = z+ph*.86; F = H-b; n = p.leaves; G = "leaf"
    if p.type == "snake":
        for i in range(n): a = 2.4*i; k = (.98, .8, .62)[i % 3]; t = .05+.13*(i/n); q = Model(); leaf(q, (0, 0, 0), (math.sin(t), 0, math.cos(t)), F*k, min(d*.2, F*.12), 0, G, "leaf", (.45, .9, 1, .7, 0), .2); m.place(q, d*.24*math.sqrt(i/n)*math.cos(a), d*.24*math.sqrt(i/n)*math.sin(a), b-4, math.degrees(a), "leaves")
    elif p.type in ("palm", "fern"):
        fr = p.type == "fern"; Q = []
        for k in (1, .85, .7):
            q = Model(); l = F*k*(1.15 if fr else 1); e = .62 if fr else .3; C = [(l*(e*t+.45*t*t)*(.8 if fr else .62), 0, l*(t*.98-(.42 if fr else .12)*t**2.6)) for t in (j/6 for j in range(7))]; q.tube(C, max(2, F*.006), G, "stem", 5, r2=1.2); u = 7 if fr else 8
            for j in range(u):
                t = .3+.68*j/(u-1); i = min(5, int(t*6)); s = t*6-i; c = [C[i][w]+(C[i+1][w]-C[i][w])*s for w in range(3)]
                for v in (-1, 1): leaf(q, c, (.75, v, .15 if fr else -.12), l*(.26 if fr else .34)*(1-.62*abs(t-.45)), l*(.055 if fr else .032), l*.05, G, "leaflet", (.3, 1, 0), .1)
            Q.append(q)
        top = max(v[2] for q in Q for w in q.parts for v in w.verts); [m.place(Q[i % 3], d*.06*math.cos(2.4*i), d*.06*math.sin(2.4*i), b-3, math.degrees(2.4*i)+g.uniform(-15, 15), "fronds") for i in range(n)]
    else:
        mo = p.type == "monstera"; w = min(F*.3, 420)*(1.25 if mo else 1)
        if not mo: m.tube([(0, 0, b-5), (F*.02, 0, b+F*.45), (0, F*.02, b+F*.86)], max(6, F*.012), "wood_dark", "trunk", 10, r2=max(4, F*.006))
        for i in range(n):
            a = 2.4*i; t = (i+.5)/n; q = Model(); k = (1, .85, .72)[i % 3]
            if mo: h = F*(.28+.52*t); r = d*.3+F*.24*(1-t*.55); q.tube([(0, 0, 0), (r*.45, 0, h*.72), (r, 0, h)], max(3, F*.005), G, "stem", 6, r2=2.5); leaf(q, (r-w*.1, 0, h), (.85, 0, .12+.3*t), w*k, w*k*.86, w*.32, G, "leaf", (.62, 1, .92, .55, 0), .1); m.place(q, 0, 0, b-4, math.degrees(a), "leaves")
            else: h = F*(.3+.56*t); e = .25+1.1*t; q.rod((0, 0, 0), (w*.25, 0, w*.12), 3, G, "stem", 5); leaf(q, (w*.24, 0, w*.12), (1, 0, e*.75), w*1.05*k, w*.6*k, w*.22, G, "leaf", (.3, .8, 1, .85, 0), .12); m.place(q, F*.02*t, 0, b+h-F*.06, math.degrees(a), "leaves")
    z1 = m.bbox()[1][2]
    if abs(z1-H) > 1:
        s = (H-b)/(z1-b)
        for q in m.parts:
            if q.name.split("/")[0] in ("leaves", "fronds", "trunk"): q.verts = [(x, y, b+(v-b)*s if v > b else v) for x, y, v in q.verts]; q.arcs = []
