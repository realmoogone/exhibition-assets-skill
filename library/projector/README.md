![ceiling projector](../../drawings/projector.svg)

# ceiling projector · 投影机

exhibition hall · lobby · meeting room · 展厅 · 序厅 · 会议室

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| standard | [skp](standard.skp) | [dwg](standard.dwg) | [dxf](standard.dxf) | [glb](standard.glb) | 450 × 474 × 780 | 300 | 30 KB |
| large-venue | [skp](large-venue.skp) | [dwg](large-venue.dwg) | [dxf](large-venue.dxf) | [glb](large-venue.glb) | 745 × 846 × 930 | 612 | 37 KB |
| tilted | [skp](tilted.skp) | [dwg](tilted.dwg) | [dxf](tilted.dxf) | [glb](tilted.glb) | 450 × 487 × 907 | 300 | 32 KB |

```
python -m exkit build projector drop=600 width=450 depth=400 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `drop` | 600 | 150–3000 | drop · 吊杆长 |
| `width` | 450 | 250–800 | body width · 机身宽 |
| `depth` | 400 | 200–800 | body depth · 机身深 |
| `body` | 160 | 80–320 | body height · 机身高 |
| `tilt` | 0 | 0–45 | downward tilt in degrees · 俯角（度） |
| `cage` | false | true · false | cage · 吊笼 |
| `material` | white | #rrggbb or a name | material · 材质 |

Fixed: Lens on the front face.
