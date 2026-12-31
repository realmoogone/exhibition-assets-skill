![light bulb](../../drawings/light-bulb.svg)

# light bulb · 灯泡

exhibition hall · restaurant · home · 展厅 · 餐厅 · 住宅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| classic | [skp](classic.skp) | [dwg](classic.dwg) | [dxf](classic.dxf) | [glb](classic.glb) | 61 × 61 × 255 | 1,770 | 126 KB |
| globe | [skp](globe.skp) | [dwg](globe.dwg) | [dxf](globe.dxf) | [glb](globe.glb) | 95 × 94 × 296 | 1,904 | 144 KB |
| tube | [skp](tube.skp) | [dwg](tube.dwg) | [dxf](tube.dxf) | [glb](tube.glb) | 32 × 32 × 261 | 1,272 | 94 KB |
| pear | [skp](pear.skp) | [dwg](pear.dwg) | [dxf](pear.dxf) | [glb](pear.glb) | 64 × 64 × 294 | 1,608 | 117 KB |
| giant | [skp](giant.skp) | [dwg](giant.dwg) | [dxf](giant.dxf) | [glb](giant.glb) | 608 × 608 × 2054 | 2,540 | 173 KB |

```
python -m exkit build light-bulb diameter=60 shape=classic cord=150 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `diameter` | 60 | 25–1000 | bulb diameter · 泡径 |
| `shape` | classic | classic · globe · tube · pear | shape · 灯泡形状 |
| `cord` | 150 | 0–5000 | cord length · 吊线长 |
| `filament` | true | true · false | filament · 灯丝 |

Fixed: Screw base and filament scale with the bulb.
