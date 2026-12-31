![Exhibition Assets Skill](../drawings/hero.svg)

[English](../README.md) · [中文](README.zh.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · **Français** · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [العربية](README.ar.md) · [हिन्दी](README.hi.md) · [Bahasa Indonesia](README.id.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md)

Je conçois des musées et des expositions. Les bons composants sont rares, et plus rares encore ceux que l’on peut redimensionner. Ceux-ci sont gratuits pour tous, et un agent peut en changer les dimensions.

221 composants · 868 versions prêtes · SKP DWG DXF GLB IES

## Avec un agent

Donnez ce lien à votre agent et dites ce qu’il vous faut.

```
Utilise https://github.com/realmoogone/exhibition-assets-skill. Il me faut un canapé 4 places de 2,9 m de large et une vitrine table de 1,8 m, en SKP.
```

## Installer la skill

Ce dépôt est une skill. Clonez-le dans le dossier skills de votre agent, ou [téléchargez le zip](https://github.com/realmoogone/exhibition-assets-skill/releases/latest/download/exhibition-assets-skill.zip) et décompressez-le dans ce dossier.

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/realmoogone/exhibition-assets-skill ~/.claude/skills/exhibition-assets-skill
cd ~/.claude/skills/exhibition-assets-skill
git sparse-checkout set exkit components sketchup
```

[SKILL.md](../SKILL.md)

## Télécharger un fichier

Ouvrez un dessin ci-dessous, puis choisissez la version et le format.

## Redimensionner dans SketchUp

Sélectionnez le composant et changez les nombres. Il est reconstruit sur place.

```ruby
load 'C:/exhibition-assets-skill/sketchup/exkit.rb'
ExKit.insert('sofa-modular', seats: 3)
ExKit.update(seats: 4, depth: 950)
```

## Ligne de commande

Python 3.9 ou plus récent. Rien d’autre à installer.

```
git clone --depth 1 https://github.com/realmoogone/exhibition-assets-skill
cd exhibition-assets-skill
python -m exkit search sofa
python -m exkit build sofa-modular seats=4 -f glb,dxf,rb -o out
python -m exkit ies --beam 24 --lumens 1200 -o out/spot24.ies
```

## Catalogue

![Rendered components](../drawings/models.jpg)

**display**

<p>
<a href="../library/bell-jar/"><img src="../drawings/thumbs/bell-jar.svg" width="24%" alt="glass dome 玻璃罩"></a>
<a href="../library/display-wall/"><img src="../drawings/thumbs/display-wall.svg" width="24%" alt="display wall 展墙"></a>
<a href="../library/drawer-cabinet/"><img src="../drawings/thumbs/drawer-cabinet.svg" width="24%" alt="specimen drawer cabinet 抽屉展柜"></a>
<a href="../library/easel/"><img src="../drawings/thumbs/easel.svg" width="24%" alt="easel 画架"></a>
<a href="../library/mannequin/"><img src="../drawings/thumbs/mannequin.svg" width="24%" alt="display mannequin 展示人台"></a>
<a href="../library/niche-wall/"><img src="../drawings/thumbs/niche-wall.svg" width="24%" alt="niche wall 壁龛展墙"></a>
<a href="../library/object-mount/"><img src="../drawings/thumbs/object-mount.svg" width="24%" alt="artefact mount 文物托架"></a>
<a href="../library/picture-frame/"><img src="../drawings/thumbs/picture-frame.svg" width="24%" alt="picture frame 画框"></a>
<a href="../library/plinth/"><img src="../drawings/thumbs/plinth.svg" width="24%" alt="display plinth 展台"></a>
<a href="../library/plinth-steps/"><img src="../drawings/thumbs/plinth-steps.svg" width="24%" alt="stepped plinth 阶梯展台"></a>
<a href="../library/sand-table/"><img src="../drawings/thumbs/sand-table.svg" width="24%" alt="model table 沙盘"></a>
<a href="../library/showcase-table/"><img src="../drawings/thumbs/showcase-table.svg" width="24%" alt="table showcase 桌式展柜"></a>
<a href="../library/showcase-tall/"><img src="../drawings/thumbs/showcase-tall.svg" width="24%" alt="free-standing showcase 独立立柜"></a>
<a href="../library/showcase-wall/"><img src="../drawings/thumbs/showcase-wall.svg" width="24%" alt="wall showcase 沿墙通柜"></a>
<a href="../library/turntable/"><img src="../drawings/thumbs/turntable.svg" width="24%" alt="rotating platform 旋转展台"></a>
</p>

**media**

<p>
<a href="../library/curved-screen/"><img src="../drawings/thumbs/curved-screen.svg" width="24%" alt="curved projection screen 弧幕"></a>
<a href="../library/display-screen/"><img src="../drawings/thumbs/display-screen.svg" width="24%" alt="display screen 显示屏"></a>
<a href="../library/hologram-case/"><img src="../drawings/thumbs/hologram-case.svg" width="24%" alt="holographic display case 全息展柜"></a>
<a href="../library/interactive-table/"><img src="../drawings/thumbs/interactive-table.svg" width="24%" alt="interactive touch table 互动触控桌"></a>
<a href="../library/laptop/"><img src="../drawings/thumbs/laptop.svg" width="24%" alt="laptop 笔记本电脑"></a>
<a href="../library/monitor-arm/"><img src="../drawings/thumbs/monitor-arm.svg" width="24%" alt="monitor on arm 显示器支架"></a>
<a href="../library/projector/"><img src="../drawings/thumbs/projector.svg" width="24%" alt="ceiling projector 投影机"></a>
<a href="../library/touch-kiosk/"><img src="../drawings/thumbs/touch-kiosk.svg" width="24%" alt="touch kiosk 触摸一体机"></a>
<a href="../library/video-wall/"><img src="../drawings/thumbs/video-wall.svg" width="24%" alt="video wall 拼接屏 / LED 屏"></a>
<a href="../library/vr-headset/"><img src="../drawings/thumbs/vr-headset.svg" width="24%" alt="VR headset VR 头显"></a>
</p>

**signage**

<p>
<a href="../library/hanging-banner/"><img src="../drawings/thumbs/hanging-banner.svg" width="24%" alt="hanging banners 吊旗"></a>
<a href="../library/label-stand/"><img src="../drawings/thumbs/label-stand.svg" width="24%" alt="label stand 说明牌"></a>
<a href="../library/letters-block/"><img src="../drawings/thumbs/letters-block.svg" width="24%" alt="block letters 立体字"></a>
<a href="../library/lightbox/"><img src="../drawings/thumbs/lightbox.svg" width="24%" alt="light box 灯箱"></a>
<a href="../library/pictogram/"><img src="../drawings/thumbs/pictogram.svg" width="24%" alt="wayfinding pictogram 导视图标"></a>
<a href="../library/rollup-banner/"><img src="../drawings/thumbs/rollup-banner.svg" width="24%" alt="roll-up banner 易拉宝"></a>
<a href="../library/signpost/"><img src="../drawings/thumbs/signpost.svg" width="24%" alt="fingerpost 指路牌"></a>
<a href="../library/totem-sign/"><img src="../drawings/thumbs/totem-sign.svg" width="24%" alt="totem sign 导视立牌"></a>
</p>

**barrier**

<p>
<a href="../library/balustrade/"><img src="../drawings/thumbs/balustrade.svg" width="24%" alt="balustrade 栏杆"></a>
<a href="../library/bollard/"><img src="../drawings/thumbs/bollard.svg" width="24%" alt="bollards 隔离柱"></a>
<a href="../library/glass-barrier/"><img src="../drawings/thumbs/glass-barrier.svg" width="24%" alt="glass balustrade 玻璃护栏"></a>
<a href="../library/stanchion/"><img src="../drawings/thumbs/stanchion.svg" width="24%" alt="queue barrier 一米线"></a>
<a href="../library/turnstile/"><img src="../drawings/thumbs/turnstile.svg" width="24%" alt="turnstile 闸机"></a>
</p>

**lighting**

<p>
<a href="../library/chandelier/"><img src="../drawings/thumbs/chandelier.svg" width="24%" alt="chandelier 枝形吊灯"></a>
<a href="../library/crystal-rain/"><img src="../drawings/thumbs/crystal-rain.svg" width="24%" alt="crystal rain ceiling light 水晶雨吊灯"></a>
<a href="../library/desk-lamp/"><img src="../drawings/thumbs/desk-lamp.svg" width="24%" alt="table lamp 台灯"></a>
<a href="../library/downlight/"><img src="../drawings/thumbs/downlight.svg" width="24%" alt="recessed downlight 筒灯"></a>
<a href="../library/floor-lamp/"><img src="../drawings/thumbs/floor-lamp.svg" width="24%" alt="floor lamp 落地灯"></a>
<a href="../library/light-bulb/"><img src="../drawings/thumbs/light-bulb.svg" width="24%" alt="light bulb 灯泡"></a>
<a href="../library/linear-light/"><img src="../drawings/thumbs/linear-light.svg" width="24%" alt="linear pendant 长条吊灯"></a>
<a href="../library/paper-lantern/"><img src="../drawings/thumbs/paper-lantern.svg" width="24%" alt="paper lantern 灯笼"></a>
<a href="../library/pendant/"><img src="../drawings/thumbs/pendant.svg" width="24%" alt="pendant light 吊灯"></a>
<a href="../library/pipe-lamp/"><img src="../drawings/thumbs/pipe-lamp.svg" width="24%" alt="pipe wall lamp 水管灯"></a>
<a href="../library/ring-pendant/"><img src="../drawings/thumbs/ring-pendant.svg" width="24%" alt="ring pendant light 环形吊灯"></a>
<a href="../library/stage-light/"><img src="../drawings/thumbs/stage-light.svg" width="24%" alt="stage light 舞台灯"></a>
<a href="../library/street-lamp/"><img src="../drawings/thumbs/street-lamp.svg" width="24%" alt="street lamp 路灯"></a>
<a href="../library/string-lights/"><img src="../drawings/thumbs/string-lights.svg" width="24%" alt="string lights 串灯"></a>
<a href="../library/track-spot/"><img src="../drawings/thumbs/track-spot.svg" width="24%" alt="track spotlights 轨道射灯"></a>
<a href="../library/wall-lamp/"><img src="../drawings/thumbs/wall-lamp.svg" width="24%" alt="wall lamp 壁灯"></a>
</p>

**ceiling**

<p>
<a href="../library/duct/"><img src="../drawings/thumbs/duct.svg" width="24%" alt="air duct run 风管"></a>
<a href="../library/pipe-ceiling/"><img src="../drawings/thumbs/pipe-ceiling.svg" width="24%" alt="exposed services ceiling 工业管道吊顶"></a>
<a href="../library/slat-ceiling/"><img src="../drawings/thumbs/slat-ceiling.svg" width="24%" alt="slat ceiling 格栅吊顶"></a>
<a href="../library/truss/"><img src="../drawings/thumbs/truss.svg" width="24%" alt="box truss 桁架"></a>
</p>

**partition**

<p>
<a href="../library/breeze-block-wall/"><img src="../drawings/thumbs/breeze-block-wall.svg" width="24%" alt="breeze block wall 镂空砖墙"></a>
<a href="../library/brick-wall/"><img src="../drawings/thumbs/brick-wall.svg" width="24%" alt="brick wall 砖墙"></a>
<a href="../library/fence/"><img src="../drawings/thumbs/fence.svg" width="24%" alt="fence 围栏"></a>
<a href="../library/folding-screen/"><img src="../drawings/thumbs/folding-screen.svg" width="24%" alt="folding screen 折屏"></a>
<a href="../library/lattice-screen/"><img src="../drawings/thumbs/lattice-screen.svg" width="24%" alt="lattice screen 窗棂隔断"></a>
<a href="../library/slat-partition/"><img src="../drawings/thumbs/slat-partition.svg" width="24%" alt="slat partition 格栅隔断"></a>
</p>

**opening**

<p>
<a href="../library/door/"><img src="../drawings/thumbs/door.svg" width="24%" alt="door 门"></a>
<a href="../library/door-pull/"><img src="../drawings/thumbs/door-pull.svg" width="24%" alt="door pull handle 门拉手"></a>
<a href="../library/dormer-window/"><img src="../drawings/thumbs/dormer-window.svg" width="24%" alt="dormer window 老虎窗"></a>
<a href="../library/shopfront/"><img src="../drawings/thumbs/shopfront.svg" width="24%" alt="glass shopfront 玻璃门面"></a>
<a href="../library/window/"><img src="../drawings/thumbs/window.svg" width="24%" alt="window 窗"></a>
</p>

**heritage**

<p>
<a href="../library/brick-gate/"><img src="../drawings/thumbs/brick-gate.svg" width="24%" alt="carved brick doorway 砖雕门头"></a>
<a href="../library/city-gate/"><img src="../drawings/thumbs/city-gate.svg" width="24%" alt="city gate 城门楼"></a>
<a href="../library/classical-column/"><img src="../drawings/thumbs/classical-column.svg" width="24%" alt="classical column 欧式柱"></a>
<a href="../library/corridor/"><img src="../drawings/thumbs/corridor.svg" width="24%" alt="covered walkway 连廊"></a>
<a href="../library/dougong/"><img src="../drawings/thumbs/dougong.svg" width="24%" alt="bracket set 斗拱"></a>
<a href="../library/garden-wall/"><img src="../drawings/thumbs/garden-wall.svg" width="24%" alt="chinese garden wall 中式景墙"></a>
<a href="../library/hall/"><img src="../drawings/thumbs/hall.svg" width="24%" alt="timber hall 殿堂 / 祠堂"></a>
<a href="../library/hip-roof/"><img src="../drawings/thumbs/hip-roof.svg" width="24%" alt="hipped roof 歇山 / 庑殿屋顶"></a>
<a href="../library/moon-gate/"><img src="../drawings/thumbs/moon-gate.svg" width="24%" alt="moon gate 月洞门"></a>
<a href="../library/opera-stage/"><img src="../drawings/thumbs/opera-stage.svg" width="24%" alt="opera stage 戏台"></a>
<a href="../library/pagoda/"><img src="../drawings/thumbs/pagoda.svg" width="24%" alt="storeyed tower 阁楼 / 塔"></a>
<a href="../library/paifang/"><img src="../drawings/thumbs/paifang.svg" width="24%" alt="paifang gateway 牌坊"></a>
<a href="../library/pavilion/"><img src="../drawings/thumbs/pavilion.svg" width="24%" alt="garden pavilion 亭子"></a>
<a href="../library/stele/"><img src="../drawings/thumbs/stele.svg" width="24%" alt="stele 石碑"></a>
<a href="../library/stone-arch/"><img src="../drawings/thumbs/stone-arch.svg" width="24%" alt="stone arch 石拱门"></a>
<a href="../library/stone-lantern/"><img src="../drawings/thumbs/stone-lantern.svg" width="24%" alt="stone lantern 石灯笼"></a>
<a href="../library/stone-ring/"><img src="../drawings/thumbs/stone-ring.svg" width="24%" alt="stone circle 石阵"></a>
<a href="../library/thatched-hut/"><img src="../drawings/thumbs/thatched-hut.svg" width="24%" alt="thatched hut 茅草屋"></a>
<a href="../library/tile-roof/"><img src="../drawings/thumbs/tile-roof.svg" width="24%" alt="tiled roof 瓦屋顶"></a>
<a href="../library/timber-gate/"><img src="../drawings/thumbs/timber-gate.svg" width="24%" alt="timber gatehouse 中式大门"></a>
</p>

**seating**

<p>
<a href="../library/armchair-lounge/"><img src="../drawings/thumbs/armchair-lounge.svg" width="24%" alt="lounge armchair 休闲单椅"></a>
<a href="../library/bar-stool/"><img src="../drawings/thumbs/bar-stool.svg" width="24%" alt="bar stool 吧椅"></a>
<a href="../library/bean-bag/"><img src="../drawings/thumbs/bean-bag.svg" width="24%" alt="bean bag 懒人沙发"></a>
<a href="../library/bench-gallery/"><img src="../drawings/thumbs/bench-gallery.svg" width="24%" alt="gallery bench 展厅长凳"></a>
<a href="../library/bench-seating/"><img src="../drawings/thumbs/bench-seating.svg" width="24%" alt="auditorium seating 影院座椅"></a>
<a href="../library/bench-trestle/"><img src="../drawings/thumbs/bench-trestle.svg" width="24%" alt="trestle bench 中式条凳"></a>
<a href="../library/camp-chair/"><img src="../drawings/thumbs/camp-chair.svg" width="24%" alt="folding camp chair 露营椅"></a>
<a href="../library/chair-cane/"><img src="../drawings/thumbs/chair-cane.svg" width="24%" alt="cane-back chair 藤面椅"></a>
<a href="../library/chair-dining/"><img src="../drawings/thumbs/chair-dining.svg" width="24%" alt="dining chair 餐椅"></a>
<a href="../library/chair-official/"><img src="../drawings/thumbs/chair-official.svg" width="24%" alt="chinese official chair 官帽椅"></a>
<a href="../library/chair-rattan/"><img src="../drawings/thumbs/chair-rattan.svg" width="24%" alt="rattan basket chair 藤编圆椅"></a>
<a href="../library/chair-shell/"><img src="../drawings/thumbs/chair-shell.svg" width="24%" alt="shell chair 壳体椅"></a>
<a href="../library/folding-chair/"><img src="../drawings/thumbs/folding-chair.svg" width="24%" alt="folding chair 折叠椅"></a>
<a href="../library/office-chair/"><img src="../drawings/thumbs/office-chair.svg" width="24%" alt="task chair 办公椅"></a>
<a href="../library/pouf/"><img src="../drawings/thumbs/pouf.svg" width="24%" alt="pouf 软凳墩"></a>
<a href="../library/sofa-modular/"><img src="../drawings/thumbs/sofa-modular.svg" width="24%" alt="modular sofa 模块沙发"></a>
<a href="../library/stool-round/"><img src="../drawings/thumbs/stool-round.svg" width="24%" alt="round stool 圆凳"></a>
<a href="../library/stump-stool/"><img src="../drawings/thumbs/stump-stool.svg" width="24%" alt="tree stump stool 树桩凳"></a>
</p>

**table**

<p>
<a href="../library/altar-table/"><img src="../drawings/thumbs/altar-table.svg" width="24%" alt="chinese long table 条案"></a>
<a href="../library/coffee-table/"><img src="../drawings/thumbs/coffee-table.svg" width="24%" alt="coffee table 茶几"></a>
<a href="../library/picnic-table/"><img src="../drawings/thumbs/picnic-table.svg" width="24%" alt="picnic table 户外连体桌椅"></a>
<a href="../library/reception-desk/"><img src="../drawings/thumbs/reception-desk.svg" width="24%" alt="reception desk 接待台"></a>
<a href="../library/table-rect/"><img src="../drawings/thumbs/table-rect.svg" width="24%" alt="rectangular table 长方桌"></a>
<a href="../library/table-round/"><img src="../drawings/thumbs/table-round.svg" width="24%" alt="round table 圆桌"></a>
<a href="../library/workbench/"><img src="../drawings/thumbs/workbench.svg" width="24%" alt="craftsman's workbench 木工台"></a>
<a href="../library/workstation/"><img src="../drawings/thumbs/workstation.svg" width="24%" alt="workstation cluster 办公工位"></a>
</p>

**storage**

<p>
<a href="../library/cabinet/"><img src="../drawings/thumbs/cabinet.svg" width="24%" alt="cabinet 柜子"></a>
<a href="../library/coat-rack/"><img src="../drawings/thumbs/coat-rack.svg" width="24%" alt="coat and umbrella stand 衣帽架与雨伞架"></a>
<a href="../library/gondola-shelf/"><img src="../drawings/thumbs/gondola-shelf.svg" width="24%" alt="gondola shelf 超市货架"></a>
<a href="../library/kitchen/"><img src="../drawings/thumbs/kitchen.svg" width="24%" alt="kitchen unit 厨房橱柜"></a>
<a href="../library/rack-industrial/"><img src="../drawings/thumbs/rack-industrial.svg" width="24%" alt="industrial rack 仓储货架"></a>
<a href="../library/shelf-grid/"><img src="../drawings/thumbs/shelf-grid.svg" width="24%" alt="grid shelf 格子架"></a>
</p>

**soft**

<p>
<a href="../library/bed/"><img src="../drawings/thumbs/bed.svg" width="24%" alt="bed 床"></a>
<a href="../library/curtain/"><img src="../drawings/thumbs/curtain.svg" width="24%" alt="curtain 窗帘"></a>
<a href="../library/pillow/"><img src="../drawings/thumbs/pillow.svg" width="24%" alt="throw pillow 抱枕"></a>
</p>

**structure**

<p>
<a href="../library/air-conditioner/"><img src="../drawings/thumbs/air-conditioner.svg" width="24%" alt="air conditioner 空调"></a>
<a href="../library/column-clad/"><img src="../drawings/thumbs/column-clad.svg" width="24%" alt="clad column 包柱"></a>
<a href="../library/escalator/"><img src="../drawings/thumbs/escalator.svg" width="24%" alt="escalator 自动扶梯"></a>
<a href="../library/fire-cabinet/"><img src="../drawings/thumbs/fire-cabinet.svg" width="24%" alt="fire hose cabinet 消防箱"></a>
<a href="../library/lift/"><img src="../drawings/thumbs/lift.svg" width="24%" alt="lift shaft and car 电梯"></a>
<a href="../library/spiral-stair/"><img src="../drawings/thumbs/spiral-stair.svg" width="24%" alt="spiral stair 旋转楼梯"></a>
<a href="../library/stairs/"><img src="../drawings/thumbs/stairs.svg" width="24%" alt="steps 台阶 / 楼梯"></a>
<a href="../library/washroom/"><img src="../drawings/thumbs/washroom.svg" width="24%" alt="washroom fittings 洗手台与马桶"></a>
</p>

**outdoor**

<p>
<a href="../library/campfire/"><img src="../drawings/thumbs/campfire.svg" width="24%" alt="campfire 篝火"></a>
<a href="../library/fountain/"><img src="../drawings/thumbs/fountain.svg" width="24%" alt="fountain 水景喷泉"></a>
<a href="../library/market-stall/"><img src="../drawings/thumbs/market-stall.svg" width="24%" alt="market stall 小吃摊"></a>
<a href="../library/parasol/"><img src="../drawings/thumbs/parasol.svg" width="24%" alt="parasol 遮阳伞"></a>
<a href="../library/planter/"><img src="../drawings/thumbs/planter.svg" width="24%" alt="planter 盆栽"></a>
<a href="../library/rock/"><img src="../drawings/thumbs/rock.svg" width="24%" alt="landscape rock 景石"></a>
<a href="../library/scholar-rock/"><img src="../drawings/thumbs/scholar-rock.svg" width="24%" alt="scholar's rock with holes 太湖石"></a>
<a href="../library/stepping-stones/"><img src="../drawings/thumbs/stepping-stones.svg" width="24%" alt="stepping stones 汀步"></a>
<a href="../library/stone-bridge/"><img src="../drawings/thumbs/stone-bridge.svg" width="24%" alt="arched bridge 石拱桥"></a>
<a href="../library/tent/"><img src="../drawings/thumbs/tent.svg" width="24%" alt="tent 帐篷"></a>
<a href="../library/traffic-light/"><img src="../drawings/thumbs/traffic-light.svg" width="24%" alt="traffic light 红绿灯"></a>
</p>

**plant**

<p>
<a href="../library/bamboo/"><img src="../drawings/thumbs/bamboo.svg" width="24%" alt="bamboo 竹子"></a>
<a href="../library/bonsai/"><img src="../drawings/thumbs/bonsai.svg" width="24%" alt="bonsai 盆景"></a>
<a href="../library/bouquet/"><img src="../drawings/thumbs/bouquet.svg" width="24%" alt="flowers in a vase 花束瓶花"></a>
<a href="../library/climbing-plant/"><img src="../drawings/thumbs/climbing-plant.svg" width="24%" alt="climbing plant on trellis 爬藤墙"></a>
<a href="../library/hedge/"><img src="../drawings/thumbs/hedge.svg" width="24%" alt="hedge 绿篱"></a>
<a href="../library/houseplant/"><img src="../drawings/thumbs/houseplant.svg" width="24%" alt="large-leaf houseplant 大叶绿植"></a>
<a href="../library/reed/"><img src="../drawings/thumbs/reed.svg" width="24%" alt="reeds 芦苇"></a>
<a href="../library/tree/"><img src="../drawings/thumbs/tree.svg" width="24%" alt="tree 树"></a>
</p>

**instrument**

<p>
<a href="../library/bell-rack/"><img src="../drawings/thumbs/bell-rack.svg" width="24%" alt="chime bell rack 编钟架"></a>
<a href="../library/drum/"><img src="../drawings/thumbs/drum.svg" width="24%" alt="barrel drum 大鼓"></a>
<a href="../library/erhu/"><img src="../drawings/thumbs/erhu.svg" width="24%" alt="erhu fiddle 二胡"></a>
<a href="../library/flute-stand/"><img src="../drawings/thumbs/flute-stand.svg" width="24%" alt="flute stand 笛箫架"></a>
<a href="../library/gong/"><img src="../drawings/thumbs/gong.svg" width="24%" alt="gong 锣"></a>
<a href="../library/guzheng/"><img src="../drawings/thumbs/guzheng.svg" width="24%" alt="guzheng zither 古筝"></a>
<a href="../library/konghou/"><img src="../drawings/thumbs/konghou.svg" width="24%" alt="bow harp 箜篌 / 竖琴"></a>
<a href="../library/lusheng/"><img src="../drawings/thumbs/lusheng.svg" width="24%" alt="mouth organ 芦笙"></a>
<a href="../library/panpipes/"><img src="../drawings/thumbs/panpipes.svg" width="24%" alt="panpipes 排箫"></a>
<a href="../library/pipa/"><img src="../drawings/thumbs/pipa.svg" width="24%" alt="pipa lute 琵琶"></a>
<a href="../library/stone-chimes/"><img src="../drawings/thumbs/stone-chimes.svg" width="24%" alt="stone chimes 编磬"></a>
</p>

**lab**

<p>
<a href="../library/balance-scale/"><img src="../drawings/thumbs/balance-scale.svg" width="24%" alt="balance scale 天平"></a>
<a href="../library/lab-bench/"><img src="../drawings/thumbs/lab-bench.svg" width="24%" alt="laboratory bench 实验台"></a>
<a href="../library/lab-glassware/"><img src="../drawings/thumbs/lab-glassware.svg" width="24%" alt="laboratory glassware 实验室玻璃器皿"></a>
<a href="../library/microscope/"><img src="../drawings/thumbs/microscope.svg" width="24%" alt="microscope 显微镜"></a>
</p>

**vehicle**

<p>
<a href="../library/bicycle/"><img src="../drawings/thumbs/bicycle.svg" width="24%" alt="bicycle 自行车"></a>
<a href="../library/steam-train/"><img src="../drawings/thumbs/steam-train.svg" width="24%" alt="steam locomotive 蒸汽火车头"></a>
<a href="../library/tram/"><img src="../drawings/thumbs/tram.svg" width="24%" alt="vintage tram 老式电车"></a>
</p>

**props**

<p>
<a href="../library/anchor/"><img src="../drawings/thumbs/anchor.svg" width="24%" alt="anchor 船锚"></a>
<a href="../library/barrel/"><img src="../drawings/thumbs/barrel.svg" width="24%" alt="wooden barrel 木桶"></a>
<a href="../library/beer-glass/"><img src="../drawings/thumbs/beer-glass.svg" width="24%" alt="beer glass 啤酒杯"></a>
<a href="../library/boat/"><img src="../drawings/thumbs/boat.svg" width="24%" alt="wooden boat 木船"></a>
<a href="../library/books/"><img src="../drawings/thumbs/books.svg" width="24%" alt="books 书籍"></a>
<a href="../library/bottle-cap/"><img src="../drawings/thumbs/bottle-cap.svg" width="24%" alt="crown cap wall piece 啤酒瓶盖"></a>
<a href="../library/brew-tank/"><img src="../drawings/thumbs/brew-tank.svg" width="24%" alt="brewing tank 酿酒罐"></a>
<a href="../library/cake-stand/"><img src="../drawings/thumbs/cake-stand.svg" width="24%" alt="tiered stand and cloche 点心架与餐罩"></a>
<a href="../library/camera/"><img src="../drawings/thumbs/camera.svg" width="24%" alt="camera 相机"></a>
<a href="../library/cart/"><img src="../drawings/thumbs/cart.svg" width="24%" alt="wooden cart 木推车"></a>
<a href="../library/container/"><img src="../drawings/thumbs/container.svg" width="24%" alt="shipping container 集装箱"></a>
<a href="../library/crate-wood/"><img src="../drawings/thumbs/crate-wood.svg" width="24%" alt="wooden crate 木箱"></a>
<a href="../library/electric-motor/"><img src="../drawings/thumbs/electric-motor.svg" width="24%" alt="electric motor 电机"></a>
<a href="../library/farm-tool/"><img src="../drawings/thumbs/farm-tool.svg" width="24%" alt="farm tools 农具"></a>
<a href="../library/gear/"><img src="../drawings/thumbs/gear.svg" width="24%" alt="gear 齿轮"></a>
<a href="../library/glass-bottle/"><img src="../drawings/thumbs/glass-bottle.svg" width="24%" alt="bottle 酒瓶"></a>
<a href="../library/globe/"><img src="../drawings/thumbs/globe.svg" width="24%" alt="globe 地球仪"></a>
<a href="../library/grain-sack/"><img src="../drawings/thumbs/grain-sack.svg" width="24%" alt="sack 麻袋"></a>
<a href="../library/jar/"><img src="../drawings/thumbs/jar.svg" width="24%" alt="ceramic jar 陶罐"></a>
<a href="../library/keg/"><img src="../drawings/thumbs/keg.svg" width="24%" alt="beer keg 啤酒桶"></a>
<a href="../library/koi/"><img src="../drawings/thumbs/koi.svg" width="24%" alt="school of koi 锦鲤"></a>
<a href="../library/log-pile/"><img src="../drawings/thumbs/log-pile.svg" width="24%" alt="log pile 柴火堆"></a>
<a href="../library/pallet/"><img src="../drawings/thumbs/pallet.svg" width="24%" alt="pallet 托盘"></a>
<a href="../library/person/"><img src="../drawings/thumbs/person.svg" width="24%" alt="scale figure 剪影人"></a>
<a href="../library/pet/"><img src="../drawings/thumbs/pet.svg" width="24%" alt="flat cat or dog 猫狗"></a>
<a href="../library/pipe-valve/"><img src="../drawings/thumbs/pipe-valve.svg" width="24%" alt="pipe with valve 管道阀门"></a>
<a href="../library/plaster-solids/"><img src="../drawings/thumbs/plaster-solids.svg" width="24%" alt="plaster drawing solids 石膏几何体"></a>
<a href="../library/poly-animal/"><img src="../drawings/thumbs/poly-animal.svg" width="24%" alt="low-poly animal 几何动物"></a>
<a href="../library/printer/"><img src="../drawings/thumbs/printer.svg" width="24%" alt="office printer 打印机"></a>
<a href="../library/retro-tv/"><img src="../drawings/thumbs/retro-tv.svg" width="24%" alt="retro television 老式电视机"></a>
<a href="../library/rocket/"><img src="../drawings/thumbs/rocket.svg" width="24%" alt="rocket 火箭"></a>
<a href="../library/sail-boat/"><img src="../drawings/thumbs/sail-boat.svg" width="24%" alt="sailing boat 帆船"></a>
<a href="../library/satellite/"><img src="../drawings/thumbs/satellite.svg" width="24%" alt="satellite 卫星"></a>
<a href="../library/sculpture-abstract/"><img src="../drawings/thumbs/sculpture-abstract.svg" width="24%" alt="abstract sculpture 抽象雕塑"></a>
<a href="../library/stone-mill/"><img src="../drawings/thumbs/stone-mill.svg" width="24%" alt="stone mill 石磨"></a>
<a href="../library/suitcase/"><img src="../drawings/thumbs/suitcase.svg" width="24%" alt="vintage suitcase 皮箱"></a>
<a href="../library/teapot/"><img src="../drawings/thumbs/teapot.svg" width="24%" alt="teapot 茶壶"></a>
<a href="../library/tripod/"><img src="../drawings/thumbs/tripod.svg" width="24%" alt="tripod 三脚架"></a>
<a href="../library/vase/"><img src="../drawings/thumbs/vase.svg" width="24%" alt="vase with branches 花瓶"></a>
<a href="../library/vending-machine/"><img src="../drawings/thumbs/vending-machine.svg" width="24%" alt="vending machine 自动售货机"></a>
<a href="../library/visitor/"><img src="../drawings/thumbs/visitor.svg" width="24%" alt="flat coloured visitor 2D 人物"></a>
<a href="../library/waste-bin/"><img src="../drawings/thumbs/waste-bin.svg" width="24%" alt="recycling bins 垃圾桶"></a>
<a href="../library/water-wheel/"><img src="../drawings/thumbs/water-wheel.svg" width="24%" alt="water wheel 水车"></a>
<a href="../library/windmill/"><img src="../drawings/thumbs/windmill.svg" width="24%" alt="windmill 风车"></a>
<a href="../library/winnower/"><img src="../drawings/thumbs/winnower.svg" width="24%" alt="winnowing machine 扇谷风车"></a>
<a href="../library/woven-basket/"><img src="../drawings/thumbs/woven-basket.svg" width="24%" alt="woven basket 箩筐"></a>
</p>

**set**

<p>
<a href="../library/gear-wall/"><img src="../drawings/thumbs/gear-wall.svg" width="24%" alt="meshing gear wall 齿轮墙"></a>
<a href="../library/set-dining/"><img src="../drawings/thumbs/set-dining.svg" width="24%" alt="dining set 餐桌椅组合"></a>
<a href="../library/set-exhibit/"><img src="../drawings/thumbs/set-exhibit.svg" width="24%" alt="exhibit unit 展示单元组合"></a>
<a href="../library/set-lounge/"><img src="../drawings/thumbs/set-lounge.svg" width="24%" alt="lounge set 会客沙发组合"></a>
<a href="../library/tea-room/"><img src="../drawings/thumbs/tea-room.svg" width="24%" alt="tea table set 茶席"></a>
<a href="../library/zen-garden/"><img src="../drawings/thumbs/zen-garden.svg" width="24%" alt="courtyard garden set 庭院小品"></a>
</p>

## Limites

- Formes génériques, pas des copies de meubles d’auteur ni de bâtiments réels.
- Pour la conception et la visualisation. Pas des plans de structure, de sécurité incendie ou de fabrication.
- Les fichiers IES sont calculés, non mesurés.

## Participer

Nouveaux composants, corrections et traductions sont les bienvenus. [CONTRIBUTING.md](../CONTRIBUTING.md)

## Licence

Code : MIT. Modèles et dessins : CC0, tout usage permis. [LICENSE](../LICENSE)

Cette traduction n’a pas été relue par un locuteur natif. Les corrections sont les bienvenues.
