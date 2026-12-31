![opera stage](../../drawings/opera-stage.svg)

# opera stage · 戏台

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| village | [skp](village.skp) | [dwg](village.dwg) | [dxf](village.dxf) | [glb](village.glb) |
| low | [skp](low.skp) | [dwg](low.dwg) | [dxf](low.dxf) | [glb](low.glb) |
| large | [skp](large.skp) | [dwg](large.dwg) | [dxf](large.dxf) | [glb](large.glb) |
| plain | [skp](plain.skp) | [dwg](plain.dwg) | [dxf](plain.dxf) | [glb](plain.glb) |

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
