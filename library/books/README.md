![books](../../drawings/books.svg)

# books · 书籍

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| row | [skp](row.skp) | [dwg](row.dwg) | [dxf](row.dxf) | [glb](row.glb) |
| stack | [skp](stack.skp) | [dwg](stack.dwg) | [dxf](stack.dxf) | [glb](stack.glb) |
| open | [skp](open.skp) | [dwg](open.dwg) | [dxf](open.dxf) | [glb](open.glb) |

```
python -m exkit build books count=10 arrangement=row height=240 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `count` | 10 | 1–60 | number of books · 本数 |
| `arrangement` | row | row · stack · open | arrangement · 摆放 |
| `height` | 240 | 120–400 | tallest height · 最高 |
| `depth` | 170 | 90–300 | depth · 进深 |
| `seed` | 1 | 0–9999 | random seed · 随机种子 |

Fixed: Sizes vary with the seed; the same seed always gives the same row.
