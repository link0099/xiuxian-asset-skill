# 修仙游戏美术 Skill · Xiuxian Asset Skill

**出一张图容易，做成一套更难。** 这个 Skill 把物品、技能、状态、按钮和背景的画风与交付规格定下来，减少反复写提示词和返工。

[下载 Skill ZIP](https://github.com/link0099/xiuxian-asset-skill/raw/refs/heads/main/downloads/xiuxian-item-art.zip) · [选平台安装](docs/install.md) · [看图样](#图样示例)

## 装上后能解决什么

| 遇到的问题 | Skill 怎么帮 |
| --- | --- |
| 换个素材就换个画风 | 同一系列沿用色板、描线／像素网格、光源和视角；换物品或升品只改该变的细节。 |
| 不会写长提示词 | 只给素材名，自动补类型、构图、材质和画幅；有需要再指定风格、1–9 品、底色。 |
| 图好看但游戏里不好用 | 按用途区分透明图标、状态图、叠字按钮和背景留白。明确说「直接出图」，有图像工具就生成；没有就给可复制提示词。 |

## 三句话上手

安装后，可以直接对 Agent 说：

```text
用 xiuxian-item-art 写凝露草的提示词。
用同一套卡通像素风做凝露草、青玉飞剑和凝元丹，分别给提示词。
沿用这套画风，直接出凝露草，透明和白底各一版。
```

想更精确就加短参数，如 `青玉飞剑，武器，卡通像素，7品`。不写则默认手绘、3 品、只给提示词。手绘 Buff 默认使用 Wiki 的满幅水墨底；常规图标默认透明。品级影响材质与工艺，不代表游戏数值。见 [品级](xiuxian-item-art/references/quality-grades.md)／[底色与出图](xiuxian-item-art/references/direct-render.md)。

## 下一次继续同一套风格

让 Agent「整理成风格卡」，把**画风、主辅色、线条或像素网格、光源、视角和交付规格**存为项目根目录的 `asset-style.md`，或者在新对话附上这份文件。之后写「沿用风格卡，做 3 品凝元丹」即可。这样复用的是同一份规则，不依赖聊天记忆；模型仍可能有偏差，建议先验收一张，再批量出图。

## 安装

[平台安装指南](docs/install.md)包含 Codex、Claude Code、Claude、ChatGPT、Cursor／Grok Build、GitHub Copilot 和 OpenClaw。没有 Skills 入口也可按[免安装方法](docs/install.md#没有-skills-入口)使用提示词版。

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
