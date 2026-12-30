![rectangular table](../../drawings/table-rect.svg)

# rectangular table · 长方桌

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| dining | [skp](dining.skp) | [dwg](dining.dwg) | [dxf](dining.dxf) | [glb](dining.glb) |
| meeting | [skp](meeting.skp) | [dwg](meeting.dwg) | [dxf](meeting.dxf) | [glb](meeting.glb) |
| a-frame | [skp](a-frame.skp) | [dwg](a-frame.dwg) | [dxf](a-frame.dxf) | [glb](a-frame.glb) |
| solid | [skp](solid.skp) | [dwg](solid.dwg) | [dxf](solid.dxf) | [glb](solid.glb) |
| high | [skp](high.skp) | [dwg](high.dwg) | [dxf](high.dxf) | [glb](high.glb) |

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
