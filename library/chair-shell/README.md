![shell chair](../../drawings/chair-shell.svg)

# shell chair · 壳体椅

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| wood | [skp](wood.skp) | [dwg](wood.dwg) | [dxf](wood.dxf) | [glb](wood.glb) |
| wire | [skp](wire.skp) | [dwg](wire.dwg) | [dxf](wire.dxf) | [glb](wire.glb) |
| sled | [skp](sled.skp) | [dwg](sled.dwg) | [dxf](sled.dxf) | [glb](sled.glb) |
| pedestal | [skp](pedestal.skp) | [dwg](pedestal.dwg) | [dxf](pedestal.dxf) | [glb](pedestal.glb) |
| bar | [skp](bar.skp) | [dwg](bar.dwg) | [dxf](bar.dxf) | [glb](bar.glb) |
| armchair | [skp](armchair.skp) | [dwg](armchair.dwg) | [dxf](armchair.dxf) | [glb](armchair.glb) |
| meeting | [skp](meeting.skp) | [dwg](meeting.dwg) | [dxf](meeting.dxf) | [glb](meeting.glb) |

```
python -m exkit build chair-shell width=480 seat=450 back=380 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `width` | 480 | 350–700 | width · 宽 |
| `seat` | 450 | 300–800 | seat height · 座高 |
| `back` | 380 | 200–800 | back height · 靠背高 |
| `arms` | false | true · false | raised sides · 扶手翼 |
| `base` | wood | wood · wire · sled · pedestal · star | base · 椅脚 |
| `pad` | false | true · false | seat pad · 坐垫 |
| `shell` | white | #rrggbb or a name | shell · 壳体 |
| `material` | wood | #rrggbb or a name | base material · 椅脚材质 |

Fixed: Generic one-piece shell, not a copy of a named design.
