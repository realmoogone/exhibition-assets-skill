![bollards](../../drawings/bollard.svg)

# bollards · 隔离柱

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| posts | [skp](posts.skp) | [dwg](posts.dwg) | [dxf](posts.dxf) | [glb](posts.glb) |
| light | [skp](light.skp) | [dwg](light.dwg) | [dxf](light.dxf) | [glb](light.glb) |
| sphere | [skp](sphere.skp) | [dwg](sphere.dwg) | [dxf](sphere.dxf) | [glb](sphere.glb) |
| chain | [skp](chain.skp) | [dwg](chain.dwg) | [dxf](chain.dxf) | [glb](chain.glb) |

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
