![stone chimes](../../drawings/stone-chimes.svg)

# stone chimes · 编磬

music gallery · scene set · stage · 音乐展厅 · 场景复原 · 舞台

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| double | [skp](double.skp) | [dwg](double.dwg) | [dxf](double.dxf) | [glb](double.glb) | 2808 × 578 × 1820 | 4,736 | 617 KB |
| single | [skp](single.skp) | [dwg](single.dwg) | [dxf](single.dxf) | [glb](single.glb) | 2808 × 374 × 1220 | 2,786 | 488 KB |
| long | [skp](long.skp) | [dwg](long.dwg) | [dxf](long.dxf) | [glb](long.glb) | 4408 × 578 × 1820 | 6,664 | 826 KB |
| one | [skp](one.skp) | [dwg](one.dwg) | [dxf](one.dxf) | [glb](one.glb) | 1108 × 374 × 1220 | 1,099 | 245 KB |

```
python -m exkit build stone-chimes stones=8 rows=2 length=2600 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `stones` | 8 | 1–16 | stones per row · 每排磬数 |
| `rows` | 2 | 1–3 | rows · 排数 |
| `length` | 2600 | 800–6000 | frame length · 架长 |
| `height` | 1700 | 700–3000 | frame height · 架高 |
| `material` | wood_red | #rrggbb or a name | frame · 架 |
| `stone` | stone | #rrggbb or a name | stones · 磬 |

Fixed: Bent stones with a real cord hole shrink evenly from left to right; lacquered frame with bronze fittings.
