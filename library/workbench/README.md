![craftsman's workbench](../../drawings/workbench.svg)

# craftsman's workbench · 木工台

lounge · restaurant · office · 休息区 · 餐厅 · 办公

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| with-tools | [skp](with-tools.skp) | [dwg](with-tools.dwg) | [dxf](with-tools.dxf) | [glb](with-tools.glb) | 1800 × 848 × 960 | 1,046 | 284 KB |
| plain | [skp](plain.skp) | [dwg](plain.dwg) | [dxf](plain.dxf) | [glb](plain.glb) | 1800 × 697 × 850 | 494 | 111 KB |
| long | [skp](long.skp) | [dwg](long.dwg) | [dxf](long.dxf) | [glb](long.glb) | 2800 × 848 × 960 | 1,046 | 219 KB |

```
python -m exkit build workbench length=1800 depth=700 height=850 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `length` | 1800 | 900–4000 | length · 长 |
| `depth` | 700 | 400–1200 | depth · 深 |
| `height` | 850 | 600–1100 | height · 高 |
| `vice` | true | true · false | vice · 台钳 |
| `tools` | true | true · false | tools · 工具 |
| `material` | wood | #rrggbb or a name | material · 材质 |

Fixed: Plank top on a braced frame; tools are optional.
