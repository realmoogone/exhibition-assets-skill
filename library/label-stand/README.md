![label stand](../../drawings/label-stand.svg)

# label stand · 说明牌

lobby · corridor · outdoor · 序厅 · 走廊 · 室外

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| a3 | [skp](a3.skp) | [dwg](a3.dwg) | [dxf](a3.dxf) | [glb](a3.glb) | 420 × 260 × 1128 | 104 | 14 KB |
| wide | [skp](wide.skp) | [dwg](wide.dwg) | [dxf](wide.dxf) | [glb](wide.glb) | 900 × 260 × 1128 | 130 | 14 KB |
| upright | [skp](upright.skp) | [dwg](upright.dwg) | [dxf](upright.dxf) | [glb](upright.glb) | 420 × 260 × 1382 | 104 | 14 KB |

```
python -m exkit build label-stand width=420 panel=297 height=950 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `width` | 420 | 150–1200 | panel width · 牌宽 |
| `panel` | 297 | 100–800 | panel height · 牌高 |
| `height` | 950 | 500–1300 | front edge height · 前沿高 |
| `tilt` | 35 | 0–75 | tilt in degrees, 0 is flat · 倾角（度，0 为水平） |
| `posts` | 1 | 1–2 | posts · 立杆数 |
| `material` | metal_black | #rrggbb or a name | material · 材质 |
| `face` | white | #rrggbb or a name | face · 牌面 |

Fixed: Reading face tilted, base plate kept low.
