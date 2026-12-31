![reception desk](../../drawings/reception-desk.svg)

# reception desk · 接待台

lounge · restaurant · office · 休息区 · 餐厅 · 办公

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| standard | [skp](standard.skp) | [dwg](standard.dwg) | [dxf](standard.dxf) | [glb](standard.glb) | 2400 × 750 × 1080 | 162 | 65 KB |
| accessible | [skp](accessible.skp) | [dwg](accessible.dwg) | [dxf](accessible.dxf) | [glb](accessible.glb) | 3600 × 750 × 1080 | 298 | 72 KB |
| wood | [skp](wood.skp) | [dwg](wood.dwg) | [dxf](wood.dxf) | [glb](wood.glb) | 2400 × 750 × 1080 | 162 | 134 KB |

```
python -m exkit build reception-desk length=2400 depth=750 height=1080 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `length` | 2400 | 1200–8000 | length · 长 |
| `depth` | 750 | 600–1200 | depth · 深 |
| `height` | 1080 | 900–1200 | public counter height · 外台高 |
| `accessible` | 0 | 0–1200 | accessible low section, 0 for none · 无障碍低位段长，0 为无 |
| `light` | true | true · false | toe light strip · 底部灯带 |
| `material` | white | #rrggbb or a name | material · 材质 |
| `top_material` | stone | #rrggbb or a name | top · 台面 |

Fixed: 1100 mm public side with a 750 mm staff shelf.
