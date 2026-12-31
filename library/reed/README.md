![reeds](../../drawings/reed.svg)

# reeds · 芦苇

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| reeds | [skp](reeds.skp) | [dwg](reeds.dwg) | [dxf](reeds.dxf) | [glb](reeds.glb) |
| wheat | [skp](wheat.skp) | [dwg](wheat.dwg) | [dxf](wheat.dxf) | [glb](wheat.glb) |
| cattail | [skp](cattail.skp) | [dwg](cattail.dwg) | [dxf](cattail.dxf) | [glb](cattail.glb) |
| strip | [skp](strip.skp) | [dwg](strip.dwg) | [dxf](strip.dxf) | [glb](strip.glb) |

```
python -m exkit build reed height=1600 stems=24 length=900 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `height` | 1600 | 300–3500 | height · 高 |
| `stems` | 24 | 1–120 | stems · 株数 |
| `length` | 900 | 50–6000 | length · 长 |
| `width` | 400 | 50–2000 | width · 宽 |
| `type` | reed | reed · wheat · cattail | type · 穗形 |
| `leaves` | 3 | 0–6 | leaves per stem · 每株叶片 |
| `seed` | 1 | 0–9999 | random seed · 随机种子 |

Fixed: Stems lean by seed; plume shape by type.
