import math
from exkit import *
from exkit.forms import curve
META = dict(zh="锣", en="gong", category="instrument", mount="floor", tags=["锣", "铜锣", "乐器", "gong"], locked="Dished bronze face with a raised boss, hung on two cords; beater on the post.", params=dict(diameter=L(600, 200, 1500, "直径", "diameter"), clearance=L(450, 100, 1200, "离地", "clearance"), frame=L(60, 30, 120, "架料", "frame size"), material=M("wood_dark"), metal=M("brass", "锣面", "gong")), presets={"standard": {}, "large": dict(diameter=1100, clearance=350)})
def build(m, p):
    cos, sin, pi = math.cos, math.sin, math.pi; r, f = p.diameter/2, p.frame; W = r+140; H = p.clearance+p.diameter+180; zc = p.clearance+r; g = Model(); t = max(2.5, r*.009); d = r*.15
    O = curve([(r*.1, d*1.32), (r*.17, d*1.18), (r*.225, d*.82), (r*.27, d*.74), (r*.6, d*.80), (r*.86, d*.72), (r*.965, d*.5), (r, d*.12), (r*.985, -d*.25)], 3)
    g.lathe([(a-t*.6, b-t) for a, b in O]+O[::-1], mat=p.metal, name="gong", n=48); m.place(g, 0, d*.4, zc, 0, None, 90)
    w, h = f*1.1, f*1.25
    for s in (-1, 1):
        x = s*W; m.prism([(-250, 0), (-150, 0), (-120, f*.28), (120, f*.28), (150, 0), (250, 0), (250, f*.45), (215, f*.75), (f*.9, f*1.05), (f*.62, f*1.9), (-f*.62, f*1.9), (-f*.9, f*1.05), (-215, f*.75), (-250, f*.45)], x-f*.55, x+f*.55, p.material, "frame/foot", "yz"); m.parts[-1].grain = (0, 1, 0)
        m.box(x, 0, f*1.9, f, f, H-f*1.9, p.material, "frame/post"); m.prism([(0, 0), (f*1.7, 0), (f*1.25, -f*.35), (f*.6, -f*.75), (f*.32, -f*1.7), (0, -f*1.7)] if s < 0 else [(0, 0), (0, -f*1.7), (-f*.32, -f*1.7), (-f*.6, -f*.75), (-f*1.25, -f*.35), (-f*1.7, 0)], -f*.22, f*.22, p.material, "frame/bracket", "xz"); q = m.parts[-1]; q.verts = [(a-s*(W-f/2) if s > 0 else a-W+f/2, b, c+H) for a, b, c in q.verts] if s < 0 else [(a+W-f/2, b, c+H) for a, b, c in q.verts]
        a = math.radians(90-s*30); hx, hz = (r*.93)*cos(a), zc+(r*.93)*sin(a); m.tube([(hx, d*.2, hz), (hx, 0, hz+(H-hz)*.5), (hx, 0, H)], 5, "rope", "cords/cord", 8); m.tube([(hx, (f*.5+5)*cos(b)*1.12, H+h/2+(h*.5+6)*sin(b)*1.02) for b in (2*pi*j/12+pi/12 for j in range(12))], 5, "rope", "cords/loop", 8, closed=True)
    e = W+f*2.6; m.prism([(-e, h*.75), (-e+f*.5, h*.15), (-W-f*.7, 0), (W+f*.7, 0), (e-f*.5, h*.15), (e, h*.75), (e-f*.15, h*1.45), (e-f*.8, h*1.12), (W+f*.6, h), (-W-f*.6, h), (-e+f*.8, h*1.12), (-e+f*.15, h*1.45)], -w/2, w/2, p.material, "frame/beam", "xz"); q = m.parts[-1]; q.verts = [(a, b, c+H) for a, b, c in q.verts]; q.grain = (1, 0, 0)
    m.box(0, 0, max(120, f*2.2), 2*W-f, f*.62, f*.8, p.material, "frame/rail"); [m.box(s*(W+f*.5+13), 0, max(120, f*2.2)+f*.12, 26, f*.4, f*.56, p.material, "frame/tenon") for s in (-1, 1)]
    x = W+f*.5+34; L = min(420, H*.4); z = H-120; m.rod((x-20, 0, z), (x+14, 0, z+4), 7, p.material, "beater/pin", 10); m.tube([(x+4, 0, z+9), (x+4, 0, z-60)], 2.5, "rope", "beater/loop", 6); m.rod((x+4, 0, z-58), (x+4, 0, z-58-L), 9, "wood_light", "beater/handle", 12, r2=12); R = 32; m.lathe([(R*.55, z-58-L-R*1.1), (R*.92, z-58-L-R*.75), (R, z-58-L), (R*.92, z-58-L+R*.75), (R*.55, z-58-L+R*1.1)], x+4, 0, "rope", "beater/head", 18)
