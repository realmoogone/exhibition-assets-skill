![auditorium seating](../../drawings/bench-seating.svg)

# auditorium seating · 影院座椅

lounge · lobby · restaurant · 休息区 · 大堂 · 餐厅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| two-rows | [skp](two-rows.skp) | [dwg](two-rows.dwg) | [dxf](two-rows.dxf) | [glb](two-rows.glb) | 3720 × 1680 × 1144 | 5,410 | 110 KB |
| single | [skp](single.skp) | [dwg](single.dwg) | [dxf](single.dxf) | [glb](single.glb) | 3420 × 606 × 984 | 2,692 | 107 KB |
| theatre | [skp](theatre.skp) | [dwg](theatre.dwg) | [dxf](theatre.dxf) | [glb](theatre.glb) | 5960 × 4530 × 1624 | 22,364 | 121 KB |
| flat | [skp](flat.skp) | [dwg](flat.dwg) | [dxf](flat.dxf) | [glb](flat.glb) | 3420 × 1556 × 984 | 5,384 | 178 KB |

```
python -m exkit build bench-seating seats=6 rows=2 pitch=560 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `seats` | 6 | 1–20 | seats per row · 每排座位 |
| `rows` | 2 | 1–8 | rows · 排数 |
| `pitch` | 560 | 480–750 | seat pitch · 座距 |
| `row_depth` | 950 | 800–1400 | row depth · 排距 |
| `rise` | 160 | 0–500 | rise per row · 每排升高 |
| `material` | red | #rrggbb or a name | material · 材质 |

Fixed: Rows step up evenly; seats share arms.
