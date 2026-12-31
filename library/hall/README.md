![timber hall](../../drawings/hall.svg)

# timber hall · 殿堂 / 祠堂

scene set · courtyard · entrance hall · 场景复原 · 庭院 · 序厅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| three-bay | [skp](three-bay.skp) | [dwg](three-bay.dwg) | [dxf](three-bay.dxf) | [glb](three-bay.glb) | 12028 × 7521 × 7170 | 10,849 | 531 KB |
| five-bay | [skp](five-bay.skp) | [dwg](five-bay.dwg) | [dxf](five-bay.dxf) | [glb](five-bay.glb) | 18192 × 7522 × 7670 | 16,169 | 570 KB |
| open | [skp](open.skp) | [dwg](open.dwg) | [dxf](open.dxf) | [glb](open.glb) | 12028 × 7521 × 7170 | 6,403 | 488 KB |
| tea-house | [skp](tea-house.skp) | [dwg](tea-house.dwg) | [dxf](tea-house.dxf) | [glb](tea-house.glb) | 12028 × 7162 × 6920 | 10,797 | 585 KB |

```
python -m exkit build hall bays=3 bay=3000 depth=4800 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `bays` | 3 | 1–7 | bays · 开间数 |
| `bay` | 3000 | 1800–5000 | side bay · 次间宽 |
| `depth` | 4800 | 2400–9000 | depth · 进深 |
| `height` | 3300 | 2400–6000 | column height · 檐柱高 |
| `base` | 450 | 0–1500 | base height · 台基高 |
| `front` | doors | doors · open | front · 正面：隔扇、敞开 |
| `back` | true | true · false | back and side walls · 后墙与山墙 |
| `material` | red | #rrggbb or a name | material · 材质 |

Fixed: Bays widen in the middle; columns, doors and roof follow the grid. Not a survey of a real building.
