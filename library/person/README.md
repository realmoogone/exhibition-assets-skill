![scale figure](../../drawings/person.svg)

# scale figure · 剪影人

scene set · shop window · 场景复原 · 橱窗

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| standing | [skp](standing.skp) | [dwg](standing.dwg) | [dxf](standing.dxf) | [glb](standing.glb) | 506 × 30 × 1700 | 646 | 63 KB |
| walking | [skp](walking.skp) | [dwg](walking.dwg) | [dxf](walking.dxf) | [glb](walking.glb) | 606 × 30 × 1700 | 646 | 60 KB |
| viewing | [skp](viewing.skp) | [dwg](viewing.dwg) | [dxf](viewing.dxf) | [glb](viewing.glb) | 501 × 30 × 1700 | 589 | 58 KB |
| child | [skp](child.skp) | [dwg](child.dwg) | [dxf](child.dxf) | [glb](child.glb) | 342 × 30 × 1150 | 634 | 61 KB |
| cutout | [skp](cutout.skp) | [dwg](cutout.dwg) | [dxf](cutout.dxf) | [glb](cutout.glb) | 578 × 272 × 1712 | 672 | 64 KB |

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
