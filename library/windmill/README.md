![windmill](../../drawings/windmill.svg)

# windmill · 风车

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| tower | [skp](tower.skp) | [dwg](tower.dwg) | [dxf](tower.dxf) | [glb](tower.glb) |
| small | [skp](small.skp) | [dwg](small.dwg) | [dxf](small.dxf) | [glb](small.glb) |
| six | [skp](six.skp) | [dwg](six.dwg) | [dxf](six.dxf) | [glb](six.glb) |

```
python -m exkit build windmill height=6000 base=3000 sail=3200 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `height` | 6000 | 800–15000 | tower height · 塔高 |
| `base` | 3000 | 400–8000 | base diameter · 底径 |
| `sail` | 3200 | 300–8000 | sail length · 叶长 |
| `sails` | 4 | 3–8 | sails · 叶片数 |
| `angle` | 20 | 0–90 | rotation · 旋转角（度） |
| `material` | white | #rrggbb or a name | material · 材质 |

Fixed: Four or more lattice sails.
