from exkit import *
META = dict(zh="接待台", en="reception desk", category="table", mount="floor", tags=["前台", "接待台", "服务台", "收银台", "吧台", "reception", "counter"], locked="1100 mm public side with a 750 mm staff shelf.",
    params=dict(length=L(2400, 1200, 8000, "长", "length"), depth=L(750, 600, 1200, "深", "depth"), height=L(1080, 900, 1200, "外台高", "public counter height"), accessible=L(0, 0, 1200, "无障碍低位段长，0 为无", "accessible low section, 0 for none"), light=B(True, "底部灯带", "toe light strip"), material=M("white"), top_material=M("stone", "台面", "top")),
    presets={"standard": {}, "accessible": dict(length=3600, accessible=900), "wood": dict(material="wood")})
def build(m, p):
    a = p.accessible
    if a and p.length-a < 900: raise ValueError("length must exceed accessible by at least 900")
    H = p.length-a; x = -p.length/2+H/2; y = -p.depth/2
    def seg(x, w, h, n):
        with m.group(n):
            m.box(x, y+20, 100, w, 40, h-140, p.material, "front"); m.box(x, y+150, h-40, w, 300, 40, p.top_material, "counter"); m.box(x, y+60, 0, w-40, 30, 100, "dark", "toe")
            if p.light: m.box(x, y+40, 86, w-60, 12, 10, "light", "light")
            for s in (-1, 1): m.box(x+s*(w/2-15), y+40+(p.depth-40)/2, 0, 30, p.depth-40, min(h-40, 710), p.material, "side")
            if h > 800: m.box(x, y+40+(p.depth-40)/2, 710, w, p.depth-40, 30, p.top_material, "worktop")
    seg(x, H, p.height, "main")
    if a: seg(p.length/2-a/2, a, 760, "accessible")
