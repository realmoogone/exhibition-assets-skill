![specimen drawer cabinet](../../drawings/drawer-cabinet.svg)

# specimen drawer cabinet · 抽屉展柜

exhibition hall · museum shop · 展厅 · 文创店

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| medicine | [skp](medicine.skp) | [dwg](medicine.dwg) | [dxf](medicine.dxf) | [glb](medicine.glb) | 1708 × 532 × 1186 | 4,718 | 168 KB |
| plan-chest | [skp](plan-chest.skp) | [dwg](plan-chest.dwg) | [dxf](plan-chest.dxf) | [glb](plan-chest.glb) | 936 × 732 × 902 | 1,298 | 161 KB |
| open | [skp](open.skp) | [dwg](open.dwg) | [dxf](open.dxf) | [glb](open.glb) | 1708 × 802 × 1008 | 3,988 | 167 KB |
| low | [skp](low.skp) | [dwg](low.dwg) | [dxf](low.dxf) | [glb](low.glb) | 2046 × 532 × 852 | 3,018 | 166 KB |

```
python -m exkit build drawer-cabinet columns=5 rows=6 drawer_width=320 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `columns` | 5 | 1–16 | columns · 列数 |
| `rows` | 6 | 1–14 | rows · 行数 |
| `drawer_width` | 320 | 120–900 | drawer width · 单抽宽 |
| `drawer_height` | 160 | 60–400 | drawer height · 单抽高 |
| `depth` | 500 | 200–1000 | depth · 深 |
| `base` | 100 | 0–600 | base height · 底高 |
| `open` | 0 | 0–80 | first column pull-out percent · 首列拉开百分比 |
| `material` | wood_dark | #rrggbb or a name | material · 材质 |

Fixed: Equal drawers with a label holder on each.
