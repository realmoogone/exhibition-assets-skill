![classical column](../../drawings/classical-column.svg)

# classical column · 欧式柱

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| fluted | [skp](fluted.skp) | [dwg](fluted.dwg) | [dxf](fluted.dxf) | [glb](fluted.glb) |
| smooth | [skp](smooth.skp) | [dwg](smooth.dwg) | [dxf](smooth.dxf) | [glb](smooth.glb) |
| ruin | [skp](ruin.skp) | [dwg](ruin.dwg) | [dxf](ruin.dxf) | [glb](ruin.glb) |
| pilaster-height | [skp](pilaster-height.skp) | [dwg](pilaster-height.dwg) | [dxf](pilaster-height.dxf) | [glb](pilaster-height.glb) |
| short | [skp](short.skp) | [dwg](short.dwg) | [dxf](short.dxf) | [glb](short.glb) |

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
