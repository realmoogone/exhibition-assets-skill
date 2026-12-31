![plaster drawing solids](../../drawings/plaster-solids.svg)

# plaster drawing solids · 石膏几何体

scene set · shop window · 场景复原 · 橱窗

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| studio | [skp](studio.skp) | [dwg](studio.dwg) | [dxf](studio.dxf) | [glb](studio.glb) | 1123 × 350 × 288 | 590 | 48 KB |
| single | [skp](single.skp) | [dwg](single.dwg) | [dxf](single.dxf) | [glb](single.glb) | 231 × 231 × 180 | 26 | 7 KB |
| giant | [skp](giant.skp) | [dwg](giant.dwg) | [dxf](giant.dxf) | [glb](giant.glb) | 4250 × 1682 × 1380 | 552 | 102 KB |

```
python -m exkit build plaster-solids size=250 pieces=5 material=white -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `size` | 250 | 60–2000 | solid size · 单件尺寸 |
| `pieces` | 5 | 1–7 | pieces · 件数 |
| `material` | white | #rrggbb or a name | material · 材质 |

Fixed: True cone, cube, sphere, cylinder and prisms at one scale.
