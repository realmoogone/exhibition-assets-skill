![stage light](../../drawings/stage-light.svg)

# stage light · 舞台灯

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| film | [skp](film.skp) | [dwg](film.dwg) | [dxf](film.dxf) | [glb](film.glb) |
| floor | [skp](floor.skp) | [dwg](floor.dwg) | [dxf](floor.dxf) | [glb](floor.glb) |
| plain | [skp](plain.skp) | [dwg](plain.dwg) | [dxf](plain.dxf) | [glb](plain.glb) |

```
python -m exkit build stage-light height=1800 diameter=260 tilt=15 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `height` | 1800 | 500–4000 | lamp height · 灯高 |
| `diameter` | 260 | 100–800 | lamp diameter · 灯径 |
| `tilt` | 15 | -45–90 | downward tilt · 俯角（度） |
| `doors` | true | true · false | barn doors · 遮光板 |
| `stand` | tripod | tripod · floor | stand · 支架 |
| `material` | metal_black | #rrggbb or a name | material · 材质 |

Fixed: Lamp head aims with the tilt; barn doors follow the lens.
