![stone arch](../../drawings/stone-arch.svg)

# stone arch · 石拱门

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| free | [skp](free.skp) | [dwg](free.dwg) | [dxf](free.dxf) | [glb](free.glb) |
| city-gate | [skp](city-gate.skp) | [dwg](city-gate.dwg) | [dxf](city-gate.dxf) | [glb](city-gate.glb) |
| low | [skp](low.skp) | [dwg](low.dwg) | [dxf](low.dxf) | [glb](low.glb) |
| doorway | [skp](doorway.skp) | [dwg](doorway.dwg) | [dxf](doorway.dxf) | [glb](doorway.glb) |

```
python -m exkit build stone-arch span=1800 springing=1500 depth=600 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `span` | 1800 | 600–6000 | clear span · 净跨 |
| `springing` | 1500 | 0–5000 | springing height · 起拱高 |
| `depth` | 600 | 200–3000 | depth · 厚 |
| `ring` | 320 | 100–900 | ring thickness · 拱圈厚 |
| `stones` | 13 | 5–31 | voussoirs · 拱石数 |
| `wall` | false | true · false | wall above · 上部墙体 |
| `material` | stone | #rrggbb or a name | material · 材质 |

Fixed: Voussoirs are evenly divided.
