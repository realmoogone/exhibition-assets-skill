import math
from exkit import *

META = dict(
    zh="弧幕", en="curved projection screen", category="media", mount="floor",
    tags=["弧幕", "环幕", "沉浸式", "投影", "影院", "多媒体", "curved screen", "immersive"],
    locked="Constant radius; seen from inside the curve.",
    params=dict(
        radius=L(4000, 1200, 15000, "半径", "radius"),
        angle=N(120, 30, 330, "弧度（度）", "arc in degrees"),
        height=L(3000, 800, 8000, "幕高", "screen height"),
        raise_=L(300, 0, 2000, "离地高", "height off floor"),
        projectors=N(0, 0, 8, "投影机数", "projectors"),
        material=M("screen", "幕面", "screen"),
    ),
    presets={"arc": {}, "panorama": dict(angle=300, radius=3500), "shallow": dict(angle=50, radius=8000), "projected": dict(projectors=3)},
)

def build(m, p):
    R, t = p.radius, 80; n = max(12, round(p.angle/5)); A = [math.radians(90-p.angle/2+p.angle*i/n) for i in range(n+1)]; yc = -R*(.5+.5*math.cos(math.radians(min(180, p.angle/2)))) if p.angle < 300 else 0; Q = lambda r: [(r*math.cos(a), yc+r*math.sin(a)) for a in A]
    m.ribbon(Q(R), Q(R+20), p.raise_, p.raise_+p.height, p.material, "screen"); m.ribbon(Q(R+20), Q(R+20+t), 0, p.raise_+p.height+100, "dark", "structure")
    if p.raise_: m.ribbon(Q(R-60), Q(R+20), 0, p.raise_-20, "dark", "skirt")
    for i in range(p.projectors): a = math.radians(90-p.angle/2+p.angle*(i+.5)/p.projectors)+math.pi; r = R*.25; x, y = r*math.cos(a), yc+r*math.sin(a); z = p.raise_+p.height+300; m.box(x, y, z, 420, 360, 170, "white", "projectors/projector"); m.cyl(x, y, z+170, 20, 300, "metal", "projectors/pole")
