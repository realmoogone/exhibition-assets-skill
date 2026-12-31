![recycling bins](../../drawings/waste-bin.svg)

# recycling bins · 垃圾桶

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| station | [skp](station.skp) | [dwg](station.dwg) | [dxf](station.dxf) | [glb](station.glb) |
| four | [skp](four.skp) | [dwg](four.dwg) | [dxf](four.dxf) | [glb](four.glb) |
| round | [skp](round.skp) | [dwg](round.dwg) | [dxf](round.dxf) | [glb](round.glb) |

```
python -m exkit build waste-bin compartments=2 width=400 height=1000 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `compartments` | 2 | 1–5 | compartments · 分类数 |
| `width` | 400 | 200–700 | compartment width · 单格宽 |
| `height` | 1000 | 300–1400 | height · 高 |
| `depth` | 400 | 200–600 | depth · 深 |
| `type` | station | station · round | type · 形式 |
| `material` | metal | #rrggbb or a name | material · 材质 |

Fixed: Compartments share one body.
