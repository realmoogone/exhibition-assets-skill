![flute stand](../../drawings/flute-stand.svg)

# flute stand · 笛箫架

music gallery · scene set · stage · 音乐展厅 · 场景复原 · 舞台

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| six | [skp](six.skp) | [dwg](six.dwg) | [dxf](six.dxf) | [glb](six.glb) | 620 × 220 × 830 | 1,508 | 156 KB |
| single | [skp](single.skp) | [dwg](single.dwg) | [dxf](single.dxf) | [glb](single.glb) | 170 × 220 × 830 | 338 | 100 KB |
| wide | [skp](wide.skp) | [dwg](wide.dwg) | [dxf](wide.dxf) | [glb](wide.glb) | 1180 × 220 × 830 | 2,444 | 201 KB |

```
python -m exkit build flute-stand flutes=6 length=800 spacing=90 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `flutes` | 6 | 1–16 | flutes · 数量 |
| `length` | 800 | 200–1200 | longest flute · 最长笛长 |
| `spacing` | 90 | 50–250 | spacing · 间距 |
| `material` | bamboo | #rrggbb or a name | material · 材质 |

Fixed: Flutes get shorter from left to right.
