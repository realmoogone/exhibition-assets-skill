![tiered stand and cloche](../../drawings/cake-stand.svg)

# tiered stand and cloche · 点心架与餐罩

scene set · shop window · 场景复原 · 橱窗

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| afternoon-tea | [skp](afternoon-tea.skp) | [dwg](afternoon-tea.dwg) | [dxf](afternoon-tea.dxf) | [glb](afternoon-tea.glb) | 280 × 280 × 400 | 2,434 | 260 KB |
| cloche | [skp](cloche.skp) | [dwg](cloche.dwg) | [dxf](cloche.dxf) | [glb](cloche.glb) | 280 × 280 × 178 | 1,216 | 124 KB |
| cheese-board | [skp](cheese-board.skp) | [dwg](cheese-board.dwg) | [dxf](cheese-board.dxf) | [glb](cheese-board.glb) | 400 × 240 × 72 | 484 | 129 KB |
| empty | [skp](empty.skp) | [dwg](empty.dwg) | [dxf](empty.dxf) | [glb](empty.glb) | 280 × 280 × 254 | 644 | 55 KB |

```
python -m exkit build cake-stand type=tiers diameter=280 tiers=3 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `type` | tiers | tiers · cloche · board | type · 类型 |
| `diameter` | 280 | 120–800 | base diameter · 底盘直径 |
| `tiers` | 3 | 1–5 | tiers · 层数 |
| `food` | true | true · false | food · 食物 |
| `material` | white | #rrggbb or a name | material · 材质 |

Fixed: Plates step in evenly; food is simple rounded pieces.
