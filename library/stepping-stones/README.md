![stepping stones](../../drawings/stepping-stones.svg)

# stepping stones · 汀步

courtyard · square · park · 庭院 · 广场 · 公园

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| natural | [skp](natural.skp) | [dwg](natural.dwg) | [dxf](natural.dxf) | [glb](natural.glb) | 3863 × 863 × 60 | 737 | 150 KB |
| slabs | [skp](slabs.skp) | [dwg](slabs.dwg) | [dxf](slabs.dxf) | [glb](slabs.glb) | 4932 × 1120 × 60 | 182 | 61 KB |
| gravel | [skp](gravel.skp) | [dwg](gravel.dwg) | [dxf](gravel.dxf) | [glb](gravel.glb) | 4360 × 1520 × 85 | 763 | 152 KB |
| straight | [skp](straight.skp) | [dwg](straight.dwg) | [dxf](straight.dxf) | [glb](straight.glb) | 3900 × 420 × 60 | 994 | 106 KB |

```
python -m exkit build stepping-stones stones=7 size=420 gap=160 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `stones` | 7 | 2–30 | stones · 石数 |
| `size` | 420 | 150–1200 | stone size · 石径 |
| `gap` | 160 | 20–600 | gap · 间距 |
| `curve` | 300 | 0–2000 | curve · 弯曲 |
| `thickness` | 60 | 20–300 | thickness · 厚 |
| `shape` | natural | natural · round · slab | shape · 石形 |
| `gravel` | false | true · false | gravel bed · 碎石底 |
| `material` | stone | #rrggbb or a name | material · 材质 |

Fixed: Stones follow a gentle curve.
