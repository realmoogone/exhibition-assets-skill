![glass balustrade](../../drawings/glass-barrier.svg)

# glass balustrade · 玻璃护栏

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| frameless | [skp](frameless.skp) | [dwg](frameless.dwg) | [dxf](frameless.dxf) | [glb](frameless.glb) |
| low-museum | [skp](low-museum.skp) | [dwg](low-museum.dwg) | [dxf](low-museum.dxf) | [glb](low-museum.glb) |
| posts | [skp](posts.skp) | [dwg](posts.dwg) | [dxf](posts.dxf) | [glb](posts.glb) |

```
python -m exkit build glass-barrier length=3000 height=1100 panel=1200 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `length` | 3000 | 500–20000 | length · 长 |
| `height` | 1100 | 300–1500 | height · 高 |
| `panel` | 1200 | 500–2000 | maximum panel width · 单片宽上限 |
| `handrail` | true | true · false | handrail · 扶手 |
| `posts` | false | true · false | posts · 立柱 |
| `material` | metal | #rrggbb or a name | material · 材质 |

Fixed: Laminated panels in a floor channel.
