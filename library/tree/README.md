![tree](../../drawings/tree.svg)

# tree · 树

lobby · courtyard · lounge · 大堂 · 庭院 · 休息区

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| broadleaf | [skp](broadleaf.skp) | [dwg](broadleaf.dwg) | [dxf](broadleaf.dxf) | [glb](broadleaf.glb) | 3131 × 3167 × 5000 | 13,965 | 2149 KB |
| conifer | [skp](conifer.skp) | [dwg](conifer.dwg) | [dxf](conifer.dxf) | [glb](conifer.glb) | 2650 × 2650 × 5000 | 10,966 | 320 KB |
| bare | [skp](bare.skp) | [dwg](bare.dwg) | [dxf](bare.dxf) | [glb](bare.glb) | 3896 × 3423 × 4340 | 3,318 | 577 KB |
| columnar | [skp](columnar.skp) | [dwg](columnar.dwg) | [dxf](columnar.dxf) | [glb](columnar.glb) | 1506 × 1406 × 5000 | 9,964 | 1567 KB |
| autumn | [skp](autumn.skp) | [dwg](autumn.dwg) | [dxf](autumn.dxf) | [glb](autumn.glb) | 3177 × 3142 × 5000 | 13,961 | 1293 KB |

```
python -m exkit build tree height=5000 spread=3200 type=broadleaf -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `height` | 5000 | 800–15000 | height · 高 |
| `spread` | 3200 | 300–10000 | crown spread · 冠幅 |
| `type` | broadleaf | broadleaf · conifer · bare · columnar | type · 树形 |
| `branches_` | 3 | 1–4 | branching levels · 分枝级数 |
| `seed` | 1 | 0–9999 | random seed · 随机种子 |
| `material` | leaf | #rrggbb or a name | crown · 树冠 |

Fixed: Branching comes from the seed; leaves are repeated clusters, so files stay small.
