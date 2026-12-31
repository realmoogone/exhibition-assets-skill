![display mannequin](../../drawings/mannequin.svg)

# display mannequin · 展示人台

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| dress-form | [skp](dress-form.skp) | [dwg](dress-form.dwg) | [dxf](dress-form.dxf) | [glb](dress-form.glb) |
| with-head | [skp](with-head.skp) | [dwg](with-head.dwg) | [dxf](with-head.dxf) | [glb](with-head.glb) |
| full | [skp](full.skp) | [dwg](full.dwg) | [dxf](full.dxf) | [glb](full.glb) |
| tripod | [skp](tripod.skp) | [dwg](tripod.dwg) | [dxf](tripod.dxf) | [glb](tripod.glb) |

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
