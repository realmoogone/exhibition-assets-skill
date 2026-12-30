from exkit import *
META = dict(zh="导视立牌", en="totem sign", category="signage", mount="floor", tags=["导视", "指示牌", "立牌", "精神堡垒", "标识", "totem", "wayfinding"], locked="Recessed plinth; rows are blank fields for your own graphics.", params=dict(width=L(600, 250, 2000, "宽", "width"), height=L(2200, 900, 6000, "高", "height"), thickness=L(120, 40, 500, "厚", "thickness"), rows=N(4, 0, 12, "信息行数", "directory rows"), band=L(300, 0, 1500, "顶部色带高", "header band height"), band_material=M("red", "色带", "band"), material=M("metal_black")), presets={"directory": {}, "slim": dict(width=350, height=1800, rows=2), "outdoor": dict(width=1200, height=4500, thickness=300, band=900)})
def build(m, p):
    if p.band > p.height*.6: raise ValueError("band must be under 60% of height")
    w, h, t = p.width, p.height, p.thickness; m.box(0, 0, 0, w-30, t-20 if t > 60 else t*.7, 60, "dark", "plinth"); m.box(0, 0, 60, w, t, h-60-p.band, p.material, "body")
    if p.band: m.box(0, 0, h-p.band, w, t+6, p.band, p.band_material, "band")
    if p.rows:
        z1 = h-p.band-80; s = min(200, (z1-500)/p.rows)
        if s > 30:
            for i in range(p.rows):
                z = z1-(i+1)*s; m.box(-w/2+w*.14, -t/2-2, z+s*.2, min(w*.14, s*.6), 4, min(w*.14, s*.6), "white", "rows/icon"); m.box(w*.12, -t/2-2, z+s*.3, w*.62, 4, s*.22, "white", "rows/line")
