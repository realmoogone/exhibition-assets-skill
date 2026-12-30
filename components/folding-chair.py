from exkit import *
META = dict(zh="折叠椅", en="folding chair", category="seating", mount="floor", tags=["折叠椅", "活动椅", "会议椅", "folding chair", "event"],
    locked="Crossed tube frame.", params=dict(width=L(450, 380, 560, "宽", "width"), seat_height=L(440, 380, 480, "座高", "seat height"), height=L(800, 700, 950, "总高", "overall height"), frame=M("metal", "框架", "frame"), seat=M("grey", "座面", "seat")), presets={"grey": {}, "black": dict(frame="metal_black", seat="dark"), "wood": dict(seat="wood_light")})
def build(m, p):
    s, h = p.seat_height, p.height; x = p.width/2-12
    with m.group("frame"):
        for k in (-1, 1): m.tube([(k*x, -230, 0), (k*x, 150, s+20), (k*x, 215, h-10)], 11, p.frame, "front-tube"); m.rod((k*(x-26), 240, 0), (k*(x-26), -170, s-20), 11, p.frame, "back-tube")
        m.rod((-x, -205, 28), (x, -205, 28), 8, p.frame, "front-foot"); m.rod((-x+26, 215, 28), (x-26, 215, 28), 8, p.frame, "back-foot"); m.rod((-x, 215, h-12), (x, 215, h-12), 11, p.frame, "top")
    m.cushion(0, -20, s-20, p.width-80, 390, 24, p.seat, "seat", 10); c = Model(); c.cushion(0, 0, 0, p.width-30, 190, 20, p.seat, "back", 8); m.place(c, 0, 192, h-120, 0, None, 80)
