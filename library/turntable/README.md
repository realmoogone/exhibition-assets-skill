![rotating platform](../../drawings/turntable.svg)

# rotating platform · 旋转展台

exhibition hall · museum shop · 展厅 · 文创店

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| car | [skp](car.skp) | [dwg](car.dwg) | [dxf](car.dxf) | [glb](car.glb) | 5620 × 5620 × 250 | 966 | 74 KB |
| product | [skp](product.skp) | [dwg](product.dwg) | [dxf](product.dxf) | [glb](product.glb) | 900 × 900 × 850 | 454 | 42 KB |
| stage | [skp](stage.skp) | [dwg](stage.dwg) | [dxf](stage.dxf) | [glb](stage.glb) | 4820 × 4820 × 450 | 1,990 | 137 KB |
| backdrop | [skp](backdrop.skp) | [dwg](backdrop.dwg) | [dxf](backdrop.dxf) | [glb](backdrop.glb) | 3670 × 4050 × 2600 | 1,176 | 90 KB |

```
python -m exkit build turntable diameter=3000 height=250 steps=1 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `diameter` | 3000 | 400–9000 | diameter · 直径 |
| `height` | 250 | 80–900 | height · 高 |
| `steps` | 1 | 0–4 | step rings · 踏步圈数 |
| `light` | true | true · false | light line · 灯带 |
| `backdrop` | false | true · false | curved backdrop · 弧形背板 |
| `material` | white | #rrggbb or a name | material · 材质 |

Fixed: Disc sits on a fixed base with one light line.
