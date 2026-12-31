import math
from exkit import *

META = dict(
    zh="显微镜", en="microscope", category="lab", mount="surface",
    tags=["显微镜", "实验室", "实验设备", "科普", "仪器", "microscope", "laboratory"],
    locked="One optical axis; the arm follows the height.",
    params=dict(
        height=L(380, 200, 2000, "高", "height"),
        objectives=N(3, 1, 5, "物镜数", "objectives"),
        tilt=N(30, 0, 60, "目镜倾角（度）", "eyepiece tilt"),
        material=M("white"),
    ),
    presets={"lab": {}, "brass": dict(material="brass", tilt=0, objectives=1), "giant": dict(height=1600)},
)

def build(m, p):
    h = p.height; k = h/380; m.prism(rrect(150*k, 200*k, 20*k), 0, 30*k, p.material, "base"); m.tube([(0, 75*k, 25*k), (0, 85*k, 120*k), (0, 80*k, 220*k), (0, 30*k, 262*k)], 20*k, p.material, "arm", 14); m.box(0, -10*k, 125*k, 130*k, 130*k, 12*k, "dark", "stage/plate"); m.box(0, 65*k, 118*k, 40*k, 40*k, 20*k, p.material, "stage/bracket"); m.box(0, -15*k, 137*k, 70*k, 24*k, 2*k, "glass", "stage/slide"); m.cyl(0, -15*k, 30*k, 26*k, 20*k, "light", "lamp"); m.cyl(0, -15*k, 88*k, 22*k, 37*k, "metal", "condenser")
    m.cyl(0, -15*k, 205*k, 34*k, 14*k, "metal", "nosepiece"); m.cyl(0, -5*k, 219*k, 32*k, 58*k, p.material, "body")
    for i in range(p.objectives): a = -math.pi/2+2*math.pi*i/p.objectives; f = 8*k if i == 0 else 20*k; m.rod((f*math.cos(a), -15*k+f*math.sin(a), 205*k), (f*1.5*math.cos(a), -15*k+f*1.5*math.sin(a), (152+12*(i > 0)+5*i)*k), 9*k, "metal", "objectives/objective", 14, r2=6*k)
    a = math.radians(p.tilt); q = lambda t: (0, -5*k-t*math.sin(a), 270*k+t*math.cos(a)); L_ = 110*k/max(.5, math.cos(a)); m.rod(q(0), q(L_*.7), 15*k, p.material, "eyepiece/tube", 18); m.rod(q(L_*.7), q(L_), 18*k, "dark", "eyepiece/cup", 18)
    for i in (-1, 1): m.rod((i*18*k, 82*k, 70*k), (i*48*k, 82*k, 70*k), 22*k, "dark", "knobs/knob", 20)
