from exkit import *

META = dict(
    zh="打印机", en="office printer", category="props", mount="floor",
    tags=["打印机", "复印机", "办公设备", "办公室", "printer", "copier"],
    locked="Generic office machine with no brand.",
    params=dict(
        width=L(600, 350, 1200, "宽", "width"),
        trays=N(3, 0, 5, "纸盒数", "paper trays"),
        material=M("white"),
    ),
    presets={"copier": {}, "desktop": dict(trays=0, width=420), "two-tray": dict(trays=2)},
)

def build(m, p):
    k = p.width/600; W = p.width; D = 620*k; z = 0; m.box(0, 0, 0, W*.96, D*.94, 30*k, "dark", "base"); z = 30*k
    for i in range(p.trays): m.box(0, 10*k, z, W, D-20*k, 135*k, p.material, "trays/tray"); m.box(0, -D/2+8*k, z+4*k, W*.96, 16*k, 125*k, p.material, "trays/front"); m.box(0, -D/2-3*k, z+90*k, W*.34, 10*k, 18*k, "dark", "trays/pull"); z += 137*k
    m.box(0, 0, z, W, D, 200*k, p.material, "body/engine"); z += 200*k; m.box(-W*.44, 0, z, W*.12, D, 130*k, p.material, "body/pillar"); m.box(0, D*.3, z, W*.76, D*.4, 130*k, "dark", "body/recess"); m.box(-W*.02, -D*.05, z+1, W*.7, D*.55, 8*k, "paper", "body/paper"); z += 130*k; m.box(0, 0, z, W, D, 60*k, p.material, "scanner/body"); m.box(0, 20*k, z+60*k, W*.96, D*.85, 70*k, p.material, "scanner/feeder"); m.bar((-W*.05, -D/2-45*k, z+40*k), (W*.4, -D/2-45*k, z+40*k), 130*k, 14*k, "screen", "panel", (0, -.4, .9))
