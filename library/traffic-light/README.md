![traffic light](../../drawings/traffic-light.svg)

# traffic light · 红绿灯

courtyard · square · park · 庭院 · 广场 · 公园

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| single | [skp](single.skp) | [dwg](single.dwg) | [dxf](single.dxf) | [glb](single.glb) | 308 × 473 × 3000 | 848 | 59 KB |
| cross | [skp](cross.skp) | [dwg](cross.dwg) | [dxf](cross.dxf) | [glb](cross.glb) | 713 × 713 × 3000 | 2,822 | 60 KB |
| pedestrian | [skp](pedestrian.skp) | [dwg](pedestrian.dwg) | [dxf](pedestrian.dxf) | [glb](pedestrian.glb) | 308 × 473 × 3000 | 926 | 64 KB |
| model | [skp](model.skp) | [dwg](model.dwg) | [dxf](model.dxf) | [glb](model.glb) | 98 × 166 × 700 | 716 | 48 KB |

```
python -m exkit build traffic-light height=3000 heads=1 diameter=220 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `height` | 3000 | 600–6000 | height · 总高 |
| `heads` | 1 | 1–4 | heads · 灯组数 |
| `diameter` | 220 | 60–400 | lamp diameter · 灯径 |
| `pedestrian` | false | true · false | pedestrian signal · 行人灯 |
| `material` | metal_black | #rrggbb or a name | material · 材质 |

Fixed: Three lamps on one or more heads.
