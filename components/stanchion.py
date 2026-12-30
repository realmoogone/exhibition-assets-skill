from exkit import *
META = dict(zh="一米线", en="queue barrier", category="barrier", mount="floor", tags=["一米线", "隔离带", "礼宾杆", "围栏", "stanchion", "queue", "rope"], locked="1 m posts on a weighted base.", params=dict(posts=N(4, 1, 30, "杆数", "posts"), spacing=L(1500, 600, 2500, "间距", "spacing"), height=L(950, 400, 1100, "高", "height"), style=E("belt", ["belt", "rope", "wire"], "样式", "style"), turn=N(0, 0, 10, "每几段折返，0 为直线", "fold the line after this many spans, 0 for straight"), row_gap=L(1000, 600, 2000, "折返间距", "gap between folded rows"), material=M("metal")), presets={"belt": {}, "rope": dict(style="rope", material="brass"), "museum-wire": dict(style="wire", height=450, spacing=1200, material="metal_black"), "snake": dict(posts=12, turn=3)})
def build(m, p):
    h = p.height; P = []; x = y = 0; d = 1
    for i in range(p.posts):
        P.append((x, y))
        if p.turn and (i+1) % (p.turn+1) == 0: y += p.row_gap; d = -d
        else: x += d*p.spacing
    cx, cy = (min(q[0] for q in P)+max(q[0] for q in P))/2, (min(q[1] for q in P)+max(q[1] for q in P))/2; P = [(a-cx, b-cy) for a, b in P]
    r = 160 if p.style != "wire" else 90
    for a, b in P: m.lathe([(r, 0), (r, 12), (r*.4, 30), (24, 40), (24, h-40), (30, h-36), (30, h)] if p.style != "wire" else [(r, 0), (r, 8), (8, 12), (8, h)], a, b, p.material, "posts/post")
    for (a, b), (c, e) in zip(P, P[1:]):
        if p.style == "belt": m.bar((a, b, h-65), (c, e, h-65), 3, 50, "rope", "links/belt")
        elif p.style == "wire": m.rod((a, b, h-15), (c, e, h-15), 3, p.material, "links/wire", 8)
        else: m.tube([(a+(c-a)*t, b+(e-b)*t, h-60-4*220*t*(1-t)) for t in (k/12 for k in range(13))], 16, "rope", "links/rope", 10)
