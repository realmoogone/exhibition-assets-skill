"""Blueprint drawings: drawings/<id>.svg (plan, front, side, sizes) and drawings/thumbs/<id>.svg.

Every line comes from the component's own geometry. Needs fontTools and an outline font:
python tools/sheets.py FONT.otf [id ...]
"""
import math, sys, time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
R = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(R))
from exkit import core
from exkit.drawing import view_lines
BLUE, WHITE, YELLOW = "#0057FF", "#FFFFFF", "#FFE100"
_f = {}

def text(s, x, y, size, col=WHITE, anchor="start", turn=0):
    """Text as outlines, so it looks the same on every computer."""
    if not _f:
        from fontTools.ttLib import TTFont
        t = TTFont(FONT); _f.update(cmap=t.getBestCmap(), gs=t.getGlyphSet(), upm=t["head"].unitsPerEm)
    from fontTools.pens.svgPathPen import SVGPathPen
    from fontTools.pens.transformPen import TransformPen
    k = size/_f["upm"]; pen = SVGPathPen(_f["gs"], ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip(".")); w = 0
    for c in s:
        g = _f["gs"][_f["cmap"].get(ord(c), ".notdef")]; g.draw(TransformPen(pen, (k, 0, 0, -k, w, 0))); w += g.width*k
    o = {"start": 0, "middle": -w/2, "end": -w}[anchor]
    return f'<path fill="{col}" transform="translate({x:.1f} {y:.1f}){f" rotate({turn})" if turn else ""} translate({o:.1f} 0)" d="{pen.getCommands()}"/>'

def bounds(L):
    X = []; Y = []
    for e in L:
        if e[1] == "L": X += [e[2], e[4]]; Y += [e[3], e[5]]
        else: X += [e[2]-e[4], e[2]+e[4]]; Y += [e[3]-e[4], e[3]+e[4]]
    return min(X), min(Y), max(X), max(Y)

def lines(L, box, w, scale=None):
    """Fit linework in box (x, y, w, h); returns the svg, the scale and the drawn rectangle."""
    a, b, c, d = bounds(L); k = scale or min(box[2]/max(c-a, 1), box[3]/max(d-b, 1)); ox = box[0]+(box[2]-(c-a)*k)/2; oy = box[1]+(box[3]+(d-b)*k)/2
    X = lambda x: ox+(x-a)*k; Y = lambda y: oy-(y-b)*k; p = []
    for e in L:
        if e[1] == "L": p.append(f"M{X(e[2]):.1f} {Y(e[3]):.1f}L{X(e[4]):.1f} {Y(e[5]):.1f}")
        else:
            r = e[4]*k; s, t = e[5], e[6]
            if t-s == 360: x = X(e[2]); y = Y(e[3]); p.append(f"M{x-r:.1f} {y:.1f}a{r:.1f} {r:.1f} 0 1 0 {2*r:.1f} 0a{r:.1f} {r:.1f} 0 1 0 {-2*r:.1f} 0"); continue
            q = lambda u: (X(e[2])+r*math.cos(math.radians(u)), Y(e[3])-r*math.sin(math.radians(u))); (x0, y0), (x1, y1) = q(s), q(t); p.append(f"M{x0:.1f} {y0:.1f}A{r:.1f} {r:.1f} 0 {int((t-s) % 360 > 180)} 0 {x1:.1f} {y1:.1f}")
    return f'<path fill="none" stroke="{WHITE}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" d="{"".join(p)}"/>', k, (ox, oy-(d-b)*k, (c-a)*k, (d-b)*k)

def dim(x0, y0, x1, y1, s, col=WHITE):
    """Dimension line with end ticks, horizontal or vertical."""
    v = abs(x1-x0) < .1; t = 6; o = f'<path fill="none" stroke="{col}" stroke-width="1.5" d="M{x0:.1f} {y0:.1f}L{x1:.1f} {y1:.1f}'
    for x, y in ((x0, y0), (x1, y1)): o += f"M{x-t:.1f} {y+t:.1f}L{x+t:.1f} {y-t:.1f}"
    return o+'"/>'+(text(s, x0-10, (y0+y1)/2, 17, col, "middle", -90) if v else text(s, (x0+x1)/2, y0+24, 17, col, "middle"))

def rule(x0, y0, x1, y1, w=1.5): return f'<path stroke="{WHITE}" stroke-width="{w}" d="M{x0} {y0}L{x1} {y1}"/>'
def svg(w, h, body, title): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{title}"><title>{title}</title><rect width="{w}" height="{h}" fill="{BLUE}"/>{"".join(body)}</svg>\n'

def run(a):
    global FONT
    cid, FONT = a; t = time.time(); m = core.make(cid); A = core.load(cid).META; lo, hi = m.bbox(); S = [hi[i]-lo[i] for i in range(3)]
    axo = view_lines(m, "AXO_UP" if A["mount"] == "ceiling" else "AXO"); ti = f"{A['en']} / {A['zh']}"
    n = [f"{round(c)}" for c in S]; b = [lines(axo, (56, 48, 368, 330), 1.4)[0], rule(32, 416, 448, 416), text(cid, 32, 448, 21), text(" × ".join(n), 448, 448, 17, YELLOW, "end")]
    (R/"drawings/thumbs").mkdir(parents=True, exist_ok=True); (R/f"drawings/thumbs/{cid}.svg").write_text(svg(480, 480, b, ti), encoding="utf-8", newline="\n")
    P, F, D = (view_lines(m, v) for v in ("PLAN", "FRONT", "SIDE")); W, H = 1600, 1000; b = []
    b += [text(A["en"], 64, 108, 46), text(A["zh"], 64, 154, 27), text(cid, W-64, 108, 27, WHITE, "end"), rule(64, 184, W-64, 184, 3), lines(axo, (84, 240, 600, 600), 1.8)[0], rule(740, 184, 740, 900)]
    k = min(400/S[0], 330/S[0] if S[1] > S[0]*4 else 9e9, 225/S[2], 215/S[1], 300/S[1]); cx, cy, sx = 1000, 490, 1400      # one scale for all three views
    f, _, r = lines(F, (cx-S[0]*k/2, cy-S[2]*k, S[0]*k, S[2]*k), 1.6, k); b += [f, dim(r[0], cy+22, r[0]+r[2], cy+22, n[0], YELLOW), dim(r[0]-24, cy, r[0]-24, cy-r[3], n[2])]
    f, _, r = lines(D, (sx-S[1]*k/2, cy-S[2]*k, S[1]*k, S[2]*k), 1.6, k); b += [f, dim(r[0], cy+22, r[0]+r[2], cy+22, n[1])]
    f, _, r = lines(P, (cx-S[0]*k/2, 650, S[0]*k, S[1]*k), 1.6, k); b += [f]
    q = [(s, v) for s, v in A["params"].items() if v["type"] != "material"][:9]; x = 1270; b += [text("PARAMETERS", x, 612, 15)]
    for i, (s, v) in enumerate(q):
        y = 640+i*27; g = f"{v['min']}–{v['max']}" if "min" in v else " / ".join(v["options"]) if "options" in v else "on / off"; g = g if len(g) < 24 else g[:22]+"…"; b += [text(s, x, y, 15), text(g, W-64, y, 15, WHITE, "end")]
    b += [rule(64, 900, W-64, 900, 3), text("mm", 64, 940, 17), text("exhibition-design-assets", W-64, 940, 17, WHITE, "end")]
    for lab, xx, yy in (("FRONT", 780, 226), ("SIDE", 1270, 226), ("PLAN", 780, 612)): b.append(text(lab, xx, yy, 15))
    (R/f"drawings/{cid}.svg").write_text(svg(W, H, b, ti), encoding="utf-8", newline="\n"); return cid, time.time()-t, len(axo)

def hero(font):
    global FONT
    FONT = font; m = core.make("set-exhibit", length=6000, frames=3); n = len(core.load_all()); b = [text("Exhibition", 64, 170, 84), text("Design Assets", 64, 262, 84), text("展陈设计 Assets 库", 64, 334, 44), rule(64, 560, 1536, 560, 3), text("SKP  DWG  DXF  GLB  IES", 64, 604, 21), text(f"{n} components", 1536, 604, 21, YELLOW, "end"), lines(view_lines(m, "AXO"), (760, 40, 776, 490), 1.5)[0]]
    (R/"drawings/hero.svg").write_text(svg(1600, 640, b, "Exhibition Design Assets"), encoding="utf-8", newline="\n")

if __name__ == "__main__":
    hero(sys.argv[1]); ids = sys.argv[2:] or [m.META["id"] for m in core.load_all()]; t = time.time()
    with ProcessPoolExecutor(10) as ex:
        for c, s, n in ex.map(run, [(i, sys.argv[1]) for i in ids]):
            if s > 15: print(c, f"{s:.0f}s", n)
    print(len(ids), "sheets", f"{time.time()-t:.0f}s", sum(f.stat().st_size for f in (R/"drawings").rglob("*.svg"))//1024, "KB")
