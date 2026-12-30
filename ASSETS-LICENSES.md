# 素材台账（上架 Steam / App Store 版权备查）

更新：2026-12-30

## 第三方素材

### Kenney Nature Kit 2.1 — CC0 1.0（公共领域）
- 作者：Kenney（www.kenney.nl）
- 官方页：https://kenney.nl/assets/nature-kit
- 实际下载镜像：https://opengameart.org/content/nature-kit
  （文件 `Nature Kit (2.1).zip`，与官方包同名同版；包内 `License.txt` 已核对）
- License 原文要点：Creative Commons Zero (CC0)，
  http://creativecommons.org/publicdomain/zero/1.0/
  "This content is free to use in personal, educational and commercial projects.
  Support us by crediting Kenney or www.kenney.nl (this is not mandatory)"
- 商用/广告变现：允许。署名：不强制（游戏内「玩法说明」已自愿致谢）。
- 使用方式：以下模型几何提取后量化压缩（顶点色三角面，约 175KB base64（含车辆））
  内嵌进 `www/index.html` 的 `KENNEY` 数据，实例化渲染；材质色按游戏暖光调色，
  几何未改形。无纹理文件内嵌。
- 实际用到的模型（20 件）：
  tree_oak, tree_detailed, tree_default, tree_fat, tree_pineTallA_detailed,
  plant_bushDetailed, plant_bushLarge, plant_flatTall,
  rock_largeA, rock_largeB, rock_largeC, rock_smallA,
  flower_redA, flower_yellowA, flower_purpleA,
  mushroom_redGroup, stump_roundDetailed, log_stack,
  fence_simple（已内嵌，暂未摆放）, crops_wheatStageB（农场麦田）
- 车辆见下方 Car Kit

### Kenney Car Kit 3.1 — CC0 1.0（公共领域）
- 作者：Kenney（www.kenney.nl）；官方页：https://kenney.nl/assets/car-kit
- 实际下载镜像：https://opengameart.org/content/car-kit
  （文件 `kenney_car-kit_3.1.zip`；包内 `License.txt` 已核对：CC0，
  个人/教育/商用均可，署名不强制）
- 使用模型（2 件）：truck（收购站货车车身）、tractor（农场拖拉机车身）。
  轮子网格面数过高已剔除，改程序化轮胎；车身颜色由包内 colormap 贴图
  按面采样为顶点色后量化内嵌，无贴图文件内嵌。

## 程序化自制（无第三方版权）
- 草海实例化叶片 + shader、地面/木板/屋顶/岩石/干草/金属/树叶/花朵/云朵
  程序化贴图、农场建筑、收购站皮卡、工具模型、粒子、UI —— 均为本项目代码生成。
- Three.js r147（MIT License，文件内保留版权头）。

## 未采用
- Sketchfab：逐个模型 license 不一且下载需登录，未使用任何 Sketchfab 素材。
- Quaternius / KayKit / Poly Pizza：本轮未下载使用（如后续引入在此登记）。

## 上架提醒
- CC0 素材无需署名，但保留本台账备查；商店页可自愿写
  "Nature models by Kenney (CC0)"。
- 游戏名/玩法/美术为原创，未复制参考游戏的资产与文本。
