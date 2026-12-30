import math
from exkit import *
META = dict(zh="窗帘", en="curtain", category="soft", mount="floor", tags=["窗帘", "幕布", "布帘", "纱帘", "curtain", "drape"], locked="Folds are an even sine wave.", params=dict(width=L(2000, 300, 12000, "宽", "width"), height=L(2700, 600, 8000, "高", "height"), folds=N(12, 2, 80, "褶数", "folds"), fold_depth=L(100, 20, 300, "褶深", "fold depth"), opening=N(0, 0, 80, "拉开百分比", "percent open"), rod=B(True, "帘杆", "rod"), fabric=M("fabric_warm", "布料", "fabric")), presets={"closed": {}, "open": dict(opening=60), "stage": dict(width=8000, height=5000, folds=50, fabric="red", fold_depth=160)})
def build(m, p):
    W = p.width/2*(1-p.opening/100); n = max(1, round(p.folds/2)); k = n*8
    for s in (-1, 1):
        a = s*p.width/2; P = [(a-s*W*i/k, p.fold_depth/2*math.sin(2*math.pi*i/8)) for i in range(k+1)]; m.ribbon(P, [(x, y+4) for x, y in P], 0, p.height, p.fabric, "panels/panel")
    if p.rod: z = p.height+20; m.rod((-p.width/2-100, 2, z), (p.width/2+100, 2, z), 16, "metal_black", "rod", 16)
