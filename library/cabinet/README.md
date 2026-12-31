![cabinet](../../drawings/cabinet.svg)

# cabinet · 柜子

museum shop · office · home · 文创店 · 办公 · 住宅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| sideboard | [skp](sideboard.skp) | [dwg](sideboard.dwg) | [dxf](sideboard.dxf) | [glb](sideboard.glb) | 1200 × 475 × 800 | 478 | 89 KB |
| chest | [skp](chest.skp) | [dwg](chest.dwg) | [dxf](chest.dxf) | [glb](chest.glb) | 900 × 475 × 800 | 594 | 89 KB |
| wardrobe | [skp](wardrobe.skp) | [dwg](wardrobe.dwg) | [dxf](wardrobe.dxf) | [glb](wardrobe.glb) | 2000 × 625 × 2400 | 594 | 89 KB |
| tv-unit | [skp](tv-unit.skp) | [dwg](tv-unit.dwg) | [dxf](tv-unit.dxf) | [glb](tv-unit.glb) | 2000 × 425 × 450 | 594 | 89 KB |
| file | [skp](file.skp) | [dwg](file.dwg) | [dxf](file.dxf) | [glb](file.glb) | 900 × 475 × 1800 | 362 | 16 KB |

```
python -m exkit build cabinet width=1200 depth=450 height=800 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `width` | 1200 | 300–4800 | width · 宽 |
| `depth` | 450 | 250–700 | depth · 深 |
| `height` | 800 | 300–2700 | height · 高 |
| `doors` | 3 | 0–12 | doors · 门扇数 |
| `drawers` | 0 | 0–8 | drawer rows · 抽屉层数 |
| `drawer_height` | 180 | 100–400 | drawer height, used when there are doors · 抽屉高（有门时生效） |
| `legs` | 80 | 0–250 | leg height · 脚高 |
| `handle` | bar | bar · knob · none | handle · 拉手 |
| `material` | wood | #rrggbb or a name | material · 材质 |
| `front` | wood | #rrggbb or a name | fronts · 门板 |

Fixed: Full-overlay fronts with 3 mm gaps.
