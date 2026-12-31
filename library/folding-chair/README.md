![folding chair](../../drawings/folding-chair.svg)

# folding chair · 折叠椅

lounge · lobby · restaurant · 休息区 · 大堂 · 餐厅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| grey | [skp](grey.skp) | [dwg](grey.dwg) | [dxf](grey.dxf) | [glb](grey.glb) | 448 × 500 × 799 | 970 | 55 KB |
| black | [skp](black.skp) | [dwg](black.dwg) | [dxf](black.dxf) | [glb](black.glb) | 448 × 500 × 799 | 970 | 55 KB |
| wood | [skp](wood.skp) | [dwg](wood.dwg) | [dxf](wood.dxf) | [glb](wood.glb) | 448 × 500 × 799 | 970 | 132 KB |

```
python -m exkit build folding-chair width=450 seat_height=440 height=800 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `width` | 450 | 380–560 | width · 宽 |
| `seat_height` | 440 | 380–480 | seat height · 座高 |
| `height` | 800 | 700–950 | overall height · 总高 |
| `frame` | metal | #rrggbb or a name | frame · 框架 |
| `seat` | grey | #rrggbb or a name | seat · 座面 |

Fixed: Crossed tube frame.
