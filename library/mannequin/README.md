![display mannequin](../../drawings/mannequin.svg)

# display mannequin · 展示人台

exhibition hall · museum shop · 展厅 · 文创店

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| dress-form | [skp](dress-form.skp) | [dwg](dress-form.dwg) | [dxf](dress-form.dxf) | [glb](dress-form.glb) | 396 × 396 × 1510 | 744 | 115 KB |
| with-head | [skp](with-head.skp) | [dwg](with-head.dwg) | [dxf](with-head.dxf) | [glb](with-head.glb) | 543 × 396 × 1650 | 1,082 | 85 KB |
| full | [skp](full.skp) | [dwg](full.dwg) | [dxf](full.dxf) | [glb](full.glb) | 543 × 495 × 1650 | 1,596 | 119 KB |
| tripod | [skp](tripod.skp) | [dwg](tripod.dwg) | [dxf](tripod.dxf) | [glb](tripod.glb) | 499 × 436 × 1510 | 1,024 | 155 KB |

```
python -m exkit build mannequin height=1650 type=torso arms=false -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `height` | 1650 | 600–2200 | height · 高 |
| `type` | torso | torso · head · full | type · 类型 |
| `arms` | false | true · false | arms · 手臂 |
| `stand` | round | round · tripod | base · 底座 |
| `material` | paper | #rrggbb or a name | material · 材质 |

Fixed: Abstract torso with no head detail.
