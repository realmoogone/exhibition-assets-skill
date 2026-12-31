![bamboo](../../drawings/bamboo.svg)

# bamboo · 竹子

lobby · courtyard · lounge · 大堂 · 庭院 · 休息区

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| screen | [skp](screen.skp) | [dwg](screen.dwg) | [dxf](screen.dxf) | [glb](screen.glb) | 2257 × 1378 × 3396 | 3,348 | 114 KB |
| single | [skp](single.skp) | [dwg](single.dwg) | [dxf](single.dxf) | [glb](single.glb) | 746 × 888 × 2801 | 362 | 38 KB |
| grove | [skp](grove.skp) | [dwg](grove.dwg) | [dxf](grove.dxf) | [glb](grove.glb) | 3522 × 2322 × 3396 | 6,624 | 144 KB |
| dry | [skp](dry.skp) | [dwg](dry.dwg) | [dxf](dry.dxf) | [glb](dry.glb) | 1525 × 596 × 3396 | 4,286 | 260 KB |

```
python -m exkit build bamboo height=3500 culms=9 length=1500 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `height` | 3500 | 800–9000 | height · 高 |
| `culms` | 9 | 1–40 | culms · 竹竿数 |
| `length` | 1500 | 100–8000 | planting length · 种植长 |
| `width` | 500 | 100–3000 | planting width · 种植宽 |
| `diameter` | 45 | 10–120 | culm diameter · 竿径 |
| `leaves` | 10 | 0–24 | leaf clusters per culm · 每竿叶簇 |
| `seed` | 1 | 0–9999 | random seed · 随机种子 |
| `material` | leaf | #rrggbb or a name | culm colour · 竿色 |

Fixed: Culms and leaves come from the seed.
