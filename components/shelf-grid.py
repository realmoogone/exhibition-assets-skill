from exkit import *
META = dict(zh="格子架", en="grid shelf", category="storage", mount="floor", tags=["书架", "格子架", "书柜", "置物架", "展示架", "陈列架", "shelf", "bookcase"], locked="Equal cells; board thickness is shared by all boards.",
    params=dict(columns=N(4, 1, 20, "列数", "columns"), rows=N(5, 1, 12, "行数", "rows"), cell_width=L(380, 150, 1200, "单格净宽", "clear cell width"), cell_height=L(350, 120, 900, "单格净高", "clear cell height"), depth=L(320, 150, 800, "深", "depth"), board=L(20, 8, 60, "板厚", "board thickness"), back=B(True, "背板", "back panel"), plinth=L(60, 0, 300, "底座高", "plinth height"), light=B(False, "层板灯", "shelf lights"), material=M("wood")),
    presets={"bookcase": {}, "low": dict(columns=6, rows=2), "open-tower": dict(columns=1, rows=6, back=False), "wall": dict(columns=10, rows=7, cell_width=420, light=True), "square": dict(columns=5, rows=5, cell_width=350, cell_height=350, back=False)})
def build(m, p):
    b = p.board; W = p.columns*(p.cell_width+b)+b; z0 = p.plinth; H = p.rows*(p.cell_height+b)+b; D = p.depth-(8 if p.back else 0); y = -(8 if p.back else 0)/2
    if z0: m.box(0, 10, 0, W-40, p.depth-40, z0, "dark", "plinth")
    with m.group("uprights"):
        for i in range(p.columns+1): m.box(-W/2+b/2+i*(p.cell_width+b), y, z0, b, D, H, p.material, "upright")
    with m.group("shelves"):
        for r in range(p.rows+1):
            for c in range(p.columns):
                x = -W/2+b+p.cell_width/2+c*(p.cell_width+b); m.box(x, y, z0+r*(p.cell_height+b), p.cell_width, D, b, p.material, "shelf")
                if p.light and r: m.box(x, -p.depth/2+30, z0+r*(p.cell_height+b)-6, p.cell_width-20, 12, 6, "light", "light")
    if p.back: m.box(0, p.depth/2-4, z0, W, 8, H, p.material, "back")
    m.info["cells"] = p.columns*p.rows
