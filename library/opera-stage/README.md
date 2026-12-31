![opera stage](../../drawings/opera-stage.svg)

# opera stage · 戏台

scene set · courtyard · entrance hall · 场景复原 · 庭院 · 序厅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| village | [skp](village.skp) | [dwg](village.dwg) | [dxf](village.dxf) | [glb](village.glb) | 9497 × 6465 × 8238 | 12,362 | 413 KB |
| low | [skp](low.skp) | [dwg](low.dwg) | [dxf](low.dxf) | [glb](low.glb) | 8474 × 6465 × 7638 | 9,086 | 388 KB |
| large | [skp](large.skp) | [dwg](large.dwg) | [dxf](large.dxf) | [glb](large.glb) | 13397 × 8160 × 10114 | 15,626 | 407 KB |
| plain | [skp](plain.skp) | [dwg](plain.dwg) | [dxf](plain.dxf) | [glb](plain.glb) | 9497 × 6465 × 8238 | 12,330 | 495 KB |

```
python -m exkit build opera-stage width=7000 depth=5000 platform=1000 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `width` | 7000 | 3000–12000 | width · 宽 |
| `depth` | 5000 | 2500–9000 | depth · 深 |
| `platform` | 1000 | 200–2200 | platform height · 台高 |
| `height` | 4200 | 2800–7000 | platform to eaves · 台面到檐口 |
| `backdrop` | true | true · false | backdrop screen · 屏风 |
| `rail` | true | true · false | side railings · 栏杆 |
| `steps` | true | true · false | side steps · 侧台阶 |
| `material` | red | #rrggbb or a name | material · 材质 |

Fixed: Open on the audience side; roof follows the platform.
