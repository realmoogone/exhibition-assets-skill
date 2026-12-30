![gong](../../drawings/gong.svg)

# gong · 锣

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| standard | [skp](standard.skp) | [dwg](standard.dwg) | [dxf](standard.dxf) | [glb](standard.glb) |
| large | [skp](large.skp) | [dwg](large.dwg) | [dxf](large.dxf) | [glb](large.glb) |

```
python -m exkit build gong diameter=600 clearance=450 frame=60 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `diameter` | 600 | 200–1500 | diameter · 直径 |
| `clearance` | 450 | 100–1200 | clearance · 离地 |
| `frame` | 60 | 30–120 | frame size · 架料 |
| `material` | wood_dark | #rrggbb or a name | material · 材质 |
| `metal` | brass | #rrggbb or a name | gong · 锣面 |

Fixed: Hung on two cords.
