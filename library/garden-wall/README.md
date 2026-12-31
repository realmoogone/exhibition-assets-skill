![chinese garden wall](../../drawings/garden-wall.svg)

# chinese garden wall · 中式景墙

scene set · courtyard · entrance hall · 场景复原 · 庭院 · 序厅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| lattice | [skp](lattice.skp) | [dwg](lattice.dwg) | [dxf](lattice.dxf) | [glb](lattice.glb) | 6176 × 560 × 2689 | 2,428 | 105 KB |
| moon-windows | [skp](moon-windows.skp) | [dwg](moon-windows.dwg) | [dxf](moon-windows.dxf) | [glb](moon-windows.glb) | 6176 × 560 × 2689 | 2,734 | 127 KB |
| octagon | [skp](octagon.skp) | [dwg](octagon.dwg) | [dxf](octagon.dxf) | [glb](octagon.glb) | 6176 × 560 × 2689 | 2,248 | 106 KB |
| horse-head | [skp](horse-head.skp) | [dwg](horse-head.dwg) | [dxf](horse-head.dxf) | [glb](horse-head.glb) | 6258 × 560 × 4028 | 3,264 | 146 KB |
| plain | [skp](plain.skp) | [dwg](plain.dwg) | [dxf](plain.dxf) | [glb](plain.glb) | 6176 × 560 × 2689 | 1,960 | 99 KB |

```
python -m exkit build garden-wall length=6000 height=2400 thickness=240 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `length` | 6000 | 1500–12000 | length · 长 |
| `height` | 2400 | 1200–5000 | height · 高 |
| `thickness` | 240 | 150–600 | thickness · 厚 |
| `windows` | 3 | 0–12 | lattice windows · 漏窗数 |
| `window` | 700 | 300–1500 | window size · 窗宽 |
| `shape` | square | square · round · octagon | window shape · 窗形 |
| `top` | coping | coping · stepped | top: coping or stepped gable · 墙头：瓦顶、马头墙 |
| `base` | 300 | 0–800 | plinth height · 勒脚高 |
| `material` | white | #rrggbb or a name | material · 材质 |

Fixed: Coping follows the wall; windows are evenly spaced.
