from exkit import *
META = dict(zh="桁架", en="box truss", category="ceiling", mount="floor", tags=["桁架", "铝架", "舞台", "展会", "truss", "stage", "exhibition"], locked="Square box section with zigzag webs.", params=dict(form=E("portal", ["portal", "beam", "tower", "booth"], "形式：门架、横梁、立柱、四柱棚", "form"), width=L(4000, 1000, 15000, "宽", "width"), depth=L(3000, 1000, 12000, "深（四柱棚）", "depth, booth only"), height=L(3000, 500, 8000, "高", "height"), section=L(300, 150, 600, "截面边长", "section size"), chord=L(50, 20, 80, "主管直径", "chord diameter"), material=M("metal")), presets={"portal": {}, "booth": dict(form="booth", width=6000, depth=6000, height=3500), "tower": dict(form="tower"), "beam": dict(form="beam")})
def build(m, p):
    s, r = p.section, p.chord/2
    if s < p.chord*2.5: raise ValueError("section must be at least 2.5 x chord")
    def run(L):
        t = Model(); a = s/2-r; n = max(1, round(L/s))
        for i in (-1, 1):
            for j in (-1, 1): t.rod((-L/2, i*a, j*a), (L/2, i*a, j*a), r, p.material, "chord", 12)
        for f in range(4):
            for k in range(n):
                x0, x1 = -L/2+L*k/n, -L/2+L*(k+1)/n; u, v = (-a, a) if (k+f) % 2 else (a, -a); q = lambda x, e: (x, e, (a if f == 0 else -a)) if f < 2 else (x, (a if f == 2 else -a), e); t.rod(q(x0, u), q(x1, v), r*.4, p.material, "web", 8)
        return t
    if min(p.width, p.depth if p.form == "booth" else p.width) < 3*s or (p.form != "beam" and p.height < 2.5*s): raise ValueError("overall size too small for this section")
    def tower(x, y, h):
        t = Model(); c = run(h); [t.parts.append(q.moved(lambda v: (-v[2], v[1], v[0]+h/2))) for q in c.parts]; m.place(t, x, y, 20, 0, "towers"); m.box(x, y, 0, s*1.8, s*1.8, 20, "metal_black", "bases/base")
    W, D, z = p.width-s, p.depth-s, p.height-s/2
    if p.form == "beam": m.place(run(p.width), 0, 0, s/2, 0, "beams"); return
    if p.form == "tower": tower(0, 0, p.height-20); return
    P = [(-W/2, 0), (W/2, 0)] if p.form == "portal" else [(i*W/2, j*D/2) for i in (-1, 1) for j in (-1, 1)]
    for x, y in P: tower(x, y, p.height-20)
    b = run(W-s)
    for y in ((0,) if p.form == "portal" else (-D/2, D/2)): m.place(b, 0, y, z, 0, "beams")
    if p.form == "booth": b = run(D-s); [m.place(b, x, 0, z, 90, "beams") for x in (-W/2, W/2)]
