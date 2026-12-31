![auditorium seating](../../drawings/bench-seating.svg)

# auditorium seating · 影院座椅

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| two-rows | [skp](two-rows.skp) | [dwg](two-rows.dwg) | [dxf](two-rows.dxf) | [glb](two-rows.glb) |
| single | [skp](single.skp) | [dwg](single.dwg) | [dxf](single.dxf) | [glb](single.glb) |
| theatre | [skp](theatre.skp) | [dwg](theatre.dwg) | [dxf](theatre.dxf) | [glb](theatre.glb) |
| flat | [skp](flat.skp) | [dwg](flat.dwg) | [dxf](flat.dxf) | [glb](flat.glb) |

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
