![VR headset](../../drawings/vr-headset.svg)

# VR headset · VR 头显

exhibition hall · lobby · meeting room · 展厅 · 序厅 · 会议室

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| stand | [skp](stand.skp) | [dwg](stand.dwg) | [dxf](stand.dxf) | [glb](stand.glb) | 209 × 245 × 376 | 685 | 116 KB |
| controllers | [skp](controllers.skp) | [dwg](controllers.dwg) | [dxf](controllers.dxf) | [glb](controllers.glb) | 486 × 245 × 376 | 1,569 | 147 KB |
| loose | [skp](loose.skp) | [dwg](loose.dwg) | [dxf](loose.dxf) | [glb](loose.glb) | 190 × 245 × 138 | 311 | 88 KB |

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
