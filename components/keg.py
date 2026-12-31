from exkit import *
META = dict(zh="啤酒桶", en="beer keg", category="props", mount="floor", tags=["啤酒桶", "扎啤桶", "不锈钢桶", "keg", "beer"], locked="Two chimes, two ribs, top valve.", params=dict(diameter=L(400, 200, 600, "直径", "diameter"), height=L(530, 250, 800, "高", "height"), columns=N(1, 1, 20, "列数", "columns"), layers=N(1, 1, 6, "层数", "layers"), material=M("metal")), presets={"single": {}, "slim": dict(diameter=240, height=560), "stack": dict(columns=4, layers=3)})
def build(m, p):
    r, h = p.diameter/2, p.height; k = Model(); k.lathe([(r*.82, h*.05), (r*.96, h*.12), (r*.97, h*.3), (r, h*.32), (r, h*.35), (r*.97, h*.37), (r*.97, h*.63), (r, h*.65), (r, h*.68), (r*.97, h*.7), (r*.96, h*.88), (r*.82, h*.95), (r*.1, h*.97)], mat=p.material, name="body", n=28)
    for z in (0, h*.9): k.prism(circle(r*.96, 28), z, z+h*.1, p.material, "chime", "xy", [circle(r*.96-6, 28)])
    k.cyl(0, 0, h*.96, 28, h*.035, "metal_black", "valve")
    for j in range(p.layers):
        for i in range(p.columns): m.place(k, (i-(p.columns-1)/2)*(p.diameter+10), 0, j*h, 0, f"keg-{j*p.columns+i+1}")
