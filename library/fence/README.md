![fence](../../drawings/fence.svg)

# fence · 围栏

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| picket | [skp](picket.skp) | [dwg](picket.dwg) | [dxf](picket.dxf) | [glb](picket.glb) |
| white-round | [skp](white-round.skp) | [dwg](white-round.dwg) | [dxf](white-round.dxf) | [glb](white-round.glb) |
| horizontal | [skp](horizontal.skp) | [dwg](horizontal.dwg) | [dxf](horizontal.dxf) | [glb](horizontal.glb) |
| lattice | [skp](lattice.skp) | [dwg](lattice.dwg) | [dxf](lattice.dxf) | [glb](lattice.glb) |
| ranch | [skp](ranch.skp) | [dwg](ranch.dwg) | [dxf](ranch.dxf) | [glb](ranch.glb) |
| privacy | [skp](privacy.skp) | [dwg](privacy.dwg) | [dxf](privacy.dxf) | [glb](privacy.glb) |

```
python -m exkit build fence bays=3 bay_width=1800 height=1100 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `bays` | 3 | 1–30 | bays · 跨数 |
| `bay_width` | 1800 | 600–3000 | bay width · 单跨宽 |
| `height` | 1100 | 300–2400 | height · 高 |
| `style` | picket | picket · horizontal · lattice · cross · solid | style · 样式 |
| `board` | 80 | 20–200 | board width · 板宽 |
| `gap` | 50 | 0–300 | target gap · 目标间隙 |
| `top` | pointed | pointed · round · flat | picket top · 板头（立板式） |
| `post` | 90 | 40–200 | post size · 柱宽 |
| `material` | wood | #rrggbb or a name | material · 材质 |

Fixed: Posts at bay ends, equal gaps worked out from the count.
