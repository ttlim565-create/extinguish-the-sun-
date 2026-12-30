# 素材台账（上架 Steam / App Store 版权备查）

更新：2026-12-30（人物版，组合一，用户已确认素材清单）

## 第三方素材：Poly Haven（全部 CC0 1.0 公共领域）

Poly Haven 全部资产均为 CC0：可商用、可修改、可用于广告变现游戏，
无需署名。官方授权说明：https://polyhaven.com/license
下载方式：Poly Haven 官方 API（api.polyhaven.com）+ dl.polyhaven.org。
使用方式：模型几何抽稀/量化压缩、纹理降采样后 base64 内嵌进
`www/index.html`（PH_ASSETS / PH_TEX），离线单文件，实例化渲染。

### 3D 模型
| 素材 | 作者 | 来源 | 游戏内用途 |
|---|---|---|---|
| Island Tree 02 | Rob Tuytel, Rico Cilliers | https://polyhaven.com/a/island_tree_02 | 主力大树（hi/lo LOD，叶片抽稀放大+叶面片填充；粉调=花海） |
| Grass Medium 02 | Rico Cilliers | https://polyhaven.com/a/grass_medium_02 | 近处草簇点缀、金调麦田、竹叶面片 |
| Rock Moss Set 01 | Kless Gyzen | https://polyhaven.com/a/rock_moss_set_01 | 苔藓岩石（取 3 块轮换） |
| Tree Stump 01 | Rob Tuytel | https://polyhaven.com/a/tree_stump_01 | 树桩 |
| Wild Rooibos Bush | James Ray Cock, Jenelle van Heerden | https://polyhaven.com/a/wild_rooibos_bush | 灌木 |
| Flower Gazania | James Ray Cock, Jenelle van Heerden | https://polyhaven.com/a/flower_gazania | 立体花丛（2 个变体） |
| Wooden Crate 01 | James Ray Cock | https://polyhaven.com/a/wooden_crate_01 | 木箱（出生点/收购站/农场） |
| Barrel 03 | Serhii Khromov | https://polyhaven.com/a/barrel_03 | 油桶 |

### PBR 纹理（含法线，降采样 512/384/256 内嵌）
| 素材 | 作者 | 来源 | 游戏内用途 |
|---|---|---|---|
| Leafy Grass | Charlotte Baglioni | https://polyhaven.com/a/leafy_grass | 地面草皮（割过地面同图浅调） |
| Bark Brown 01 | Rob Tuytel | https://polyhaven.com/a/bark_brown_01 | 树干/原木树皮 |
| Pine Bark | Dimitrios Savva | https://polyhaven.com/a/pine_bark | 雪原松树干 |
| Oak Wood Planks | Dimitrios Savva | https://polyhaven.com/a/oak_wood_planks | 谷仓墙（染红）、围栏、招牌、工具木柄、木桥 |
| Clay Roof Tiles 02 | Amal Kumar | https://polyhaven.com/a/clay_roof_tiles_02 | 屋顶瓦 |
| White Plaster Rough 01 | Rob Tuytel | https://polyhaven.com/a/white_plaster_rough_01 | 小屋/风车墙面 |
| Stony Dirt Path | eye-candy.xyz | https://polyhaven.com/a/stony_dirt_path | 土路 |
| Mossy Rock | Rob Tuytel | https://polyhaven.com/a/mossy_rock | 岩石/山体纹理 |
| Dirt | Charlotte Baglioni | https://polyhaven.com/a/dirt | 泥土（塘边等） |

模型自带纹理（树干/树枝/叶片、草簇、岩石、树桩、灌木、花、木箱、油桶
的 diffuse/normal/alpha）随对应模型同为 CC0，来源同上表模型页。

## 人物素材（人物版新增）
| 素材 | 作者 | 来源 | License | 游戏内用途 |
|---|---|---|---|---|
| Farmer（Ultimate Modular Men） | Quaternius | https://poly.pizza/m/7pn3R6hPvE ；原包 https://quaternius.com/packs/ultimatemodularcharacters.html | CC0 1.0（2026-12-30 于 Poly Pizza 模型页核对，页面标注 CC0） | 玩家全身（第三人称/第一人称影子）、收购站老板、农场工人、花海游客（换色变体）；动画只保留 Idle/Walk/Run/Wave/Interact，几何与动画量化压缩后内嵌（CHAR_META/CHAR_B64），原始 GLB 未提交仓库 |
| Brown Leather 纹理（albedo+normal，降采样 384） | Poly Haven | https://polyhaven.com/a/brown_leather | CC0 1.0 | 第一人称半指手套皮革 |

## 程序化自制（无第三方版权）
- 收购站精细皮卡货车、拖拉机、第一人称工具与手臂（三节手指/指甲/卷袖，握姿按工具切换）、
  松树（针叶锥层）、竹子（竹节+叶面片）、蘑菇、原木堆、麦穗氛围、
  草海实例化叶片 + shader、干草/金属程序化贴图、农场建筑、粒子、UI
  ——均为本项目代码生成。
- Three.js r147（MIT License，文件内保留版权头）。

## 已移除 / 未采用
- Kenney Nature Kit / Car Kit：上一版使用，本版已全部移除（块状低多边形）。
- Sketchfab（含 POLYSCAN 草簇包）：无免费授权/带 NoAI，未使用任何文件，
  仅作风格参考。
- KayKit：低多边形，未使用。Quaternius 仅使用上表 Farmer 人物（CC0）。

## 上架提醒
- CC0 素材无需署名，保留本台账备查；游戏内「玩法说明」已自愿致谢 Poly Haven 与 Quaternius Farmer（CC0）。
- 游戏名/玩法/美术为原创，未复制参考游戏的资产与文本。
