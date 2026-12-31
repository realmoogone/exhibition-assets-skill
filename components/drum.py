import math
from exkit import *
META = dict(zh="大鼓", en="barrel drum", category="instrument", mount="floor", tags=["鼓", "大鼓", "锣鼓", "堂鼓", "战鼓", "乐器", "drum"], locked="Coopered body, hide pulled down between the nails, half-lapped trestles with wedged tenons. Nails, joints and rings keep their size.",
    params=dict(diameter=L(710, 250, 2000, "鼓面直径", "head diameter"), depth=L(920, 250, 2400, "鼓身长", "body depth"), clearance=L(730, 0, 1600, "鼓腹离地高", "clearance under the drum"), stand=E("trestle", ["trestle", "chocks"], "鼓架：交叉架、垫木", "trestle or floor chocks"),
        belly=N(120, 100, 145, "鼓腹比例（%）", "belly width in percent of the head"), nails=N(0, 0, 80, "每圈鼓钉数，0 为自动", "nails per row, 0 for automatic"), rings=B(True, "拉环", "ring handles"), material=M("wood_red", "鼓身", "body"), stand_material=M("wood_dark", "鼓架", "stand")),
    presets={"trestle": {}, "red": dict(material="red"), "war-drum": dict(diameter=1300, depth=1300, clearance=820, material="red"), "long": dict(diameter=520, depth=1100, belly=130), "on-chocks": dict(stand="chocks", clearance=60, diameter=900, depth=700, material="red")})

def build(m, p):
    R, D = p.diameter/2, p.depth; k = p.belly/100; rad = lambda z: R*(1+(k-1)*(1-(abs(z)/(D/2))**2.15)); q = Model(); cos, sin, pi = math.cos, math.sin, math.pi
    n = max(12, min(28, round(2*pi*R*k/118))); w = 2*pi/n; Z = [-D/2+D*i/10 for i in range(11)]; t = min(24, R*.12)      # staves
    for s in range(n):
        q.loft([[((rad(z)-d)*cos(w*(s+u)), (rad(z)-d)*sin(w*(s+u)), z) for u, d in ((0, t), (0, 3.2), (.022, .2), (.5, -.9*R/355), (.978, .2), (1, 3.2), (1, t))] for z in Z], p.material, "body/stave"); q.parts[-1].grain = (0, 0, 1); q.parts[-1].edge = 0
    M_ = p.nails or max(12, min(72, round(2*pi*R/62))); N_ = M_*2
    nail = Model(); nail.loft([[(e*cos(2*pi*j/8), e*sin(2*pi*j/8), h) for j in range(8)] for e, h in ((9.8, 0), (9.2, 3), (7, 6.2), (3.4, 8.4))], "brass", "nail"); nail.parts[-1].edge = 0
    for s in (1, -1):
        row = lambda f: [f(cos(M_*2*pi*j/N_), 2*pi*j/N_) for j in range(N_)][::s]; at = lambda r, h, a: (r*cos(a), r*sin(a), s*(D/2+2.5+h))
        P = [row(lambda c, a, r=r, h=h: at(R*r, h, a)) for r, h in ((.94, 2.5), (.975, -1), (1.003, -7))]
        P += [row(lambda c, a, d=d: at(rad(D/2-d)+3.2+1.1*c, -d, a)) for d in (18, 36, 54)]+[row(lambda c, a, e=e: at(rad(D/2-66)+e, -66-6*c, a)) for e in (3.2, -1.5)]
        q.loft(P, "hide", "hides/hide"); q.parts[-1].grain = (1, 0, 0); q.parts[-1].edge = 0
        for d, ph in ((26, .5), (50, 0)):
            for i in range(M_): a = 2*pi*(i+ph)/M_; r = rad(D/2-d)+3; q.place(nail, r*cos(a), r*sin(a), s*(D/2-d), math.degrees(a)+90, "nails", 90)
    if p.rings:
        e = max(.6, min(1.3, R/355))
        for s in (-1, 1):
            a = math.radians(24 if s > 0 else 156); r = rad(0); u = (cos(a), sin(a), 0); g = lambda o, y=0, d=0: (u[0]*(r+o)+u[1]*d*s, u[1]*(r+o)-u[0]*d*s, y)      # o outwards, d down the side
            q.rod(g(0), g(6), 36*e, "iron", "rings/plate"); [q.rod(g(5, y*18*e), g(23*e, y*18*e), 7.5*e, "iron", "rings/lug", 8) for y in (-1, 1)]; q.rod(g(17*e, -26*e), g(17*e, 26*e), 5*e, "iron", "rings/pin", 8)
            q.tube([g(17*e+7*(1-cos(b))/2, 54*e*sin(b), 54*e*(1-cos(b))) for b in (2*pi*j/26 for j in range(26))], 6*e, "iron", "rings/ring", 8, closed=True)
    Rb = R*k; cz = p.clearance+Rb; m.place(q, 0, 0, cz, 0, None, 90); mat = p.stand_material
    if p.stand == "chocks":
        for y in (-D*.27, D*.27):
            r = rad(abs(y))+1; h = min(R*.42, 220)+p.clearance; o = [(-R*.85, 0), (R*.85, 0), (R*.85, min(h, p.clearance+Rb*.3))]; b = [x for x in (math.radians(-90+46-92*j/12) for j in range(13)) if True]
            m.prism(o[:2]+[(r*cos(x), cz+r*sin(x)) for x in b if cz+r*sin(x) > 12] if cz-r > 12 else o[:2]+[(R*.62, cz-math.sqrt(r*r-(R*.62)**2)), (R*.3, max(12, cz-math.sqrt(r*r-(R*.3)**2))), (-R*.3, max(12, cz-math.sqrt(r*r-(R*.3)**2))), (-R*.62, cz-math.sqrt(r*r-(R*.62)**2))], y-35, y+35, mat, "stand/chock", "xz")
        m.box(0, 0, 0, 80, D*.54-70, min(45, p.clearance+Rb-rad(0)*.0-Rb+45), mat, "stand/tie") if p.clearance >= 50 else None
        return
    ph = math.radians(43); W, T = max(44, min(110, R*.186)), max(56, min(150, R*.26)); yf = D*.315; r = rad(yf)+3; zx = cz-(r+T/2)/sin(ph); low = R*.45
    if zx < low: raise ValueError(f"clearance must be at least {math.ceil(p.clearance+low-zx)} mm for this drum on a trestle")
    up = min((r+T/2)/math.tan(ph)*1.24, (zx+R)/cos(ph)); zr = min(170, zx*.33); Zt = zx+up*cos(ph)-10; fl = (0, 0, 1)
    A, B = (sin(ph), 0, cos(ph)), (-sin(ph), 0, cos(ph)); nA = (cos(ph), 0, -sin(ph)); on = lambda y, d, z: (d[0]*(z-zx)/d[2], y, z)
    for y in (-yf, yf):
        o = 1 if y > 0 else -1; g = T/2/abs(sin(2*ph)); H = lambda s: (B[0]*s, y, zx+B[2]*s)
        with m.group("stand"):
            m.bar(on(y, A, 0), on(y, A, Zt), T, W, mat, "leg", (0, 1, 0), (fl, fl)); m.bar(on(y, B, 0), H(-g-.4), T, W, mat, "leg", (0, 1, 0), (fl, nA)); m.bar(H(g+.4), on(y, B, Zt), T, W, mat, "leg", (0, 1, 0), (nA, fl))
            m.rod((0, y+o*(W/2-4), zx), (0, y+o*(W/2+4), zx), 12, mat, "peg", 12)
            for d in (A, B):
                c = (r+T/2)/math.tan(ph); nn = (-abs(d[2])*(1 if d[0] > 0 else -1), 0, abs(d[0])); f = lambda s: tuple((0, y, zx)[i]+d[i]*s+nn[i]*(T/2+1.2) for i in range(3)); m.bar(f(c-R*.22), f(c+R*.22), W-8, 5, "leather", "pad", nn)
                x = on(y, d, zr)[0]; m.box(x, y+o*(W/2+14), zr-26, 28, 36, 52, mat, "tenon"); m.box(x, y+o*(W/2+11), zr-50, 11, 12, 96, mat, "wedge")
    L_ = 2*yf-W+4
    for d in (A, B): m.box(on(0, d, zr)[0], 0, zr-36, 38, L_, 72, mat, "stand/rail")
    m.box(0, 0, zx-T/2/sin(ph)-78, 48, L_, 66, mat, "stand/rail")
