![stage light](../../drawings/stage-light.svg)

# stage light · 舞台灯

exhibition hall · restaurant · home · 展厅 · 餐厅 · 住宅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| film | [skp](film.skp) | [dwg](film.dwg) | [dxf](film.dxf) | [glb](film.glb) | 751 × 742 × 1940 | 876 | 66 KB |
| floor | [skp](floor.skp) | [dwg](floor.dwg) | [dxf](floor.dxf) | [glb](floor.glb) | 413 × 527 × 702 | 556 | 50 KB |
| plain | [skp](plain.skp) | [dwg](plain.dwg) | [dxf](plain.dxf) | [glb](plain.glb) | 751 × 652 × 1964 | 828 | 65 KB |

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
