from exkit import *
META = dict(zh="软凳墩", en="pouf", category="seating", mount="floor", tags=["凳墩", "软凳", "懒人沙发", "豆袋", "pouf", "ottoman", "bean bag"],
    locked="Soft rounded edges.", params=dict(shape=E("round", ["round", "square", "beanbag"], "形状", "shape"), size=L(500, 300, 1200, "直径或边长", "diameter or side"), height=L(400, 250, 900, "高", "height"), fabric=M("fabric_warm", "布料", "upholstery")),
    presets={"round": {}, "cube": dict(shape="square", size=450, height=430), "beanbag": dict(shape="beanbag", size=950, height=750), "round-large": dict(size=900)})
def build(m, p):
    r, h = p.size/2, p.height
    if p.shape == "square": m.cushion(0, 0, 0, p.size, p.size, h, p.fabric, "body", 45); return
    if p.shape == "round": prof = [(r-30, 0), (r-8, 10), (r, 35), (r, h-50), (r-12, h-22), (r-40, h-5), (r-80, h)]
    else: prof = [(r*a, h*b) for a, b in ((.72, 0), (.92, .06), (1, .18), (.97, .34), (.84, .52), (.64, .7), (.42, .85), (.2, .96), (.08, 1))]
    m.lathe(prof, mat=p.fabric, name="body", n=36)
