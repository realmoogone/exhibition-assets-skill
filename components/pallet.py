from exkit import *
META = dict(zh="托盘", en="pallet", category="props", mount="floor", tags=["托盘", "栈板", "卡板", "木架", "pallet"], locked="Three bearers.", params=dict(length=L(1200, 600, 1500, "长", "length"), width=L(1000, 600, 1500, "宽", "width"), height=L(145, 100, 200, "高", "height"), boards=N(7, 3, 15, "面板数", "top boards"), stack=N(1, 1, 12, "叠放层数", "stacked"), material=M("wood_light")), presets={"single": {}, "stack": dict(stack=5), "eu-size": dict(width=800)})
def build(m, p):
    t = 22; b = min(100, p.length/p.boards*.8)
    for k in range(p.stack):
        z = k*p.height
        with m.group(f"pallet-{k+1}"):
            for x in spread(p.boards, -p.length/2+b/2, p.length/2-b/2): m.box(x, 0, z+p.height-t, b, p.width, t, p.material, "board")
            for y in (-p.width/2+50, 0, p.width/2-50):
                m.box(0, y, z, p.length, 100, t, p.material, "runner"); m.box(0, y, z+p.height-2*t, p.length, 100, t, p.material, "stringer")
                for x in (-p.length/2+70, 0, p.length/2-70): m.box(x, y, z+t, 140, 100, p.height-3*t, p.material, "block")
