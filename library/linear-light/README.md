![linear pendant](../../drawings/linear-light.svg)

# linear pendant · 长条吊灯

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| line | [skp](line.skp) | [dwg](line.dwg) | [dxf](line.dxf) | [glb](line.glb) |
| rectangle | [skp](rectangle.skp) | [dwg](rectangle.dwg) | [dxf](rectangle.dxf) | [glb](rectangle.glb) |
| ring | [skp](ring.skp) | [dwg](ring.dwg) | [dxf](ring.dxf) | [glb](ring.glb) |

```
python -m exkit build linear-light shape=line length=1500 width=800 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `shape` | line | line · rectangle · ring | shape · 形状 |
| `length` | 1500 | 300–12000 | length or diameter · 长或直径 |
| `width` | 800 | 200–6000 | rectangle width · 矩形宽 |
| `profile` | 50 | 20–150 | profile width · 型材宽 |
| `height` | 70 | 20–150 | profile height · 型材高 |
| `drop` | 800 | 100–6000 | drop · 吊高 |
| `material` | metal_black | #rrggbb or a name | material · 材质 |

Fixed: Extruded profile with a flush diffuser.
