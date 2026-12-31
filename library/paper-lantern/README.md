![paper lantern](../../drawings/paper-lantern.svg)

# paper lantern · 灯笼

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| round | [skp](round.skp) | [dwg](round.dwg) | [dxf](round.dxf) | [glb](round.glb) |
| cylinder | [skp](cylinder.skp) | [dwg](cylinder.dwg) | [dxf](cylinder.dxf) | [glb](cylinder.glb) |
| palace | [skp](palace.skp) | [dwg](palace.dwg) | [dxf](palace.dxf) | [glb](palace.glb) |
| bamboo | [skp](bamboo.skp) | [dwg](bamboo.dwg) | [dxf](bamboo.dxf) | [glb](bamboo.glb) |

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
