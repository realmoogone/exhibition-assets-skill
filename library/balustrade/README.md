![balustrade](../../drawings/balustrade.svg)

# balustrade · 栏杆

exhibition hall · entrance · 展厅 · 入口

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| bars | [skp](bars.skp) | [dwg](bars.dwg) | [dxf](bars.dxf) | [glb](bars.glb) | 3000 × 50 × 1050 | 806 | 14 KB |
| lattice | [skp](lattice.skp) | [dwg](lattice.dwg) | [dxf](lattice.dxf) | [glb](lattice.glb) | 3000 × 90 × 1050 | 1,118 | 101 KB |
| stone | [skp](stone.skp) | [dwg](stone.dwg) | [dxf](stone.dxf) | [glb](stone.glb) | 3018 × 198 × 1190 | 644 | 126 KB |
| cable | [skp](cable.skp) | [dwg](cable.dwg) | [dxf](cable.dxf) | [glb](cable.glb) | 3000 × 50 × 1050 | 830 | 14 KB |
| panel | [skp](panel.skp) | [dwg](panel.dwg) | [dxf](panel.dxf) | [glb](panel.glb) | 3000 × 70 × 1050 | 182 | 11 KB |

```
python -m exkit build balustrade length=3000 height=1050 style=bars -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `length` | 3000 | 500–12000 | length · 长 |
| `height` | 1050 | 500–1500 | height · 高 |
| `style` | bars | bars · lattice · stone · cable · panel | style · 样式 |
| `bay` | 1200 | 500–2400 | post spacing · 柱距 |
| `material` | wood_dark | #rrggbb or a name | material · 材质 |

Fixed: Posts at both ends and at even bays.
