![coat and umbrella stand](../../drawings/coat-rack.svg)

# coat and umbrella stand · 衣帽架与雨伞架

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| tree | [skp](tree.skp) | [dwg](tree.dwg) | [dxf](tree.dxf) | [glb](tree.glb) |
| rail | [skp](rail.skp) | [dwg](rail.dwg) | [dxf](rail.dxf) | [glb](rail.glb) |
| umbrella | [skp](umbrella.skp) | [dwg](umbrella.dwg) | [dxf](umbrella.dxf) | [glb](umbrella.glb) |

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
