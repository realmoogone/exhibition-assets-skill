from exkit import *
META = dict(zh="阶梯展台", en="stepped plinth", category="display", mount="floor", tags=["展台", "阶梯", "堆头", "陈列台", "stepped", "riser"], locked="Every level is a full-height block, so levels can be pulled apart.",
    params=dict(levels=N(3, 2, 8, "级数", "levels"), width=L(1800, 400, 6000, "宽", "width"), step_depth=L(350, 150, 900, "单级深", "depth per level"), step_height=L(250, 80, 600, "单级高", "rise per level"), mode=E("tiers", ["tiers", "pyramid", "round"], "形式", "form"), material=M("white")), presets={"tiers": {}, "pyramid": dict(mode="pyramid", width=2400), "round": dict(mode="round", width=1800, step_depth=250), "seating": dict(levels=4, step_height=400, step_depth=800, width=4000, material="wood")})
def build(m, p):
    n = p.levels
    if p.mode != "tiers" and p.width-2*(n-1)*p.step_depth < 200: raise ValueError("width too small for this many levels; lower step_depth")
    for i in range(n):
        if p.mode == "tiers": m.box(0, (i-(n-1)/2)*p.step_depth, 0, p.width, p.step_depth, (i+1)*p.step_height, p.material, "level")
        elif p.mode == "pyramid": s = p.width-2*i*p.step_depth; m.box(0, 0, i*p.step_height, s, s, p.step_height, p.material, "level")
        else: m.cyl(0, 0, i*p.step_height, p.width/2-i*p.step_depth, p.step_height, p.material, "level", n=60)
