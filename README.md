# 浇灭太阳（Extinguish the Sun）

一款第一人称 3D 增量游戏：你住在小行星基地，乘胶囊降落到太阳表面，从一口口水开始，喷水把 60 个扇区逐个浇黑，升级 12 档工具、8 类套装、5 种载具和 7 类自动化，最后浇灭整颗太阳。画面是 Three.js WebGL 实时 3D（熔岩地表、蒸汽、阴影、昼夜变暗），完全离线运行。

> 说明：这是受《Put Out The Sun》玩法启发的**单人改编版**，不是官方移植，也没有联机 / 双人合作。所有进度只存在你自己的手机里，不需要联网。

---

## 这个游戏怎么变成 iPhone App？（先看懂原理）

1. 游戏本体是一个网页文件：`www/index.html`。
2. 外面套了一个很薄的 iOS 外壳（`ios/App/` 里的 Swift 代码），打开 App 就是全屏横屏玩这个游戏。
3. 编译 iPhone App 必须用 Mac。我们没有 Mac 也没关系：用 GitHub 的免费云端 Mac（GitHub Actions）帮我们编译。
4. 云端编译出来的是一个**未签名的 IPA** 文件（`ExtinguishTheSun-unsigned.ipa`）。未签名的 IPA 不能直接装到 iPhone 上，必须先用你自己的签名工具签一下，才能安装。

所以整个流程是：**上传到 GitHub → 云端自动编译 → 下载 IPA → 自己签名 → 装到手机。**

---

## 第一步：把项目上传到 GitHub

1. 打开 https://github.com ，登录（没有账号就先免费注册一个）。
2. 点右上角的 **+** → **New repository**，仓库名字随便起，比如 `extinguish-the-sun`，选 **Private**（私有）或 Public 都可以，然后点 **Create repository**。
3. 把这个项目文件夹里的**全部文件**上传上去。注意：必须包括下面这些，少一个都编译不了：
   - `www` 文件夹（游戏本体）
   - `ios` 文件夹（App 外壳和图标）
   - `project.yml`（项目设置）
   - `.github` 文件夹（云端编译的“说明书”，里面是 `workflows/build-ipa.yml`）
   - `README.md`（就是你现在看的这个文件，可传可不传）

### 上传方法 A：网页拖拽（简单，但有个坑）

1. 在仓库页面点 **uploading an existing file**（或 **Add file → Upload files**）。
2. 把整个项目文件夹里的文件**全选后一起拖进**上传区。
3. ⚠️ **坑在这里**：`.github` 是以点开头的文件夹，有些电脑默认不显示它，拖拽时很容易漏掉。漏掉它，GitHub 就不会自动编译。
   - Mac：在访达里按 `Command + Shift + .` 显示隐藏文件。
   - Windows：在文件资源管理器里勾选「查看 → 显示 → 隐藏的项目」。
   - 确认拖进去的文件列表里有 `.github/workflows/build-ipa.yml`，再点 **Commit changes** 提交。

### 上传方法 B：用 Git 命令（最稳，不会漏文件）

如果你电脑上装了 Git，在项目文件夹里打开终端 / 命令行，依次运行（把地址换成你自己仓库的地址，仓库页面上有）：

```bash
git init
git add .
git commit -m "浇灭太阳"
git branch -M main
git remote add origin https://github.com/你的用户名/extinguish-the-sun.git
git push -u origin main
```

以后游戏有更新，改完文件再运行 `git add .`、`git commit -m "更新"`、`git push` 就行，推送到 `main` 分支会自动重新编译。

---

## 第二步：在 GitHub 上编译（Actions）

1. 打开你的仓库页面，点顶部的 **Actions** 标签。
2. 如果第一次用，GitHub 可能会问要不要启用 Actions，点绿色的启用按钮。
3. 左边列表里点 **Build unsigned IPA**。
4. 点右边的 **Run workflow** 按钮，再点一次绿色的 **Run workflow** 确认。
   （如果你用 Git 推送到了 `main` 分支，它也会自动开始编译，不用手动点。）
5. 等几分钟，列表里那一条运行记录前面出现**绿色对勾**，就是编译成功了。
   如果是**红色叉**，看本文最后的「出问题了怎么办」。

---

## 第三步：下载 IPA

1. 在 **Actions** 里点开刚刚那条绿色对勾的运行记录。
2. 拉到页面最下面 **Artifacts** 区域，点 **ExtinguishTheSun-unsigned-ipa** 下载。
3. 下载下来的是一个 zip 压缩包，解压后里面就是 **`ExtinguishTheSun-unsigned.ipa`**。
   （注意：Artifact 一般只保留 90 天，过期就重新 Run 一次 workflow 即可。）

---

## 第四步：签名并安装到 iPhone

未签名的 IPA 不能直接安装，用你顺手的签名工具签一下。常见选择：

- **AltStore / SideStore**：用你的 Apple ID 签名后安装。
- **Sideloadly**：在电脑上用 Apple ID 签名并装到手机。
- **企业证书 / 其他签名服务**：按那个工具自己的说明操作。

具体点哪个按钮每个工具不一样，按工具的教程来，核心就是：**选中 `ExtinguishTheSun-unsigned.ipa` → 用你的账号签名 → 安装到手机**。

### 免费 Apple ID 签名的注意事项

1. 用免费 Apple ID 签的 App，大约 **7 天后会过期**，过期后 App 打不开（图标还在）。
2. 过期不用慌：重新签名、重新安装一次就能继续玩。
3. **存档不会丢**：只要重新安装时还是同一个 App（包名 `com.alfred.extinguishthesun` 没变），而且你**不要先卸载旧 App**，游戏进度就会保留。
   ⚠️ 如果你先把 App 卸载再装，存档会被一起删掉。切记：直接覆盖安装，不要卸载。
4. 免费 Apple ID 一般同时最多装 3 个自签 App，装不下时先删掉不用的。

### 如果你有 Mac（另一条路）

1. 装好 Xcode 和 XcodeGen（终端运行 `brew install xcodegen`）。
2. 在项目文件夹里运行 `xcodegen generate`，会生成 `ExtinguishTheSun.xcodeproj`。
3. 用 Xcode 打开它，插上 iPhone，在 Signing 里选你的 Apple ID 团队，点运行按钮即可装到手机。
   （免费 Apple ID 同样是 7 天过期。）

---

## 玩法和操作

- **横屏游玩**：打开 App 后把手机横过来，游戏是全屏横屏的。
- **移动**：左手边的虚拟摇杆。
- **看方向**：在屏幕上拖动转头，准星对准发光的地面。
- **喷水**：按住右下角「喷水」按钮，左右扫动把地面浇黑。浇黑的格子永久变暗，整个扇区浇完有奖金。
- **补水和降温**：水箱空了或体温太高，就走回胶囊边，按住绿色互动按钮补水；胶囊也没水时点右上角「返回基地」。
- **基地挖冰**：在小行星基地走到冰山边，按住「挖冰」按钮，抱满冰后去水井边按互动投进去，水井会给胶囊补水。
- **升级**：点「补给终端」，里面有工具（口水→氢冰湮灭弹共 12 档）、套装（8 类）、载具（5 种）、自动化（7 类）和前哨站（5 个，共 60 个扇区）。
- **扇区图**：点右上角「扇区」可以跳到已解锁的扇区。浇灭整个太阳后可以开启「新班次+」或巨型太阳模式。
- 玩的时候屏幕不会自动熄灭，也不用担心页面上下滑动或缩放——外壳已经把这些都锁死了。
- **画质设置**：标题画面或补给终端「成就/设置」里可以切换高 / 中 / 低三档。手机发烫或掉帧就调到「中」或「低」（关阴影、减粒子）；新款 iPhone 可以开「高」。

## 存档和离线进度

1. 进度自动保存在 App 内部（手机本地），关掉 App 再打开还在。
2. 游戏不需要联网，飞行模式也能玩。
3. 如果游戏有离线收益，关掉 App 的这段时间也会结算（以游戏内规则为准）。
4. 换手机或卸载 App，存档会没了——它没有云存档，请知悉。
5. 重新签名覆盖安装（不卸载）存档保留，见上面第四步的注意事项。

---

## 出问题了怎么办

**1. Actions 里没有 “Build unsigned IPA”**
多半是 `.github` 文件夹没传上去。检查仓库里有没有 `.github/workflows/build-ipa.yml` 这个文件，没有就按第一步重新上传（注意隐藏文件夹那个坑）。

**2. 编译失败（红色叉）**
点开那条运行记录，再点失败的那一步，看红色报错：
- 提示 `www/index.html is missing`：`www` 文件夹没传全，重新上传。
- 提示 `www/index.html is missing - the game was not bundled`：游戏文件没打进 App，把报错截图发给 Muse 看。
- 其他报错：把报错那几行复制 / 截图发给 Muse，不要自己乱改 `project.yml` 和 workflow 文件。

**3. 下载的 Artifact 里没有 IPA**
说明编译那一步其实没成功。回到 Actions 看是不是绿色对勾，重新 Run 一次。

**4. 签名工具说 IPA 无效 / 装不上**
确认你选的是解压出来的 `.ipa` 文件本身，不是外层那个 zip。也确认签名工具支持你当前的 iOS 版本。

**5. App 打开是黑屏或提示“游戏文件缺失”**
说明打包时游戏文件没进去。重新 Run workflow、重新下载、重新签名覆盖安装（不要卸载，保住存档）。

**6. 图标不对 / 没有图标**
图标在 `ios/App/Assets.xcassets/AppIcon.appiconset/AppIcon-1024.png`。确认这个文件传上去了；换图标就替换这个 1024×1024 的 PNG 再重新编译。已经装好的 App 图标有时要等一会儿或重启手机才刷新。

**7. 画面是竖的 / 方向不对**
把手机横过来，并确认没有开竖屏锁定（控制中心里的锁形图标）。这个 App 只支持横屏，这是故意的。

**8. 7 天后 App 打不开**
免费签名过期了，正常现象。重新签名覆盖安装即可，**不要卸载**，存档还在。

---

## 文件说明（给以后维护用）

| 路径 | 作用 |
| --- | --- |
| `www/index.html` | 游戏本体 |
| `ios/App/AppDelegate.swift` | App 入口：横屏、常亮、声音 |
| `ios/App/ViewController.swift` | 全屏网页视图，加载 `www/index.html`，存档持久化 |
| `ios/App/Info.plist` | App 名称（浇灭太阳）、横屏等设置 |
| `ios/App/Assets.xcassets/` | App 图标 |
| `project.yml` | XcodeGen 项目设置（包名 `com.alfred.extinguishthesun`，最低 iOS 15） |
| `.github/workflows/build-ipa.yml` | GitHub 云端 Mac 编译未签名 IPA 的流程 |
