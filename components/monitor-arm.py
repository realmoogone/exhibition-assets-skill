from exkit import *

META = dict(
    zh="显示器支架", en="monitor on arm", category="media", mount="surface",
    tags=["显示器支架", "屏幕支架", "伸缩臂", "电脑", "办公", "互动", "monitor arm"],
    locked="Clamp and joints keep their size; reach and height move the arm.",
    params=dict(
        inches=N(27, 15, 49, "屏幕英寸", "screen inches"),
        height=L(420, 200, 700, "屏幕中心高", "screen centre height"),
        reach=L(420, 150, 700, "前伸", "reach"),
        screens=N(1, 1, 2, "屏幕数", "screens"),
        tilt=N(5, 0, 45, "后仰角", "tilt back in degrees"),
        material=M("metal_black"),
    ),
    presets={"single": {}, "dual": dict(screens=2, inches=24), "ultrawide": dict(inches=34, reach=500), "portrait-desk": dict(height=600, inches=24)},
)

def build(m, p):
    d = p.inches*25.4; w, h = (d*.9191, d*.394) if p.inches >= 34 else (d*.8716, d*.4903); n = p.screens; zc = p.height
    if zc-h/2 < 25: raise ValueError(f"height must be at least {h/2+25:.0f} mm for this screen")
    y1 = -p.reach; m.box(0, 0, 0, 110, 100, 12, p.material, "clamp/plate"); m.cyl(0, 0, 12, 18, 90, p.material, "clamp/post")
    for i in range(n):
        x = (i-(n-1)/2)*(w+12); k = 1 if x >= 0 else -1; e = (k*max(60, abs(x)*.5+60*(n == 1)), y1*.35, 112+22*i); m.cyl(0, 0, 96+22*i, 24, 22, p.material, "arm/hub"); m.bar((0, 0, 107+22*i), e, 34, 20, p.material, "arm/lower"); m.cyl(e[0], e[1], e[2]-14, 24, 40, p.material, "arm/elbow"); m.bar((e[0], e[1], e[2]+22), (x, y1+70, zc), 34, 28, p.material, "arm/upper"); q = Model(); q.box(0, 0, -50, 100, 14, 100, p.material, "mount"); q.box(0, -20, -h/2, w, 28, h, p.material, "case"); q.box(0, -35, -h/2+8, w-12, 2, h-16, "screen", "panel"); m.place(q, x, y1+45, zc, 0, "screen", -p.tilt); m.rod((x, y1+72, zc), (x, y1+45, zc), 16, p.material, "arm/head")
