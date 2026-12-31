![industrial rack](../../drawings/rack-industrial.svg)

# industrial rack · 仓储货架

museum shop · office · home · 文创店 · 办公 · 住宅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| standard | [skp](standard.skp) | [dwg](standard.dwg) | [dxf](standard.dxf) | [glb](standard.glb) | 2440 × 500 × 2000 | 1,092 | 81 KB |
| single | [skp](single.skp) | [dwg](single.dwg) | [dxf](single.dxf) | [glb](single.glb) | 1240 × 500 × 2000 | 624 | 80 KB |
| warehouse | [skp](warehouse.skp) | [dwg](warehouse.dwg) | [dxf](warehouse.dxf) | [glb](warehouse.glb) | 7240 × 1000 × 4000 | 1,742 | 81 KB |

```
python -m exkit build rack-industrial bays=2 levels=4 bay_width=1200 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `bays` | 2 | 1–12 | bays · 跨数 |
| `levels` | 4 | 2–8 | levels · 层数 |
| `bay_width` | 1200 | 600–2700 | bay width · 单跨宽 |
| `depth` | 500 | 300–1200 | depth · 深 |
| `height` | 2000 | 900–6000 | height · 高 |
| `bracing` | true | true · false | end bracing · 侧拉杆 |
| `post` | metal_black | #rrggbb or a name | posts · 立柱 |
| `shelf` | wood_light | #rrggbb or a name | shelves · 层板 |

Fixed: Perforated-post look is simplified to plain posts; X-bracing on the ends.
