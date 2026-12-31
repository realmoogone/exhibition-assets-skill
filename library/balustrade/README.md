![balustrade](../../drawings/balustrade.svg)

# balustrade · 栏杆

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| bars | [skp](bars.skp) | [dwg](bars.dwg) | [dxf](bars.dxf) | [glb](bars.glb) |
| lattice | [skp](lattice.skp) | [dwg](lattice.dwg) | [dxf](lattice.dxf) | [glb](lattice.glb) |
| stone | [skp](stone.skp) | [dwg](stone.dwg) | [dxf](stone.dxf) | [glb](stone.glb) |
| cable | [skp](cable.skp) | [dwg](cable.dwg) | [dxf](cable.dxf) | [glb](cable.glb) |
| panel | [skp](panel.skp) | [dwg](panel.dwg) | [dxf](panel.dxf) | [glb](panel.glb) |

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
