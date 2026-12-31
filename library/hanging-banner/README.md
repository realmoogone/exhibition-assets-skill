![hanging banners](../../drawings/hanging-banner.svg)

# hanging banners · 吊旗

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| single | [skp](single.skp) | [dwg](single.dwg) | [dxf](single.dxf) | [glb](single.glb) |
| row | [skp](row.skp) | [dwg](row.dwg) | [dxf](row.dxf) | [glb](row.glb) |
| layered | [skp](layered.skp) | [dwg](layered.dwg) | [dxf](layered.dxf) | [glb](layered.glb) |
| wide | [skp](wide.skp) | [dwg](wide.dwg) | [dxf](wide.dxf) | [glb](wide.glb) |

```
python -m exkit build hanging-banner width=900 height=3000 count=1 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `width` | 900 | 200–6000 | banner width · 幅宽 |
| `height` | 3000 | 300–9000 | banner height · 幅高 |
| `count` | 1 | 1–16 | count · 数量 |
| `spacing` | 1200 | 200–4000 | spacing · 间距 |
| `drop` | 500 | 0–6000 | drop · 吊挂高差 |
| `layers` | 1 | 1–6 | layers in depth · 前后层数 |
| `material` | paper | #rrggbb or a name | material · 材质 |

Fixed: Banners share one size; drop to the top rail is adjustable.
