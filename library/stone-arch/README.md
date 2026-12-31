![stone arch](../../drawings/stone-arch.svg)

# stone arch · 石拱门

scene set · courtyard · entrance hall · 场景复原 · 庭院 · 序厅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| free | [skp](free.skp) | [dwg](free.dwg) | [dxf](free.dxf) | [glb](free.glb) | 2452 × 640 × 2780 | 624 | 109 KB |
| city-gate | [skp](city-gate.skp) | [dwg](city-gate.dwg) | [dxf](city-gate.dxf) | [glb](city-gate.glb) | 5240 × 2040 × 5220 | 971 | 158 KB |
| low | [skp](low.skp) | [dwg](low.dwg) | [dxf](low.dxf) | [glb](low.glb) | 3252 × 640 × 1980 | 468 | 99 KB |
| doorway | [skp](doorway.skp) | [dwg](doorway.dwg) | [dxf](doorway.dxf) | [glb](doorway.glb) | 1452 × 640 × 2480 | 676 | 100 KB |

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
