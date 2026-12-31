![chandelier](../../drawings/chandelier.svg)

# chandelier · 枝形吊灯

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| classic | [skp](classic.skp) | [dwg](classic.dwg) | [dxf](classic.dxf) | [glb](classic.glb) |
| two-tier | [skp](two-tier.skp) | [dwg](two-tier.dwg) | [dxf](two-tier.dxf) | [glb](two-tier.glb) |
| plain | [skp](plain.skp) | [dwg](plain.dwg) | [dxf](plain.dxf) | [glb](plain.glb) |
| grand | [skp](grand.skp) | [dwg](grand.dwg) | [dxf](grand.dxf) | [glb](grand.glb) |

```
python -m exkit build chandelier diameter=900 arms=8 tiers=1 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `diameter` | 900 | 250–3500 | diameter · 直径 |
| `arms` | 8 | 3–18 | arms per tier · 每层灯臂 |
| `tiers` | 1 | 1–3 | tiers · 层数 |
| `drop` | 500 | 50–5000 | stem length · 吊杆长 |
| `crystals` | true | true · false | crystals · 水晶挂饰 |
| `material` | brass | #rrggbb or a name | material · 材质 |

Fixed: Arms are evenly spaced; each tier is smaller.
