![storeyed tower](../../drawings/pagoda.svg)

# storeyed tower · 阁楼 / 塔

scene set · courtyard · entrance hall · 场景复原 · 庭院 · 序厅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| three-storey | [skp](three-storey.skp) | [dwg](three-storey.dwg) | [dxf](three-storey.dxf) | [glb](three-storey.glb) | 7408 × 7469 × 13130 | 9,247 | 616 KB |
| belvedere | [skp](belvedere.skp) | [dwg](belvedere.dwg) | [dxf](belvedere.dxf) | [glb](belvedere.glb) | 8871 × 8946 × 10697 | 5,932 | 480 KB |
| five-storey | [skp](five-storey.skp) | [dwg](five-storey.dwg) | [dxf](five-storey.dxf) | [glb](five-storey.glb) | 6823 × 6878 × 18966 | 15,769 | 881 KB |
| dark | [skp](dark.skp) | [dwg](dark.dwg) | [dxf](dark.dxf) | [glb](dark.glb) | 7408 × 7469 × 13130 | 9,247 | 691 KB |

```
python -m exkit build pagoda width=5000 tiers=3 storey=3000 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `width` | 5000 | 1800–12000 | ground width · 底层面宽 |
| `tiers` | 3 | 1–9 | storeys · 层数 |
| `storey` | 3000 | 1800–5000 | ground storey height · 底层层高 |
| `taper` | 14 | 0–25 | step-in per storey in percent · 每层收分百分比 |
| `base` | 500 | 0–1500 | base height · 台基高 |
| `material` | red | #rrggbb or a name | material · 材质 |

Fixed: Every storey steps in evenly; roofs follow each storey.
