![laptop](../../drawings/laptop.svg)

# laptop · 笔记本电脑

| | SKP | DWG | DXF | GLB |
|---|---|---|---|---|
| laptop | [skp](laptop.skp) | [dwg](laptop.dwg) | [dxf](laptop.dxf) | [glb](laptop.glb) |
| monitor | [skp](monitor.skp) | [dwg](monitor.dwg) | [dxf](monitor.dxf) | [glb](monitor.glb) |
| tablet | [skp](tablet.skp) | [dwg](tablet.dwg) | [dxf](tablet.dxf) | [glb](tablet.glb) |
| closed | [skp](closed.skp) | [dwg](closed.dwg) | [dxf](closed.dxf) | [glb](closed.glb) |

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
