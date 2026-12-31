![flute stand](../../drawings/flute-stand.svg)

# flute stand · 笛箫架

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| six | [skp](six.skp) | [dwg](six.dwg) | [dxf](six.dxf) | [glb](six.glb) |
| single | [skp](single.skp) | [dwg](single.dwg) | [dxf](single.dxf) | [glb](single.glb) |
| wide | [skp](wide.skp) | [dwg](wide.dwg) | [dxf](wide.dxf) | [glb](wide.glb) |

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
