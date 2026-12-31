![paifang gateway](../../drawings/paifang.svg)

# paifang gateway · 牌坊

scene set · courtyard · entrance hall · 场景复原 · 庭院 · 序厅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| three-bay | [skp](three-bay.skp) | [dwg](three-bay.dwg) | [dxf](three-bay.dxf) | [glb](three-bay.glb) | 8820 × 1648 × 5565 | 4,384 | 254 KB |
| one-bay | [skp](one-bay.skp) | [dwg](one-bay.dwg) | [dxf](one-bay.dxf) | [glb](one-bay.glb) | 4120 × 1648 × 5538 | 1,742 | 218 KB |
| five-bay | [skp](five-bay.skp) | [dwg](five-bay.dwg) | [dxf](five-bay.dxf) | [glb](five-bay.glb) | 13749 × 1648 × 5565 | 6,744 | 285 KB |
| stone | [skp](stone.skp) | [dwg](stone.dwg) | [dxf](stone.dxf) | [glb](stone.glb) | 8820 × 936 × 4776 | 688 | 124 KB |
| upturned | [skp](upturned.skp) | [dwg](upturned.dwg) | [dxf](upturned.dxf) | [glb](upturned.glb) | 8820 × 1748 × 5716 | 7,147 | 448 KB |
| soaring | [skp](soaring.skp) | [dwg](soaring.dwg) | [dxf](soaring.dxf) | [glb](soaring.glb) | 9216 × 1648 × 6180 | 4,112 | 358 KB |
| soaring-stone | [skp](soaring-stone.skp) | [dwg](soaring-stone.dwg) | [dxf](soaring-stone.dxf) | [glb](soaring-stone.glb) | 10596 × 1648 × 6180 | 3,590 | 220 KB |
| one-bay-upturned | [skp](one-bay-upturned.skp) | [dwg](one-bay-upturned.dwg) | [dxf](one-bay-upturned.dxf) | [glb](one-bay-upturned.glb) | 4267 × 1748 × 5716 | 2,735 | 321 KB |

```
python -m exkit build paifang bays=3 centre_bay=3600 side_ratio=65 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `bays` | 3 | 1 · 3 · 5 | bays · 间数 |
| `centre_bay` | 3600 | 1800–8000 | centre bay width · 明间宽 |
| `side_ratio` | 65 | 40–100 | side bay as percent of centre · 次间占明间百分比 |
| `column_height` | 4200 | 2400–9000 | centre column height · 明间柱高 |
| `column` | 360 | 160–800 | column size · 柱径 |
| `roofs` | true | true · false | roofs · 楼顶 |
| `eaves` | straight | straight · upturned | eaves · 屋檐：平直、起翘 |
| `soaring` | false | true · false | columns rise above the roofs · 柱出头（冲天式） |
| `plaque` | true | true · false | name board · 匾额 |
| `brackets` | true | true · false | bracket sets · 斗拱 |
| `material` | red | #rrggbb or a name | frame · 柱枋 |
| `base_material` | stone | #rrggbb or a name | bases · 柱础 |

Fixed: Bracket sets are simplified to stepped blocks. A stage-set form, not a survey of any real gate.
