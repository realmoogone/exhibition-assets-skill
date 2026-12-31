![timber gatehouse](../../drawings/timber-gate.svg)

# timber gatehouse · 中式大门

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| courtyard | [skp](courtyard.skp) | [dwg](courtyard.dwg) | [dxf](courtyard.dxf) | [glb](courtyard.glb) |
| village | [skp](village.skp) | [dwg](village.dwg) | [dxf](village.dxf) | [glb](village.glb) |
| grand | [skp](grand.skp) | [dwg](grand.dwg) | [dxf](grand.dxf) | [glb](grand.glb) |
| open | [skp](open.skp) | [dwg](open.dwg) | [dxf](open.dxf) | [glb](open.glb) |
| pavilion-gate | [skp](pavilion-gate.skp) | [dwg](pavilion-gate.dwg) | [dxf](pavilion-gate.dxf) | [glb](pavilion-gate.glb) |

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
| `open` | 0 | 0–90 | door angle in degrees · 开启角（度） |
| `wall` | white | #rrggbb or a name | wall · 墙 |
| `material` | wood_dark | #rrggbb or a name | material · 材质 |

Fixed: Doors, studs and roof follow the opening. Not a survey of a real gate.
