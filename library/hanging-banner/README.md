![hanging banners](../../drawings/hanging-banner.svg)

# hanging banners · 吊旗

lobby · corridor · outdoor · 序厅 · 走廊 · 室外

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| single | [skp](single.skp) | [dwg](single.dwg) | [dxf](single.dxf) | [glb](single.glb) | 930 × 30 × 3540 | 158 | 17 KB |
| row | [skp](row.skp) | [dwg](row.dwg) | [dxf](row.dxf) | [glb](row.glb) | 5730 × 30 × 3540 | 790 | 17 KB |
| layered | [skp](layered.skp) | [dwg](layered.dwg) | [dxf](layered.dxf) | [glb](layered.glb) | 930 × 2130 × 3540 | 632 | 17 KB |
| wide | [skp](wide.skp) | [dwg](wide.dwg) | [dxf](wide.dxf) | [glb](wide.glb) | 4030 × 30 × 2040 | 158 | 17 KB |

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
