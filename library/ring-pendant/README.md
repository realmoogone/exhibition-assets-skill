![ring pendant light](../../drawings/ring-pendant.svg)

# ring pendant light · 环形吊灯

exhibition hall · restaurant · home · 展厅 · 餐厅 · 住宅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| three-rings | [skp](three-rings.skp) | [dwg](three-rings.dwg) | [dxf](three-rings.dxf) | [glb](three-rings.glb) | 1200 × 1182 × 1800 | 1,466 | 156 KB |
| single | [skp](single.skp) | [dwg](single.dwg) | [dxf](single.dxf) | [glb](single.glb) | 1200 × 1200 × 1800 | 594 | 56 KB |
| lobby | [skp](lobby.skp) | [dwg](lobby.dwg) | [dxf](lobby.dxf) | [glb](lobby.glb) | 3200 × 3142 × 4999 | 2,530 | 265 KB |
| black | [skp](black.skp) | [dwg](black.dwg) | [dxf](black.dxf) | [glb](black.glb) | 1200 × 1104 × 1798 | 1,466 | 156 KB |

```
python -m exkit build ring-pendant diameter=1200 rings=3 drop=1800 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `diameter` | 1200 | 300–6000 | largest ring · 最大环径 |
| `rings` | 3 | 1–6 | rings · 环数 |
| `drop` | 1800 | 300–9000 | drop · 吊高 |
| `profile` | 40 | 12–150 | ring profile · 灯环断面 |
| `tilt` | 12 | 0–40 | tilt in degrees · 倾角 |
| `material` | brass | #rrggbb or a name | material · 材质 |

Fixed: Rings hang level or tilted from thin cables; light strip faces inward.
