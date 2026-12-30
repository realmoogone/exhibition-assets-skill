from exkit import *
META = dict(zh="门", en="door", category="opening", mount="floor", tags=["门", "单开门", "双开门", "平开门", "玻璃门", "木门", "door"], locked="Leaf thickness 45 mm; swing is drawn on plan only when open.", params=dict(leaves=N(1, 1, 2, "门扇数", "leaves"), width=L(900, 600, 3000, "洞口宽", "opening width"), height=L(2100, 1800, 4000, "洞口高", "opening height"), wall=L(200, 80, 600, "墙厚", "wall thickness"), style=E("flush", ["flush", "panel", "glass", "half-glass", "plank"], "门扇样式", "leaf style"), open=N(0, 0, 110, "开启角（度）", "open angle in degrees"), transom=L(0, 0, 1200, "亮子高，0 为无", "transom height, 0 for none"), casing=L(60, 20, 200, "门套线宽", "casing width"), material=M("wood")), presets={"single": {}, "double": dict(leaves=2, width=1600), "glass-double": dict(leaves=2, width=1800, style="glass", material="metal_black", height=2400), "panel-open": dict(style="panel", open=60), "barn": dict(style="plank", material="wood_dark"), "tall": dict(height=2400, transom=500)})
def build(m, p):
    w, h, c, t = p.width, p.height, p.casing, p.wall; H = h+p.transom+(40 if p.transom else 0)
    if w/p.leaves > 1500: raise ValueError("a single leaf is limited to 1500 mm; use two leaves")
    if w/p.leaves < 300: raise ValueError("leaves would be under 300 mm wide")
    m.prism([(-w/2-c, 0), (-w/2, 0), (-w/2, H), (w/2, H), (w/2, 0), (w/2+c, 0), (w/2+c, H+c), (-w/2-c, H+c)], -t/2-10, t/2+10, p.material, "casing", "xz")
    if p.transom: m.box(0, 0, h, w, 60, 40, p.material, "transom/bar"); m.box(0, 0, h+40, w, 10, p.transom, "glass", "transom/glass")
    lw = w/p.leaves-(4 if p.leaves == 1 else 3); lh = h-10
    for k in range(p.leaves):
        s = 1 if k == 0 else -1; L = Model(); a, b = (0, lw) if s > 0 else (-lw, 0); R = lambda x0, x1, z0, z1: [(x0, z0), (x1, z0), (x1, z1), (x0, z1)]; st = min(110, lw*.2)
        if p.style == "flush": L.prism(R(a, b, 0, lh), -22, 22, p.material, "leaf", "xz")
        elif p.style in ("glass", "half-glass"):
            q = 45 if p.style == "glass" else st; z0 = 90 if p.style == "glass" else lh*.45; g = R(a+q, b-q, z0, lh-q); L.prism(R(a, b, 0, lh), -22, 22, p.material, "leaf", "xz", [g]); L.prism(g, -5, 5, "glass", "glass", "xz")
        elif p.style == "panel":
            Z = [st, lh*.42, lh*.42+st*.8, lh-st]; hs = [R(a+st, b-st, Z[0], Z[1]), R(a+st, b-st, Z[2], Z[3])]; L.prism(R(a, b, 0, lh), -22, 22, p.material, "leaf", "xz", hs); [L.prism(q, -12, 12, p.material, "panel", "xz") for q in hs]
        else:
            n = max(2, round(lw/140))
            for i in range(n): L.prism(R(a+(b-a)*i/n+1, a+(b-a)*(i+1)/n-1, 0, lh), -18, 18, p.material, "plank", "xz")
            for z in (lh*.15, lh*.8): L.prism(R(a+20, b-20, z, z+120), -38, -18, p.material, "ledge", "xz")
        x = (b-70) if s > 0 else (a+70)
        for y in (-1, 1): L.rod((x, y*18, 1000), (x, y*65, 1000), 9, "metal", "handle"); L.box(x-s*45, y*65, 991, 120, 14, 18, "metal", "lever")
        m.place(L, -s*w/2+s*2, 0, 8, -s*p.open, f"leaf-{k+1}")
    m.box(0, 0, 0, w, 60, 5, "metal", "threshold"); m.info["clear_width"] = round(w-2*45 if p.leaves == 2 else w-45)
