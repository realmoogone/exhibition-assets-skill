![wall showcase](../../drawings/showcase-wall.svg)

# wall showcase · 沿墙通柜

exhibition hall · museum shop · 展厅 · 文创店

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| standard | [skp](standard.skp) | [dwg](standard.dwg) | [dxf](standard.dxf) | [glb](standard.glb) | 4500 × 900 × 3000 | 206 | 78 KB |
| scroll | [skp](scroll.skp) | [dwg](scroll.dwg) | [dxf](scroll.dxf) | [glb](scroll.glb) | 7500 × 700 × 3000 | 218 | 80 KB |
| deep | [skp](deep.skp) | [dwg](deep.dwg) | [dxf](deep.dxf) | [glb](deep.glb) | 4500 × 1600 × 3000 | 232 | 83 KB |

```
python -m exkit build showcase-wall bays=3 bay_width=1500 depth=900 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `bays` | 3 | 1–20 | bays · 跨数 |
| `bay_width` | 1500 | 800–3000 | bay width · 单跨宽 |
| `depth` | 900 | 400–2000 | depth · 深 |
| `height` | 3000 | 2000–5000 | overall height · 总高 |
| `sill` | 600 | 100–1100 | deck height · 台面高 |
| `head` | 500 | 150–1200 | head height · 上檐高 |
| `step` | 0 | 0–500 | inner step height, 0 for none · 内部台阶高，0 为无 |
| `material` | dark | #rrggbb or a name | body · 柜体 |
| `lining` | fabric_warm | #rrggbb or a name | lining · 背板布 |

Fixed: Continuous glass front, joints line up with the bays.
