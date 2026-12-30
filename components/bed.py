from exkit import *
META = dict(zh="床", en="bed", category="soft", mount="floor", tags=["床", "双人床", "单人床", "酒店", "bed"], locked="Mattress sizes are free; headboard is a plain panel.", params=dict(width=L(1800, 800, 2400, "床垫宽", "mattress width"), length=L(2000, 1800, 2200, "床垫长", "mattress length"), mattress=L(220, 100, 400, "床垫厚", "mattress thickness"), headboard=L(1100, 0, 2000, "床头高，0 为无", "headboard height, 0 for none"), tables=B(False, "床头柜", "bedside tables"), frame=M("wood"), linen=M("white", "床品", "linen")), presets={"double": {}, "single": dict(width=900), "with-tables": dict(tables=True)})
def build(m, p):
    w, l = p.width, p.length; base = 300; m.box(0, 0, 80, w+40, l+20, base-80, p.frame, "frame"); [m.box(i*(w/2-80), j*(l/2-80), 0, 60, 60, 80, "metal_black", "feet/foot") for i in (-1, 1) for j in (-1, 1)]; m.cushion(0, 0, base, w, l, p.mattress, p.linen, "mattress", 45); z = base+p.mattress; m.cushion(0, -l*.14, z-5, w+30, l*.72, 60, "fabric", "duvet", 28); n = 2 if w >= 1300 else 1
    for i in range(n): m.cushion((i-(n-1)/2)*w*.48, l/2-250, z-8, min(700, w/n-60), 420, 130, p.linen, "pillows/pillow", 60)
    if p.headboard: m.box(0, l/2+40, 0, w+80, 60, p.headboard, p.frame, "headboard")
    if p.tables: c = m.sub("cabinet", width=480, depth=400, height=500, doors=0, drawers=2); [m.place(c, s*(w/2+300), l/2-210, 0, 0, "bedside") for s in (-1, 1)]
