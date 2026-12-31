![lounge armchair](../../drawings/armchair-lounge.svg)

# lounge armchair · 休闲单椅

lounge · lobby · restaurant · 休息区 · 大堂 · 餐厅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| standard | [skp](standard.skp) | [dwg](standard.dwg) | [dxf](standard.dxf) | [glb](standard.glb) | 744 × 756 × 824 | 648 | 185 KB |
| fabric | [skp](fabric.skp) | [dwg](fabric.dwg) | [dxf](fabric.dxf) | [glb](fabric.glb) | 744 × 756 × 824 | 648 | 203 KB |
| wide | [skp](wide.skp) | [dwg](wide.dwg) | [dxf](wide.dxf) | [glb](wide.glb) | 904 × 826 × 824 | 648 | 185 KB |

```
python -m exkit build armchair-lounge width=720 depth=780 seat_height=400 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `width` | 720 | 600–900 | width · 宽 |
| `depth` | 780 | 650–950 | depth · 深 |
| `seat_height` | 400 | 340–460 | seat height · 座高 |
| `height` | 800 | 650–1050 | overall height · 总高 |
| `material` | wood | #rrggbb or a name | material · 材质 |
| `fabric` | leather | #rrggbb or a name | upholstery · 软包 |

Fixed: Sloped seat and back angles, exposed side frames. Generic form.
