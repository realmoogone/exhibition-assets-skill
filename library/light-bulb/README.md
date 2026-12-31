![light bulb](../../drawings/light-bulb.svg)

# light bulb · 灯泡

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| classic | [skp](classic.skp) | [dwg](classic.dwg) | [dxf](classic.dxf) | [glb](classic.glb) |
| globe | [skp](globe.skp) | [dwg](globe.dwg) | [dxf](globe.dxf) | [glb](globe.glb) |
| tube | [skp](tube.skp) | [dwg](tube.dwg) | [dxf](tube.dxf) | [glb](tube.glb) |
| pear | [skp](pear.skp) | [dwg](pear.dwg) | [dxf](pear.dxf) | [glb](pear.glb) |
| giant | [skp](giant.skp) | [dwg](giant.dwg) | [dxf](giant.dxf) | [glb](giant.glb) |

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
