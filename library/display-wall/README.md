![display wall](../../drawings/display-wall.svg)

# display wall · 展墙

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| standard | [skp](standard.skp) | [dwg](standard.dwg) | [dxf](standard.dxf) | [glb](standard.glb) |
| long | [skp](long.skp) | [dwg](long.dwg) | [dxf](long.dxf) | [glb](long.glb) |
| lit | [skp](lit.skp) | [dwg](lit.dwg) | [dxf](lit.dxf) | [glb](lit.glb) |
| low | [skp](low.skp) | [dwg](low.dwg) | [dxf](low.dxf) | [glb](low.glb) |

```
python -m exkit build display-wall length=3600 height=3000 thickness=200 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `length` | 3600 | 600–20000 | length · 长 |
| `height` | 3000 | 1200–6000 | height · 高 |
| `thickness` | 200 | 60–800 | thickness · 厚 |
| `panel_width` | 1200 | 600–2440 | panel width · 分缝宽 |
| `gap` | 50 | 0–200 | shadow gap · 底部离缝 |
| `wash` | false | true · false | wall-wash cove · 顶部洗墙灯 |
| `material` | white | #rrggbb or a name | material · 材质 |

Fixed: Shadow gap at the floor; panel seams every panel_width.
