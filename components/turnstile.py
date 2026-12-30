from exkit import *
META = dict(zh="闸机", en="turnstile", category="barrier", mount="floor", tags=["闸机", "门禁", "检票", "通道", "turnstile", "gate"], locked="1000 mm housings, glass wings.", params=dict(lanes=N(3, 1, 12, "通道数", "lanes"), lane_width=L(600, 500, 1000, "通道净宽", "clear lane width"), wide_lane=B(True, "末道加宽至 900 无障碍", "make the last lane 900 mm for access"), length=L(1400, 900, 2000, "机身长", "housing length"), wing=L(900, 400, 1700, "翼高", "wing height"), material=M("metal")), presets={"three-lane": {}, "single": dict(lanes=1, wide_lane=False), "high": dict(wing=1600)})
def build(m, p):
    t = 180; W = [p.lane_width]*p.lanes
    if p.wide_lane: W[-1] = max(900, p.lane_width)
    x = -(sum(W)+t*(p.lanes+1))/2+t/2
    for i in range(p.lanes+1):
        with m.group("housings"): m.prism(rrect(t, p.length, 60), 0, 960, p.material, "body"); m.parts[-1] = m.parts[-1].moved(lambda v, x=x: (v[0]+x, v[1], v[2])); m.prism([(a+x, b) for a, b in rrect(t-10, p.length-10, 55)], 960, 990, "dark", "top"); m.box(x, -p.length/2+180, 990, 90, 130, 12, "screen", "reader")
        if i < p.lanes:
            w = W[i]
            for s, c in ((1, x+t/2), (-1, x+t/2+w)): m.box(c+s*(w/4-5), 0, 250, w/2-20, 12, p.wing-250, "glass", "wings/wing")
            x += t+w
    m.info["lanes"] = p.lanes
