![planter](../../drawings/planter.svg)

# planter · 盆栽

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| blades | [skp](blades.skp) | [dwg](blades.dwg) | [dxf](blades.dxf) | [glb](blades.glb) |
| bush | [skp](bush.skp) | [dwg](bush.dwg) | [dxf](bush.dxf) | [glb](bush.glb) |
| tree | [skp](tree.skp) | [dwg](tree.dwg) | [dxf](tree.dxf) | [glb](tree.glb) |
| trough | [skp](trough.skp) | [dwg](trough.dwg) | [dxf](trough.dxf) | [glb](trough.glb) |
| empty | [skp](empty.skp) | [dwg](empty.dwg) | [dxf](empty.dxf) | [glb](empty.glb) |

```
python -m exkit build planter shape=round size=400 length=1200 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `shape` | round | round · square · trough | pot shape · 盆形 |
| `size` | 400 | 120–1500 | pot size · 盆径 |
| `length` | 1200 | 400–6000 | trough length · 花箱长 |
| `pot_height` | 420 | 100–1200 | pot height · 盆高 |
| `plant` | blades | blades · bush · tree · none | plant · 植物 |
| `plant_height` | 700 | 100–4000 | plant height · 植物高 |
| `leaves` | 24 | 4–120 | leaves · 叶片数 |
| `seed` | 1 | 0–9999 | random seed · 随机种子 |
| `pot` | white | #rrggbb or a name | pot · 盆 |

Fixed: Leaves are light low-poly blades placed by the seed.
