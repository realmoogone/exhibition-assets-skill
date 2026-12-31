![wooden crate](../../drawings/crate-wood.svg)

# wooden crate · 木箱

scene set · shop window · 场景复原 · 橱窗

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| open | [skp](open.skp) | [dwg](open.dwg) | [dxf](open.dxf) | [glb](open.glb) | 600 × 400 × 350 | 546 | 98 KB |
| closed | [skp](closed.skp) | [dwg](closed.dwg) | [dxf](closed.dxf) | [glb](closed.glb) | 900 × 630 × 615 | 728 | 116 KB |
| fruit | [skp](fruit.skp) | [dwg](fruit.dwg) | [dxf](fruit.dxf) | [glb](fruit.glb) | 500 × 350 × 280 | 442 | 98 KB |

```
python -m exkit build crate-wood length=600 width=400 height=350 -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `length` | 600 | 200–2000 | length · 长 |
| `width` | 400 | 200–1500 | width · 宽 |
| `height` | 350 | 100–1500 | height · 高 |
| `slats` | 4 | 1–12 | slats per side · 板条数 |
| `gap` | 12 | 0–60 | gap · 缝宽 |
| `lid` | false | true · false | lid · 盖板 |
| `brace` | false | true · false | diagonal brace · 斜撑 |
| `material` | wood | #rrggbb or a name | material · 材质 |

Fixed: Corner posts inside, slatted sides.
