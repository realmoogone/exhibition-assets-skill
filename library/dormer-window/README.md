![dormer window](../../drawings/dormer-window.svg)

# dormer window · 老虎窗

shop · home · scene set · 商店 · 住宅 · 场景复原

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| gable | [skp](gable.skp) | [dwg](gable.dwg) | [dxf](gable.dxf) | [glb](gable.glb) | 1460 × 1230 × 1849 | 246 | 50 KB |
| arched | [skp](arched.skp) | [dwg](arched.dwg) | [dxf](arched.dxf) | [glb](arched.glb) | 1460 × 1230 × 1735 | 335 | 60 KB |
| shed | [skp](shed.skp) | [dwg](shed.dwg) | [dxf](shed.dxf) | [glb](shed.glb) | 2060 × 1230 × 1668 | 216 | 46 KB |

```
python -m exkit build dormer-window width=1200 height=1300 depth=1100 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `width` | 1200 | 600–3000 | width · 宽 |
| `height` | 1300 | 700–2600 | wall height · 墙高 |
| `depth` | 1100 | 400–3000 | depth · 进深 |
| `roof` | gable | gable · arch · shed | roof shape · 顶形 |
| `columns` | 2 | 1–5 | pane columns · 窗列 |
| `rows` | 3 | 1–6 | pane rows · 窗行 |
| `material` | white | #rrggbb or a name | material · 材质 |
| `tile` | tile | #rrggbb or a name | roof · 屋面 |

Fixed: Pitched cheeks follow the roof angle; panes divide evenly.
