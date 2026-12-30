import math, random
from exkit import *
from exkit.geom import cross, dot, norm
META = dict(zh="盆栽", en="planter", category="outdoor", mount="floor", tags=["盆栽", "绿植", "花盆", "植物", "花箱", "planter", "plant"], locked="Leaves are light low-poly blades placed by the seed.", params=dict(shape=E("round", ["round", "square", "trough"], "盆形", "pot shape"), size=L(400, 120, 1500, "盆径", "pot size"), length=L(1200, 400, 6000, "花箱长", "trough length"), pot_height=L(420, 100, 1200, "盆高", "pot height"), plant=E("blades", ["blades", "bush", "tree", "none"], "植物", "plant"), plant_height=L(700, 100, 4000, "植物高", "plant height"), leaves=N(24, 4, 120, "叶片数", "leaves"), seed=N(1, 0, 9999, "随机种子", "random seed"), pot=M("white", "盆", "pot")), presets={"blades": {}, "bush": dict(plant="bush", size=500), "tree": dict(plant="tree", plant_height=2000, size=550, leaves=60), "trough": dict(shape="trough", length=2000, size=350, plant="bush", leaves=60), "empty": dict(plant="none")})
def build(m, p):
    h, s = p.pot_height, p.size; r = random.Random(p.seed); lx = max(p.length, s) if p.shape == "trough" else s
    if p.shape == "round": t = s*.05; ring = lambda q, z: [(q*math.cos(2*math.pi*k/36), q*math.sin(2*math.pi*k/36), z) for k in range(36)]; m.loft([ring(s*.36, 0), ring(s*.5, h), ring(s*.5-t, h), ring(s*.44-t, h*.6)], p.pot, "pot"); m.cyl(0, 0, h*.88, s*.47-t, 8, "soil", "soil", r2=s*.47-t+1, n=36)
    else: t = min(30, s*.08); a, b = lx/2, s/2; m.prism([(-a, -b), (a, -b), (a, b), (-a, b)], 40, h, p.pot, "pot", "xy", [[(-a+t, -b+t), (a-t, -b+t), (a-t, b-t), (-a+t, b-t)]]); m.box(0, 0, 0, lx, s, 40, p.pot, "bottom"); m.box(0, 0, 40, lx-2*t, s-2*t, h*.88-40, "soil", "soil")
    if p.plant == "none": return
    H = p.plant_height; z = h*.88+4
    def leaf(b, d, l, w, sag):
        u = norm(d); v = norm(cross(u, (0, 0, 1))) if abs(u[2]) < .99 else (1, 0, 0); g = lambda t, q, o=0: tuple(b[i]+u[i]*l*t+v[i]*q+(-sag*t*t+o if i == 2 else 0) for i in range(3)); V = [g(0, -w*.12), g(0, w*.12), g(.45, w/2), g(1, w*.06), g(1, -w*.06), g(.45, -w/2)]; V += [(a, c, e-3) for a, c, e in V]; F = [(0, 1, 2), (0, 2, 5), (5, 2, 3), (5, 3, 4)]; F += [tuple(i+6 for i in f[::-1]) for f in F]; E_ = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0)]; F += [q for i, j in E_ for q in ((j, i, i+6), (j, i+6, j+6))]; m.mesh(V, F, "leaf", "leaves/leaf")
    if p.plant == "tree": m.tube([(0, 0, z), (H*.02, 0, z+H*.3), (0, H*.015, z+H*.7)], max(8, H*.014), "wood_dark", "trunk", 10, r2=max(5, H*.007))
    for i in range(p.leaves):
        a = i*2.39996; e = (i+.5)/p.leaves; ox = r.uniform(-1, 1)*(lx/2-s*.3) if p.shape == "trough" else 0; c, k = math.cos(a), math.sin(a)
        if p.plant == "blades": t = .16+.5*e; l = H*r.uniform(.75, 1)/max(.7, math.cos(t)); leaf((ox+c*s*.1, k*s*.1, z), (c*math.sin(t), k*math.sin(t), math.cos(t)), l*(.72 if t > .5 else .98), H*.09, H*.12*e)
        else:
            t = math.acos(1-1.7*e); R = H*.32; cz = z+(H*.68 if p.plant == "tree" else H*.36); q = (ox+c*math.sin(t)*R*.45, k*math.sin(t)*R*.45, cz+math.cos(t)*R*.45); leaf(q, (c*math.sin(t), k*math.sin(t), math.cos(t)+.05), R*r.uniform(.6, .9), R*.3, R*.12)
            if p.plant == "tree": m.rod((0, 0, z+H*.5+H*.12*e), q, max(2.5, H*.0025), "wood_dark", "branches/branch", 6)
            else: m.rod((ox*.98, 0, z), q, 4, "wood_dark", "branches/branch", 6)
