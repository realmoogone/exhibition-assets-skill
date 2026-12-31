![bamboo](../../drawings/bamboo.svg)

# bamboo · 竹子

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| screen | [skp](screen.skp) | [dwg](screen.dwg) | [dxf](screen.dxf) | [glb](screen.glb) |
| single | [skp](single.skp) | [dwg](single.dwg) | [dxf](single.dxf) | [glb](single.glb) |
| grove | [skp](grove.skp) | [dwg](grove.dwg) | [dxf](grove.dxf) | [glb](grove.glb) |
| dry | [skp](dry.skp) | [dwg](dry.dwg) | [dxf](dry.dxf) | [glb](dry.glb) |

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
