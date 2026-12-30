from exkit import *
META = dict(zh="指路牌", en="fingerpost", category="signage", mount="floor", tags=["路牌", "指路牌", "路标", "指示牌", "signpost"], locked="Arrow-shaped arms.", params=dict(height=L(2600, 1500, 4000, "高", "height"), arms=N(4, 1, 10, "牌数", "arms"), arm_length=L(800, 300, 1500, "牌长", "arm length"), arm_height=L(150, 80, 300, "牌高", "arm height"), spread=N(40, 0, 90, "展开角（度）", "fan angle in degrees"), post=M("wood_dark", "立柱", "post"), arm=M("wood", "牌", "arms")), presets={"rustic": {}, "modern": dict(post="metal_black", arm="white", spread=0)})
def build(m, p):
    if p.arms*(p.arm_height+30) > p.height-1000: raise ValueError("too many arms for this height")
    m.cyl(0, 0, 0, 50, p.height, p.post, "post"); m.cyl(0, 0, p.height, 60, 40, p.post, "cap", 10); h = p.arm_height; l = p.arm_length
    for i in range(p.arms):
        s = 1 if i % 2 == 0 else -1; c = Model(); c.prism([(-60, -h/2), (l-h*.6, -h/2), (l, 0), (l-h*.6, h/2), (-60, h/2)], -14, 14, p.arm, "arm", "xz"); a = p.spread*((i//2) % 3-1)
        q = Model(); q.place(c, 0, -62, 0); m.place(q, 0, 0, p.height-100-h/2-i*(h+30), a+(0 if s > 0 else 180), f"arm-{i+1}")
