from exkit import *

META = dict(
    zh="露营椅", en="folding camp chair", category="seating", mount="floor",
    tags=["露营椅", "折叠椅", "户外", "月亮椅", "野餐", "camping chair"],
    locked="Crossed tubes and one sling; sizes follow width and seat height.",
    params=dict(
        width=L(540, 400, 800, "宽", "width"),
        seat=L(400, 250, 500, "座高", "seat height"),
        height=L(800, 600, 1100, "总高", "overall height"),
        arms=B(True, "扶手", "arms"),
        fabric=M("#6b6a4a", "布", "fabric"),
        material=M("wood"),
    ),
    presets={"wood-frame": {}, "black": dict(material="metal_black", fabric="dark"), "low": dict(seat=280, height=650, arms=False)},
)

def build(m, p):
    W, S, H = p.width, p.seat, p.height; D = W*.95; x = W/2-14; r = 11
    if H < S+250: raise ValueError("height must be at least seat + 250")
    for i in (-1, 1): m.rod((i*x, -D*.48, 0), (i*x, D*.3, S+(H-S)*.35), r, p.material, "frame/leg", 12); m.rod((i*(x-24), D*.5, 0), (i*(x-24), -D*.42, S+10), r, p.material, "frame/cross", 12); m.rod((i*(x-24), D*.18, S*.55), (i*(x-24), D*.52, H-10), r, p.material, "frame/back", 12)
    for y, z in ((-D*.42, S+10), (D*.52, H-10), (D*.36, S*.17)): m.rod((-x+10, y, z), (x-10, y, z), r*.85, p.material, "frame/bar", 10)
    C = [(-D*.42, S+10), (-D*.2, S-28), (D*.08, S-52), (D*.24, S-20), (D*.36, S+(H-S)*.42), (D*.46, S+(H-S)*.74), (D*.52, H-10)]; m.ribbon([(a, b) for a, b in C], [(a+(2 if i > 3 else 0), b-5) for i, (a, b) in enumerate(C)], -W/2+50, W/2-50, p.fabric, "sling", "yz")
    if p.arms: [m.box(i*x, -D*.02, S+(H-S)*.42, 46, D*.72, 18, p.material, "arms/arm") or m.rod((i*x, -D*.3, S*.12), (i*x, -D*.3, S+(H-S)*.42), r*.8, p.material, "arms/post", 10) for i in (-1, 1)]
