![lattice screen](../../drawings/lattice-screen.svg)

# lattice screen · 窗棂隔断

exhibition hall · tea room · office · 展厅 · 茶室 · 办公

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| grid | [skp](grid.skp) | [dwg](grid.dwg) | [dxf](grid.dxf) | [glb](grid.glb) | 2398 × 50 × 2400 | 1,968 | 102 KB |
| stepped | [skp](stepped.skp) | [dwg](stepped.dwg) | [dxf](stepped.dxf) | [glb](stepped.glb) | 2398 × 50 × 2400 | 2,176 | 135 KB |
| diagonal | [skp](diagonal.skp) | [dwg](diagonal.dwg) | [dxf](diagonal.dxf) | [glb](diagonal.glb) | 2398 × 50 × 2400 | 3,480 | 133 KB |
| lantern | [skp](lantern.skp) | [dwg](lantern.dwg) | [dxf](lantern.dxf) | [glb](lantern.glb) | 2398 × 50 × 2400 | 2,592 | 119 KB |
| bars | [skp](bars.skp) | [dwg](bars.dwg) | [dxf](bars.dxf) | [glb](bars.glb) | 2398 × 50 × 2400 | 880 | 88 KB |
| window | [skp](window.skp) | [dwg](window.dwg) | [dxf](window.dxf) | [glb](window.glb) | 1198 × 50 × 1200 | 648 | 83 KB |

```
python -m exkit build lattice-screen panels=4 panel_width=600 height=2400 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `panels` | 4 | 1–16 | panels · 扇数 |
| `panel_width` | 600 | 300–1500 | panel width · 单扇宽 |
| `height` | 2400 | 600–4500 | height · 高 |
| `pattern` | grid | grid · bubu · diagonal · wan · ladder | pattern: grid, stepped, diagonal, lantern frame, bars · 花型：方格、步步锦、斜格、灯笼框、直棂 |
| `cell` | 120 | 50–400 | cell size · 格距 |
| `bar` | 18 | 8–40 | bar width · 棂条宽 |
| `frame` | 50 | 25–120 | frame width · 边框宽 |
| `skirt` | 600 | 0–1200 | solid lower panel, 0 for none · 裙板高，0 为无 |
| `material` | wood_dark | #rrggbb or a name | material · 材质 |

Fixed: Bars share one thickness; traditional geometric patterns.
