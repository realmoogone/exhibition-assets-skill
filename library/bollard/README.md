![bollards](../../drawings/bollard.svg)

# bollards · 隔离柱

exhibition hall · entrance · 展厅 · 入口

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| posts | [skp](posts.skp) | [dwg](posts.dwg) | [dxf](posts.dxf) | [glb](posts.glb) | 3757 × 157 × 900 | 1,128 | 25 KB |
| light | [skp](light.skp) | [dwg](light.dwg) | [dxf](light.dxf) | [glb](light.glb) | 3740 × 139 × 700 | 856 | 25 KB |
| sphere | [skp](sphere.skp) | [dwg](sphere.dwg) | [dxf](sphere.dxf) | [glb](sphere.glb) | 4050 × 450 × 439 | 1,672 | 206 KB |
| chain | [skp](chain.skp) | [dwg](chain.dwg) | [dxf](chain.dxf) | [glb](chain.glb) | 3757 × 157 × 900 | 1,470 | 36 KB |

```
python -m exkit build bollard count=4 height=900 diameter=140 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `count` | 4 | 1–20 | count · 数量 |
| `height` | 900 | 200–1400 | height · 高 |
| `diameter` | 140 | 60–600 | diameter · 直径 |
| `spacing` | 1200 | 400–3000 | spacing · 间距 |
| `style` | post | post · light · sphere · chain | style · 样式 |
| `material` | metal | #rrggbb or a name | material · 材质 |

Fixed: Posts are evenly spaced.
