![artefact mount](../../drawings/object-mount.svg)

# artefact mount · 文物托架

exhibition hall · museum shop · 展厅 · 文创店

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| plate | [skp](plate.skp) | [dwg](plate.dwg) | [dxf](plate.dxf) | [glb](plate.glb) | 250 × 146 × 254 | 464 | 40 KB |
| book | [skp](book.skp) | [dwg](book.dwg) | [dxf](book.dxf) | [glb](book.glb) | 288 × 216 × 99 | 32 | 9 KB |
| post | [skp](post.skp) | [dwg](post.dwg) | [dxf](post.dxf) | [glb](post.glb) | 108 × 108 × 256 | 272 | 55 KB |
| ring | [skp](ring.skp) | [dwg](ring.dwg) | [dxf](ring.dxf) | [glb](ring.glb) | 150 × 158 × 220 | 875 | 105 KB |

```
python -m exkit build object-mount type=plate size=250 angle=70 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `type` | plate | plate · book · post · ring | type · 支架类型 |
| `size` | 250 | 40–1200 | object size · 展品尺寸 |
| `angle` | 70 | 20–85 | angle · 倾角（度） |
| `object` | true | true · false | placeholder object · 示意展品 |
| `material` | brass | #rrggbb or a name | material · 材质 |

Fixed: Arms hold the object at the set angle.
