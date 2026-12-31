![queue barrier](../../drawings/stanchion.svg)

# queue barrier · 一米线

exhibition hall · entrance · 展厅 · 入口

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| belt | [skp](belt.skp) | [dwg](belt.dwg) | [dxf](belt.dxf) | [glb](belt.glb) | 4820 × 320 × 950 | 1,466 | 35 KB |
| rope | [skp](rope.skp) | [dwg](rope.dwg) | [dxf](rope.dxf) | [glb](rope.glb) | 4820 × 320 × 950 | 1,862 | 55 KB |
| museum-wire | [skp](museum-wire.skp) | [dwg](museum-wire.dwg) | [dxf](museum-wire.dxf) | [glb](museum-wire.glb) | 3780 × 179 × 450 | 974 | 26 KB |
| snake | [skp](snake.skp) | [dwg](snake.dwg) | [dxf](snake.dxf) | [glb](snake.glb) | 4820 × 2320 × 950 | 4,410 | 36 KB |

```
python -m exkit build stanchion posts=4 spacing=1500 height=950 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `posts` | 4 | 1–30 | posts · 杆数 |
| `spacing` | 1500 | 600–2500 | spacing · 间距 |
| `height` | 950 | 400–1100 | height · 高 |
| `style` | belt | belt · rope · wire | style · 样式 |
| `turn` | 0 | 0–10 | fold the line after this many spans, 0 for straight · 每几段折返，0 为直线 |
| `row_gap` | 1000 | 600–2000 | gap between folded rows · 折返间距 |
| `material` | metal | #rrggbb or a name | material · 材质 |

Fixed: 1 m posts on a weighted base.
