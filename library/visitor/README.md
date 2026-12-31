![flat coloured visitor](../../drawings/visitor.svg)

# flat coloured visitor · 2D 人物

scene set · shop window · 场景复原 · 橱窗

![every version, rendered](preview.jpg)

| | SKP | DWG | DXF | GLB | mm | faces | SKP size |
|---|---|---|---|---|---|---|---|
| standing | [skp](standing.skp) | [dwg](standing.dwg) | [dxf](standing.dxf) | [glb](standing.glb) | 508 × 74 × 1706 | 735 | 71 KB |
| walking | [skp](walking.skp) | [dwg](walking.dwg) | [dxf](walking.dxf) | [glb](walking.glb) | 648 × 74 × 1708 | 750 | 69 KB |
| photographing | [skp](photographing.skp) | [dwg](photographing.dwg) | [dxf](photographing.dxf) | [glb](photographing.glb) | 488 × 82 × 1706 | 785 | 75 KB |
| pointing | [skp](pointing.skp) | [dwg](pointing.dwg) | [dxf](pointing.dxf) | [glb](pointing.glb) | 851 × 74 × 1706 | 755 | 72 KB |
| reading | [skp](reading.skp) | [dwg](reading.dwg) | [dxf](reading.dxf) | [glb](reading.glb) | 509 × 76 × 1768 | 787 | 76 KB |
| with-bag | [skp](with-bag.skp) | [dwg](with-bag.dwg) | [dxf](with-bag.dxf) | [glb](with-bag.glb) | 588 × 74 × 1708 | 939 | 133 KB |
| talking | [skp](talking.skp) | [dwg](talking.dwg) | [dxf](talking.dxf) | [glb](talking.glb) | 634 × 74 × 1706 | 735 | 71 KB |
| sitting | [skp](sitting.skp) | [dwg](sitting.dwg) | [dxf](sitting.dxf) | [glb](sitting.glb) | 769 × 84 × 1298 | 791 | 74 KB |
| wheelchair | [skp](wheelchair.skp) | [dwg](wheelchair.dwg) | [dxf](wheelchair.dxf) | [glb](wheelchair.glb) | 884 × 104 × 1298 | 1,145 | 103 KB |
| elder | [skp](elder.skp) | [dwg](elder.dwg) | [dxf](elder.dxf) | [glb](elder.glb) | 561 × 74 × 1606 | 821 | 137 KB |
| child | [skp](child.skp) | [dwg](child.dwg) | [dxf](child.dxf) | [glb](child.glb) | 344 × 74 × 1156 | 723 | 70 KB |
| parent-and-child | [skp](parent-and-child.skp) | [dwg](parent-and-child.dwg) | [dxf](parent-and-child.dxf) | [glb](parent-and-child.glb) | 972 × 164 × 1708 | 1,467 | 133 KB |
| couple | [skp](couple.skp) | [dwg](couple.dwg) | [dxf](couple.dxf) | [glb](couple.glb) | 1375 × 164 × 1706 | 1,674 | 196 KB |

```
python -m exkit build visitor pose=stand height=1700 hair=short -f skp,dwg,glb
```

| parameter | default | range | |
|---|---|---|---|
| `pose` | stand | stand · walk · photo · point · read · bag · talk · sit · wheelchair · elder · child · parent · couple | pose · 姿态 |
| `height` | 1700 | 800–2100 | height · 身高 |
| `hair` | short | short · long · bun · cap | hair · 发型 |
| `skirt` | false | true · false | skirt · 裙装 |
| `top` | #2f6fb0 | #rrggbb or a name | top · 上衣 |
| `bottom` | #2b3340 | #rrggbb or a name | trousers or skirt · 下装 |
| `hair_colour` | #2a211d | #rrggbb or a name | hair colour · 发色 |
| `skin` | #d9a982 | #rrggbb or a name | skin · 肤色 |

Fixed: Flat figures 40 mm thick; body proportions follow the height. No real person.
