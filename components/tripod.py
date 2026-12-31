import math
from exkit import *

META = dict(
    zh="三脚架", en="tripod", category="props", mount="floor",
    tags=["三脚架", "相机架", "摄影", "支架", "tripod"],
    locked="Three equal legs; head plate stays level.",
    params=dict(
        height=L(1400, 300, 2200, "高", "height"),
        spread=L(900, 200, 1600, "脚距直径", "foot circle"),
        camera=B(True, "带相机", "with camera"),
        material=M("metal_black"),
    ),
    presets={"camera": {}, "bare": dict(camera=False), "low": dict(height=600, spread=700), "wood": dict(material="wood")},
)

def build(m, p):
    H = p.height-(130 if p.camera else 0); R = p.spread/2
    for i in range(3): a = math.radians(90+120*i); c, s = math.cos(a), math.sin(a); e = lambda t: (R*c*(1-t)+30*c*t, R*s*(1-t)+30*s*t, H*.86*t); m.rod(e(0), e(.5), 10, p.material, "legs/lower"); m.rod(e(.45), e(1), 15, p.material, "legs/upper"); m.rod(e(.42), e(.51), 18, "metal", "legs/lock"); m.rod(e(.55), (0, 0, H*.5), 6, p.material, "legs/brace", 8)
    m.cyl(0, 0, H*.45, 14, H*.5, "metal", "column"); m.cyl(0, 0, H*.83, 42, H*.06, p.material, "crown"); m.cyl(0, 0, H*.95, 28, H*.05-10, p.material, "head"); m.box(0, 0, H-10, 90, 60, 10, p.material, "plate"); m.rod((20, 10, H*.96), (60, 260, H*.88), 7, p.material, "handle")
    if p.camera: m.place(m.sub("camera"), 0, 0, H, 0, "camera")
