import math
from exkit import *
META = dict(zh="格栅吊顶", en="slat ceiling", category="ceiling", mount="ceiling", tags=["格栅吊顶", "木吊顶", "铝方通", "吊顶", "天花", "slat ceiling", "baffle"], locked="Carriers every 1200 mm at most.", params=dict(length=L(3600, 600, 20000, "条长", "slat length"), width=L(2400, 600, 20000, "排布宽", "layout width"), slat_width=L(40, 15, 150, "条宽", "slat width"), slat_height=L(100, 20, 400, "条高", "slat height"), pitch=L(150, 40, 600, "中距", "centre spacing"), drop=L(300, 60, 2000, "吊顶完成面下沉", "drop to underside"), wave=L(0, 0, 800, "波浪起伏高，0 为平", "wave height, 0 for flat"), material=M("wood")), presets={"standard": {}, "wave": dict(wave=400, drop=900, pitch=200), "dense": dict(pitch=80, slat_width=30)})
def build(m, p):
    if p.slat_width >= p.pitch: raise ValueError("pitch must be larger than slat_width")
    if p.drop < p.slat_height+p.wave+40: raise ValueError("drop must be at least slat_height + wave + 40")
    n = int((p.width-p.slat_width)//p.pitch)+1; X = spread(n, -(n-1)*p.pitch/2, (n-1)*p.pitch/2) if n > 1 else [0]
    for i, x in enumerate(X): m.box(x, 0, -p.drop+p.wave*(.5-.5*math.cos(2*math.pi*i/max(1, n-1))), p.slat_width, p.length, p.slat_height, p.material, "slats/slat")
    z = -p.drop+p.slat_height+p.wave
    for y in spread(max(2, math.ceil((p.length-300)/1200)+1), -p.length/2+150, p.length/2-150):
        m.box(0, y, z, p.width, 40, 25, "metal", "carriers/carrier")
        for x in spread(max(2, math.ceil(p.width/1200)+1), -p.width/2+60, p.width/2-60): m.cyl(x, y, z+25, 4, -z-25, "metal", "carriers/rod", n=8)
        if p.wave:
            for i, x in enumerate(X):
                t = -p.drop+p.wave*(.5-.5*math.cos(2*math.pi*i/max(1, n-1)))+p.slat_height
                if z-t > 1: m.box(x, y, t, 8, 8, z-t, "metal", "carriers/hanger")
    m.info["slats"] = n
