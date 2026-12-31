![throw pillow](../../drawings/pillow.svg)

# throw pillow · 抱枕

lounge · hotel · home · 休息区 · 酒店 · 住宅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| single | [skp](single.skp) | [dwg](single.dwg) | [dxf](single.dxf) | [glb](single.glb) | 456 × 184 × 441 | 688 | 159 KB |
| row | [skp](row.skp) | [dwg](row.dwg) | [dxf](row.dxf) | [glb](row.glb) | 1338 × 184 × 441 | 2,064 | 160 KB |
| flat | [skp](flat.skp) | [dwg](flat.dwg) | [dxf](flat.dxf) | [glb](flat.glb) | 456 × 456 × 150 | 688 | 152 KB |
| lumbar | [skp](lumbar.skp) | [dwg](lumbar.dwg) | [dxf](lumbar.dxf) | [glb](lumbar.glb) | 607 × 168 × 315 | 688 | 160 KB |

```
python -m exkit build pillow width=450 height=450 thickness=150 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `width` | 450 | 200–1000 | width · 宽 |
| `height` | 450 | 200–1000 | height · 高 |
| `thickness` | 150 | 50–400 | thickness · 厚 |
| `lean` | 15 | 0–90 | lean in degrees · 后靠角 |
| `count` | 1 | 1–6 | count · 数量 |
| `fabric` | fabric_warm | #rrggbb or a name | material · 材质 |

Fixed: Full in the middle, edges drawn in, piped seam all round.
