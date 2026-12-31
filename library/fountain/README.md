![fountain](../../drawings/fountain.svg)

# fountain · 水景喷泉

courtyard · square · park · 庭院 · 广场 · 公园

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| tiered | [skp](tiered.skp) | [dwg](tiered.dwg) | [dxf](tiered.dxf) | [glb](tiered.glb) | 2496 × 2496 × 1800 | 1,198 | 188 KB |
| basin | [skp](basin.skp) | [dwg](basin.dwg) | [dxf](basin.dxf) | [glb](basin.glb) | 2496 × 2496 × 941 | 1,272 | 174 KB |
| single | [skp](single.skp) | [dwg](single.dwg) | [dxf](single.dxf) | [glb](single.glb) | 2496 × 2496 × 1200 | 872 | 152 KB |

```
python -m exkit build fountain diameter=2400 height=1800 tiers=2 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `diameter` | 2400 | 500–8000 | basin diameter · 水池直径 |
| `height` | 1800 | 300–5000 | height · 高 |
| `tiers` | 2 | 0–4 | tiers · 层数 |
| `jets` | 0 | 0–24 | jets · 喷柱数 |
| `material` | stone | #rrggbb or a name | material · 材质 |

Fixed: Bowls shrink evenly upwards.
