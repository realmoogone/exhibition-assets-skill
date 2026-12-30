from exkit import *
META = dict(zh="画框", en="picture frame", category="display", mount="wall", tags=["画框", "油画框", "相框", "装饰画", "挂画", "frame", "painting"], locked="Mitred corners.", params=dict(width=L(600, 100, 4000, "画芯宽", "artwork width"), height=L(800, 100, 4000, "画芯高", "artwork height"), frame=L(30, 8, 200, "框宽", "frame width"), depth=L(35, 15, 120, "框厚", "frame depth"), mat=L(60, 0, 300, "卡纸宽", "mat width"), profile=E("flat", ["flat", "bevel", "stepped"], "线型", "profile"), glazed=B(True, "玻璃", "glazing"), material=M("wood_dark"), art=M("paper", "画芯", "artwork")), presets={"print": {}, "oil": dict(profile="stepped", frame=90, depth=60, mat=0, glazed=False, material="brass", width=1200, height=900), "bevel": dict(profile="bevel", frame=50), "large": dict(width=2000, height=1500)})
def build(m, p):
    w, h = p.width/2+p.mat, p.height/2+p.mat; f, d = p.frame, p.depth
    prof = {"flat": [(0, 0), (0, d), (f, d), (f, 0)], "bevel": [(0, 0), (0, d*.45), (f*.85, d), (f, d*.9), (f, 0)], "stepped": [(0, 0), (0, d*.4), (f*.2, d*.4), (f*.35, d*.65), (f*.6, d*.65), (f*.75, d), (f, d), (f, 0)]}[p.profile]
    m.loft([[(sx*(w+u), -v, sz*(h+u)) for u, v in prof] for sx, sz in ((-1, -1), (1, -1), (1, 1), (-1, 1))], p.material, "frame", closed=True)
    m.box(0, -4, -h, 2*w, 8, 2*h, "white" if p.mat else p.art, "board")
    if p.mat: m.box(0, -9, -p.height/2, p.width, 2, p.height, p.art, "art")
    if p.glazed: m.box(0, -13, -h, 2*w, 2, 2*h, "glass", "glass")
