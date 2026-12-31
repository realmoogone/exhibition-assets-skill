![camera](../../drawings/camera.svg)

# camera · 相机

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| slr | [skp](slr.skp) | [dwg](slr.dwg) | [dxf](slr.dxf) | [glb](slr.glb) |
| rangefinder | [skp](rangefinder.skp) | [dwg](rangefinder.dwg) | [dxf](rangefinder.dxf) | [glb](rangefinder.glb) |
| box | [skp](box.skp) | [dwg](box.dwg) | [dxf](box.dxf) | [glb](box.glb) |
| telephoto | [skp](telephoto.skp) | [dwg](telephoto.dwg) | [dxf](telephoto.dxf) | [glb](telephoto.glb) |
| giant | [skp](giant.skp) | [dwg](giant.dwg) | [dxf](giant.dxf) | [glb](giant.glb) |

```
python -m exkit build camera type=slr width=140 lens=70 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `type` | slr | slr · rangefinder · box | type · 机型 |
| `width` | 140 | 60–1200 | body width · 机身宽 |
| `lens` | 70 | 10–800 | lens length · 镜头长 |
| `strap` | false | true · false | strap lugs · 背带环 |
| `material` | metal_black | #rrggbb or a name | material · 材质 |

Fixed: Generic body with no brand; lens length is adjustable.
