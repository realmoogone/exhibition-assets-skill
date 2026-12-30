![coffee table](../../drawings/coffee-table.svg)

# coffee table · 茶几

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| rounded | [skp](rounded.skp) | [dwg](rounded.dwg) | [dxf](rounded.dxf) | [glb](rounded.glb) |
| oval | [skp](oval.skp) | [dwg](oval.dwg) | [dxf](oval.dxf) | [glb](oval.glb) |
| stone | [skp](stone.skp) | [dwg](stone.dwg) | [dxf](stone.dxf) | [glb](stone.glb) |
| glass | [skp](glass.skp) | [dwg](glass.dwg) | [dxf](glass.dxf) | [glb](glass.glb) |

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
