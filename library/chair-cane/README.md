![cane-back chair](../../drawings/chair-cane.svg)

# cane-back chair · 藤面椅

lounge · lobby · restaurant · 休息区 · 大堂 · 餐厅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| with-arms | [skp](with-arms.skp) | [dwg](with-arms.dwg) | [dxf](with-arms.dxf) | [glb](with-arms.glb) | 518 × 584 × 795 | 1,915 | 202 KB |
| side | [skp](side.skp) | [dwg](side.dwg) | [dxf](side.dxf) | [glb](side.glb) | 518 × 584 × 795 | 1,778 | 182 KB |
| dark | [skp](dark.skp) | [dwg](dark.dwg) | [dxf](dark.dxf) | [glb](dark.glb) | 518 × 584 × 795 | 1,915 | 189 KB |

```
python -m exkit build chair-cane width=500 depth=520 seat=450 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `width` | 500 | 400–700 | width · 宽 |
| `depth` | 520 | 420–750 | depth · 深 |
| `seat` | 450 | 380–750 | seat height · 座高 |
| `height` | 800 | 650–1200 | overall height · 总高 |
| `arms` | true | true · false | arms · 扶手 |
| `cane` | 9 | 4–16 | cane cells across · 藤格数 |
| `material` | wood | #rrggbb or a name | material · 材质 |

Fixed: Cane panel is a light lattice; joints keep their size.
