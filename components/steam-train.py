import math
from exkit import *

META = dict(
    zh="蒸汽火车头", en="steam locomotive", category="vehicle", mount="floor",
    tags=["蒸汽火车", "火车头", "工业革命", "铁路", "工业遗产", "locomotive", "train"],
    locked="Generic engine, not a scale model of a real class.",
    params=dict(
        length=L(8000, 1500, 14000, "车长", "length"),
        drivers=N(3, 2, 5, "动轮对数", "driving axles"),
        rails=B(True, "轨道", "rails"),
        material=M("metal_black"),
        accent=M("red", "轮", "wheels"),
    ),
    presets={"engine": {}, "small": dict(length=2400), "five": dict(drivers=5, length=11000), "no-rails": dict(rails=False)},
)

def build(m, p):
    L_ = p.length; k = L_/8000; rz = 120*k if p.rails else 0; g = 717*k; rb = 700*k; zb = rz+2150*k; X = lambda a, b, r, mat, n, s=36, z=zb: m.rod((a, 0, z), (b, 0, z), r, mat, n, s)
    x0 = -L_/2+300*k; cab = L_/2-1700*k; X(x0+100*k, cab, rb, p.material, "boiler/barrel"); X(x0, x0+100*k, rb*.92, p.material, "boiler/smokebox door"); X(x0-50*k, x0, rb*.2, "brass", "boiler/boss", 20); [X(x, x+50*k, rb*1.03, "brass", "boiler/band") for x in (x0+(cab-x0)*e for e in (.3, .55, .8))]
    m.lathe([(230*k, zb+rb*.9), (200*k, zb+rb+500*k), (290*k, zb+rb+700*k), (290*k, zb+rb+760*k), (180*k, zb+rb+760*k), (180*k, zb+rb+520*k)], x0+500*k, 0, p.material, "boiler/chimney", 28); [m.lathe([(q*k, zb+rb*.9), (q*k, zb+rb+180*k), (q*.6*k, zb+rb+330*k), (1, zb+rb+370*k)], x0+(cab-x0)*e, 0, mat, "boiler/dome", 28) for e, q, mat in ((.45, 260, "brass"), (.72, 230, p.material))]
    m.box(0, 0, rz+1050*k, L_-600*k, 1100*k, 300*k, p.material, "chassis/frame"); [m.box((x0+cab)/2, y*1080*k, rz+1500*k, cab-x0, 420*k, 40*k, p.accent, "chassis/running board") for y in (-1, 1)]
    cz = rz+1350*k; cw = 1350*k; cx = cab+cw/2; [m.prism([(cab, cz), (cab+cw, cz), (cab+cw, cz+900*k), (cab+cw*.8, cz+900*k), (cab+cw*.8, cz+1500*k), (cab+cw*.25, cz+1500*k), (cab+cw*.25, cz+900*k), (cab, cz+900*k)][::1], y*1280*k-20*k, y*1280*k+20*k, p.material, "cab/side", "xz") for y in (-1, 1)]; m.box(cab+20*k, 0, cz, 40*k, 2520*k, 1700*k, p.material, "cab/front"); m.loft([[(x, y*k, z*k+cz) for y, z in ((-1400, 1700), (1400, 1700), (900, 1950), (0, 2050), (-900, 1950))] for x in (cab-100*k, cab+cw+150*k)], p.material, "cab/roof"); [m.box(cab+cw-40*k, y*1240*k, cz+900*k, 50*k, 50*k, 800*k, p.material, "cab/post") for y in (-1, 1)]; m.box(cx, 0, cz-40*k, cw, 2560*k, 40*k, p.material, "cab/floor")
    R = min(620*k, (cab-x0-900*k)/p.drivers*.46); D_ = spread(p.drivers, x0+1500*k+R, cab+cw*.3)
    def wheel(x, r, n):
        for y in (-1, 1): m.prism(circle(r, 32, x, rz+r), y*g-50*k, y*g+50*k, p.accent, "wheels/"+n, "xz", [circle(r*.78, 32, x, rz+r)]); m.rod((x, y*g-60*k, rz+r), (x, y*g+60*k, rz+r), r*.22, p.accent, "wheels/hub", 16); [m.bar((x, y*g, rz+r), (x+r*.82*math.cos(a), y*g, rz+r+r*.82*math.sin(a)), r*.07, 40*k, p.accent, "wheels/spoke", (0, 1, 0)) for a in (2*math.pi*i/10 for i in range(10))]
        m.rod((x, -g, rz+r), (x, g, rz+r), 60*k, "metal", "wheels/axle")
    for x in D_: wheel(x, R, "driver")
    wheel(x0+500*k, 330*k, "leading")
    for y in (-1, 1): m.box((D_[0]+D_[-1])/2, y*(g+100*k), rz+R*.62, D_[-1]-D_[0]+200*k, 40*k, 90*k, "metal", "motion/coupling rod"); m.rod((x0+300*k, y*(g+190*k), rz+900*k), (x0+1150*k, y*(g+190*k), rz+900*k), 230*k, p.material, "motion/cylinder", 24); m.bar((x0+1150*k, y*(g+170*k), rz+900*k), (D_[min(1, len(D_)-1)], y*(g+170*k), rz+R*.68), 40*k, 80*k, "metal", "motion/connecting rod")
    for i in (-1, 1): m.box(i*(L_/2-250*k), 0, rz+950*k, 100*k, 2500*k, 350*k, p.accent, "buffers/beam"); [m.rod((i*(L_/2-200*k), y*870*k, rz+1120*k), (i*L_/2, y*870*k, rz+1120*k), 160*k, "metal", "buffers/buffer", 20) for y in (-1, 1)]
    m.rod((x0-20*k, 0, zb+rb*1.05), (x0-240*k, 0, zb+rb*1.05), 130*k, "light", "lamp", 20); m.box(x0+60*k, 0, zb+rb*.85, 160*k, 60*k, rb*.2, p.material, "lamp bracket")
    if p.rails: [m.box(0, y*g, 60*k, L_+800*k, 70*k, 60*k, "metal", "rails/rail") for y in (-1, 1)]; [m.box(x, 0, 0, 220*k, 2500*k, 60*k, "wood_dark", "rails/sleeper") for x in spread(max(3, round(L_/(620*k))), -L_/2-300*k, L_/2+300*k)]
