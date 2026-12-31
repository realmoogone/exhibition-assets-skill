![fence](../../drawings/fence.svg)

# fence · 围栏

exhibition hall · tea room · office · 展厅 · 茶室 · 办公

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| picket | [skp](picket.skp) | [dwg](picket.dwg) | [dxf](picket.dxf) | [glb](picket.glb) | 5510 × 110 × 1185 | 1,676 | 113 KB |
| white-round | [skp](white-round.skp) | [dwg](white-round.dwg) | [dxf](white-round.dxf) | [glb](white-round.glb) | 5510 × 110 × 1185 | 2,027 | 17 KB |
| horizontal | [skp](horizontal.skp) | [dwg](horizontal.dwg) | [dxf](horizontal.dxf) | [glb](horizontal.glb) | 5510 × 110 × 1685 | 1,442 | 102 KB |
| lattice | [skp](lattice.skp) | [dwg](lattice.dwg) | [dxf](lattice.dxf) | [glb](lattice.glb) | 5510 × 110 × 1185 | 2,300 | 186 KB |
| ranch | [skp](ranch.skp) | [dwg](ranch.dwg) | [dxf](ranch.dxf) | [glb](ranch.glb) | 7310 × 110 × 1185 | 584 | 111 KB |
| privacy | [skp](privacy.skp) | [dwg](privacy.dwg) | [dxf](privacy.dxf) | [glb](privacy.glb) | 5510 × 110 × 2085 | 1,364 | 97 KB |
| arched | [skp](arched.skp) | [dwg](arched.dwg) | [dxf](arched.dxf) | [glb](arched.glb) | 5510 × 110 × 1385 | 2,027 | 208 KB |
| scalloped | [skp](scalloped.skp) | [dwg](scalloped.dwg) | [dxf](scalloped.dxf) | [glb](scalloped.glb) | 5510 × 110 × 1185 | 1,676 | 28 KB |
| lattice-top | [skp](lattice-top.skp) | [dwg](lattice-top.dwg) | [dxf](lattice-top.dxf) | [glb](lattice-top.glb) | 5510 × 110 × 1885 | 3,860 | 186 KB |
| bamboo | [skp](bamboo.skp) | [dwg](bamboo.dwg) | [dxf](bamboo.dxf) | [glb](bamboo.glb) | 5510 × 110 × 1785 | 6,122 | 40 KB |
| stakes | [skp](stakes.skp) | [dwg](stakes.dwg) | [dxf](stakes.dxf) | [glb](stakes.glb) | 5510 × 131 × 1385 | 4,980 | 236 KB |
| woven | [skp](woven.skp) | [dwg](woven.dwg) | [dxf](woven.dxf) | [glb](woven.glb) | 5510 × 110 × 1585 | 6,248 | 189 KB |
| shadowbox | [skp](shadowbox.skp) | [dwg](shadowbox.dwg) | [dxf](shadowbox.dxf) | [glb](shadowbox.glb) | 5510 × 110 × 1885 | 1,598 | 118 KB |
| louvre | [skp](louvre.skp) | [dwg](louvre.dwg) | [dxf](louvre.dxf) | [glb](louvre.glb) | 5510 × 110 × 1885 | 1,808 | 105 KB |
| gate | [skp](gate.skp) | [dwg](gate.dwg) | [dxf](gate.dxf) | [glb](gate.glb) | 5510 × 110 × 1185 | 1,812 | 237 KB |

```
python -m exkit build fence bays=3 bay_width=1800 height=1100 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `bays` | 3 | 1–30 | bays · 跨数 |
| `bay_width` | 1800 | 600–3000 | bay width · 单跨宽 |
| `height` | 1100 | 300–2400 | height · 高 |
| `style` | picket | picket · horizontal · lattice · cross · solid · lattice-top · bamboo · stake · woven · shadowbox · louvre | style · 样式 |
| `line` | flat | flat · arch · dip | top line of upright boards · 顶边线形（立板类） |
| `gate` | false | true · false | gate in the middle bay · 中间跨做门 |
| `board` | 80 | 20–200 | board width · 板宽 |
| `gap` | 50 | 0–300 | target gap · 目标间隙 |
| `top` | pointed | pointed · round · flat | picket top · 板头（立板式） |
| `post` | 90 | 40–200 | post size · 柱宽 |
| `material` | wood | #rrggbb or a name | material · 材质 |

Fixed: Posts at bay ends, equal gaps worked out from the count.
