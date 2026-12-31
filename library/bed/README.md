![bed](../../drawings/bed.svg)

# bed · 床

lounge · hotel · home · 休息区 · 酒店 · 住宅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| double | [skp](double.skp) | [dwg](double.dwg) | [dxf](double.dxf) | [glb](double.glb) | 1880 × 2080 × 1100 | 828 | 175 KB |
| single | [skp](single.skp) | [dwg](single.dwg) | [dxf](single.dxf) | [glb](single.glb) | 980 × 2080 × 1100 | 686 | 176 KB |
| with-tables | [skp](with-tables.skp) | [dwg](with-tables.dwg) | [dxf](with-tables.dxf) | [glb](with-tables.glb) | 2880 × 2080 × 1100 | 1,552 | 197 KB |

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
