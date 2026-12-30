from exkit import *
META = dict(zh="筒灯", en="recessed downlight", category="lighting", mount="ceiling", tags=["筒灯", "嵌灯", "天花灯", "downlight", "recessed"], locked="Trim sits just below the ceiling at z = 0; the can above it is not modelled.", params=dict(columns=N(1, 1, 20, "列数", "columns"), rows=N(1, 1, 20, "行数", "rows"), spacing=L(1200, 200, 4000, "间距", "spacing"), diameter=L(100, 40, 300, "直径", "diameter"), trim=L(10, 3, 40, "边宽", "trim width"), material=M("white")), presets={"single": {}, "grid-3x3": dict(columns=3, rows=3), "large": dict(diameter=200)})
def build(m, p):
    r = p.diameter/2
    if r-p.trim < 8: raise ValueError("trim is too wide for this diameter")
    for i in range(p.columns):
        for j in range(p.rows): x, y = (i-(p.columns-1)/2)*p.spacing, (j-(p.rows-1)/2)*p.spacing; m.prism(circle(r, 32, x, y), -6, 0, p.material, "trims/trim", "xy", [circle(r-p.trim, 32, x, y)]); m.cyl(x, y, -3, r-p.trim, 3, "light", "lenses/lens", n=32)
