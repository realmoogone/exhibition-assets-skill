![picnic table](../../drawings/picnic-table.svg)

# picnic table · 户外连体桌椅

lounge · restaurant · office · 休息区 · 餐厅 · 办公

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| park | [skp](park.skp) | [dwg](park.dwg) | [dxf](park.dxf) | [glb](park.glb) | 1800 × 1534 × 740 | 442 | 111 KB |
| kids | [skp](kids.skp) | [dwg](kids.dwg) | [dxf](kids.dxf) | [glb](kids.glb) | 1200 × 1384 × 520 | 442 | 111 KB |
| umbrella | [skp](umbrella.skp) | [dwg](umbrella.dwg) | [dxf](umbrella.dxf) | [glb](umbrella.glb) | 2402 × 2402 × 2500 | 1,244 | 213 KB |

```
python -m exkit build picnic-table length=1800 table_width=750 height=740 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `length` | 1800 | 900–4000 | length · 长 |
| `table_width` | 750 | 500–1100 | table width · 桌宽 |
| `height` | 740 | 450–1050 | table height · 桌高 |
| `bench` | 440 | 250–650 | bench height · 凳高 |
| `slats` | 5 | 2–9 | table slats · 桌面板数 |
| `umbrella` | false | true · false | parasol · 遮阳伞 |
| `material` | wood | #rrggbb or a name | material · 材质 |

Fixed: Benches are fixed to the frame.
