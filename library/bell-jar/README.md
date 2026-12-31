![glass dome](../../drawings/bell-jar.svg)

# glass dome · 玻璃罩

exhibition hall · museum shop · 展厅 · 文创店

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| dome | [skp](dome.skp) | [dwg](dome.dwg) | [dxf](dome.dxf) | [glb](dome.glb) | 340 × 340 × 450 | 1,298 | 157 KB |
| specimen | [skp](specimen.skp) | [dwg](specimen.dwg) | [dxf](specimen.dxf) | [glb](specimen.glb) | 340 × 340 × 600 | 1,460 | 170 KB |
| low | [skp](low.skp) | [dwg](low.dwg) | [dxf](low.dxf) | [glb](low.glb) | 440 × 440 × 260 | 1,298 | 157 KB |

```
python -m exkit build bell-jar diameter=300 height=450 base=30 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `diameter` | 300 | 60–1500 | diameter · 直径 |
| `height` | 450 | 80–2000 | height · 高 |
| `base` | 30 | 10–200 | base height · 座高 |
| `mount` | false | true · false | object mount · 内部托架 |
| `material` | wood_dark | #rrggbb or a name | material · 材质 |

Fixed: Glass 4 mm; dome is a half sphere.
