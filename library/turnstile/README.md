![turnstile](../../drawings/turnstile.svg)

# turnstile · 闸机

exhibition hall · entrance · 展厅 · 入口

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| three-lane | [skp](three-lane.skp) | [dwg](three-lane.dwg) | [dxf](three-lane.dxf) | [glb](three-lane.glb) | 2820 × 1400 × 1002 | 556 | 19 KB |
| single | [skp](single.skp) | [dwg](single.dwg) | [dxf](single.dxf) | [glb](single.glb) | 960 × 1400 × 1002 | 272 | 18 KB |
| high | [skp](high.skp) | [dwg](high.dwg) | [dxf](high.dxf) | [glb](high.glb) | 2820 × 1400 × 1600 | 556 | 19 KB |

```
python -m exkit build turnstile lanes=3 lane_width=600 wide_lane=true -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `lanes` | 3 | 1–12 | lanes · 通道数 |
| `lane_width` | 600 | 500–1000 | clear lane width · 通道净宽 |
| `wide_lane` | true | true · false | make the last lane 900 mm for access · 末道加宽至 900 无障碍 |
| `length` | 1400 | 900–2000 | housing length · 机身长 |
| `wing` | 900 | 400–1700 | wing height · 翼高 |
| `material` | metal | #rrggbb or a name | material · 材质 |

Fixed: 1000 mm housings, glass wings.
