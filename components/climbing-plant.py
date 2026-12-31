import math, random
from exkit import *
from exkit.forms import leaf

META = dict(
    zh="爬藤墙", en="climbing plant on trellis", category="plant", mount="floor",
    tags=["爬藤", "藤蔓", "绿墙", "常春藤", "葡萄", "花架", "围栏绿化", "ivy", "climber", "trellis"],
    locked="Leaves repeat in three sizes and thin out towards the edges.",
    params=dict(
        width=L(1800, 400, 8000, "宽", "width"),
        height=L(2000, 500, 5000, "高", "height"),
        leaves=N(160, 20, 600, "叶片数", "leaves"),
        mesh=L(200, 80, 500, "网格", "trellis mesh"),
        box=B(True, "花箱", "planter box"),
        seed=N(1, 0, 9999, "随机种子", "random seed"),
        material=M("metal_black", "网架", "trellis"),
    ),
    presets={"trellis": {}, "wide": dict(width=4000, leaves=320), "ground": dict(box=False), "timber": dict(material="wood", mesh=300)},
)

def build(m, p):
    g = random.Random(p.seed); W, H = p.width, p.height; b = min(400, H*.25) if p.box else 0
    if b: m.prism([(-W/2, -160), (W/2, -160), (W/2, 160), (-W/2, 160)], 0, b, "dark", "box/shell", "xy", [[(-W/2+25, -135), (W/2-25, -135), (W/2-25, 135), (-W/2+25, 135)]]); m.box(0, 0, 0, W-52, 268, b*.85, "soil", "box/soil")
    z0 = b*.85
    for x in (-1, 1): m.box(x*(W/2-45), 40, z0, 40, 40, H-z0, p.material, "trellis/post")
    n = max(1, round((W-130)/p.mesh)); k = max(1, round((H-z0-80)/p.mesh)); [m.rod((x, 40, z0+20), (x, 40, H), 4, p.material, "trellis/wire", 6) for x in spread(n+1, -W/2+65, W/2-65)[1:-1]]; [m.rod((-W/2+65, 40, z), (W/2-65, 40, z), 4, p.material, "trellis/wire", 6) for z in spread(k+1, z0+70, H-10)]
    S = max(3, round(W/420)); V = []
    for i in range(S):
        x = -W/2+(i+.5)*W/S; h = (H-z0)*g.uniform(.72, .97); a = g.uniform(0, 6); P = [(x+W/S*.3*math.sin(a+5*t), 25-8*math.cos(4*t+a), max(8, z0-10)+h*t) for t in (j/7 for j in range(8))]; V.append(P); m.tube(P, 8, "wood_dark", "stems/stem", 6, r2=3)
    s = max(60, min(130, W*.05)); Q = []
    for k in (1, .8, .62): q = Model(); leaf(q, (0, 0, 0), (0, -.55, -.75), s*k, s*k*.95, 0, "leaf", "leaf", (.5, 1, .8, .38, 0), .14); Q.append(q)
    for i in range(p.leaves): P = V[i % S]; t = g.uniform(0, 6.999); j = int(t); e = t-j; c = [P[j][w]+(P[j+1][w]-P[j][w])*e for w in range(3)]; u = 1-.6*t/7; m.place(Q[i % 3], max(-W/2+s, min(W/2-s, c[0]+g.uniform(-1, 1)*W/S*.55*u)), c[1]-g.uniform(5, 70)*u, max(b+s*.95, min(H-5, c[2]+g.uniform(-.06, .06)*H)), g.choice((-50, -25, 0, 25, 50)), "leaves")
