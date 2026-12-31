![tent](../../drawings/tent.svg)

# tent · 帐篷

courtyard · square · park · 庭院 · 广场 · 公园

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| ridge | [skp](ridge.skp) | [dwg](ridge.dwg) | [dxf](ridge.dxf) | [glb](ridge.glb) | 3312 × 3480 × 1800 | 173 | 153 KB |
| dome | [skp](dome.skp) | [dwg](dome.dwg) | [dxf](dome.dxf) | [glb](dome.glb) | 2200 × 2808 × 1315 | 1,107 | 93 KB |
| bell | [skp](bell.skp) | [dwg](bell.dwg) | [dxf](bell.dxf) | [glb](bell.glb) | 5347 × 3745 × 2700 | 250 | 97 KB |
| expedition | [skp](expedition.skp) | [dwg](expedition.dwg) | [dxf](expedition.dxf) | [glb](expedition.glb) | 4813 × 6209 × 2400 | 173 | 153 KB |

```
python -m exkit build tent width=2200 length=2800 height=1800 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `width` | 2200 | 800–6000 | width · 宽 |
| `length` | 2800 | 800–9000 | length · 长 |
| `height` | 1800 | 600–4500 | height · 高 |
| `type` | ridge | ridge · dome · bell | type · 形式 |
| `open` | true | true · false | open door · 门帘打开 |
| `material` | fabric_warm | #rrggbb or a name | material · 材质 |

Fixed: Fabric is one closed skin.
