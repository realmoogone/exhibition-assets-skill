![rattan basket chair](../../drawings/chair-rattan.svg)

# rattan basket chair · 藤编圆椅

lounge · lobby · restaurant · 休息区 · 大堂 · 餐厅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| basket | [skp](basket.skp) | [dwg](basket.dwg) | [dxf](basket.dxf) | [glb](basket.glb) | 808 × 704 × 780 | 3,302 | 260 KB |
| black | [skp](black.skp) | [dwg](black.dwg) | [dxf](black.dxf) | [glb](black.glb) | 808 × 704 × 780 | 3,302 | 259 KB |
| wide | [skp](wide.skp) | [dwg](wide.dwg) | [dxf](wide.dxf) | [glb](wide.glb) | 1087 × 1014 × 843 | 3,938 | 300 KB |

```
python -m exkit build chair-rattan diameter=780 seat=400 height=800 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `diameter` | 780 | 450–1300 | bowl diameter · 椅面直径 |
| `seat` | 400 | 280–520 | seat height · 座高 |
| `height` | 800 | 600–1200 | overall height · 总高 |
| `hoops` | 6 | 3–12 | hoops · 圈数 |
| `cushion` | true | true · false | cushion · 坐垫 |
| `material` | #c79a5b | #rrggbb or a name | material · 材质 |
| `fabric` | white | #rrggbb or a name | cushion · 坐垫 |

Fixed: Bowl of hoops and ribs on four splayed legs; generic form.
