from exkit import *
META = dict(zh="壁龛展墙", en="niche wall", category="display", mount="floor", tags=["壁龛", "龛", "洞洞墙", "展墙", "niche"], locked="Niches are centred and evenly spaced.",
    params=dict(columns=N(4, 1, 16, "列数", "columns"), rows=N(2, 1, 8, "行数", "rows"), niche_width=L(400, 150, 1500, "龛宽", "niche width"), niche_height=L(500, 150, 2000, "龛高", "niche height"), niche_depth=L(250, 80, 600, "龛深", "niche depth"), spacing=L(250, 60, 1000, "龛间距", "spacing"), sill=L(700, 100, 1500, "最低龛底高", "lowest niche sill"), arched=B(False, "拱顶", "arched top"), glass=B(False, "玻璃门", "glass front"), material=M("white"), lining=M("wood", "龛内", "lining")),
    presets={"grid": {}, "arched": dict(arched=True, rows=1, niche_height=900, columns=5), "sealed": dict(glass=True), "honeycomb-wall": dict(columns=8, rows=4, niche_width=250, niche_height=250, spacing=80, sill=500)})
def build(m, p):
    a, h, s = p.niche_width, p.niche_height, p.spacing; W = p.columns*(a+s)+s; H = p.sill+p.rows*(h+s); D = p.niche_depth+20; holes = []
    if p.arched and h <= a/2+40: raise ValueError("an arched niche must be taller than half its width")
    for r in range(p.rows):
        for c in range(p.columns):
            x, z = -W/2+s+a/2+c*(a+s), p.sill+r*(h+s)
            o = [(x-a/2, z), (x+a/2, z), (x+a/2, z+h), (x-a/2, z+h)] if not p.arched else [(x-a/2, z), (x+a/2, z)]+circle(a/2, 17, x, z+h-a/2, 0, 180)
            holes.append(o)
            if p.glass: m.prism(o, -D/2+15, -D/2+21, "glass", "glass/pane", "xz")
            m.prism(o, D/2-20, D/2-14, p.lining, "lining/back", "xz")
    m.prism([(-W/2, 0), (W/2, 0), (W/2, H), (-W/2, H)], -D/2, D/2-20, p.material, "wall", "xz", holes); m.prism([(-W/2, 0), (W/2, 0), (W/2, H), (-W/2, H)], D/2-14, D/2, p.material, "backing", "xz")
    m.info["niches"] = p.columns*p.rows
