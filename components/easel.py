import math
from exkit import *
META = dict(zh="画架", en="easel", category="display", mount="floor", tags=["画架", "画室", "写生", "easel"], locked="Three-leg studio form.", params=dict(height=L(1700, 900, 2400, "高", "height"), width=L(620, 400, 900, "脚宽", "foot width"), ledge=L(750, 300, 1200, "托架高", "ledge height"), canvas_width=L(600, 0, 1500, "画布宽，0 为无", "canvas width, 0 for none"), canvas_height=L(800, 100, 1500, "画布高", "canvas height"), material=M("wood_light")), presets={"with-canvas": {}, "empty": dict(canvas_width=0), "sign-stand": dict(height=1500, canvas_width=500, canvas_height=700)})
def build(m, p):
    if p.ledge > p.height-300: raise ValueError("ledge must be at least 300 below the top")
    H, w = p.height, p.width/2; k = 250/H; y = lambda z: -250+k*z
    for s in (-1, 1): m.bar((s*w, y(0), 0), (s*45, y(H), H-20), 45, 22, p.material, "front-leg", (0, 1, 0))
    m.bar((0, 420, 0), (0, y(H)+35, H-60), 45, 22, p.material, "back-leg", (0, 1, 0)); L = p.ledge; m.box(0, y(L)-50, L-25, 2*w, 90, 25, p.material, "ledge"); m.box(0, y(L)+22, L-110, 2*w*.8, 22, 50, p.material, "cross"); m.box(0, y(H-120), H-140, 150, 40, 45, p.material, "head")
    if p.canvas_width: c = Model(); c.box(0, 0, 0, p.canvas_width, 20, p.canvas_height, "paper", "canvas"); m.place(c, 0, y(L)-28, L, 0, None, -math.degrees(math.atan(k)))
