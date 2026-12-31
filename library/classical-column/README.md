![classical column](../../drawings/classical-column.svg)

# classical column · 欧式柱

scene set · courtyard · entrance hall · 场景复原 · 庭院 · 序厅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| fluted | [skp](fluted.skp) | [dwg](fluted.dwg) | [dxf](fluted.dxf) | [glb](fluted.glb) | 522 × 522 × 3200 | 1,014 | 171 KB |
| smooth | [skp](smooth.skp) | [dwg](smooth.dwg) | [dxf](smooth.dxf) | [glb](smooth.glb) | 522 × 522 × 3200 | 718 | 146 KB |
| ruin | [skp](ruin.skp) | [dwg](ruin.dwg) | [dxf](ruin.dxf) | [glb](ruin.glb) | 522 × 522 × 1908 | 816 | 145 KB |
| pilaster-height | [skp](pilaster-height.skp) | [dwg](pilaster-height.dwg) | [dxf](pilaster-height.dxf) | [glb](pilaster-height.glb) | 754 × 754 × 5000 | 1,014 | 172 KB |
| short | [skp](short.skp) | [dwg](short.dwg) | [dxf](short.dxf) | [glb](short.glb) | 435 × 435 × 900 | 1,013 | 172 KB |

```
python -m exkit build classical-column height=3200 diameter=360 flutes=16 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `height` | 3200 | 600–9000 | height · 总高 |
| `diameter` | 360 | 100–1200 | shaft diameter · 柱径 |
| `flutes` | 16 | 0–24 | flutes · 凹槽数 |
| `taper` | 85 | 60–100 | top diameter percent · 收分百分比 |
| `base` | true | true · false | base · 柱础 |
| `broken` | false | true · false | broken top · 残柱 |
| `material` | stone | #rrggbb or a name | material · 材质 |

Fixed: Base and capital scale with the diameter.
