from exkit import *

META = dict(
    zh="笔记本电脑", en="laptop", category="media", mount="surface",
    tags=["笔记本", "电脑", "办公", "显示器", "一体机", "computer", "laptop", "monitor"],
    locked="Lid opens to the set angle.",
    params=dict(
        width=L(340, 200, 900, "宽", "width"),
        angle=N(105, 5, 135, "开合角（度）", "opening angle"),
        type=E("laptop", ["laptop", "monitor", "tablet"], "类型", "type"),
        material=M("metal"),
    ),
    presets={"laptop": {}, "monitor": dict(type="monitor", width=610), "tablet": dict(type="tablet", width=260), "closed": dict(angle=5)},
)

def build(m, p):
    W = p.width
    if p.type == "monitor": H = W*.57; m.prism(rrect(W*.42, W*.3, 15, 4), 0, 8, p.material, "stand/foot"); m.box(0, W*.05, 8, W*.09, 14, W*.42, p.material, "stand/arm"); m.prism([(x, z+W*.2+H/2) for x, z in rrect(W, H, 8, 3)], -W*.02, W*.05, "dark", "screen/case", "xz"); m.box(0, -W*.02-1, W*.2+10, W-18, 2, H-20, "screen", "screen/panel")
    elif p.type == "tablet": D = W*.7; a = 65; q = Model(); q.prism([(x, z+D/2) for x, z in rrect(W, D, 12, 4)], -4, 4, p.material, "body", "xz"); q.box(0, -5, 9, W-18, 2, D-18, "screen", "panel"); m.place(q, 0, -D*.2, 6, 0, "tablet", -(90-a)); m.prism([(-D*.32, 0), (D*.32, 0), (D*.12, D*.42), (D*.09, D*.42), (D*.26, 6), (-D*.32, 6)], -W*.18, W*.18, "dark", "stand", "yz")
    else:
        D = W*.68; m.prism(rrect(W, D, 14, 4), 0, 12, p.material, "base/body"); m.box(0, D*.12, 12, W*.86, D*.38, 1.5, "dark", "base/keys"); m.box(0, -D*.28, 12, W*.36, D*.3, .8, "grey", "base/trackpad"); q = Model(); q.prism([(x, y-D/2) for x, y in rrect(W, D, 14, 4)], 0, 6, p.material, "lid/body"); q.box(0, -D/2, -1.2, W-16, D-20, 1.2, "screen", "lid/screen"); m.place(q, 0, D/2-3, 15, 0, None, -p.angle)
