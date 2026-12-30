![floor lamp](../../drawings/floor-lamp.svg)

# floor lamp · 落地灯

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| tripod | [skp](tripod.skp) | [dwg](tripod.dwg) | [dxf](tripod.dxf) | [glb](tripod.glb) |
| studio | [skp](studio.skp) | [dwg](studio.dwg) | [dxf](studio.dxf) | [glb](studio.glb) |
| column | [skp](column.skp) | [dwg](column.dwg) | [dxf](column.dxf) | [glb](column.glb) |

```
python -m exkit build floor-lamp height=1600 base=tripod head=drum -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `height` | 1600 | 900–2400 | height · 高 |
| `base` | tripod | tripod · column | base · 底座 |
| `head` | drum | drum · studio | head · 灯头 |
| `diameter` | 400 | 150–700 | shade diameter · 灯罩直径 |
| `material` | wood | #rrggbb or a name | stand · 支架 |
| `shade` | light | #rrggbb or a name | shade · 灯罩 |

Fixed: Drum or studio head on a tripod or column.
