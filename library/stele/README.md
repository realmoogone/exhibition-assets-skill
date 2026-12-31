![stele](../../drawings/stele.svg)

# stele · 石碑

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| round | [skp](round.skp) | [dwg](round.dwg) | [dxf](round.dxf) | [glb](round.glb) |
| square | [skp](square.skp) | [dwg](square.dwg) | [dxf](square.dxf) | [glb](square.glb) |
| tortoise | [skp](tortoise.skp) | [dwg](tortoise.dwg) | [dxf](tortoise.dxf) | [glb](tortoise.glb) |
| slab | [skp](slab.skp) | [dwg](slab.dwg) | [dxf](slab.dxf) | [glb](slab.glb) |
| obelisk | [skp](obelisk.skp) | [dwg](obelisk.dwg) | [dxf](obelisk.dxf) | [glb](obelisk.glb) |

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
