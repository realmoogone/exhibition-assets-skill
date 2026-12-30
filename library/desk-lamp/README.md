![table lamp](../../drawings/desk-lamp.svg)

# table lamp · 台灯

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| shade | [skp](shade.skp) | [dwg](shade.dwg) | [dxf](shade.dxf) | [glb](shade.glb) |
| task | [skp](task.skp) | [dwg](task.dwg) | [dxf](task.dxf) | [glb](task.glb) |

```
python -m exkit build desk-lamp style=shade height=500 diameter=300 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `style` | shade | shade · arm | form: shade or jointed arm · 形式：罩灯、摇臂 |
| `height` | 500 | 250–900 | height · 高 |
| `diameter` | 300 | 100–600 | shade diameter · 灯罩直径 |
| `body` | ceramic | #rrggbb or a name | body · 灯体 |
| `shade` | paper | #rrggbb or a name | shade · 灯罩 |

Fixed: Generic forms.
