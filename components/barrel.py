import math
from exkit import *
META = dict(zh="木桶", en="wooden barrel", category="props", mount="floor", tags=["木桶", "橡木桶", "酒桶", "啤酒桶", "barrel", "cask"], locked="Coopered staves with tight joints; heads sit in a groove; hoops and rivets keep their size.", params=dict(diameter=L(600, 200, 1500, "最大直径", "belly diameter"), height=L(850, 200, 2000, "高", "height"), bulge=N(16, 0, 35, "鼓肚百分比", "bulge percent"), hoops=N(4, 2, 8, "箍数", "hoops"), lying=B(False, "横放带托架", "lying on a cradle"), material=M("wood")), presets={"standing": {}, "lying": dict(lying=True), "bucket": dict(bulge=0, height=400, diameter=380, hoops=2)})
def build(m, p):
    R, h = p.diameter/2, p.height; f = lambda z: R*(1-p.bulge/100*(2*z/h-1)**2); b = Model(); cos, sin, pi = math.cos, math.sin, math.pi
    n = max(12, min(26, round(2*pi*R/88))); w = 2*pi/n; t = max(10, min(26, R*.075)); Z = [h*k/10 for k in range(11)] if p.bulge else [0, h]
    for s in range(n): b.loft([[((f(z)-d)*cos(w*(s+u)), (f(z)-d)*sin(w*(s+u)), z) for u, d in ((0, t), (0, 2.4), (.03, .2), (.5, -.7), (.97, .2), (1, 2.4), (1, t))] for z in Z], p.material, "body/stave"); b.parts[-1].grain = (0, 0, 1); b.parts[-1].edge = 0
    for z, up in ((h*.045, False), (h*.955-16, True)):      # heads sit in a groove below the ends of the staves
        if up and not p.bulge and not p.lying and p.hoops == 2: continue
        r = f(z)-t+3; k = max(3, round(r/85)); e = 2*r/k
        for i in range(k):
            y0, y1 = -r+i*e, -r+(i+1)*e-1; q = lambda y: math.sqrt(max(4, r*r-min(r, abs(y))**2)); Y = [y0+(y1-y0)*j/5 for j in range(6)]; b.prism([(-q(y), y) for y in Y][::-1]+[(q(y), y) for y in Y], z, z+16, p.material, "heads/board"); b.parts[-1].grain = (1, 0, 0)
    H = [.055, .945] if p.hoops == 2 else spread(p.hoops, .055, .945); c = min(17, h*.028)
    if p.bulge and p.hoops >= 4: H = [x if i in (0, len(H)-1) else .5+(x-.5)*.92 for i, x in enumerate(H)]
    for i, x in enumerate(H):
        z = h*x; o = 1.6; b.loft([[(q*cos(2*pi*j/36), q*sin(2*pi*j/36), y) for j in range(36)] for q, y in ((f(z-c)-2, z-c), (f(z-c)+o+1.6, z-c), (f(z)+o+1.8, z), (f(z+c)+o+1.6, z+c), (f(z+c)-2, z+c))], "iron", "hoops/hoop", closed=True); a = .7*i
        for j in (-1, 1): g = a+j*22/R; b.rod((f(z)*cos(g), f(z)*sin(g), z), ((f(z)+6.5)*cos(g), (f(z)+6.5)*sin(g), z), 5, "iron", "hoops/rivet", 8, r2=3.4)
    if p.bulge: a = -pi/2 if not p.lying else 0; r = f(h/2); b.rod(((r-6)*cos(a), (r-6)*sin(a), h/2), ((r+9)*cos(a), (r+9)*sin(a), h/2), max(13, R*.075), "wood_light", "bung", 16, r2=max(12, R*.068))
    if not p.lying: m.place(b); return
    for q in b.parts: m.parts.append(q.moved(lambda v: (v[2]-h/2, v[1], v[0]+R+94)))
    for x in (-h*.28, h*.28):
        r = f(h/2+x)+5; m.prism([(-R*.8, 0), (R*.8, 0), (R*.8, 90+R*.35)]+[(r*sin(t), R+94-r*cos(t)) for t in (math.radians(46-92*k/12) for k in range(13))]+[(-R*.8, 90+R*.35)], x-30, x+30, "wood_dark", "cradle/chock", "yz")
    for y in (-R*.55, R*.55): m.box(0, y, 26, h*.56-60, 46, 46, "wood_dark", "cradle/rail")
