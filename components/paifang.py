from exkit import *
META = dict(zh="牌坊", en="paifang gateway", category="heritage", mount="floor", tags=["牌坊", "牌楼", "门楼", "古建", "中式大门", "斗拱", "paifang", "chinese gate"], locked="Bracket sets are simplified to stepped blocks. A stage-set form, not a survey of any real gate.", params=dict(bays=E("3", ["1", "3", "5"], "间数", "bays"), centre_bay=L(3600, 1800, 8000, "明间宽", "centre bay width"), side_ratio=N(65, 40, 100, "次间占明间百分比", "side bay as percent of centre"), column_height=L(4200, 2400, 9000, "明间柱高", "centre column height"), column=L(360, 160, 800, "柱径", "column size"), roofs=B(True, "楼顶", "roofs"), eaves=E("straight", ["straight", "upturned"], "屋檐：平直、起翘", "eaves"), soaring=B(False, "柱出头（冲天式）", "columns rise above the roofs"), plaque=B(True, "匾额", "name board"), brackets=B(True, "斗拱", "bracket sets"), material=M("red", "柱枋", "frame"), base_material=M("stone", "柱础", "bases")), presets={"three-bay": {}, "one-bay": dict(bays="1", centre_bay=3000), "five-bay": dict(bays="5", centre_bay=4200), "stone": dict(roofs=False, material="stone", brackets=False), "upturned": dict(eaves="upturned"), "soaring": dict(soaring=True, material="wood_dark"), "soaring-stone": dict(soaring=True, material="stone", brackets=False, centre_bay=4200), "one-bay-upturned": dict(bays="1", eaves="upturned", centre_bay=3200)})
def build(m, p):
    n = int(p.bays); k = p.side_ratio/100; w = [p.centre_bay*(k**abs(i-n//2)) for i in range(n)]; x = -sum(w)/2; X = [x]
    for v in w: x += v; X.append(x)
    q = p.column; hs = [p.column_height*(.86**max(0, abs(i-n/2)-.5)) for i in range(n+1)]
    if min(w) < q*2.5: raise ValueError("side bays are too narrow for the column size")
    for i, x in enumerate(X):
        with m.group("columns"):
            m.box(x, 0, 0, q*1.5, q*2.6, q*.5, p.base_material, "base"); m.box(x, 0, q*.5, q, q, hs[i]-q*.5+(q*5.2 if p.soaring else 0 if p.roofs else q*1.6), p.material, "column")
            if p.soaring: zt = hs[i]+q*5.2; m.box(x, 0, zt, q*1.35, q*1.35, q*.3, p.base_material, "column-cap"); m.box(x, 0, zt-q*1.3, q*2.6, q*.35, q*.5, p.base_material, "cloud-board")
            for s in (-1, 1): m.prism([(s*q*.5, q*.5), (s*q*1.25, q*.5), (s*q*1.1, q*1.6), (s*q*.8, q*2.2), (s*q*.5, q*2.9)], x-q*.2, x+q*.2, p.base_material, "drum-stone", "yz")
    for i in range(n):
        c = (X[i]+X[i+1])/2; u = w[i]-q; h = min(hs[i], hs[i+1]); b = q*.8; g = q*1.5; mid = i == n//2
        with m.group(f"bay-{i+1}"):
            m.box(c, 0, h-b, u, q*.7, b, p.material, "upper-beam"); m.box(c, 0, h-2*b-g, u, q*.6, b, p.material, "lower-beam"); m.box(c, 0, h-b-g, u, q*.25, g, "white" if p.material != "stone" else "stone", "board")
            for s in (-1, 1): m.prism([(c+s*u/2, h-2*b-g), (c+s*(u/2-q*1.4), h-2*b-g), (c+s*(u/2-q*.9), h-2*b-g-q*.4), (c+s*u/2, h-2*b-g-q*1.1)], -q*.12, q*.12, p.material, "corner-brace", "xz")
            if mid and p.plaque: m.box(c, -q*.3, h-b-g-q*.1, min(u*.5, g*2.6), q*.35, g+q*.2, "brass", "plaque-frame"); m.box(c, -q*.5, h-b-g+q*.02, min(u*.5, g*2.6)-q*.24, q*.08, g-q*.04, "dark", "plaque")
            z = h
            if p.brackets:
                bh = q*.28
                for x in spread(max(2, round((w[i])/(q*2.2))), c-u/2+q*.3, c+u/2-q*.3):
                    for r in range(3): m.box(x, 0, h+r*bh, q*(.35+.25*r), q*(.7+.6*r), bh, "wood" if p.material != "stone" else "stone", "bracket")
                z = h+3*bh
            if p.roofs:
                if z == h: z = h
                m.box(c, 0, z, w[i]+(q*.6 if mid else 0), q*2.1, q*.2, p.material, "eave-board"); l = w[i]-q if p.soaring else w[i]+(q*2.4 if mid else q*.2); hip = p.eaves == "upturned" and q*4.4 >= 1200 and l >= q*4.4; m.place(m.sub("hip-roof", length=min(20000, l), depth=q*4.4, rise=q*1.9, lift=q*.8, tile=max(140, min(400, q*.6))) if hip else m.sub("tile-roof", length=max(400, min(12000, l)), span=q*4.4 if q*4.4 > 400 else 400, pitch=32, tile=max(130, min(400, q*.6))), c, 0, z+q*.2, 0, "roof")
    m.info["clear_centre"] = round(w[n//2]-q)
