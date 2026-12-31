![laptop](../../drawings/laptop.svg)

# laptop · 笔记本电脑

exhibition hall · lobby · meeting room · 展厅 · 序厅 · 会议室

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| laptop | [skp](laptop.skp) | [dwg](laptop.dwg) | [dxf](laptop.dxf) | [glb](laptop.glb) | 340 × 294 × 238 | 142 | 19 KB |
| monitor | [skp](monitor.skp) | [dwg](monitor.dwg) | [dxf](monitor.dxf) | [glb](monitor.glb) | 610 × 183 × 470 | 144 | 18 KB |
| tablet | [skp](tablet.skp) | [dwg](tablet.dwg) | [dxf](tablet.dxf) | [glb](tablet.glb) | 260 × 116 × 173 | 103 | 16 KB |
| closed | [skp](closed.skp) | [dwg](closed.dwg) | [dxf](closed.dxf) | [glb](closed.glb) | 340 × 233 × 41 | 142 | 19 KB |

```
python -m exkit build laptop width=340 angle=105 type=laptop -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `width` | 340 | 200–900 | width · 宽 |
| `angle` | 105 | 5–135 | opening angle · 开合角（度） |
| `type` | laptop | laptop · monitor · tablet | type · 类型 |
| `material` | metal | #rrggbb or a name | material · 材质 |

Fixed: Lid opens to the set angle.
