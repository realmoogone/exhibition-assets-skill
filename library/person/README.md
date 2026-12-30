![scale figure](../../drawings/person.svg)

# scale figure · 剪影人

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| standing | [skp](standing.skp) | [dwg](standing.dwg) | [dxf](standing.dxf) | [glb](standing.glb) |
| walking | [skp](walking.skp) | [dwg](walking.dwg) | [dxf](walking.dxf) | [glb](walking.glb) |
| viewing | [skp](viewing.skp) | [dwg](viewing.dwg) | [dxf](viewing.dxf) | [glb](viewing.glb) |
| child | [skp](child.skp) | [dwg](child.dwg) | [dxf](child.dxf) | [glb](child.glb) |
| cutout | [skp](cutout.skp) | [dwg](cutout.dwg) | [dxf](cutout.dxf) | [glb](cutout.glb) |

```
python -m exkit build person pose=standing height=1700 base=false -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `pose` | standing | standing · walking · viewing · child | pose · 姿态 |
| `height` | 1700 | 700–2100 | height · 身高 |
| `base` | false | true · false | base plate · 底板 |
| `material` | grey | #rrggbb or a name | material · 材质 |

Fixed: Original flat silhouettes for scale, 10 mm thick.
