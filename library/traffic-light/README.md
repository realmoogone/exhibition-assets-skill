![traffic light](../../drawings/traffic-light.svg)

# traffic light · 红绿灯

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| single | [skp](single.skp) | [dwg](single.dwg) | [dxf](single.dxf) | [glb](single.glb) |
| cross | [skp](cross.skp) | [dwg](cross.dwg) | [dxf](cross.dxf) | [glb](cross.glb) |
| pedestrian | [skp](pedestrian.skp) | [dwg](pedestrian.dwg) | [dxf](pedestrian.dxf) | [glb](pedestrian.glb) |
| model | [skp](model.skp) | [dwg](model.dwg) | [dxf](model.dxf) | [glb](model.glb) |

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
