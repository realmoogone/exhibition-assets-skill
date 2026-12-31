![workstation cluster](../../drawings/workstation.svg)

# workstation cluster · 办公工位

lounge · restaurant · office · 休息区 · 餐厅 · 办公

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| four-person | [skp](four-person.skp) | [dwg](four-person.dwg) | [dxf](four-person.dxf) | [glb](four-person.glb) | 2796 × 2619 × 1200 | 5,760 | 203 KB |
| six-person | [skp](six-person.skp) | [dwg](six-person.dwg) | [dxf](six-person.dxf) | [glb](six-person.glb) | 4196 × 2619 × 1200 | 8,562 | 206 KB |
| single | [skp](single.skp) | [dwg](single.dwg) | [dxf](single.dxf) | [glb](single.glb) | 1396 × 1323 × 1200 | 1,492 | 192 KB |
| bare-row | [skp](bare-row.skp) | [dwg](bare-row.dwg) | [dxf](bare-row.dxf) | [glb](bare-row.glb) | 5596 × 728 × 1115 | 598 | 137 KB |

```
python -m exkit build workstation columns=2 double=true desk_width=1400 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `columns` | 2 | 1–8 | desks per row · 列数 |
| `double` | true | true · false | two facing rows · 双面对坐 |
| `desk_width` | 1400 | 1000–2000 | desk width · 单桌宽 |
| `desk_depth` | 700 | 550–900 | desk depth · 单桌深 |
| `height` | 740 | 680–1050 | desk height · 桌高 |
| `screen` | 400 | 0–800 | screen height, 0 for none · 屏风高，0 为无 |
| `monitors` | true | true · false | monitors · 显示器 |
| `chairs` | true | true · false | chairs · 椅子 |
| `top_material` | wood_light | #rrggbb or a name | top · 台面 |

Fixed: Screens sit on the shared centre line.
