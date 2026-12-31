import math
from exkit import *

META = dict(
    zh="几何动物", en="low-poly animal", category="props", mount="floor",
    tags=["动物", "长颈鹿", "鹿", "鲸鱼", "晶格化", "几何", "雕塑", "户外", "deer", "giraffe", "whale", "low poly"],
    locked="Original faceted forms, built from simple blocks.",
    params=dict(
        animal=E("deer", ["deer", "giraffe", "whale", "horse"], "动物", "animal"),
        height=L(1500, 200, 6000, "高", "height"),
        base=B(False, "底座", "base"),
        material=M("white"),
    ),
    presets={"deer": {}, "giraffe": dict(animal="giraffe", height=3500, material="#d9a441"), "whale": dict(animal="whale", height=700, material="#4a7fa8"), "horse": dict(animal="horse", material="wood_dark")},
)

def build(m, p):
    h = p.height; z0 = 20 if p.base else 0; n = 6; mt = p.material
    def body(P, name): m.loft([[(x*h+tx*d*h*math.sin(2*math.pi*k/n+math.pi/6), w*h*math.cos(2*math.pi*k/n+math.pi/6), z0+z*h+tz*d*h*math.sin(2*math.pi*k/n+math.pi/6)) for k in range(n)] for x, z, w, d, tx, tz in P], mt, name); m.parts[-1].crease = .995
    if p.animal == "whale":
        c = .5; body([(-1.55, c-.02, .06, .05, 0, 1), (-1.35, c, .33, .3, 0, 1), (-.8, c+.03, .5, .46, 0, 1), (-.1, c+.04, .5, .45, 0, 1), (.6, c+.06, .33, .3, 0, 1), (1.2, c+.14, .14, .13, 0, 1), (1.55, c+.25, .06, .06, 0, 1)], "body")
        for s in (-1, 1): m.mesh([(x*h, s*y*h, z0+z*h) for x, y, z in ((1.45, .02, c+.2), (1.95, .55, c+.42), (1.68, .03, c+.3), (1.62, .1, c+.33))], [(0, 2, 1), (0, 1, 3), (1, 2, 3), (0, 3, 2)], mt, "tail"); m.mesh([(x*h, s*y*h, z0+z*h) for x, y, z in ((-.75, .36, c-.2), (-.4, .4, c-.22), (-.2, .95, c-.4), (-.55, .42, c-.1))], [(0, 1, 2), (0, 2, 3), (1, 3, 2), (0, 3, 1)], mt, "fin")
        if p.base: m.box(0, 0, 0, h*1.2, h*.8, 20, "dark", "base"); m.rod((0, 0, 20), (0, 0, z0+.15*h), h*.03, "metal", "pole")
        else: lo = m.bbox()[0][2]; [setattr(q, "verts", [(x, y, z-lo) for x, y, z in q.verts]) for q in m.parts]
    else:
        L_, bz, bw, nx, nz, leg = {"deer": (.32, .56, .11, -.46, .8, .035), "horse": (.36, .6, .13, -.55, .86, .045), "giraffe": (.17, .46, .075, -.36, .9, .022)}[p.animal]
        body([(L_*1.05, bz+.01, bw*.4, bw*.45, 0, 1), (L_*.8, bz, bw*.95, bw*1.15, 0, 1), (0, bz-.01, bw, bw*1.1, 0, 1), (-L_*.75, bz+.01, bw*1.05, bw*1.35, 0, 1), (-L_*1.08, bz+.05, bw*.6, bw*.85, 0, 1)], "body"); a = math.atan2(nz-bz, -(nx+L_*.85)); ux, uz = math.sin(a), math.cos(a)
        body([(-L_*.75, bz+.03, bw*.62, bw*1.0, ux, uz), ((nx-L_*.85)/2, (bz+nz)/2+.01, bw*.45, bw*.62, ux, uz), (nx, nz, bw*.38, bw*.45, ux, uz)], "neck"); body([(nx+bw*.45, nz+bw*.25, bw*.35, bw*.4, .2, 1), (nx-bw*.35, nz+bw*.18, bw*.5, bw*.55, .2, 1), (nx-bw*1.2, nz-bw*.25, bw*.3, bw*.33, .3, 1), (nx-bw*1.7, nz-bw*.5, bw*.22, bw*.22, .3, 1)], "head")
        for x in (-L_*.78, L_*.78):
            for s in (-1, 1): f = 1 if x > 0 else 0; m.tube([(x*h, s*bw*.6*h, z0+(bz-bw*.5)*h), ((x+.025*f)*h, s*bw*.62*h, z0+bz*.5*h), (x*h+(.01*f)*h, s*bw*.62*h, z0)], leg*1.5*h, mt, "legs/leg", 6, r2=leg*.62*h)
        for s in (-1, 1):
            m.rod(((nx+bw*.3)*h, s*bw*.3*h, z0+(nz+bw*.4)*h), ((nx+bw*.55)*h, s*bw*.85*h, z0+(nz+bw*1.0)*h), bw*.18*h, mt, "ears/ear", 5, r2=bw*.03*h)
            if p.animal == "deer": b = [(nx+.01, .03, nz+.05), (nx+.07, .1, nz+.13), (nx+.03, .16, nz+.2)]; T = [(x*h, s*y*h, z0+z*h) for x, y, z in b]; m.tube(T, .011*h, "wood_light", "antlers/beam", 6, r2=.005*h); [m.rod(T[1], (T[1][0]+i*h, T[1][1]+s*.01*h, T[1][2]+j*h), .008*h, "wood_light", "antlers/tine", 6, r2=.003*h) for i, j in ((-.07, .05), (.03, .07))]
            if p.animal == "giraffe": m.rod(((nx-.01)*h, s*.012*h, z0+(nz+.03)*h), ((nx-.005)*h, s*.018*h, z0+(nz+.09)*h), .006*h, mt, "ears/horn", 6)
        m.tube([(L_*1.05*h, 0, z0+(bz+.03)*h), ((L_*1.05+.05)*h, 0, z0+(bz-.05)*h), ((L_*1.05+.04)*h, 0, z0+(bz-.2)*h)] if p.animal != "deer" else [(L_*1.05*h, 0, z0+(bz+.04)*h), ((L_*1.05+.04)*h, 0, z0+(bz+.05)*h), ((L_*1.05+.06)*h, 0, z0+bz*h)], .016*h, mt, "tail", 6, r2=.01*h)
        if p.base: m.box(0, 0, 0, h*(2*L_+.3), h*.35, 20, "dark", "base")
