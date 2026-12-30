![bed](../../drawings/bed.svg)

# bed · 床

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| double | [skp](double.skp) | [dwg](double.dwg) | [dxf](double.dxf) | [glb](double.glb) |
| single | [skp](single.skp) | [dwg](single.dwg) | [dxf](single.dxf) | [glb](single.glb) |
| with-tables | [skp](with-tables.skp) | [dwg](with-tables.dwg) | [dxf](with-tables.dxf) | [glb](with-tables.glb) |

```
python -m exkit build bed width=1800 length=2000 mattress=220 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `width` | 1800 | 800–2400 | mattress width · 床垫宽 |
| `length` | 2000 | 1800–2200 | mattress length · 床垫长 |
| `mattress` | 220 | 100–400 | mattress thickness · 床垫厚 |
| `headboard` | 1100 | 0–2000 | headboard height, 0 for none · 床头高，0 为无 |
| `tables` | false | true · false | bedside tables · 床头柜 |
| `frame` | wood | #rrggbb or a name | material · 材质 |
| `linen` | white | #rrggbb or a name | linen · 床品 |

Fixed: Mattress sizes are free; headboard is a plain panel.
