![recycling bins](../../drawings/waste-bin.svg)

# recycling bins · 垃圾桶

scene set · shop window · 场景复原 · 橱窗

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| station | [skp](station.skp) | [dwg](station.dwg) | [dxf](station.dxf) | [glb](station.glb) | 810 × 410 × 1000 | 260 | 21 KB |
| four | [skp](four.skp) | [dwg](four.dwg) | [dxf](four.dxf) | [glb](four.glb) | 1610 × 410 × 1000 | 468 | 28 KB |
| round | [skp](round.skp) | [dwg](round.dwg) | [dxf](round.dxf) | [glb](round.glb) | 400 × 400 × 700 | 508 | 42 KB |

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
