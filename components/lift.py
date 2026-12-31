from exkit import *

META = dict(
    zh="电梯", en="lift shaft and car", category="structure", mount="floor",
    tags=["电梯", "观光电梯", "升降电梯", "无障碍", "轿厢", "lift", "elevator"],
    locked="Panorama version has glass on three sides.",
    params=dict(
        width=L(1600, 1000, 3000, "井道宽", "width"),
        depth=L(1700, 1000, 3500, "井道深", "depth"),
        height=L(4500, 2400, 12000, "井道高", "shaft height"),
        door=L(900, 700, 1500, "门宽", "door width"),
        type=E("panorama", ["panorama", "solid", "front"], "类型", "type"),
        car=L(0, 0, 9000, "轿厢位置", "car position"),
        material=M("metal"),
    ),
    presets={"panorama": {}, "solid": dict(type="solid"), "front": dict(type="front", height=2800), "upper": dict(height=8000, car=3600)},
)

def build(m, p):
    W, D, H = p.width, p.depth, p.height; dw = min(p.door, W-300); t = 80; f = -D/2
    m.prism([(-W/2, 0), (-dw/2-60, 0), (-dw/2-60, 2160), (dw/2+60, 2160), (dw/2+60, 0), (W/2, 0), (W/2, H), (-W/2, H)], f, f+t, "white" if p.type != "panorama" else p.material, "front/wall", "xz") if H > 2200 else None; [m.box(s*dw/4, f+t/2, 0, dw/2-3, 30, 2100, "metal", "front/door") for s in (-1, 1)]; [m.box(s*(dw/2+30), f+t/2-10, 0, 60, t+20, 2100, "metal", "front/jamb") for s in (-1, 1)]; m.box(0, f+t/2-10, 2100, dw+120, t+20, 60, "metal", "front/head"); m.box(dw/2+150 if dw/2+190 < W/2 else W/2-45, f-8, 1000, 70, 16, 180, "metal", "front/call panel"); m.box(0, f-8, 2220, 260, 16, 90, "screen", "front/display")
    if p.type != "front":
        if p.car+2500 > H: raise ValueError("lift car would stand above the shaft; raise the shaft or lower the car")
        if p.type == "solid": [m.box(s*(W/2-t/2), t/2, 0, t, D-t, H, "white", "shaft/side") for s in (-1, 1)]; m.box(0, D/2-t/2, 0, W-2*t, t, H, "white", "shaft/back")
        else:
            [m.box(s*(W/2-30), y, 0, 60, 60, H, p.material, "shaft/post") for s in (-1, 1) for y in (D/2-30, f+t+30)]; k = max(1, round(H/1500))
            for i in range(k+1): z = (H-60)*i/k; [m.box(s*(W/2-30), t/2, z, 60, D-t-120, 60, p.material, "shaft/ring") for s in (-1, 1)]; m.box(0, D/2-30, z, W-120, 60, 60, p.material, "shaft/ring")
            for i in range(k): z = (H-60)*i/k+60; h = (H-60)/k-60; [m.box(s*(W/2-30), t/2, z, 12, D-t-120, h, "glass", "shaft/glass") for s in (-1, 1)]; m.box(0, D/2-30, z, W-120, 12, h, "glass", "shaft/glass")
        a, b = W-320, D-t-300; z = p.car; y = t/2+20; m.box(0, y, z+20, a, b, 60, "dark", "car/floor"); m.box(0, y, z+2300, a, b, 100, p.material, "car/ceiling"); [m.box(s*(a/2-12), y, z+80, 24, b, 2220, "glass" if p.type == "panorama" else p.material, "car/side") for s in (-1, 1)]; m.box(0, y+b/2-12, z+80, a-48, 24, 2220, "glass" if p.type == "panorama" else p.material, "car/back"); m.rod((-a/2+80, y+b/2-60, z+980), (a/2-80, y+b/2-60, z+980), 18, "metal", "car/handrail"); m.info["car_floor"] = z+80
