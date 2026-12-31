![coat and umbrella stand](../../drawings/coat-rack.svg)

# coat and umbrella stand · 衣帽架与雨伞架

museum shop · office · home · 文创店 · 办公 · 住宅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| tree | [skp](tree.skp) | [dwg](tree.dwg) | [dxf](tree.dxf) | [glb](tree.glb) | 412 × 412 × 1700 | 1,466 | 162 KB |
| rail | [skp](rail.skp) | [dwg](rail.dwg) | [dxf](rail.dxf) | [glb](rail.glb) | 980 × 450 × 1727 | 728 | 99 KB |
| umbrella | [skp](umbrella.skp) | [dwg](umbrella.dwg) | [dxf](umbrella.dxf) | [glb](umbrella.glb) | 300 × 300 × 837 | 602 | 127 KB |

```
python -m exkit build coat-rack type=tree height=1700 width=900 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `type` | tree | tree · rail · umbrella | type · 类型 |
| `height` | 1700 | 400–2200 | height · 高 |
| `width` | 900 | 200–2400 | width · 宽 |
| `hooks` | 8 | 0–24 | hooks · 挂钩数 |
| `umbrellas` | 3 | 0–8 | umbrellas · 雨伞数 |
| `material` | metal_black | #rrggbb or a name | material · 材质 |

Fixed: Hooks are evenly spaced.
