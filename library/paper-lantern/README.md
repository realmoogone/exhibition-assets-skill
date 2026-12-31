![paper lantern](../../drawings/paper-lantern.svg)

# paper lantern · 灯笼

exhibition hall · restaurant · home · 展厅 · 餐厅 · 住宅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| round | [skp](round.skp) | [dwg](round.dwg) | [dxf](round.dxf) | [glb](round.glb) | 504 × 504 × 1106 | 1,976 | 66 KB |
| cylinder | [skp](cylinder.skp) | [dwg](cylinder.dwg) | [dxf](cylinder.dxf) | [glb](cylinder.glb) | 323 × 323 × 1191 | 2,544 | 58 KB |
| palace | [skp](palace.skp) | [dwg](palace.dwg) | [dxf](palace.dxf) | [glb](palace.glb) | 504 × 438 × 1408 | 1,004 | 52 KB |
| bamboo | [skp](bamboo.skp) | [dwg](bamboo.dwg) | [dxf](bamboo.dxf) | [glb](bamboo.glb) | 701 × 701 × 875 | 1,908 | 226 KB |

```
python -m exkit build paper-lantern diameter=500 height=420 shape=round -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `diameter` | 500 | 100–2500 | diameter · 直径 |
| `height` | 420 | 100–3000 | body height · 灯身高 |
| `shape` | round | round · cylinder · palace · drop | shape · 灯形 |
| `ribs` | 16 | 6–36 | ribs · 骨架数 |
| `drop_height` | 400 | 0–6000 | cord length · 吊线长 |
| `tassel` | true | true · false | tassel · 流苏 |
| `material` | red | #rrggbb or a name | material · 材质 |

Fixed: Ribs follow the profile.
