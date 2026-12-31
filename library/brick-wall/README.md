![brick wall](../../drawings/brick-wall.svg)

# brick wall · 砖墙

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| intact | [skp](intact.skp) | [dwg](intact.dwg) | [dxf](intact.dxf) | [glb](intact.glb) |
| ruin | [skp](ruin.skp) | [dwg](ruin.dwg) | [dxf](ruin.dxf) | [glb](ruin.glb) |
| low | [skp](low.skp) | [dwg](low.dwg) | [dxf](low.dxf) | [glb](low.glb) |
| blocks | [skp](blocks.skp) | [dwg](blocks.dwg) | [dxf](blocks.dxf) | [glb](blocks.glb) |

```
python -m exkit build brick-wall length=2400 height=1500 brick=240 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `length` | 2400 | 500–6000 | length · 长 |
| `height` | 1500 | 200–3000 | height · 高 |
| `brick` | 240 | 150–500 | brick length · 砖长 |
| `ruin` | 0 | 0–90 | ruin percent · 破损百分比 |
| `seed` | 1 | 0–9999 | random seed · 随机种子 |
| `material` | brick | #rrggbb or a name | material · 材质 |

Fixed: Running bond; broken edge comes from the seed.
