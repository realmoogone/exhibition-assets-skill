![coffee table](../../drawings/coffee-table.svg)

# coffee table · 茶几

lounge · restaurant · office · 休息区 · 餐厅 · 办公

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| rounded | [skp](rounded.skp) | [dwg](rounded.dwg) | [dxf](rounded.dxf) | [glb](rounded.glb) | 1200 × 600 × 380 | 348 | 95 KB |
| oval | [skp](oval.skp) | [dwg](oval.dwg) | [dxf](oval.dxf) | [glb](oval.glb) | 1200 × 600 × 380 | 286 | 89 KB |
| stone | [skp](stone.skp) | [dwg](stone.dwg) | [dxf](stone.dxf) | [glb](stone.glb) | 1000 × 1000 × 380 | 348 | 75 KB |
| glass | [skp](glass.skp) | [dwg](glass.dwg) | [dxf](glass.dxf) | [glb](glass.glb) | 1200 × 600 × 380 | 276 | 19 KB |

```
python -m exkit build coffee-table length=1200 depth=600 height=380 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `length` | 1200 | 500–2000 | length · 长 |
| `depth` | 600 | 350–1200 | depth · 深 |
| `height` | 380 | 250–500 | height · 高 |
| `corner` | 60 | 0–600 | corner radius · 圆角半径 |
| `shelf` | true | true · false | lower shelf · 下层板 |
| `top_material` | wood | #rrggbb or a name | top · 台面 |
| `leg_material` | metal_black | #rrggbb or a name | legs · 腿 |

Fixed: Rounded-rectangle top.
