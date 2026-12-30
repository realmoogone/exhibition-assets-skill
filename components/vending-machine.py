from exkit import *
META = dict(zh="自动售货机", en="vending machine", category="props", mount="floor", tags=["售货机", "自动售卖机", "饮料柜", "冰柜", "vending machine"], locked="Blank front; no brand graphics.", params=dict(width=L(1000, 600, 2000, "宽", "width"), depth=L(800, 500, 1100, "深", "depth"), height=L(1850, 1400, 2100, "高", "height"), rows=N(5, 2, 8, "货道层数", "product rows"), columns=N(6, 2, 14, "货道列数", "products per row"), product=E("can", ["can", "box"], "商品", "product"), material=M("red")), presets={"drinks": {}, "snacks": dict(product="box", material="dark"), "wide": dict(width=1600, columns=10)})
def build(m, p):
    w, d, h = p.width, p.depth, p.height; gw = w*.7; x = -w/2+30+gw/2; z0, z1 = 520, h-120; m.prism([(-w/2, 0), (w/2, 0), (w/2, h), (-w/2, h)], -d/2, -d/2+400, p.material, "case", "xz", [[(x-gw/2, z0), (x+gw/2, z0), (x+gw/2, z1), (x-gw/2, z1)]]); m.box(0, 200, 0, w, d-400, h, p.material, "rear"); m.box(x, -d/2+15, z0, gw, 8, z1-z0, "glass", "window"); s = (z1-z0)/p.rows; c = gw/p.columns; r = min(c*.38, s*.3, 40)
    for j in range(p.rows):
        z = z0+j*s; m.box(x, -d/2+210, z, gw, 350, 12, "metal", "shelves/shelf")
        for i in range(p.columns):
            u = x-gw/2+(i+.5)*c; mat = ("red", "#2b6cb0", "#d69e2e", "leaf")[(i+j) % 4]
            m.cyl(u, -d/2+100, z+12, r, min(s*.7, r*3.6), mat, "products/product", n=16) if p.product == "can" else m.box(u, -d/2+100, z+12, r*1.9, 40, min(s*.7, r*3), mat, "products/product")
    m.box(x, -d/2-3, 180, gw*.8, 6, 200, "dark", "chute"); q = w/2-(w*.3-30)/2; m.box(q, -d/2-4, h*.6, (w*.3-30)*.7, 8, 260, "screen", "panel/screen"); m.box(q, -d/2-4, h*.5, (w*.3-30)*.5, 8, 100, "metal", "panel/slot")
