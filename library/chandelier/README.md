![chandelier](../../drawings/chandelier.svg)

# chandelier · 枝形吊灯

exhibition hall · restaurant · home · 展厅 · 餐厅 · 住宅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| classic | [skp](classic.skp) | [dwg](classic.dwg) | [dxf](classic.dxf) | [glb](classic.glb) | 896 × 894 × 910 | 1,992 | 48 KB |
| two-tier | [skp](two-tier.skp) | [dwg](two-tier.dwg) | [dxf](two-tier.dxf) | [glb](two-tier.glb) | 1194 × 1138 × 1496 | 4,156 | 60 KB |
| plain | [skp](plain.skp) | [dwg](plain.dwg) | [dxf](plain.dxf) | [glb](plain.glb) | 896 × 894 × 910 | 1,768 | 46 KB |
| grand | [skp](grand.skp) | [dwg](grand.dwg) | [dxf](grand.dxf) | [glb](grand.glb) | 2388 × 2328 × 4392 | 8,014 | 71 KB |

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
