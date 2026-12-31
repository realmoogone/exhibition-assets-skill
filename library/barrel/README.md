![wooden barrel](../../drawings/barrel.svg)

# wooden barrel · 木桶

scene set · shop window · 场景复原 · 橱窗

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| standing | [skp](standing.skp) | [dwg](standing.dwg) | [dxf](standing.dxf) | [glb](standing.glb) | 601 × 611 × 850 | 4,054 | 388 KB |
| lying | [skp](lying.skp) | [dwg](lying.dwg) | [dxf](lying.dxf) | [glb](lying.glb) | 850 × 602 × 703 | 4,248 | 449 KB |
| bucket | [skp](bucket.skp) | [dwg](bucket.dwg) | [dxf](bucket.dxf) | [glb](bucket.glb) | 389 × 387 × 400 | 952 | 125 KB |

```
python -m exkit build barrel diameter=600 height=850 bulge=16 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `diameter` | 600 | 200–1500 | belly diameter · 最大直径 |
| `height` | 850 | 200–2000 | height · 高 |
| `bulge` | 16 | 0–35 | bulge percent · 鼓肚百分比 |
| `hoops` | 4 | 2–8 | hoops · 箍数 |
| `lying` | false | true · false | lying on a cradle · 横放带托架 |
| `material` | wood | #rrggbb or a name | material · 材质 |

Fixed: Coopered staves with tight joints; heads sit in a groove; hoops and rivets keep their size.
