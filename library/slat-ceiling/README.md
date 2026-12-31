![slat ceiling](../../drawings/slat-ceiling.svg)

# slat ceiling · 格栅吊顶

exhibition hall · office · shop · 展厅 · 办公 · 商店

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| standard | [skp](standard.skp) | [dwg](standard.dwg) | [dxf](standard.dxf) | [glb](standard.glb) | 2400 × 3600 × 300 | 1,120 | 85 KB |
| wave | [skp](wave.skp) | [dwg](wave.dwg) | [dxf](wave.dxf) | [glb](wave.glb) | 2400 × 3600 × 900 | 2,104 | 95 KB |
| dense | [skp](dense.skp) | [dwg](dense.dwg) | [dxf](dense.dxf) | [glb](dense.glb) | 2400 × 3600 × 300 | 1,484 | 86 KB |

```
python -m exkit build slat-ceiling length=3600 width=2400 slat_width=40 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `length` | 3600 | 600–20000 | slat length · 条长 |
| `width` | 2400 | 600–20000 | layout width · 排布宽 |
| `slat_width` | 40 | 15–150 | slat width · 条宽 |
| `slat_height` | 100 | 20–400 | slat height · 条高 |
| `pitch` | 150 | 40–600 | centre spacing · 中距 |
| `drop` | 300 | 60–2000 | drop to underside · 吊顶完成面下沉 |
| `wave` | 0 | 0–800 | wave height, 0 for flat · 波浪起伏高，0 为平 |
| `material` | wood | #rrggbb or a name | material · 材质 |

Fixed: Carriers every 1200 mm at most.
