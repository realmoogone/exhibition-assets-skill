![pouf](../../drawings/pouf.svg)

# pouf · 软凳墩

lounge · lobby · restaurant · 休息区 · 大堂 · 餐厅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| round | [skp](round.skp) | [dwg](round.dwg) | [dxf](round.dxf) | [glb](round.glb) | 500 × 500 × 400 | 254 | 96 KB |
| cube | [skp](cube.skp) | [dwg](cube.dwg) | [dxf](cube.dxf) | [glb](cube.glb) | 450 × 450 × 430 | 194 | 84 KB |
| beanbag | [skp](beanbag.skp) | [dwg](beanbag.dwg) | [dxf](beanbag.dxf) | [glb](beanbag.glb) | 950 × 950 × 750 | 326 | 104 KB |
| round-large | [skp](round-large.skp) | [dwg](round-large.dwg) | [dxf](round-large.dxf) | [glb](round-large.glb) | 900 × 900 × 400 | 254 | 96 KB |

```
python -m exkit build pouf shape=round size=500 height=400 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `shape` | round | round · square · beanbag | shape · 形状 |
| `size` | 500 | 300–1200 | diameter or side · 直径或边长 |
| `height` | 400 | 250–900 | height · 高 |
| `fabric` | fabric_warm | #rrggbb or a name | upholstery · 布料 |

Fixed: Soft rounded edges.
