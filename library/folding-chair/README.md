![folding chair](../../drawings/folding-chair.svg)

# folding chair · 折叠椅

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| grey | [skp](grey.skp) | [dwg](grey.dwg) | [dxf](grey.dxf) | [glb](grey.glb) |
| black | [skp](black.skp) | [dwg](black.dwg) | [dxf](black.dxf) | [glb](black.glb) |
| wood | [skp](wood.skp) | [dwg](wood.dwg) | [dxf](wood.dxf) | [glb](wood.glb) |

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
