![tent](../../drawings/tent.svg)

# tent · 帐篷

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| ridge | [skp](ridge.skp) | [dwg](ridge.dwg) | [dxf](ridge.dxf) | [glb](ridge.glb) |
| dome | [skp](dome.skp) | [dwg](dome.dwg) | [dxf](dome.dxf) | [glb](dome.glb) |
| bell | [skp](bell.skp) | [dwg](bell.dwg) | [dxf](bell.dxf) | [glb](bell.glb) |
| expedition | [skp](expedition.skp) | [dwg](expedition.dwg) | [dxf](expedition.dxf) | [glb](expedition.glb) |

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
