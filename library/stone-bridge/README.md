![arched bridge](../../drawings/stone-bridge.svg)

# arched bridge · 石拱桥

courtyard · square · park · 庭院 · 广场 · 公园

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| garden | [skp](garden.skp) | [dwg](garden.dwg) | [dxf](garden.dxf) | [glb](garden.glb) | 5000 × 1600 × 1850 | 1,456 | 141 KB |
| wooden | [skp](wooden.skp) | [dwg](wooden.dwg) | [dxf](wooden.dxf) | [glb](wooden.glb) | 5000 × 1600 × 1850 | 1,456 | 39 KB |
| flat | [skp](flat.skp) | [dwg](flat.dwg) | [dxf](flat.dxf) | [glb](flat.glb) | 5000 × 1600 × 1350 | 1,387 | 131 KB |
| no-rail | [skp](no-rail.skp) | [dwg](no-rail.dwg) | [dxf](no-rail.dxf) | [glb](no-rail.glb) | 3000 × 1600 × 960 | 164 | 74 KB |

```
python -m exkit build stone-bridge length=5000 width=1600 rise=900 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `length` | 5000 | 1500–12000 | length · 长 |
| `width` | 1600 | 600–5000 | width · 宽 |
| `rise` | 900 | 200–3000 | rise · 拱高 |
| `arch` | true | true · false | arch opening · 桥洞 |
| `rail` | true | true · false | railings · 栏杆 |
| `material` | stone | #rrggbb or a name | material · 材质 |

Fixed: Deck, arch and railings share one curve.
