![VR headset](../../drawings/vr-headset.svg)

# VR headset · VR 头显

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| stand | [skp](stand.skp) | [dwg](stand.dwg) | [dxf](stand.dxf) | [glb](stand.glb) |
| controllers | [skp](controllers.skp) | [dwg](controllers.dwg) | [dxf](controllers.dxf) | [glb](controllers.glb) |
| loose | [skp](loose.skp) | [dwg](loose.dwg) | [dxf](loose.dxf) | [glb](loose.glb) |

```
python -m exkit build vr-headset width=190 strap=true controllers=false -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `width` | 190 | 120–800 | width · 宽 |
| `strap` | true | true · false | strap · 头带 |
| `controllers` | false | true · false | controllers · 手柄 |
| `stand` | true | true · false | stand · 展示架 |
| `material` | white | #rrggbb or a name | material · 材质 |

Fixed: Generic visor with no brand; optional display head.
