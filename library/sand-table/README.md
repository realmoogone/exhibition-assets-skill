![model table](../../drawings/sand-table.svg)

# model table · 沙盘

exhibition hall · museum shop · 展厅 · 文创店

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| city | [skp](city.skp) | [dwg](city.dwg) | [dxf](city.dxf) | [glb](city.glb) | 4000 × 2500 × 976 | 3,814 | 240 KB |
| terrain | [skp](terrain.skp) | [dwg](terrain.dwg) | [dxf](terrain.dxf) | [glb](terrain.glb) | 4000 × 2500 × 920 | 1,719 | 165 KB |
| guarded | [skp](guarded.skp) | [dwg](guarded.dwg) | [dxf](guarded.dxf) | [glb](guarded.glb) | 6000 × 4000 × 1050 | 8,994 | 535 KB |
| blank | [skp](blank.skp) | [dwg](blank.dwg) | [dxf](blank.dxf) | [glb](blank.glb) | 4000 × 2500 × 750 | 90 | 12 KB |

```
python -m exkit build sand-table length=4000 width=2500 height=700 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `length` | 4000 | 1000–12000 | length · 长 |
| `width` | 2500 | 800–9000 | width · 宽 |
| `height` | 700 | 250–1100 | table height · 台高 |
| `content` | city | city · terrain · blank | content · 内容 |
| `glass` | 0 | 0–900 | glass guard height · 玻璃围挡高，0 为无 |
| `seed` | 1 | 0–9999 | random seed · 随机种子 |
| `material` | dark | #rrggbb or a name | material · 材质 |

Fixed: Blocks or terrain come from the seed.
