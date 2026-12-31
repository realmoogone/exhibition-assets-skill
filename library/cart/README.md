![wooden cart](../../drawings/cart.svg)

# wooden cart · 木推车

scene set · shop window · 场景复原 · 橱窗

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| farm | [skp](farm.skp) | [dwg](farm.dwg) | [dxf](farm.dxf) | [glb](farm.glb) | 2400 × 1150 × 830 | 1,852 | 254 KB |
| flat | [skp](flat.skp) | [dwg](flat.dwg) | [dxf](flat.dxf) | [glb](flat.glb) | 2400 × 1150 × 800 | 1,748 | 243 KB |
| vendor | [skp](vendor.skp) | [dwg](vendor.dwg) | [dxf](vendor.dxf) | [glb](vendor.glb) | 2750 × 1350 × 2110 | 1,991 | 266 KB |

```
python -m exkit build cart length=1500 width=850 wheel=800 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `length` | 1500 | 700–3000 | bed length · 车斗长 |
| `width` | 850 | 500–1800 | bed width · 车斗宽 |
| `wheel` | 800 | 350–1500 | wheel diameter · 轮径 |
| `spokes` | 10 | 4–20 | spokes · 辐条数 |
| `sides` | 300 | 0–900 | side height, 0 for flat · 栏板高，0 为平板 |
| `handles` | 900 | 0–2000 | handle length · 车把长 |
| `canopy` | false | true · false | canopy · 布棚 |
| `material` | wood | #rrggbb or a name | material · 材质 |

Fixed: Two spoked wheels.
