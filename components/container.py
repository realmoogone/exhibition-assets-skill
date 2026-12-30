from exkit import *
META = dict(zh="集装箱", en="shipping container", category="props", mount="floor", tags=["集装箱", "货柜", "箱式建筑", "container"], locked="ISO outside width 2438 mm; corrugated sides.", params=dict(size=E("20", ["10", "20", "40"], "尺（英尺）", "length in feet"), high_cube=B(False, "高柜", "high cube"), doors=N(0, 0, 180, "箱门开启角（度）", "door angle in degrees"), pitch=L(280, 150, 600, "瓦楞间距", "corrugation pitch"), window=B(False, "侧开口", "side opening"), material=M("red")), presets={"20ft": {}, "40ft": dict(size="40", high_cube=True), "open": dict(doors=100), "kiosk": dict(size="10", window=True, material="#2f6f8f")})
def build(m, p):
    L = {"10": 2991, "20": 6058, "40": 12192}[p.size]; W = 2438; H = 2896 if p.high_cube else 2591; f = 150; e = 36
    for i in (-1, 1):
        for j in (-1, 1): m.box(i*(L/2-f/2), j*(W/2-f/2), 0, f, f, H, p.material, "frame/post")
        for z in (0, H-f): m.box(0, i*(W/2-f/2), z, L-2*f, f, f, p.material, "frame/rail"); m.box(i*(L/2-f/2), 0, z, f, W-2*f, f, p.material, "frame/end-rail")
    m.box(0, 0, 100, L-2*f, W-2*f, 40, "wood_dark", "floor"); m.box(0, 0, H-50, L-2*f, W-2*f, 30, p.material, "roof")
    def wave(a, b, y, s):
        n = max(1, round((b-a)/p.pitch)); q = (b-a)/n; P = [(a+q*(i+u), v) for i in range(n) for u, v in ((0, 0), (.3, 0), (.5, e), (.8, e))]+[(b, 0)]; return [(x, y-s*v) for x, v in P], [(x, y-s*(v+4)) for x, v in P]
    for s in (-1, 1):
        a, b = -L/2+f, L/2-f; y = s*(W/2-20)
        if p.window and s < 0: c = (b-a)*.3; m.ribbon(*wave(a, -c, y, s), f, H-f, p.material, "sides/side"); m.ribbon(*wave(c, b, y, s), f, H-f, p.material, "sides/side"); m.ribbon(*wave(-c, c, y, s), f, 950, p.material, "sides/side"); m.box(0, -W/2-150, 950, 2*c, 420, 40, "wood", "counter")
        else: m.ribbon(*wave(a, b, y, s), f, H-f, p.material, "sides/side")
    m.ribbon(*([(y, x) for x, y in q] for q in wave(-W/2+f, W/2-f, -L/2+20, -1)), f, H-f, p.material, "end")
    for s in (-1, 1):
        d = Model(); w = W/2-f/2-4; d.box(0, s*w/2*-1, 0, 50, w-6, H-2*f-10, p.material, "leaf"); [d.rod((36, -s*w*k, 20), (36, -s*w*k, H-2*f-30), 16, "metal", "lock-rod", 10) for k in (.35, .7)]; m.place(d, L/2+28, s*(W/2-f/2), f+5, s*p.doors, "doors")
