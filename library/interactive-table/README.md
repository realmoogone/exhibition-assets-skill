![interactive touch table](../../drawings/interactive-table.svg)

# interactive touch table · 互动触控桌

exhibition hall · lobby · meeting room · 展厅 · 序厅 · 会议室

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| single | [skp](single.skp) | [dwg](single.dwg) | [dxf](single.dxf) | [glb](single.glb) | 1558 × 929 × 800 | 132 | 17 KB |
| long | [skp](long.skp) | [dwg](long.dwg) | [dxf](long.dxf) | [glb](long.glb) | 3781 × 806 × 800 | 144 | 17 KB |
| tilted | [skp](tilted.skp) | [dwg](tilted.dwg) | [dxf](tilted.dxf) | [glb](tilted.glb) | 1558 × 897 × 1115 | 132 | 16 KB |
| column | [skp](column.skp) | [dwg](column.dwg) | [dxf](column.dxf) | [glb](column.glb) | 1079 × 659 × 800 | 300 | 29 KB |

```
python -m exkit build interactive-table diagonal=1650 tiles=1 height=800 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `diagonal` | 1650 | 600–2800 | screen diagonal · 屏幕对角线 |
| `tiles` | 1 | 1–4 | screens · 拼屏数 |
| `height` | 800 | 450–1100 | height · 台高 |
| `tilt` | 0 | 0–30 | tilt · 倾角（度） |
| `base` | box | box · slab · column | base · 底座 |
| `material` | white | #rrggbb or a name | material · 材质 |

Fixed: Screen keeps a 16:9 ratio per tile.
