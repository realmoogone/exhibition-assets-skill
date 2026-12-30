import math
from exkit import *
META = dict(zh="休闲单椅", en="lounge armchair", category="seating", mount="floor", tags=["休闲椅", "单椅", "躺椅", "洽谈椅", "lounge chair", "armchair"],
    locked="Sloped seat and back angles, exposed side frames. Generic form.", params=dict(width=L(720, 600, 900, "宽", "width"), depth=L(780, 650, 950, "深", "depth"), seat_height=L(400, 340, 460, "座高", "seat height"), height=L(800, 650, 1050, "总高", "overall height"), material=M("wood"), fabric=M("leather", "软包", "upholstery")),
    presets={"standard": {}, "fabric": dict(fabric="fabric_warm", material="wood_light"), "wide": dict(width=880, depth=850)})
def build(m, p):
    if p.height < p.seat_height+250: raise ValueError("height must be at least seat_height + 250")
    w, d, s = p.width, p.depth, p.seat_height; x = w/2-20; y = d/2; a = s+190
    with m.group("frame"):
        for k in (-1, 1):
            m.bar((k*x, -y+40, 0), (k*x, -y+70, a), 34, 40, p.material, "front-leg", (0, 1, 0)); m.bar((k*x, y-40, 0), (k*x, y-150, a), 34, 40, p.material, "back-leg", (0, 1, 0))
            m.prism([(-y+20, a), (y-90, a-25), (y-90, a), (-y+20, a+28)], k*x-32, k*x+32, p.material, "arm", "yz"); m.bar((k*x, -y+55, s-95), (k*x, y-75, s-165), 24, 50, p.material, "side-rail")
        m.box(0, -y+62, s-120, 2*x-34, 24, 50, p.material, "front-rail"); m.box(0, y-80, s-190, 2*x-34, 24, 50, p.material, "back-rail")
    iw = 2*x-50; c = Model(); c.cushion(0, 0, 0, iw, d-190, 120, p.fabric, "seat", 35); m.place(c, 0, -25, s-125, 0, None, -7)
    c = Model(); L = (p.height-s+90)/math.cos(math.radians(20)); c.cushion(0, 0, 0, iw, L, 120, p.fabric, "back", 35); m.place(c, 0, y-170+L*.5*math.sin(math.radians(20)), s-75+L*.5*math.cos(math.radians(20))-20, 0, None, 70)
