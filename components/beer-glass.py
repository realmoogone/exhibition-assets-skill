from exkit import *

META = dict(
    zh="啤酒杯", en="beer glass", category="props", mount="surface",
    tags=["啤酒", "扎啤", "酒杯", "杯子", "beer", "mug", "glass"],
    locked="Foam and level follow the glass.",
    params=dict(
        height=L(160, 50, 1500, "高", "height"),
        diameter=L(90, 30, 900, "口径", "rim diameter"),
        type=E("mug", ["mug", "pint", "wine", "cup"], "杯型", "type"),
        foam=N(18, 0, 40, "泡沫百分比", "foam percent"),
        drink=M("#d99a2b", "饮料", "drink"),
    ),
    presets={"mug": {}, "pint": dict(type="pint"), "wine": dict(type="wine", height=210, diameter=80, foam=0, drink="#7a1f2b"), "cup": dict(type="cup", height=95, diameter=85, foam=0, drink="#5a3a22")},
)

def build(m, p):
    h, r = p.height, p.diameter/2; t = r*.06; S = {"mug": [(1, 0), (1, 1)], "pint": [(.7, 0), (.82, .5), (1, .72), (1, 1)], "cup": [(.75, 0), (1, 1)], "wine": [(.12, .42), (.75, .52), (1, .68), (.85, 1)]}[p.type]; mat = "white" if p.type == "cup" else "glass"
    O = [(a*r, b*h) for a, b in S]; b0 = t*1.5; m.lathe(O+[(a-t if a-t > 1 else 1, b) for a, b in O[:0:-1]]+[(max(1, O[0][0]-t), O[0][1]+b0)], mat=mat, name="glass", n=36)
    if p.type == "wine": m.lathe([(r*.85, 0), (r*.85, h*.008), (r*.1, h*.03), (r*.07, h*.3), (r*.12, h*.42)], mat="glass", name="stem", n=32)
    def at(z):
        for (a, b), (c, d) in zip(O, O[1:]):
            if z <= d: return max(1, a+(c-a)*(z-b)/(d-b)-t-.3)
        return O[-1][0]-t-.3
    z0 = O[0][1]+b0+.3; z1 = z0+(h-z0)*(.55 if p.type == "wine" else .92); zf = z1-(z1-z0)*p.foam/100; K = sorted({z0, zf, *[b for _, b in O if z0 < b < zf]}); m.lathe([(at(z), z) for z in K], mat=p.drink, name="drink", n=36)
    if p.foam: m.lathe([(at(zf), zf+.2), (at(z1), z1), (at(z1)*.7, z1+h*.04), (1, z1+h*.05)], mat="paper", name="foam", n=36)
    if p.type in ("mug", "cup"): k = .5; m.tube([(r*(.93 if p.type == "cup" else .99), 0, h*.8), (r*1.4, 0, h*.8), (r*1.6, 0, h*.62), (r*1.55, 0, h*.38), (r*1.3, 0, h*.24), (r*(.8 if p.type == "cup" else .99), 0, h*.24)], min(r*.1, h*.1), mat, "handle", 12)
