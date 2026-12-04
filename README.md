# 修仙游戏美术 Skill · Xiuxian Asset Skill

[English](README.en.md) · [免安装试用](docs/try-it.md) · [安装指南](docs/install.md) · [下载 ZIP](https://github.com/link0099/xiuxian-asset-skill/raw/refs/heads/main/downloads/xiuxian-item-art.zip)

**只写素材名，把物品、Buff、按钮和背景做成同一套游戏美术。** 适合正在做修仙或东方奇幻 RPG 的独立开发者：用风格卡锁定色板、描线和光源；做新素材或升品时，只改该变的细节。

| 手绘 · 引气 | 卡通像素 · 炼丹按钮 | 同一把剑 · 1 品 / 9 品 |
| --- | --- | --- |
| <a href="docs/images/status/qi-induction.png"><img src="docs/images/status/qi-induction.png" width="104" alt="手绘 Buff：引气"></a> | <a href="docs/images/style/pixel-alchemy-button-rose.png"><img src="docs/images/style/pixel-alchemy-button-rose.png" width="104" alt="卡通像素炼丹按钮"></a> | <a href="#同一物品的品级对照"><img src="docs/images/grades/hand-sword-1.png" width="82" alt="青玉飞剑 1 品"> <img src="docs/images/grades/hand-sword-9.png" width="82" alt="青玉飞剑 9 品"></a> |

## 先试，再装

不需要 Git 或 Skills 入口。复制[试用页的一段提示词](docs/try-it.md)，就能让普通聊天模型输出**三件共用画风、可分别复制的素材提示词**。示例让丹药、灵草和青玉飞剑共用一张风格卡，剑的品级变化不需要重定画风。

装好后，可以把同一个需求缩成一句：

```text
用 xiuxian-item-art 做凝露草、青玉飞剑（7 品）、凝元丹，统一卡通像素风。
```

默认只给提示词。说「直接出图」时才调用现有图像工具；Skill 不自带绘图模型，也不自动改游戏文件。

## 不用反复写什么

| 你想解决的事 | Skill 如何处理 |
| --- | --- |
| 同一套图像拼出来像不同游戏 | 共用色板、描线／像素网格、光源和视角；用 [风格卡模板](docs/try-it.md#可复制风格卡) 跨对话复用。 |
| 画出来好看，缩小后却看不清 | 按素材类型补尺寸、留白与小图检查；区分道具、Buff、按钮叠字区和背景 UI 落区。 |
| 稀有度差异只能靠换颜色 | [1–9 品](xiuxian-item-art/references/quality-grades.md)用材质、工艺和局部效果区分。 |
| 想要透明底和纯色底，但两次出图长得不一样 | [直接出图](xiuxian-item-art/references/direct-render.md)复用一张透明母图，再合成纯色版。 |

[分平台安装](docs/install.md)覆盖 Codex、Claude Code、Claude、ChatGPT、Cursor／Grok Build、GitHub Copilot、OpenClaw。没有安装权限也可用免安装试用页。

## 图样示例

每行一种风格，每列一种素材。点击缩略图看单张。外部原图不随仓库分发。

**手绘**

| 物品 · 凝露草 | 状态 · 引气 | 图标按钮 · 炼丹 | 背景 · 洞府 |
| --- | --- | --- | --- |
| <a href="docs/images/dew-grass.png"><img src="docs/images/dew-grass.png" width="112" alt="手绘 物品 · 凝露草"></a> | <a href="docs/images/status/qi-induction.png"><img src="docs/images/status/qi-induction.png" width="112" alt="手绘 状态 · 引气"></a> | <a href="docs/images/style/hand-alchemy-button.png"><img src="docs/images/style/hand-alchemy-button.png" width="112" alt="手绘 图标按钮 · 炼丹"></a> | <a href="docs/images/style/hand-painted-background.png"><img src="docs/images/style/hand-painted-background.png" width="112" alt="手绘 背景 · 洞府"></a> |

**卡通像素**

| 物品 · 凝露草 | 状态 · 引气 | 图标按钮 · 炼丹 | 背景 · 洞府 |
| --- | --- | --- | --- |
| <a href="docs/images/style/pixel-item.png"><img src="docs/images/style/pixel-item.png" width="112" alt="像素 物品 · 凝露草"></a> | <a href="docs/images/style/pixel-qi-induction.png"><img src="docs/images/style/pixel-qi-induction.png" width="112" alt="像素 状态 · 引气"></a> | <a href="docs/images/style/pixel-alchemy-button-rose.png"><img src="docs/images/style/pixel-alchemy-button-rose.png" width="112" alt="像素 图标按钮 · 炼丹"></a> | <a href="docs/images/style/pixel-cave-ui-safe.png"><img src="docs/images/style/pixel-cave-ui-safe.png" width="112" alt="像素 背景 · 洞府"></a> |

更多状态：[增益与减益对照](xiuxian-item-art/references/status-icons.md#增益与减益对照)。

## 物品与技能细分类

四种实体物品放在一排；技能图单独对照，避免和背包里的功法书混淆。

**手绘物品**

| 灵草 · 凝露草 | 武器 · 青玉飞剑 | 功法书 · 青云诀 | 丹药 · 凝元丹 |
| --- | --- | --- | --- |
| <a href="docs/images/dew-grass.png"><img src="docs/images/dew-grass.png" width="88" alt="手绘 灵草 · 凝露草"></a> | <a href="docs/images/style/hand-item-sword.png"><img src="docs/images/style/hand-item-sword.png" width="88" alt="手绘 武器 · 青玉飞剑"></a> | <a href="docs/images/style/hand-item-book.png"><img src="docs/images/style/hand-item-book.png" width="88" alt="手绘 功法书 · 青云诀"></a> | <a href="docs/images/style/hand-item-pill.png"><img src="docs/images/style/hand-item-pill.png" width="88" alt="手绘 丹药 · 凝元丹"></a> |

**卡通像素物品**

| 灵草 · 凝露草 | 武器 · 青玉飞剑 | 功法书 · 青云诀 | 丹药 · 凝元丹 |
| --- | --- | --- | --- |
| <a href="docs/images/style/pixel-item.png"><img src="docs/images/style/pixel-item.png" width="88" alt="像素 灵草 · 凝露草"></a> | <a href="docs/images/style/pixel-item-sword.png"><img src="docs/images/style/pixel-item-sword.png" width="88" alt="像素 武器 · 青玉飞剑"></a> | <a href="docs/images/style/pixel-item-book.png"><img src="docs/images/style/pixel-item-book.png" width="88" alt="像素 功法书 · 青云诀"></a> | <a href="docs/images/style/pixel-item-pill.png"><img src="docs/images/style/pixel-item-pill.png" width="88" alt="像素 丹药 · 凝元丹"></a> |

**技能图 · 回澜诀**（画释放时的水龙，不画书）

| 手绘 | 像素 |
| --- | --- |
| <a href="docs/images/water-dragon.png"><img src="docs/images/water-dragon.png" width="88" alt="手绘技能 回澜诀"></a> | <a href="docs/images/style/pixel-skill-water-dragon.png"><img src="docs/images/style/pixel-skill-water-dragon.png" width="88" alt="像素技能 回澜诀"></a> |

## 同一物品的品级对照

青玉飞剑保留相同的视角、基础造型和主色，差别主要看护手工艺、剑刃材质和局部灵气。下面展示 1、4、7、9 四档；完整规则覆盖 1–9 品。

**手绘**

| 1 品 | 4 品 | 7 品 | 9 品 |
| --- | --- | --- | --- |
| <a href="docs/images/grades/hand-sword-1.png"><img src="docs/images/grades/hand-sword-1.png" width="88" alt="手绘 青玉飞剑 1 品"></a> | <a href="docs/images/grades/hand-sword-4.png"><img src="docs/images/grades/hand-sword-4.png" width="88" alt="手绘 青玉飞剑 4 品"></a> | <a href="docs/images/grades/hand-sword-7.png"><img src="docs/images/grades/hand-sword-7.png" width="88" alt="手绘 青玉飞剑 7 品"></a> | <a href="docs/images/grades/hand-sword-9.png"><img src="docs/images/grades/hand-sword-9.png" width="88" alt="手绘 青玉飞剑 9 品"></a> |

**卡通像素**

| 1 品 | 4 品 | 7 品 | 9 品 |
| --- | --- | --- | --- |
| <a href="docs/images/grades/pixel-sword-1.png"><img src="docs/images/grades/pixel-sword-1.png" width="88" alt="卡通像素 青玉飞剑 1 品"></a> | <a href="docs/images/grades/pixel-sword-4.png"><img src="docs/images/grades/pixel-sword-4.png" width="88" alt="卡通像素 青玉飞剑 4 品"></a> | <a href="docs/images/grades/pixel-sword-7.png"><img src="docs/images/grades/pixel-sword-7.png" width="88" alt="卡通像素 青玉飞剑 7 品"></a> | <a href="docs/images/grades/pixel-sword-9.png"><img src="docs/images/grades/pixel-sword-9.png" width="88" alt="卡通像素 青玉飞剑 9 品"></a> |

## 可选：检查透明 PNG

脚本依赖 Python 3 和 Pillow，按需在独立环境安装 Pillow，再运行：

```sh
python xiuxian-item-art/scripts/check_icon.py path/to/icon.png
```

它检查默认的 128×128、8 位 RGBA 和每边至少 13 像素透明区，不适用于满幅底色 PNG 或自定义尺寸，也不能替代小图的视觉检查。更多提示词见 [物品与功法](xiuxian-item-art/references/prompt-examples.md)、[增益与减益](xiuxian-item-art/references/status-icons.md) 和 [按钮与背景](xiuxian-item-art/references/ui-and-background.md)。

## 许可

文档与脚本使用 [MIT License](LICENSE)。风格、品级对照图和原道具、功法示例为本仓库新制；原有六张状态示例源自《挂机修仙传》。仅已发布示例按可适用权利随本仓库以 MIT 提供，不包含游戏源码、整套原画或外部参考图。使用外部参考或具体图像模型时，需分别确认其使用许可。

如果它帮你少花时间统一画风，欢迎点个 Star。
