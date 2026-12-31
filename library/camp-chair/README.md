![folding camp chair](../../drawings/camp-chair.svg)

# folding camp chair · 露营椅

lounge · lobby · restaurant · 休息区 · 大堂 · 餐厅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| wood-frame | [skp](wood-frame.skp) | [dwg](wood-frame.dwg) | [dxf](wood-frame.dxf) | [glb](wood-frame.glb) | 558 × 537 × 799 | 603 | 145 KB |
| black | [skp](black.skp) | [dwg](black.dwg) | [dxf](black.dxf) | [glb](black.glb) | 558 × 537 × 799 | 603 | 33 KB |
| low | [skp](low.skp) | [dwg](low.dwg) | [dxf](low.dxf) | [glb](low.glb) | 534 × 539 × 649 | 487 | 130 KB |

```
python -m exkit build camp-chair width=540 seat=400 height=800 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `width` | 540 | 400–800 | width · 宽 |
| `seat` | 400 | 250–500 | seat height · 座高 |
| `height` | 800 | 600–1100 | overall height · 总高 |
| `arms` | true | true · false | arms · 扶手 |
| `fabric` | #6b6a4a | #rrggbb or a name | fabric · 布 |
| `material` | wood | #rrggbb or a name | material · 材质 |

Fixed: Crossed tubes and one sling; sizes follow width and seat height.
