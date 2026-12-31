![teapot](../../drawings/teapot.svg)

# teapot · 茶壶

scene set · shop window · 场景复原 · 橱窗

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| side | [skp](side.skp) | [dwg](side.dwg) | [dxf](side.dxf) | [glb](side.glb) | 250 × 151 × 134 | 2,551 | 325 KB |
| overhead | [skp](overhead.skp) | [dwg](overhead.dwg) | [dxf](overhead.dxf) | [glb](overhead.glb) | 203 × 151 × 221 | 2,500 | 316 KB |
| set | [skp](set.skp) | [dwg](set.dwg) | [dxf](set.dxf) | [glb](set.glb) | 418 × 317 × 152 | 4,827 | 414 KB |
| giant | [skp](giant.skp) | [dwg](giant.dwg) | [dxf](giant.dxf) | [glb](giant.glb) | 1504 × 904 × 874 | 2,981 | 372 KB |

```
python -m exkit build teapot width=150 height=100 handle=side -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `width` | 150 | 60–1200 | body diameter · 壶身直径 |
| `height` | 100 | 40–900 | body height · 壶身高 |
| `handle` | side | side · top | handle: side or overhead · 壶把：侧把、提梁 |
| `cups` | 0 | 0–8 | cups · 茶杯数 |
| `tray` | false | true · false | tray · 茶盘 |
| `material` | ceramic | #rrggbb or a name | material · 材质 |

Fixed: Spout tip is level with the rim.
