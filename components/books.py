import random
from exkit import *
META = dict(zh="书籍", en="books", category="props", mount="surface", tags=["书", "书籍", "书本", "books"], locked="Sizes vary with the seed; the same seed always gives the same row.", params=dict(count=N(10, 1, 60, "本数", "number of books"), arrangement=E("row", ["row", "stack", "open"], "摆放", "arrangement"), height=L(240, 120, 400, "最高", "tallest height"), depth=L(170, 90, 300, "进深", "depth"), seed=N(1, 0, 9999, "随机种子", "random seed")), presets={"row": {}, "stack": dict(arrangement="stack", count=5), "open": dict(arrangement="open", count=1)})
def build(m, p):
    if p.arrangement == "open":
        d = p.height; w = p.depth
        for s in (-1, 1): m.prism([(0, 0), (s*w, 0), (s*w, 6), (s*w*.6, 16), (s*w*.2, 20), (0, 10)], -d/2, d/2, "paper", "pages", "xz")
        return
    r = random.Random(p.seed); C = ["#7a2f22", "#2f4a3a", "#26364f", "#b08a4c", "#44403c", "#8c8f94", "#5a2a3a", "#c9bfa8"]; x = 0; items = []
    for _ in range(p.count): items.append((r.uniform(14, 46), p.height*r.uniform(.68, 1), p.depth*r.uniform(.75, 1), r.choice(C), r.uniform(-8, 8)))
    T = sum(i[0] for i in items); x = -T/2 if p.arrangement == "row" else 0
    for i, (t, h, d, c, a) in enumerate(items):
        b = Model(); b.box(0, 0, 0, t, d, 3, c, "cover")
        b = Model(); b.box(-t/2+1.5, 0, 0, 3, d, h, c, "cover"); b.box(t/2-1.5, 0, 0, 3, d, h, c, "cover"); b.box(0, -d/2+1.5, 0, t-6, 3, h, c, "spine"); b.box(0, 1, 4, t-6, d-6, h-8, "paper", "pages")
        if p.arrangement == "row": m.place(b, x+t/2, (d-p.depth)/2, 0, 0, f"book-{i+1}"); x += t
        else:
            q = Model(); [q.parts.append(pp.moved(lambda v: (v[2]-h/2, v[1], v[0]+t/2))) for pp in b.parts]; m.place(q, 0, 0, x, a, f"book-{i+1}"); x += t
