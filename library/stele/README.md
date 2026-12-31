![stele](../../drawings/stele.svg)

# stele · 石碑

scene set · courtyard · entrance hall · 场景复原 · 庭院 · 序厅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| round | [skp](round.skp) | [dwg](round.dwg) | [dxf](round.dxf) | [glb](round.glb) | 1120 × 528 × 2200 | 239 | 82 KB |
| square | [skp](square.skp) | [dwg](square.dwg) | [dxf](square.dxf) | [glb](square.glb) | 1120 × 528 × 2200 | 116 | 64 KB |
| tortoise | [skp](tortoise.skp) | [dwg](tortoise.dwg) | [dxf](tortoise.dxf) | [glb](tortoise.glb) | 1152 × 2017 × 2800 | 583 | 121 KB |
| slab | [skp](slab.skp) | [dwg](slab.dwg) | [dxf](slab.dxf) | [glb](slab.glb) | 800 × 220 × 1400 | 65 | 60 KB |
| obelisk | [skp](obelisk.skp) | [dwg](obelisk.dwg) | [dxf](obelisk.dxf) | [glb](obelisk.glb) | 1120 × 528 × 2200 | 131 | 67 KB |

```
python -m exkit build stele height=2200 width=800 thickness=220 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `height` | 2200 | 500–5000 | height · 碑高 |
| `width` | 800 | 250–2000 | width · 碑宽 |
| `thickness` | 220 | 60–600 | thickness · 厚 |
| `top` | round | round · square · point | top shape · 碑首 |
| `base` | block | block · tortoise · none | base · 碑座 |
| `frame` | true | true · false | raised frame · 边框 |
| `material` | stone | #rrggbb or a name | material · 材质 |

Fixed: Blank faces for your own text.
