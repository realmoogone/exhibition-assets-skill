![tree](../../drawings/tree.svg)

# tree · 树

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| broadleaf | [skp](broadleaf.skp) | [dwg](broadleaf.dwg) | [dxf](broadleaf.dxf) | [glb](broadleaf.glb) |
| conifer | [skp](conifer.skp) | [dwg](conifer.dwg) | [dxf](conifer.dxf) | [glb](conifer.glb) |
| bare | [skp](bare.skp) | [dwg](bare.dwg) | [dxf](bare.dxf) | [glb](bare.glb) |
| columnar | [skp](columnar.skp) | [dwg](columnar.dwg) | [dxf](columnar.dxf) | [glb](columnar.glb) |
| autumn | [skp](autumn.skp) | [dwg](autumn.dwg) | [dxf](autumn.dxf) | [glb](autumn.glb) |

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

Fixed: Branching comes from the seed; faceted crown.
