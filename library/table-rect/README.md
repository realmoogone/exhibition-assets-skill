![rectangular table](../../drawings/table-rect.svg)

# rectangular table · 长方桌

lounge · restaurant · office · 休息区 · 餐厅 · 办公

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| dining | [skp](dining.skp) | [dwg](dining.dwg) | [dxf](dining.dxf) | [glb](dining.glb) | 1600 × 800 × 750 | 182 | 77 KB |
| meeting | [skp](meeting.skp) | [dwg](meeting.dwg) | [dxf](meeting.dxf) | [glb](meeting.glb) | 3600 × 1200 × 750 | 140 | 76 KB |
| a-frame | [skp](a-frame.skp) | [dwg](a-frame.dwg) | [dxf](a-frame.dxf) | [glb](a-frame.glb) | 1600 × 800 × 750 | 260 | 101 KB |
| solid | [skp](solid.skp) | [dwg](solid.dwg) | [dxf](solid.dxf) | [glb](solid.glb) | 1600 × 800 × 750 | 78 | 78 KB |
| high | [skp](high.skp) | [dwg](high.dwg) | [dxf](high.dxf) | [glb](high.glb) | 1800 × 600 × 1050 | 182 | 77 KB |

```
python -m exkit build table-rect length=1600 depth=800 height=750 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `length` | 1600 | 600–6000 | length · 长 |
| `depth` | 800 | 400–1600 | depth · 深 |
| `height` | 750 | 400–1100 | height · 高 |
| `top` | 30 | 12–80 | top thickness · 台面厚 |
| `legs` | four | four · frame · a-frame · panel | leg style · 腿型 |
| `overhang` | 80 | 0–400 | end overhang · 台面出挑 |
| `top_material` | wood | #rrggbb or a name | top · 台面 |
| `leg_material` | metal_black | #rrggbb or a name | legs · 腿 |

Fixed: Legs never wider than the top; long tables get extra supports by themselves.
