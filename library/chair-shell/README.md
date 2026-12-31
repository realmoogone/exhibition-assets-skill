![shell chair](../../drawings/chair-shell.svg)

# shell chair · 壳体椅

lounge · lobby · restaurant · 休息区 · 大堂 · 餐厅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| wood | [skp](wood.skp) | [dwg](wood.dwg) | [dxf](wood.dxf) | [glb](wood.glb) | 477 × 456 × 830 | 1,019 | 166 KB |
| wire | [skp](wire.skp) | [dwg](wire.dwg) | [dxf](wire.dxf) | [glb](wire.glb) | 477 × 456 × 830 | 988 | 66 KB |
| sled | [skp](sled.skp) | [dwg](sled.dwg) | [dxf](sled.dxf) | [glb](sled.glb) | 477 × 456 × 830 | 492 | 42 KB |
| pedestal | [skp](pedestal.skp) | [dwg](pedestal.dwg) | [dxf](pedestal.dxf) | [glb](pedestal.glb) | 480 × 480 × 830 | 562 | 47 KB |
| bar | [skp](bar.skp) | [dwg](bar.dwg) | [dxf](bar.dxf) | [glb](bar.glb) | 477 × 456 × 970 | 988 | 64 KB |
| armchair | [skp](armchair.skp) | [dwg](armchair.dwg) | [dxf](armchair.dxf) | [glb](armchair.glb) | 477 × 456 × 830 | 1,213 | 240 KB |
| meeting | [skp](meeting.skp) | [dwg](meeting.dwg) | [dxf](meeting.dxf) | [glb](meeting.glb) | 536 × 513 × 830 | 810 | 46 KB |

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
