![rocket](../../drawings/rocket.svg)

# rocket · 火箭

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| boosters | [skp](boosters.skp) | [dwg](boosters.dwg) | [dxf](boosters.dxf) | [glb](boosters.glb) |
| classic | [skp](classic.skp) | [dwg](classic.dwg) | [dxf](classic.dxf) | [glb](classic.glb) |
| tall | [skp](tall.skp) | [dwg](tall.dwg) | [dxf](tall.dxf) | [glb](tall.glb) |
| model | [skp](model.skp) | [dwg](model.dwg) | [dxf](model.dxf) | [glb](model.glb) |

```
python -m exkit build rocket height=4000 stages=2 boosters=4 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `height` | 4000 | 300–15000 | height · 高 |
| `stages` | 2 | 1–4 | stages · 级数 |
| `boosters` | 4 | 0–6 | boosters · 助推器数 |
| `fins` | 4 | 0–6 | fins · 尾翼数 |
| `stand` | true | true · false | stand · 展台 |
| `material` | white | #rrggbb or a name | material · 材质 |

Fixed: Generic staged form, not a scale model of a real vehicle.
