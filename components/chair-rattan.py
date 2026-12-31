import math
from exkit import *

META = dict(
    zh="藤编圆椅", en="rattan basket chair", category="seating", mount="floor",
    tags=["藤椅", "藤编", "圆椅", "休闲椅", "户外", "度假", "侘寂", "rattan", "wicker"],
    locked="Bowl of hoops and ribs on four splayed legs; generic form.",
    params=dict(
        diameter=L(780, 450, 1300, "椅面直径", "bowl diameter"),
        seat=L(400, 280, 520, "座高", "seat height"),
        height=L(800, 600, 1200, "总高", "overall height"),
        hoops=N(6, 3, 12, "圈数", "hoops"),
        cushion=B(True, "坐垫", "cushion"),
        material=M("#c79a5b"),
        fabric=M("white", "坐垫", "cushion"),
    ),
    presets={"basket": {}, "black": dict(material="metal_black", fabric="grey"), "wide": dict(diameter=1050, hoops=8)},
)

def build(m, p):
    R, S, H = p.diameter/2, p.seat, p.height; e = math.asin(min(.75, max(.1, (H-S)/(2.05*R)))); dp = R*.42
    def pt(k, a): d = -dp*(1-k*k); x, y = R*k*math.cos(a), R*k*math.sin(a); return (x, y*math.cos(e)-d*math.sin(e)*-1*-1, S+dp*.92+y*math.sin(e)+R*.05+d*math.cos(e))
    r = max(6, R*.022); m.tube([pt(1, 2*math.pi*j/36) for j in range(36)], r*1.7, p.material, "bowl/rim", 10, closed=True)
    for i in range(1, p.hoops): m.tube([pt(i/p.hoops, 2*math.pi*j/28) for j in range(28)], r*.7, p.material, "bowl/hoop", 6, closed=True)
    for i in range(16): m.tube([pt(k, 2*math.pi*i/16) for k in (.12, .4, .7, 1)], r*.8, p.material, "bowl/rib", 6)
    z0 = min(pt(k/8, 2*math.pi*j/16)[2] for k in range(9) for j in range(16)); zf = z0+R*.09
    for i in (-1, 1):
        for j in (-1, 1): m.rod((i*R*.62, j*R*.58, 0), (i*R*.3, j*R*.28, zf), r*1.5, p.material, "legs/leg", 10)
        m.rod((i*R*.46, -R*.43, zf*.5), (i*R*.46, R*.43, zf*.5), r, p.material, "legs/brace", 8); m.rod((i*R*.3, -R*.28, zf), (i*R*.3, R*.28, zf), r, p.material, "legs/rail", 8)
    for j in (-1, 1): m.rod((-R*.46, j*R*.43, zf*.5), (R*.46, j*R*.43, zf*.5), r, p.material, "legs/brace", 8)
    if p.cushion: q = Model(); q.lathe([(R*.42, 0), (R*.56, 22), (R*.6, 50), (R*.54, 82), (R*.3, 98)], mat=p.fabric, name="cushion", n=28); a, b = pt(.0, 0), pt(.45, -math.pi/2); m.place(q, 0, a[1]-R*.02, a[2]+r*2, 0, None, math.degrees(e)*.75)
