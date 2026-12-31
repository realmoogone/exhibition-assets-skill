from exkit import *
from exkit.forms import curve
META = dict(zh="陶罐", en="ceramic jar", category="props", mount="surface", tags=["陶罐", "瓦罐", "花瓶", "水缸", "瓷器", "陶瓷", "jar", "vase", "pottery"], locked="Turned profiles; not copies of any artefact.", params=dict(form=E("jar", ["jar", "vase", "bottle", "bowl", "vat"], "器形：罐、瓶、长颈瓶、碗、缸", "form"), height=L(350, 40, 1500, "高", "height"), diameter=L(300, 40, 1500, "最大直径", "maximum diameter"), wall=L(6, 2, 40, "壁厚", "wall thickness"), material=M("ceramic")), presets={"jar": {}, "vase": dict(form="vase", height=450, diameter=220), "bottle": dict(form="bottle", height=400, diameter=200, material="white"), "bowl": dict(form="bowl", height=80, diameter=180, material="white", wall=4), "vat": dict(form="vat", height=700, diameter=800, wall=20)})
def build(m, p):
    r, h, t = p.diameter/2, p.height, p.wall
    F = {"jar": [(.5, 0), (.72, .12), (.95, .4), (1, .58), (.9, .76), (.62, .9), (.55, .94), (.62, 1)], "vase": [(.55, 0), (.6, .1), (.85, .4), (1, .65), (.85, .82), (.45, .92), (.6, 1)], "bottle": [(.6, 0), (.9, .12), (1, .3), (.8, .48), (.32, .62), (.2, .75), (.2, .95), (.3, 1)], "bowl": [(.35, 0), (.38, .1), (.6, .2), (.85, .55), (1, 1)], "vat": [(.6, 0), (.75, .2), (.92, .6), (.97, .9), (1, 1)]}[p.form]
    if t > r*.12 or t > h*.12: raise ValueError("wall is too thick for this size")
    O = [(a*r, b*h) for a, b in F]; O = [(O[0][0]*.97, 0), (O[0][0], h*.008)]+curve([(O[0][0], h*.03)]+O[1:], 3); I = [(a-t, max(b, t)) for a, b in O[1:]]; m.lathe(O+I[::-1], mat=p.material, name="vessel", n=36)
