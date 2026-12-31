import math
from exkit import *

META = dict(
    zh="旋转楼梯", en="spiral stair", category="structure", mount="floor",
    tags=["旋转楼梯", "螺旋楼梯", "楼梯", "阁楼", "spiral stair", "staircase"],
    locked="Equal risers; rail follows the treads.",
    params=dict(
        height=L(3000, 600, 6000, "总高", "total rise"),
        diameter=L(1800, 1200, 4000, "直径", "diameter"),
        turn=N(360, 90, 720, "旋转角度", "turn in degrees"),
        max_riser=L(200, 140, 240, "踏步高上限", "maximum riser"),
        rail=B(True, "栏杆", "rail"),
        clockwise=B(True, "顺时针上行", "clockwise going up"),
        material=M("metal_black"),
        tread=M("wood", "踏板", "treads"),
    ),
    presets={"full": {}, "quarter": dict(turn=180, height=2000), "wide": dict(diameter=2800, turn=300), "no-rail": dict(rail=False)},
)

def build(m, p):
    n = max(3, math.ceil(p.height/p.max_riser)); h = p.height/n; R = p.diameter/2; s = -1 if p.clockwise else 1; d = math.radians(p.turn)/n; r0 = 60; m.cyl(0, 0, 0, r0, p.height+(1000 if p.rail else 0), p.material, "column", n=24)
    for i in range(n):
        a = s*d*i-math.pi/2; b = a+s*d*1.12; z = h*(i+1); A = [(r0*.98*math.cos(a), r0*.98*math.sin(a))]+[(R*math.cos(a+(b-a)*k/4), R*math.sin(a+(b-a)*k/4)) for k in range(5)]+[(r0*.98*math.cos(b), r0*.98*math.sin(b))]; m.prism(A, z-45, z, p.tread, "treads/tread"); c = (a+b)/2; m.bar((r0*math.cos(c), r0*math.sin(c), z-75), (R*.92*math.cos(c), R*.92*math.sin(c), z-60), 30, 50, p.material, "treads/bracket")
        if p.rail: m.rod((R*.96*math.cos(c), R*.96*math.sin(c), z), (R*.96*math.cos(c), R*.96*math.sin(c), z+920), 9, p.material, "rail/baluster", 8)
    if p.rail: m.tube([(R*.96*math.cos(s*d*(i+.56)-math.pi/2), R*.96*math.sin(s*d*(i+.56)-math.pi/2), h*(i+1)+930) for i in range(n)], 20, p.tread, "rail/handrail", 10)
