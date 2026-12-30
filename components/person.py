import math
from exkit import *
META = dict(zh="剪影人", en="scale figure", category="props", mount="floor", tags=["人物", "2D人", "剪影", "比例人", "纸片人", "figure", "people", "scale"], locked="Original flat silhouettes for scale, 10 mm thick.", params=dict(pose=E("standing", ["standing", "walking", "viewing", "child"], "姿态", "pose"), height=L(1700, 700, 2100, "身高", "height"), base=B(False, "底板", "base plate"), material=M("grey")), presets={"standing": {}, "walking": dict(pose="walking"), "viewing": dict(pose="viewing"), "child": dict(pose="child", height=1150), "cutout": dict(base=True, material="white")})
def build(m, p):
    def soft(P, n=2):                       # round the corners of an outline
        for _ in range(n): P = [q for a, b in zip(P, P[1:]+P[:1]) for q in ((a[0]*.75+b[0]*.25, a[1]*.75+b[1]*.25), (a[0]*.25+b[0]*.75, a[1]*.25+b[1]*.75))]
        return P
    k = 1.25 if p.pose == "child" else 1; z0 = 12 if p.base else 0; h = p.height; hr = .062*k; neck = 1-2*hr-.018; sh = neck-.025; hip = .5 if k == 1 else .46; sw = .118
    def limb(pts, ws, n):
        L, R = [], []
        for i, (x, y) in enumerate(pts):
            a = pts[max(0, i-1)]; b = pts[min(len(pts)-1, i+1)]; l = math.dist(a, b); nx, ny = (b[1]-a[1])/l, -(b[0]-a[0])/l; L.append(((x+nx*ws[i])*h, z0+(y+ny*ws[i])*h)); R.append(((x-nx*ws[i])*h, z0+(y-ny*ws[i])*h))
        m.prism(soft(L+R[::-1]), n[1], n[1]+10, p.material, n[0], "xz")
    m.prism([(x*h, z0+y*h) for x, y in circle(hr, 24, 0, 1-hr)], 0, 10, p.material, "head", "xz")
    m.prism(soft([(x*h, z0+y*h) for x, y in ((-.024, neck+.03), (.024, neck+.03), (.03, sh+.012), (sw*.85, sh-.005), (sw, sh-.04), (.08, .66), (.095, hip), (.06, hip-.03), (-.06, hip-.03), (-.095, hip), (-.08, .66), (-sw, sh-.04), (-sw*.85, sh-.005), (-.03, sh+.012))][::-1]), -10, 0, p.material, "torso", "xz")
    feet = {"walking": ((-.13, .06), (.12, -.02))}.get(p.pose, ((-.055, 0), (.055, 0)))
    for i, (f, kn) in enumerate(feet):
        s = (-1, 1)[i]; limb([(s*.045, hip), ((s*.045+f)/2+(.03 if p.pose == "walking" else 0), .27), (f, .03)], (.05, .034, .022), ("leg", 0)); t = 1 if p.pose == "walking" or s > 0 else -1; m.prism([(x*h, z0+y*h) for x, y in ((f-t*.025, 0), (f+t*.075, 0), (f+t*.07, .016), (f+t*.022, .04), (f-t*.024, .04))][::t], 0, 10, p.material, "foot", "xz")
    A = {"walking": (((-.105, sh-.03), (-.15, .62), (-.1, .49)), ((.105, sh-.03), (.13, .62), (.19, .52))), "viewing": (((-.105, sh-.03), (-.15, .63), (-.03, .67)), ((.105, sh-.03), (.15, .66), (.055, .83)))}.get(p.pose, (((-.105, sh-.03), (-.13, .62), (-.125, .47)), ((.105, sh-.03), (.13, .62), (.125, .47))))
    for a in A: limb(a, (.028, .022, .016), ("arm", -20))
    if p.base: m.box(0, 0, 0, h*.34, h*.16, 12, p.material, "base")
