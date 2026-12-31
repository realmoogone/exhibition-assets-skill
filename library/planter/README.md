![planter](../../drawings/planter.svg)

# planter · 盆栽

courtyard · square · park · 庭院 · 广场 · 公园

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| blades | [skp](blades.skp) | [dwg](blades.dwg) | [dxf](blades.dxf) | [glb](blades.glb) | 679 × 655 × 1028 | 736 | 145 KB |
| bush | [skp](bush.skp) | [dwg](bush.dwg) | [dxf](bush.dxf) | [glb](bush.glb) | 542 × 531 × 862 | 1,648 | 349 KB |
| tree | [skp](tree.skp) | [dwg](tree.dwg) | [dxf](tree.dxf) | [glb](tree.glb) | 1516 × 1678 × 2458 | 3,868 | 678 KB |
| trough | [skp](trough.skp) | [dwg](trough.dwg) | [dxf](trough.dxf) | [glb](trough.glb) | 2057 × 548 × 887 | 3,550 | 650 KB |
| empty | [skp](empty.skp) | [dwg](empty.dwg) | [dxf](empty.dxf) | [glb](empty.glb) | 400 × 400 × 420 | 256 | 77 KB |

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
