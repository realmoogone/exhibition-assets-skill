![woven basket](../../drawings/woven-basket.svg)

# woven basket · 箩筐

scene set · shop window · 场景复原 · 橱窗

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| empty | [skp](empty.skp) | [dwg](empty.dwg) | [dxf](empty.dxf) | [glb](empty.glb) | 472 × 472 × 381 | 3,798 | 435 KB |
| grain | [skp](grain.skp) | [dwg](grain.dwg) | [dxf](grain.dxf) | [glb](grain.glb) | 472 × 472 × 395 | 3,950 | 516 KB |
| handle | [skp](handle.skp) | [dwg](handle.dwg) | [dxf](handle.dxf) | [glb](handle.glb) | 342 × 342 × 396 | 3,992 | 463 KB |
| fruit | [skp](fruit.skp) | [dwg](fruit.dwg) | [dxf](fruit.dxf) | [glb](fruit.glb) | 472 × 472 × 428 | 4,358 | 480 KB |

```
python -m exkit build woven-basket diameter=450 height=380 taper=78 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `diameter` | 450 | 120–1500 | rim diameter · 口径 |
| `height` | 380 | 80–1200 | height · 高 |
| `taper` | 78 | 40–110 | base as percent of rim · 底口比例百分比 |
| `bands` | 9 | 2–24 | weave bands · 编条数 |
| `staves` | 20 | 8–48 | staves · 竖条数 |
| `handle` | false | true · false | handle · 提梁 |
| `content` | none | none · grain · balls | content · 内容物 |
| `material` | bamboo | #rrggbb or a name | material · 材质 |

Fixed: Weave bands follow the height.
