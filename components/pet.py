from exkit import *

META = dict(
    zh="猫狗", en="flat cat or dog", category="props", mount="floor",
    tags=["猫", "狗", "宠物", "2D", "动物", "cat", "dog", "pet"],
    locked="Flat outline 20 mm thick; keeps its proportions.",
    params=dict(
        kind=E("dog", ["dog", "cat", "dog-sitting"], "种类", "kind"),
        height=L(600, 150, 1200, "高", "height"),
        material=M("#6b5442"),
    ),
    presets={"dog": {}, "cat": dict(kind="cat", height=380, material="#2f2f31"), "dog-sitting": dict(kind="dog-sitting", height=700, material="#c89b5a")},
)

def build(m, p):
    O = {"dog": [(0, 62), (6, 70), (14, 72), (18, 84), (23, 97), (27, 100), (30, 92), (40, 84), (42, 78), (38, 75), (31, 75), (30, 62), (31, 45), (29, 25), (29, 5), (33, 0), (24, 0), (23, 22), (21, 38), (8, 40), (-20, 42), (-27, 36), (-32, 22), (-31, 5), (-27, 0), (-37, 0), (-38, 20), (-42, 35), (-40, 52), (-52, 68), (-56, 80), (-52, 82), (-46, 70), (-36, 63)], "cat": [(-6, 0), (22, 0), (24, 5), (18, 7), (17, 30), (19, 50), (22, 60), (31, 66), (33, 76), (30, 84), (31, 100), (23, 91), (16, 91), (8, 100), (6, 84), (5, 72), (-8, 62), (-20, 45), (-26, 22), (-30, 8), (-52, 10), (-66, 6), (-66, 1), (-50, 0)], "dog-sitting": [(-4, 0), (26, 0), (27, 5), (20, 8), (19, 32), (22, 52), (22, 62), (38, 68), (42, 75), (38, 80), (28, 88), (22, 97), (10, 98), (3, 88), (0, 70), (-12, 58), (-24, 38), (-30, 16), (-46, 18), (-56, 26), (-60, 22), (-50, 8), (-32, 0)]}[p.kind]; P = [(x, z) for x, z in O]
    Q = [q for a, b in zip(P, P[1:]+P[:1]) for q in ((a[0]*.75+b[0]*.25, a[1]*.75+b[1]*.25), (a[0]*.25+b[0]*.75, a[1]*.25+b[1]*.75))]; lo, hi = min(z for _, z in Q), max(z for _, z in Q); k = p.height/(hi-lo); m.prism([(x*k, (z-lo)*k) for x, z in Q], -10, 10, p.material, "body", "xz")
    x, z = {"dog": (30, 85), "cat": (23, 78), "dog-sitting": (26, 82)}[p.kind]; m.prism(circle(1.3*k, 10, x*k, (z-lo)*k), -12, -10, "dark", "eye", "xz")
    if p.kind != "cat": a = {"dog": ((14, 68), (22, 60)), "dog-sitting": ((4, 64), (22, 60))}[p.kind]; m.bar((a[0][0]*k, -11, (a[0][1]-lo)*k), (a[1][0]*k, -11, (a[1][1]-lo)*k), 4, 4*k, "red", "collar")
