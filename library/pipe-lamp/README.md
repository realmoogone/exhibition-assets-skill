![pipe wall lamp](../../drawings/pipe-lamp.svg)

# pipe wall lamp · 水管灯

exhibition hall · restaurant · home · 展厅 · 餐厅 · 住宅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| two-bulb | [skp](two-bulb.skp) | [dwg](two-bulb.dwg) | [dxf](two-bulb.dxf) | [glb](two-bulb.glb) | 754 × 155 × 500 | 3,500 | 156 KB |
| single | [skp](single.skp) | [dwg](single.dwg) | [dxf](single.dxf) | [glb](single.glb) | 217 × 155 × 350 | 2,110 | 157 KB |
| long | [skp](long.skp) | [dwg](long.dwg) | [dxf](long.dxf) | [glb](long.glb) | 1827 × 155 × 400 | 6,108 | 156 KB |

```
python -m exkit build pipe-lamp width=700 height=500 diameter=34 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `width` | 700 | 200–2500 | width · 宽 |
| `height` | 500 | 150–1500 | height · 高 |
| `diameter` | 34 | 15–80 | pipe diameter · 管径 |
| `bulbs` | 2 | 1–5 | bulbs · 灯泡数 |
| `wheel` | true | true · false | valve wheel · 阀门手轮 |
| `material` | metal_black | #rrggbb or a name | material · 材质 |

Fixed: Fittings scale with the pipe; bulb points up or down.
