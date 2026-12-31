![bracket set](../../drawings/dougong.svg)

# bracket set · 斗拱

scene set · courtyard · entrance hall · 场景复原 · 庭院 · 序厅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| three | [skp](three.skp) | [dwg](three.dwg) | [dxf](three.dxf) | [glb](three.glb) | 948 × 948 × 732 | 940 | 109 KB |
| single | [skp](single.skp) | [dwg](single.dwg) | [dxf](single.dxf) | [glb](single.glb) | 492 × 492 × 456 | 368 | 90 KB |
| five | [skp](five.skp) | [dwg](five.dwg) | [dxf](five.dxf) | [glb](five.glb) | 1404 × 1404 × 1008 | 1,512 | 129 KB |
| corner | [skp](corner.skp) | [dwg](corner.dwg) | [dxf](corner.dxf) | [glb](corner.glb) | 948 × 948 × 732 | 1,660 | 125 KB |
| wall | [skp](wall.skp) | [dwg](wall.dwg) | [dxf](wall.dxf) | [glb](wall.glb) | 720 × 180 × 498 | 390 | 88 KB |
| painted | [skp](painted.skp) | [dwg](painted.dwg) | [dxf](painted.dxf) | [glb](painted.glb) | 948 × 948 × 732 | 940 | 24 KB |

```
python -m exkit build dougong module=60 tiers=3 arms=cross -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `module` | 60 | 20–200 | module · 斗口 |
| `tiers` | 3 | 1–7 | tiers · 层数 |
| `arms` | cross | cross · front · corner | arm directions · 出拱方向 |
| `beam` | true | true · false | top beam · 托枋 |
| `material` | wood_dark | #rrggbb or a name | material · 材质 |

Fixed: Block and arm sizes follow the module. A teaching form, not a survey of a real building.
