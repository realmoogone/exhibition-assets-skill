![timber gatehouse](../../drawings/timber-gate.svg)

# timber gatehouse · 中式大门

scene set · courtyard · entrance hall · 场景复原 · 庭院 · 序厅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| courtyard | [skp](courtyard.skp) | [dwg](courtyard.dwg) | [dxf](courtyard.dxf) | [glb](courtyard.glb) | 5152 × 2662 × 4285 | 6,444 | 404 KB |
| village | [skp](village.skp) | [dwg](village.dwg) | [dxf](village.dxf) | [glb](village.glb) | 3952 × 2662 × 4285 | 4,056 | 398 KB |
| grand | [skp](grand.skp) | [dwg](grand.dwg) | [dxf](grand.dxf) | [glb](grand.glb) | 6520 × 3662 × 5839 | 8,744 | 361 KB |
| open | [skp](open.skp) | [dwg](open.dwg) | [dxf](open.dxf) | [glb](open.glb) | 5152 × 2662 × 4285 | 6,444 | 409 KB |
| pavilion-gate | [skp](pavilion-gate.skp) | [dwg](pavilion-gate.dwg) | [dxf](pavilion-gate.dxf) | [glb](pavilion-gate.glb) | 3878 × 2662 × 4285 | 5,648 | 394 KB |
| upturned | [skp](upturned.skp) | [dwg](upturned.dwg) | [dxf](upturned.dxf) | [glb](upturned.glb) | 5152 × 3009 × 4747 | 7,017 | 506 KB |
| temple | [skp](temple.skp) | [dwg](temple.dwg) | [dxf](temple.dxf) | [glb](temple.glb) | 6064 × 3838 × 5739 | 8,033 | 413 KB |

```
python -m exkit build timber-gate opening=2400 height=3000 depth=1600 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `opening` | 2400 | 1200–6000 | opening width · 门洞宽 |
| `height` | 3000 | 2200–6000 | column height · 檐柱高 |
| `depth` | 1600 | 600–4000 | depth · 进深 |
| `walls` | 1200 | 0–6000 | side wall length · 两侧墙长 |
| `studs` | 5 | 0–9 | door stud rows · 门钉路数 |
| `drums` | true | true · false | drum stones · 门枕石 |
| `eaves` | straight | straight · upturned | eaves · 屋檐：平直、起翘 |
| `open` | 0 | 0–90 | door angle in degrees · 开启角（度） |
| `wall` | white | #rrggbb or a name | wall · 墙 |
| `material` | wood_dark | #rrggbb or a name | material · 材质 |

Fixed: Doors, studs and roof follow the opening. Not a survey of a real gate.
