import math
from exkit import *
META = dict(zh="展示单元组合", en="exhibit unit", category="set", mount="floor", tags=["展示组合", "展厅", "展墙", "展柜", "博物馆", "成套", "exhibit", "museum"], locked="Wall, showcase, barrier and label from the library, spaced for viewing.", params=dict(length=L(4800, 2400, 12000, "墙长", "wall length"), height=L(3200, 2400, 5000, "墙高", "wall height"), frames=N(2, 0, 8, "画框数", "frames"), showcase=B(True, "展柜", "showcase"), barrier=B(True, "隔离线", "barrier"), bench=B(True, "长凳", "bench"), lights=B(True, "轨道灯", "track lights"), distance=L(900, 500, 2500, "隔离距离", "barrier distance")), presets={"mixed": {}, "paintings": dict(showcase=False, frames=4, length=7200), "minimal": dict(frames=1, bench=False, barrier=False, length=3000)})
def build(m, p):
    L = p.length; m.place(m.sub("display-wall", length=L, height=p.height), 0, 0, 0, 0, "wall"); f = -100
    if p.frames:
        w = L/p.frames
        if w < 700: raise ValueError("too many frames for this wall")
        a = min(900, w*.5); [m.place(m.sub("picture-frame", width=a, height=min(1100, a*1.2)), x, f, 1550, 0, f"frame-{i+1}") for i, x in enumerate(spread(p.frames, -L/2+w/2, L/2-w/2))]
    y = f
    if p.showcase: s = min(1800, L*.45); m.place(m.sub("showcase-table", length=s, depth=600, height=950, hood=250), 0, f-450, 0, 0, "showcase"); y = f-750
    m.place(m.sub("label-stand", width=300, panel=210), min(L/2-250, L*.42), y-300, 0, 0, "label")
    if p.barrier: n = max(2, math.ceil(L/1500)+1); m.place(m.sub("stanchion", posts=n, spacing=max(600, L/(n-1)), style="wire", height=450, material="metal_black"), 0, y-p.distance, 0, 0, "barrier")
    if p.bench: m.place(m.sub("bench-gallery"), 0, y-p.distance-1500, 0, 0, "bench")
    if p.lights: m.place(m.sub("track-spot", length=min(12000, L), heads=max(2, round(L/900)), tilt=30), 0, f-1200, p.height+400, 180, "lights")
