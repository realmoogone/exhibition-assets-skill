![drum on stand](../../drawings/drum.svg)

# drum on stand · 鼓

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| facing | [skp](facing.skp) | [dwg](facing.dwg) | [dxf](facing.dxf) | [glb](facing.glb) |
| tilted | [skp](tilted.skp) | [dwg](tilted.dwg) | [dxf](tilted.dxf) | [glb](tilted.glb) |
| floor | [skp](floor.skp) | [dwg](floor.dwg) | [dxf](floor.dxf) | [glb](floor.glb) |

```
python -m exkit build drum diameter=800 depth=700 stand=450 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `diameter` | 800 | 250–2000 | head diameter · 鼓面直径 |
| `depth` | 700 | 200–1800 | body depth · 鼓身长 |
| `stand` | 450 | 0–1200 | clearance under the drum, 0 for none · 鼓架净高，0 为无 |
| `tilt` | 0 | 0–60 | tilt in degrees · 倾角（度） |
| `studs` | 24 | 0–60 | studs per head · 鼓钉数 |
| `material` | red | #rrggbb or a name | body · 鼓身 |

Fixed: Crossed timber stand, studs round both heads.
