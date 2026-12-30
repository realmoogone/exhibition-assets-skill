from exkit import *
META = dict(zh="小吃摊", en="market stall", category="outdoor", mount="floor", tags=["摊位", "小吃摊", "集市", "老街", "商铺", "市集", "stall", "kiosk", "booth"], locked="Striped cloth roof with front awning.", params=dict(width=L(2000, 1000, 6000, "宽", "width"), depth=L(1200, 700, 3000, "深", "depth"), height=L(2400, 1900, 3500, "高", "height"), counter=L(850, 500, 1100, "台面高", "counter height"), stripes=N(8, 1, 30, "条纹数", "stripes"), shelf=B(True, "后货架", "back shelf"), cloth=M("red", "布棚", "cloth"), material=M("wood")), presets={"food": {}, "double": dict(width=4000, stripes=16), "plain": dict(stripes=1, cloth="bamboo", shelf=False)})
def build(m, p):
    w, d, h = p.width, p.depth, p.height; back = h-250
    if back < p.counter+500: raise ValueError("height must exceed counter by 750")
    for s in (-1, 1): m.box(s*(w/2-35), -d/2+35, 0, 60, 60, h-40, p.material, "frame/post"); m.box(s*(w/2-35), d/2-35, 0, 60, 60, back, p.material, "frame/post"); m.bar((s*(w/2-35), -d/2+5, h-65), (s*(w/2-35), d/2-5, back-25), 50, 50, p.material, "frame/rafter")
    for y, z in ((-d/2+35, h-140), (d/2-35, back-120)): m.box(0, y, z, w-130, 50, 60, p.material, "frame/beam")
    m.box(0, -d/2+225, p.counter-40, w-140, 450, 40, p.material, "counter/top"); n = max(3, round((w-140)/160)); [m.box(x, -d/2+20, 60, (w-140)/n-8, 20, p.counter-100, p.material, "counter/board") for x in spread(n, -(w-140)/2+(w-140)/n/2, (w-140)/2-(w-140)/n/2)]
    if p.shelf: [m.box(0, d/2-160, z, w-140, 300, 25, p.material, "shelf/board") for z in (p.counter-100, p.counter+350) if z < back-200]
    sl = 250/d; e = 350; y0, y1 = -d/2-e, d/2+80; zz = lambda y: h-30-(y+d/2)*sl
    for i in range(p.stripes):
        a = -w/2-60+(w+120)*i/p.stripes; b = a+(w+120)/p.stripes; mat = p.cloth if i % 2 == 0 else "white"; F = -d/2; m.prism([(y0, h-330), (F, zz(F)), (y1, zz(y1)), (y1, zz(y1)+8), (F, zz(F)+8), (y0-3, h-322)], a, b, mat, "cloth/stripe", "yz"); m.box((a+b)/2, y0, h-480, b-a, 6, 150, mat, "cloth/valance")
