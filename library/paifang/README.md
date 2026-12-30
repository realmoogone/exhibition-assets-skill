![paifang gateway](../../drawings/paifang.svg)

# paifang gateway · 牌坊

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| three-bay | [skp](three-bay.skp) | [dwg](three-bay.dwg) | [dxf](three-bay.dxf) | [glb](three-bay.glb) |
| one-bay | [skp](one-bay.skp) | [dwg](one-bay.dwg) | [dxf](one-bay.dxf) | [glb](one-bay.glb) |
| five-bay | [skp](five-bay.skp) | [dwg](five-bay.dwg) | [dxf](five-bay.dxf) | [glb](five-bay.glb) |
| stone | [skp](stone.skp) | [dwg](stone.dwg) | [dxf](stone.dxf) | [glb](stone.glb) |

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
| `plaque` | true | true · false | name board · 匾额 |
| `brackets` | true | true · false | bracket sets · 斗拱 |
| `material` | red | #rrggbb or a name | frame · 柱枋 |
| `base_material` | stone | #rrggbb or a name | bases · 柱础 |

Fixed: Bracket sets are simplified to stepped blocks. A stage-set form, not a survey of any real gate.
