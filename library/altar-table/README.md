![chinese long table](../../drawings/altar-table.svg)

# chinese long table · 条案

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| scroll | [skp](scroll.skp) | [dwg](scroll.dwg) | [dxf](scroll.dxf) | [glb](scroll.glb) |
| painting-table | [skp](painting-table.skp) | [dwg](painting-table.dwg) | [dxf](painting-table.dxf) | [glb](painting-table.glb) |
| drawers | [skp](drawers.skp) | [dwg](drawers.dwg) | [dxf](drawers.dxf) | [glb](drawers.glb) |
| low | [skp](low.skp) | [dwg](low.dwg) | [dxf](low.dxf) | [glb](low.glb) |

```
python -m exkit build altar-table length=1800 depth=420 height=850 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `length` | 1800 | 700–4000 | length · 长 |
| `depth` | 420 | 280–1000 | depth · 深 |
| `height` | 850 | 300–1100 | height · 高 |
| `ends` | true | true · false | everted ends · 翘头 |
| `panels` | true | true · false | side panels · 侧板 |
| `drawers` | 0 | 0–5 | drawers · 抽屉数 |
| `material` | wood_dark | #rrggbb or a name | material · 材质 |

Fixed: Everted ends are optional; proportions follow the length.
