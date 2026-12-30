![Exhibition Design Assets](../drawings/hero.svg)

[English](../README.md) · [中文](README.zh.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · **Français** · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [العربية](README.ar.md) · [हिन्दी](README.hi.md) · [Bahasa Indonesia](README.id.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md)

Je conçois des musées et des expositions. Les bons composants sont rares, et plus rares encore ceux que l’on peut redimensionner. Ceux-ci sont gratuits pour tous, et un agent peut en changer les dimensions.

85 composants · 307 versions prêtes · SKP DWG DXF GLB IES

## Avec un agent

Donnez ce lien à votre agent et dites ce qu’il vous faut.

```
Utilise https://github.com/realmoogone/exhibition-design-assets. Il me faut un canapé 4 places de 2,9 m de large et une vitrine table de 1,8 m, en SKP.
```

[SKILL.md](../skills/exhibition-assets/SKILL.md)

## Télécharger un fichier

Ouvrez un dessin ci-dessous, puis choisissez la version et le format.

## Redimensionner dans SketchUp

Sélectionnez le composant et changez les nombres. Il est reconstruit sur place.

```ruby
load 'C:/exhibition-design-assets/sketchup/exkit.rb'
ExKit.insert('sofa-modular', seats: 3)
ExKit.update(seats: 4, depth: 950)
```

## Ligne de commande

Python 3.9 ou plus récent. Rien d’autre à installer.

```
git clone --depth 1 https://github.com/realmoogone/exhibition-design-assets
cd exhibition-design-assets
python -m exkit search sofa
python -m exkit build sofa-modular seats=4 -f glb,dxf,rb -o out
python -m exkit ies --beam 24 --lumens 1200 -o out/spot24.ies
```

## Catalogue

**display**

<p>
<a href="../library/display-wall/"><img src="../drawings/thumbs/display-wall.svg" width="24%" alt="display wall 展墙"></a>
<a href="../library/easel/"><img src="../drawings/thumbs/easel.svg" width="24%" alt="easel 画架"></a>
<a href="../library/niche-wall/"><img src="../drawings/thumbs/niche-wall.svg" width="24%" alt="niche wall 壁龛展墙"></a>
<a href="../library/picture-frame/"><img src="../drawings/thumbs/picture-frame.svg" width="24%" alt="picture frame 画框"></a>
<a href="../library/plinth/"><img src="../drawings/thumbs/plinth.svg" width="24%" alt="display plinth 展台"></a>
<a href="../library/plinth-steps/"><img src="../drawings/thumbs/plinth-steps.svg" width="24%" alt="stepped plinth 阶梯展台"></a>
<a href="../library/showcase-table/"><img src="../drawings/thumbs/showcase-table.svg" width="24%" alt="table showcase 桌式展柜"></a>
<a href="../library/showcase-tall/"><img src="../drawings/thumbs/showcase-tall.svg" width="24%" alt="free-standing showcase 独立立柜"></a>
<a href="../library/showcase-wall/"><img src="../drawings/thumbs/showcase-wall.svg" width="24%" alt="wall showcase 沿墙通柜"></a>
</p>

**media**

<p>
<a href="../library/display-screen/"><img src="../drawings/thumbs/display-screen.svg" width="24%" alt="display screen 显示屏"></a>
<a href="../library/projector/"><img src="../drawings/thumbs/projector.svg" width="24%" alt="ceiling projector 投影机"></a>
<a href="../library/touch-kiosk/"><img src="../drawings/thumbs/touch-kiosk.svg" width="24%" alt="touch kiosk 触摸一体机"></a>
<a href="../library/video-wall/"><img src="../drawings/thumbs/video-wall.svg" width="24%" alt="video wall 拼接屏 / LED 屏"></a>
</p>

**signage**

<p>
<a href="../library/label-stand/"><img src="../drawings/thumbs/label-stand.svg" width="24%" alt="label stand 说明牌"></a>
<a href="../library/lightbox/"><img src="../drawings/thumbs/lightbox.svg" width="24%" alt="light box 灯箱"></a>
<a href="../library/signpost/"><img src="../drawings/thumbs/signpost.svg" width="24%" alt="fingerpost 指路牌"></a>
<a href="../library/totem-sign/"><img src="../drawings/thumbs/totem-sign.svg" width="24%" alt="totem sign 导视立牌"></a>
</p>

**barrier**

<p>
<a href="../library/glass-barrier/"><img src="../drawings/thumbs/glass-barrier.svg" width="24%" alt="glass balustrade 玻璃护栏"></a>
<a href="../library/stanchion/"><img src="../drawings/thumbs/stanchion.svg" width="24%" alt="queue barrier 一米线"></a>
<a href="../library/turnstile/"><img src="../drawings/thumbs/turnstile.svg" width="24%" alt="turnstile 闸机"></a>
</p>

**lighting**

<p>
<a href="../library/desk-lamp/"><img src="../drawings/thumbs/desk-lamp.svg" width="24%" alt="table lamp 台灯"></a>
<a href="../library/downlight/"><img src="../drawings/thumbs/downlight.svg" width="24%" alt="recessed downlight 筒灯"></a>
<a href="../library/floor-lamp/"><img src="../drawings/thumbs/floor-lamp.svg" width="24%" alt="floor lamp 落地灯"></a>
<a href="../library/linear-light/"><img src="../drawings/thumbs/linear-light.svg" width="24%" alt="linear pendant 长条吊灯"></a>
<a href="../library/pendant/"><img src="../drawings/thumbs/pendant.svg" width="24%" alt="pendant light 吊灯"></a>
<a href="../library/track-spot/"><img src="../drawings/thumbs/track-spot.svg" width="24%" alt="track spotlights 轨道射灯"></a>
</p>

**ceiling**

<p>
<a href="../library/pipe-ceiling/"><img src="../drawings/thumbs/pipe-ceiling.svg" width="24%" alt="exposed services ceiling 工业管道吊顶"></a>
<a href="../library/slat-ceiling/"><img src="../drawings/thumbs/slat-ceiling.svg" width="24%" alt="slat ceiling 格栅吊顶"></a>
<a href="../library/truss/"><img src="../drawings/thumbs/truss.svg" width="24%" alt="box truss 桁架"></a>
</p>

**partition**

<p>
<a href="../library/breeze-block-wall/"><img src="../drawings/thumbs/breeze-block-wall.svg" width="24%" alt="breeze block wall 镂空砖墙"></a>
<a href="../library/fence/"><img src="../drawings/thumbs/fence.svg" width="24%" alt="fence 围栏"></a>
<a href="../library/folding-screen/"><img src="../drawings/thumbs/folding-screen.svg" width="24%" alt="folding screen 折屏"></a>
<a href="../library/lattice-screen/"><img src="../drawings/thumbs/lattice-screen.svg" width="24%" alt="lattice screen 窗棂隔断"></a>
<a href="../library/slat-partition/"><img src="../drawings/thumbs/slat-partition.svg" width="24%" alt="slat partition 格栅隔断"></a>
</p>

**opening**

<p>
<a href="../library/door/"><img src="../drawings/thumbs/door.svg" width="24%" alt="door 门"></a>
<a href="../library/shopfront/"><img src="../drawings/thumbs/shopfront.svg" width="24%" alt="glass shopfront 玻璃门面"></a>
<a href="../library/window/"><img src="../drawings/thumbs/window.svg" width="24%" alt="window 窗"></a>
</p>

**heritage**

<p>
<a href="../library/moon-gate/"><img src="../drawings/thumbs/moon-gate.svg" width="24%" alt="moon gate 月洞门"></a>
<a href="../library/paifang/"><img src="../drawings/thumbs/paifang.svg" width="24%" alt="paifang gateway 牌坊"></a>
<a href="../library/tile-roof/"><img src="../drawings/thumbs/tile-roof.svg" width="24%" alt="tiled roof 瓦屋顶"></a>
</p>

**seating**

<p>
<a href="../library/armchair-lounge/"><img src="../drawings/thumbs/armchair-lounge.svg" width="24%" alt="lounge armchair 休闲单椅"></a>
<a href="../library/bar-stool/"><img src="../drawings/thumbs/bar-stool.svg" width="24%" alt="bar stool 吧椅"></a>
<a href="../library/bench-gallery/"><img src="../drawings/thumbs/bench-gallery.svg" width="24%" alt="gallery bench 展厅长凳"></a>
<a href="../library/bench-trestle/"><img src="../drawings/thumbs/bench-trestle.svg" width="24%" alt="trestle bench 中式条凳"></a>
<a href="../library/chair-dining/"><img src="../drawings/thumbs/chair-dining.svg" width="24%" alt="dining chair 餐椅"></a>
<a href="../library/folding-chair/"><img src="../drawings/thumbs/folding-chair.svg" width="24%" alt="folding chair 折叠椅"></a>
<a href="../library/office-chair/"><img src="../drawings/thumbs/office-chair.svg" width="24%" alt="task chair 办公椅"></a>
<a href="../library/pouf/"><img src="../drawings/thumbs/pouf.svg" width="24%" alt="pouf 软凳墩"></a>
<a href="../library/sofa-modular/"><img src="../drawings/thumbs/sofa-modular.svg" width="24%" alt="modular sofa 模块沙发"></a>
<a href="../library/stool-round/"><img src="../drawings/thumbs/stool-round.svg" width="24%" alt="round stool 圆凳"></a>
</p>

**table**

<p>
<a href="../library/coffee-table/"><img src="../drawings/thumbs/coffee-table.svg" width="24%" alt="coffee table 茶几"></a>
<a href="../library/reception-desk/"><img src="../drawings/thumbs/reception-desk.svg" width="24%" alt="reception desk 接待台"></a>
<a href="../library/table-rect/"><img src="../drawings/thumbs/table-rect.svg" width="24%" alt="rectangular table 长方桌"></a>
<a href="../library/table-round/"><img src="../drawings/thumbs/table-round.svg" width="24%" alt="round table 圆桌"></a>
<a href="../library/workstation/"><img src="../drawings/thumbs/workstation.svg" width="24%" alt="workstation cluster 办公工位"></a>
</p>

**storage**

<p>
<a href="../library/cabinet/"><img src="../drawings/thumbs/cabinet.svg" width="24%" alt="cabinet 柜子"></a>
<a href="../library/gondola-shelf/"><img src="../drawings/thumbs/gondola-shelf.svg" width="24%" alt="gondola shelf 超市货架"></a>
<a href="../library/rack-industrial/"><img src="../drawings/thumbs/rack-industrial.svg" width="24%" alt="industrial rack 仓储货架"></a>
<a href="../library/shelf-grid/"><img src="../drawings/thumbs/shelf-grid.svg" width="24%" alt="grid shelf 格子架"></a>
</p>

**soft**

<p>
<a href="../library/bed/"><img src="../drawings/thumbs/bed.svg" width="24%" alt="bed 床"></a>
<a href="../library/curtain/"><img src="../drawings/thumbs/curtain.svg" width="24%" alt="curtain 窗帘"></a>
</p>

**structure**

<p>
<a href="../library/stairs/"><img src="../drawings/thumbs/stairs.svg" width="24%" alt="steps 台阶 / 楼梯"></a>
</p>

**outdoor**

<p>
<a href="../library/market-stall/"><img src="../drawings/thumbs/market-stall.svg" width="24%" alt="market stall 小吃摊"></a>
<a href="../library/parasol/"><img src="../drawings/thumbs/parasol.svg" width="24%" alt="parasol 遮阳伞"></a>
<a href="../library/planter/"><img src="../drawings/thumbs/planter.svg" width="24%" alt="planter 盆栽"></a>
<a href="../library/rock/"><img src="../drawings/thumbs/rock.svg" width="24%" alt="landscape rock 景石"></a>
</p>

**props**

<p>
<a href="../library/barrel/"><img src="../drawings/thumbs/barrel.svg" width="24%" alt="wooden barrel 木桶"></a>
<a href="../library/bell-rack/"><img src="../drawings/thumbs/bell-rack.svg" width="24%" alt="chime bell rack 编钟架"></a>
<a href="../library/boat/"><img src="../drawings/thumbs/boat.svg" width="24%" alt="wooden boat 木船"></a>
<a href="../library/books/"><img src="../drawings/thumbs/books.svg" width="24%" alt="books 书籍"></a>
<a href="../library/cart/"><img src="../drawings/thumbs/cart.svg" width="24%" alt="wooden cart 木推车"></a>
<a href="../library/container/"><img src="../drawings/thumbs/container.svg" width="24%" alt="shipping container 集装箱"></a>
<a href="../library/crate-wood/"><img src="../drawings/thumbs/crate-wood.svg" width="24%" alt="wooden crate 木箱"></a>
<a href="../library/drum/"><img src="../drawings/thumbs/drum.svg" width="24%" alt="drum on stand 鼓"></a>
<a href="../library/gear/"><img src="../drawings/thumbs/gear.svg" width="24%" alt="gear 齿轮"></a>
<a href="../library/gong/"><img src="../drawings/thumbs/gong.svg" width="24%" alt="gong 锣"></a>
<a href="../library/jar/"><img src="../drawings/thumbs/jar.svg" width="24%" alt="ceramic jar 陶罐"></a>
<a href="../library/keg/"><img src="../drawings/thumbs/keg.svg" width="24%" alt="beer keg 啤酒桶"></a>
<a href="../library/log-pile/"><img src="../drawings/thumbs/log-pile.svg" width="24%" alt="log pile 柴火堆"></a>
<a href="../library/pallet/"><img src="../drawings/thumbs/pallet.svg" width="24%" alt="pallet 托盘"></a>
<a href="../library/person/"><img src="../drawings/thumbs/person.svg" width="24%" alt="scale figure 剪影人"></a>
<a href="../library/vending-machine/"><img src="../drawings/thumbs/vending-machine.svg" width="24%" alt="vending machine 自动售货机"></a>
</p>

**set**

<p>
<a href="../library/set-dining/"><img src="../drawings/thumbs/set-dining.svg" width="24%" alt="dining set 餐桌椅组合"></a>
<a href="../library/set-exhibit/"><img src="../drawings/thumbs/set-exhibit.svg" width="24%" alt="exhibit unit 展示单元组合"></a>
<a href="../library/set-lounge/"><img src="../drawings/thumbs/set-lounge.svg" width="24%" alt="lounge set 会客沙发组合"></a>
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
