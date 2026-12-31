import math
from exkit import *

META = dict(
    zh="自动扶梯", en="escalator", category="structure", mount="floor",
    tags=["自动扶梯", "扶梯", "商场", "电梯", "交通", "escalator"],
    locked="Fixed 30 degree incline.",
    params=dict(
        rise=L(3500, 1000, 7000, "提升高度", "rise"),
        width=L(1000, 600, 1200, "梯级宽", "step width"),
        glass=B(True, "玻璃护板", "glass balustrade"),
        material=M("metal"),
    ),
    presets={"single": {}, "narrow": dict(width=600), "low": dict(rise=1500), "solid": dict(glass=False)},
)

def build(m, p):
    H, w = p.rise, p.width; g = H/math.tan(math.radians(30)); f = 1200; L_ = g+2*f; x0 = -L_/2; T = w/2+90; path = [(x0, 0), (x0+f, 0), (x0+f+g, H), (x0+L_, H)]; under = [(x0+L_, H-500 if H > 700 else H*.4), (x0+f+g+150, H-600 if H > 800 else H*.35), (x0+f+700, 0), (x0, 0)]
    m.prism([(x0+f+30, 0), (x0+f+g, H-20), (x0+L_, H-20), (x0+L_, H-600), (x0+f+g+120, H-700), (x0+f+1240, 0)], -T, T, p.material, "truss", "xz"); m.box(x0+f/2, 0, 0, f-20, 2*T, 20, "metal", "landings/lower"); m.box(x0+L_-f/2, 0, H-20, f, 2*T, 20, "dark", "landings/upper"); n = max(3, round(H/200)); [m.box(x0+f+g*(i+.5)/n, 0, H*(i+.5)/n-60, g/n, w, H/n*.5+60, "dark", "steps/step") for i in range(n)]
    for y in (-T+45, T-45):
        B_ = [(x0+150, 20), (x0+f, 20), (x0+f+g, H+20), (x0+L_-150, H+20)]; m.prism(B_+[(x0+L_-60, H+500), (x0+L_-150, H+900), (x0+f+g, H+900), (x0+f, 900), (x0+150, 900), (x0+60, 500)], y-(8 if p.glass else 25), y+(8 if p.glass else 25), "glass" if p.glass else p.material, "balustrade/panel", "xz"); m.tube([(x0+170, y, 60), (x0+30, y, 250), (x0+10, y, 500), (x0+50, y, 800), (x0+170, y, 920), (x0+f, y, 920), (x0+f+g, y, H+920), (x0+L_-170, y, H+920), (x0+L_-50, y, H+800), (x0+L_-10, y, H+500), (x0+L_-30, y, H+250), (x0+L_-170, y, H+60)], 32, "dark", "balustrade/handrail", 10)
