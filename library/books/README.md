![books](../../drawings/books.svg)

# books · 书籍

scene set · shop window · 场景复原 · 橱窗

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| row | [skp](row.skp) | [dwg](row.dwg) | [dxf](row.dxf) | [glb](row.glb) | 320 × 169 × 229 | 840 | 47 KB |
| stack | [skp](stack.skp) | [dwg](stack.dwg) | [dxf](stack.dxf) | [glb](stack.glb) | 244 × 183 × 109 | 420 | 32 KB |
| open | [skp](open.skp) | [dwg](open.dwg) | [dxf](open.dxf) | [glb](open.glb) | 340 × 240 × 20 | 16 | 7 KB |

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
