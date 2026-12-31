![bottle](../../drawings/glass-bottle.svg)

# bottle · 酒瓶

scene set · shop window · 场景复原 · 橱窗

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| wine | [skp](wine.skp) | [dwg](wine.dwg) | [dxf](wine.dxf) | [glb](wine.glb) | 76 × 76 × 300 | 310 | 31 KB |
| beer | [skp](beer.skp) | [dwg](beer.dwg) | [dxf](beer.dxf) | [glb](beer.glb) | 62 × 62 × 231 | 272 | 27 KB |
| spirits | [skp](spirits.skp) | [dwg](spirits.dwg) | [dxf](spirits.dxf) | [glb](spirits.glb) | 90 × 51 × 260 | 182 | 77 KB |
| perfume | [skp](perfume.skp) | [dwg](perfume.dwg) | [dxf](perfume.dxf) | [glb](perfume.glb) | 70 × 41 × 110 | 282 | 28 KB |
| row | [skp](row.skp) | [dwg](row.dwg) | [dxf](row.dxf) | [glb](row.glb) | 741 × 76 × 300 | 2,480 | 32 KB |
| giant | [skp](giant.skp) | [dwg](giant.dwg) | [dxf](giant.dxf) | [glb](giant.glb) | 520 × 523 × 2002 | 430 | 38 KB |

```
python -m exkit build glass-bottle height=300 diameter=76 type=wine -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `height` | 300 | 60–2500 | height · 高 |
| `diameter` | 76 | 25–700 | diameter · 直径 |
| `type` | wine | wine · beer · spirits · perfume | type · 瓶型 |
| `count` | 1 | 1–24 | count · 数量 |
| `label` | true | true · false | label · 酒标 |
| `material` | #2f4a38 | #rrggbb or a name | material · 材质 |

Fixed: Blank label for your own artwork.
