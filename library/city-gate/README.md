![city gate](../../drawings/city-gate.svg)

# city gate · 城门楼

scene set · courtyard · entrance hall · 场景复原 · 庭院 · 序厅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| with-tower | [skp](with-tower.skp) | [dwg](with-tower.dwg) | [dxf](with-tower.dxf) | [glb](with-tower.glb) | 14160 × 7163 × 10940 | 16,254 | 566 KB |
| wall-only | [skp](wall-only.skp) | [dwg](wall-only.dwg) | [dxf](wall-only.dxf) | [glb](wall-only.glb) | 14160 × 7160 × 6170 | 917 | 90 KB |
| stage-set | [skp](stage-set.skp) | [dwg](stage-set.dwg) | [dxf](stage-set.dxf) | [glb](stage-set.glb) | 8160 × 2560 × 4370 | 657 | 89 KB |

```
python -m exkit build city-gate length=14000 height=5000 depth=7000 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `length` | 14000 | 4000–40000 | wall length · 墙长 |
| `height` | 5000 | 2400–12000 | wall height · 墙高 |
| `depth` | 7000 | 2000–14000 | wall depth · 墙厚 |
| `opening` | 3200 | 1200–8000 | gate width · 门洞宽 |
| `tower` | true | true · false | tower · 城楼 |
| `merlons` | true | true · false | battlements · 垛口 |
| `material` | grey | #rrggbb or a name | material · 材质 |

Fixed: Wall leans in slightly; arch is a true half circle. Tower is the timber hall.
