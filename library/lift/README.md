![lift shaft and car](../../drawings/lift.svg)

# lift shaft and car · 电梯

lobby · multi-storey hall · 大堂 · 多层展厅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| panorama | [skp](panorama.skp) | [dwg](panorama.dwg) | [dxf](panorama.dxf) | [glb](panorama.glb) | 1600 × 1720 × 4500 | 784 | 32 KB |
| solid | [skp](solid.skp) | [dwg](solid.dwg) | [dxf](solid.dxf) | [glb](solid.glb) | 1600 × 1720 × 4500 | 452 | 31 KB |
| front | [skp](front.skp) | [dwg](front.dwg) | [dxf](front.dxf) | [glb](front.glb) | 1600 × 100 × 2800 | 206 | 17 KB |
| upper | [skp](upper.skp) | [dwg](upper.dwg) | [dxf](upper.dxf) | [glb](upper.glb) | 1600 × 1720 × 8000 | 976 | 32 KB |

```
python -m exkit build lift width=1600 depth=1700 height=4500 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `width` | 1600 | 1000–3000 | width · 井道宽 |
| `depth` | 1700 | 1000–3500 | depth · 井道深 |
| `height` | 4500 | 2400–12000 | shaft height · 井道高 |
| `door` | 900 | 700–1500 | door width · 门宽 |
| `type` | panorama | panorama · solid · front | type · 类型 |
| `car` | 0 | 0–9000 | car position · 轿厢位置 |
| `material` | metal | #rrggbb or a name | material · 材质 |

Fixed: Panorama version has glass on three sides.
