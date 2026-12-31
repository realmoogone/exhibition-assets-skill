from exkit import *

META = dict(
    zh="老式电车", en="vintage tram", category="vehicle", mount="floor",
    tags=["电车", "有轨电车", "老上海", "民国", "街景", "铛铛车", "tram", "streetcar"],
    locked="Generic body; window bays follow the length.",
    params=dict(
        length=L(8000, 2500, 15000, "车长", "length"),
        width=L(2200, 900, 3000, "车宽", "width"),
        height=L(3200, 1200, 4000, "车高", "height"),
        windows=N(6, 2, 14, "侧窗数", "side windows"),
        rails=B(True, "轨道", "rails"),
        material=M("#2f5d50"),
    ),
    presets={"street": {}, "short": dict(length=5000, windows=4), "photo-prop": dict(length=3500, width=1200, height=2300, windows=3, rails=False), "red": dict(material="red")},
)

def build(m, p):
    W, D, H = p.length, p.width, p.height; z0 = H*.17+(60 if p.rails else 0); zb = z0+(H-z0)*.38; zt = z0+(H-z0)*.82; s = D*.04; cream = "paper"
    def ring(k, z, q=0): return [(x, y, z) for x, y in rrect(W-2*q, D-2*q, D*.28, 5)]
    m.loft([ring(0, z0, 60), ring(0, z0+60), ring(0, zb)], p.material, "body/lower"); m.loft([ring(0, zb, 8), ring(0, zt, 8)], "glass", "body/glass"); m.loft([ring(0, zb-5, D*.14), ring(0, zt+5, D*.14)], "dark", "body/interior"); m.loft([ring(0, zt), ring(0, zt+(H-zt)*.35)], cream, "body/frieze"); m.loft([ring(0, zt+(H-zt)*.35, -40), ring(0, zt+(H-zt)*.5, -20), ring(0, zt+(H-zt)*.62, D*.12)], "dark", "roof/lower"); m.loft([[(x*.78, y*.5, z) for x, y, z in ring(0, e)] for e in (zt+(H-zt)*.62, H-40)]+[[(x*.76, y*.42, H) for x, y, z in ring(0, 0)]], p.material, "roof/clerestory")
    L_ = W-D*.6; X = spread(p.windows+1, -L_/2, L_/2)
    for y in (-1, 1): [m.box(x, y*(D/2-s/2-2), zb-4, s*1.3, s, zt-zb+8, cream, "body/pillar") for x in X]; m.box(0, y*(D/2+4), zb-60, L_, 12, 40, "brass", "body/trim")
    for i in (-1, 1): [m.box(i*(W/2-s/2-2), y, zb-4, s, s*1.3, zt-zb+8, cream, "body/end pillar") for y in (-D*.2, D*.2)]; k = Model(); k.lathe([(D*.07, 0), (D*.075, 50), (D*.06, 60)], mat="light", name="lamp"); m.place(k, i*(W/2-5), 0, z0+(zb-z0)*.6, i*90, "lamps", 90); m.box(i*(W/2+60), 0, z0+40, 160, D*.6, 80, "metal_black", "buffer")
    r = z0*.42; rz = 60 if p.rails else 0
    for i in (-1, 1):
        m.box(i*W*.24, 0, rz+r*.8, W*.26, D*.5, z0-rz-r*.8, "metal_black", "truck/frame")
        for x in (i*W*.24-r*1.4, i*W*.24+r*1.4): [m.rod((x, y*D*.33-40, rz+r), (x, y*D*.33+40, rz+r), r, "metal_black", "truck/wheel", 24) for y in (-1, 1)]
    if p.rails: [m.box(0, y*D*.33, 0, W+1200, 70, 60, "metal", "rails/rail") for y in (-1, 1)]
