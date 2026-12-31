![crystal rain ceiling light](../../drawings/crystal-rain.svg)

# crystal rain ceiling light · 水晶雨吊灯

exhibition hall · restaurant · home · 展厅 · 餐厅 · 住宅

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| wave | [skp](wave.skp) | [dwg](wave.dwg) | [dxf](wave.dxf) | [glb](wave.glb) | 2400 × 1200 × 1779 | 4,706 | 30 KB |
| cone | [skp](cone.skp) | [dwg](cone.dwg) | [dxf](cone.dxf) | [glb](cone.glb) | 2000 × 2000 × 1783 | 6,526 | 29 KB |
| curtain | [skp](curtain.skp) | [dwg](curtain.dwg) | [dxf](curtain.dxf) | [glb](curtain.glb) | 3000 × 300 × 1784 | 2,626 | 16 KB |
| lobby | [skp](lobby.skp) | [dwg](lobby.dwg) | [dxf](lobby.dxf) | [glb](lobby.glb) | 6000 × 2400 × 4976 | 9,386 | 47 KB |

```
python -m exkit build crystal-rain length=2400 width=1200 drop=1800 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `length` | 2400 | 500–12000 | length · 长 |
| `width` | 1200 | 300–6000 | width · 宽 |
| `drop` | 1800 | 300–9000 | longest drop · 最大吊高 |
| `pitch` | 200 | 80–600 | strand spacing · 间距 |
| `shape` | wave | wave · cone · flat | lower outline · 下沿形状 |
| `drops` | 3 | 1–6 | drops per strand · 每串珠数 |
| `material` | metal | #rrggbb or a name | ceiling plate · 天花板 |

Fixed: Strands hang on an even grid; their lengths draw a wave.
