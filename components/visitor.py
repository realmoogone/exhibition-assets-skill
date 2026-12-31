import math
from exkit import *
from exkit.forms import settle

META = dict(
    zh="2D 人物", en="flat coloured visitor", category="props", mount="floor",
    tags=["2D人", "人物", "剪影", "纸片人", "观众", "尺度人", "参观者", "亲子", "轮椅", "people", "scale figure"],
    locked="Flat figures 40 mm thick; body proportions follow the height. No real person.",
    params=dict(
        pose=E("stand", ["stand", "walk", "photo", "point", "read", "bag", "talk", "sit", "wheelchair", "elder", "child", "parent", "couple"], "姿态", "pose"),
        height=L(1700, 800, 2100, "身高", "height"),
        hair=E("short", ["short", "long", "bun", "cap"], "发型", "hair"),
        skirt=B(False, "裙装", "skirt"),
        top=M("#2f6fb0", "上衣", "top"),
        bottom=M("#2b3340", "下装", "trousers or skirt"),
        hair_colour=M("#2a211d", "发色", "hair colour"),
        skin=M("#d9a982", "肤色", "skin"),
    ),
    presets={"standing": {}, "walking": dict(pose="walk", hair="long", top="#c9543c"), "photographing": dict(pose="photo", top="#3f7d5a"), "pointing": dict(pose="point", top="#e0b23c", hair="cap"), "reading": dict(pose="read", hair="bun", top="#f0f0ee"), "with-bag": dict(pose="bag", hair="long", skirt=True, top="#7a4f8c"), "talking": dict(pose="talk", top="#40484f"), "sitting": dict(pose="sit", top="#b8573a"), "wheelchair": dict(pose="wheelchair", top="#2f6fb0"), "elder": dict(pose="elder", hair_colour="#d8d8d4", height=1600, top="#6d5a48"), "child": dict(pose="child", height=1150, top="#e07a3c"), "parent-and-child": dict(pose="parent", hair="long", top="#4a8a9c"), "couple": dict(pose="couple", top="#35506b")},
)

def build(m, p):
    def soft(P, n=2):
        for _ in range(n): P = [q for a, b in zip(P, P[1:]+P[:1]) for q in ((a[0]*.75+b[0]*.25, a[1]*.75+b[1]*.25), (a[0]*.25+b[0]*.75, a[1]*.25+b[1]*.75))]
        return P
    def figure(h, pose, top, bottom, hair, skirt, kid=False):
        q = Model(); k = 1.28 if kid else 1; hr = .062*k; neck = 1-2*hr-.015; sh = neck-.022; hip = .47 if kid else .5; s0 = pose in ("sit", "wheelchair"); dz = -.24 if s0 else 0
        def flat(P, y, mat, name, n=2, t=5): q.prism([(x*h, (z+dz)*h) for x, z in (soft(P, n) if n else P)], y, y+t, mat, name, "xz")
        def limb(P, w, y, mat, name):
            L_, R = [], []
            for i, (x, z) in enumerate(P):
                a, b = P[max(0, i-1)], P[min(len(P)-1, i+1)]; l = math.dist(a, b); nx, nz = (b[1]-a[1])/l, -(b[0]-a[0])/l; L_.append((x+nx*w[i], z+nz*w[i])); R.append((x-nx*w[i], z-nz*w[i]))
            flat(L_+R[::-1], y, mat, name)
        walk = pose == "walk"; feet = ((-.14, .05), (.13, -.02)) if walk else ((-.05, 0), (.055, 0)); shoe = "#23211f"
        if s0: feet = None
        if feet:
            for i, (f, _) in enumerate(feet):
                s = (-1, 1)[i]; limb([(s*.042, hip+.02), ((s*.042+f)/2+(.03 if walk else 0), .27), (f, .035)], (.054, .036, .023), 6*i, p.skin if skirt else bottom, "legs/leg"); t = 1 if walk or s > 0 else -1; flat([(f-t*.03, 0), (f+t*.075, 0), (f+t*.07, .02), (f+t*.02, .045), (f-t*.028, .045)][::t], 6*i-1, shoe, "legs/shoe", 0, 7)
            if skirt: flat([(-.085, hip+.09), (.085, hip+.09), (.135, .26), (-.135, .26)], -7, bottom, "legs/skirt", 1)
        else:
            for i in (0, 1): limb([(-.02, hip), (.2, hip+.005-.015*i), (.215+.03*i, hip-.12), (.2+.05*i, hip-.225)], (.052, .044, .034, .024), 6*i, bottom, "legs/leg"); flat([(.17+.05*i, .24), (.28+.05*i, .24), (.275+.05*i, .26), (.225+.05*i, .287), (.175+.05*i, .285)], 6*i-1, shoe, "legs/shoe", 0, 7)
        w = .112*(1.06 if kid else 1); flat([(-.03, sh+.02), (.03, sh+.02), (w*.85, sh-.002), (w, sh-.045), (.082, .66), (.09, hip-.01), (-.09, hip-.01), (-.082, .66), (-w, sh-.045), (-w*.85, sh-.002)], -14, top, "body/top")
        flat([(-.022, sh-.005), (.022, sh-.005), (.022, neck+.04), (-.022, neck+.04)], -20, p.skin, "body/neck", 0); H = [(a, z) for a, z in circle(hr, 20, 0, 1-hr)]; flat(H, -26, p.skin, "head/face", 0)
        c = 1-hr
        if hair == "long": flat([(hr*1.08*math.cos(e), c+hr*1.08*math.sin(e)) for e in (math.pi*j/12 for j in range(13))]+[(-hr*1.2, c-hr*1.5), (-hr*.55, c-hr*1.6), (-hr*.75, c+hr*.1), (0, c+hr*.55), (hr*.75, c+hr*.1), (hr*.55, c-hr*1.6), (hr*1.2, c-hr*1.5)], -32, p.hair_colour, "head/hair", 0)
        else:
            flat([(hr*1.06*math.cos(e), c+hr*1.06*math.sin(e)) for e in (math.pi*j/12 for j in range(13))]+[(-hr*.95, c-hr*.25), (-hr*.7, c+hr*.3), (hr*.7, c+hr*.35), (hr*.95, c-hr*.25)], -32, "#8a2f2a" if hair == "cap" else p.hair_colour, "head/hair", 0)
            if hair == "bun": flat([(a, z) for a, z in circle(hr*.42, 12, hr*.2, 1+hr*.22)], -25, p.hair_colour, "head/bun", 0)
            if hair == "cap": flat([(hr*.5, c+hr*.32), (hr*1.75, c+hr*.22), (hr*1.7, c+hr*.38), (hr*.5, c+hr*.55)], -38, "#8a2f2a", "head/peak", 0)
        a, b = (-.1, sh-.035), (.1, sh-.035); D = {"walk": ((a, (-.15, .63), (-.09, .5)), (b, (.135, .63), (.19, .53))), "photo": ((a, (-.15, .7), (-.05, .86)), (b, (.15, .7), (.05, .86))), "point": ((a, (-.13, .63), (-.12, .48)), (b, (.21, .8), (.33, .86))), "read": ((a, (-.14, .64), (-.045, .67)), (b, (.14, .64), (.045, .67))), "bag": ((a, (-.13, .63), (-.115, .48)), (b, (.15, .68), (.08, .78))), "talk": ((a, (-.15, .65), (-.2, .74)), (b, (.14, .64), (.07, .59))), "sit": ((a, (-.09, .62), (.07, .54)), (b, (.13, .63), (.16, .545))), "wheelchair": ((a, (-.09, .62), (.05, .55)), (b, (.13, .63), (.15, .55))), "elder": ((a, (-.13, .63), (-.12, .49)), (b, (.15, .64), (.18, .52)))}
        if pose == "hold": D["hold"] = ((a, (-.13, .63), (-.12, .49)), (b, (.15, .62), (.2, .47)))
        if pose == "up": D["up"] = ((a, (-.17, .8), (-.2, .92)), (b, (.13, .63), (.12, .48)))
        for i, A in enumerate(D.get(pose, ((a, (-.13, .63), (-.12, .48)), (b, (.13, .63), (.12, .48))))):
            limb(A, (.03, .024, .018), -44-6*i, top, "arms/sleeve"); flat([(x, z) for x, z in circle(.021*k, 10, A[2][0], A[2][1])], -50-12*i if pose != "read" else -56, p.skin, "arms/hand", 0)
        if pose == "photo": flat([(-.045, .85), (.045, .85), (.045, .9), (-.045, .9)], -70, "dark", "camera", 0, 8)
        if pose == "read": flat([(-.07, .65), (0, .635), (.07, .65), (.07, .73), (0, .715), (-.07, .73)], -64, "paper", "leaflet", 0)
        if pose == "bag": flat([(.07, .42), (.2, .42), (.19, .55), (.08, .55)], -44, "leather", "bag/body", 1); limb([(.13, .54), (.1, .7), (.06, sh)], (.008, .008, .008), -38, "leather", "bag/strap")
        if pose == "elder": limb([(.18, .5), (.19, .25), (.19, .003)], (.008, .008, .008), -40, "wood_dark", "cane")
        if s0: flat([(-.1, .24), (.12, .24), (.12, hip-.05), (-.1, hip-.05)], 14, "grey", "seat", 0, 8)
        if pose == "wheelchair":
            q.prism([(x*h, z*h) for x, z in circle(.17, 32, -.02, .17)], -74, -66, "metal_black", "chair/wheel", "xz", [[(x*h, z*h) for x, z in circle(.152, 32, -.02, .17)]]); [q.prism([(x*h, z*h) for x, z in ((-.02-.156*math.sin(e)-.004*math.cos(e), .17-.156*math.cos(e)+.004*math.sin(e)), (-.02-.156*math.sin(e)+.004*math.cos(e), .17-.156*math.cos(e)-.004*math.sin(e)), (-.02+.156*math.sin(e)+.004*math.cos(e), .17+.156*math.cos(e)-.004*math.sin(e)), (-.02+.156*math.sin(e)-.004*math.cos(e), .17+.156*math.cos(e)+.004*math.sin(e)))], -72+j, -71+j, "metal", "chair/spoke", "xz") for j, e in enumerate((0, math.pi/4, math.pi/2, 3*math.pi/4))]; q.prism([(x*h, z*h) for x, z in circle(.045, 18, .21, .045)], 22, 30, "metal_black", "chair/castor", "xz"); limb([(-.13, .8), (-.11, .6), (-.1, .45)], (.012, .012, .012), 22, "metal_black", "chair/back")
        return q
    h = p.height
    if p.pose == "parent": m.place(figure(h, "hold", p.top, p.bottom, p.hair, p.skirt), -h*.16, 0, 0, 0, "adult"); m.place(figure(h*.62, "up", "#e07a3c", "#35506b", "short", False, True), h*.17, 90, 0, 0, "child")
    elif p.pose == "couple": m.place(figure(h, "talk", p.top, p.bottom, "short", False), -h*.2, 0, 0, 0, "left"); q = figure(h*.95, "bag", "#c9543c", "#4a3a44", "long", True); m.place(q, h*.2, 90, 0, 0, "right")
    else: m.place(figure(h, "stand" if p.pose == "child" else p.pose, p.top, p.bottom, p.hair, p.skirt, p.pose == "child" or h < 1300))
    settle(m)
