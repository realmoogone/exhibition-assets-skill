![niche wall](../../drawings/niche-wall.svg)

# niche wall · 壁龛展墙

exhibition hall · museum shop · 展厅 · 文创店

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| grid | [skp](grid.skp) | [dwg](grid.dwg) | [dxf](grid.dxf) | [glb](grid.glb) | 2850 × 270 × 2200 | 356 | 89 KB |
| arched | [skp](arched.skp) | [dwg](arched.dwg) | [dxf](arched.dxf) | [glb](arched.glb) | 3500 × 270 × 1850 | 662 | 123 KB |
| sealed | [skp](sealed.skp) | [dwg](sealed.dwg) | [dxf](sealed.dxf) | [glb](sealed.glb) | 2850 × 270 × 2200 | 404 | 91 KB |
| honeycomb-wall | [skp](honeycomb-wall.skp) | [dwg](honeycomb-wall.dwg) | [dxf](honeycomb-wall.dxf) | [glb](honeycomb-wall.glb) | 2720 × 270 × 1820 | 1,268 | 107 KB |

```
python -m exkit build niche-wall columns=4 rows=2 niche_width=400 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `columns` | 4 | 1–16 | columns · 列数 |
| `rows` | 2 | 1–8 | rows · 行数 |
| `niche_width` | 400 | 150–1500 | niche width · 龛宽 |
| `niche_height` | 500 | 150–2000 | niche height · 龛高 |
| `niche_depth` | 250 | 80–600 | niche depth · 龛深 |
| `spacing` | 250 | 60–1000 | spacing · 龛间距 |
| `sill` | 700 | 100–1500 | lowest niche sill · 最低龛底高 |
| `arched` | false | true · false | arched top · 拱顶 |
| `glass` | false | true · false | glass front · 玻璃门 |
| `material` | white | #rrggbb or a name | material · 材质 |
| `lining` | wood | #rrggbb or a name | lining · 龛内 |

Fixed: Niches are centred and evenly spaced.
