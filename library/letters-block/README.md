![block letters](../../drawings/letters-block.svg)

# block letters · 立体字

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| exhibition | [skp](exhibition.skp) | [dwg](exhibition.dwg) | [dxf](exhibition.dxf) | [glb](exhibition.glb) |
| museum | [skp](museum.skp) | [dwg](museum.dwg) | [dxf](museum.dxf) | [glb](museum.glb) |
| art | [skp](art.skp) | [dwg](art.dwg) | [dxf](art.dxf) | [glb](art.glb) |
| open | [skp](open.skp) | [dwg](open.dwg) | [dxf](open.dxf) | [glb](open.glb) |

```
python -m exkit build letters-block text=EXHIBITION height=600 depth=120 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `text` | EXHIBITION | EXHIBITION · MUSEUM · GALLERY · WELCOME · OPEN · ART | text · 文字 |
| `height` | 600 | 60–3000 | letter height · 字高 |
| `depth` | 120 | 10–800 | letter depth · 字厚 |
| `stroke` | 20 | 10–26 | stroke percent · 笔画占字高百分比 |
| `plinth` | false | true · false | plinth · 底座 |
| `material` | red | #rrggbb or a name | material · 材质 |

Fixed: Built-in block alphabet, A to Z and 0 to 9.
