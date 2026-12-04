# 修仙游戏美术提示词 Skill · Xiuxian Asset Skill

一个入口处理**物品图、状态图（Buff／Debuff）、按钮图、背景图**。默认给可复制的提示词；说「直接出图」时，如当前会话有图像生成工具，就实际生成图。

## 快速开始

将 [`xiuxian-item-art/`](xiuxian-item-art) 整个目录装进 Codex 的 Skills 目录，保留 `references/` 和 `scripts/`。新开会话后直接输入：

```text
$xiuxian-item-art 青玉飞剑
$xiuxian-item-art 青玉飞剑 类型=武器 风格=卡通像素 品级=7
$xiuxian-item-art 封脉，减益，手绘，5品
$xiuxian-item-art 山门，背景，卡通像素，3品
```

**只有名称必填**。类型可以是灵草、武器、功法书、丹药、技能图、增益／减益（Buff／Debuff）、按钮或背景。类型没写就按名称推断，风格默认手绘，品级默认 3。可以用自然语言，也可以显式写参数。未明确要图时只给提示词。

## 参数各管什么

| 参数 | 控制内容 |
| --- | --- |
| 类型 | 决定画什么、怎么构图、用什么比例。功法书画实体书，技能图画释放效果；背景默认 16:9，按钮默认留叠字区。 |
| 风格 | 手绘用细描线、分层上色与材质；卡通像素用醒目的轮廓、成组色块和硬边。也可指定其他风格。 |
| 品级 1–9 | 控制材质、工艺、纹饰和效果的丰富度，不代表数值或固定颜色。背景的品级控制场景丰富度，而不是按钮或图标的稀有度。 |
| 输出 | 默认提示词；想要图片，加「直接出图」。 |
| 底色 | 图标默认透明，可指定纯色（如 `#243447`），也可输出同图两种底。手绘状态图例外，按游戏 Wiki 默认满幅水墨底；场景背景也默认满幅。 |

一次输入多项会按单件分别交付。同系列可统一风格，再为每项单独指定品级。详见 [1–9 品级规则](xiuxian-item-art/references/quality-grades.md)。

## 直接出图，选透明或纯色

```text
$xiuxian-item-art 引气，状态图，手绘，直接出图
$xiuxian-item-art 引气，状态图，卡通像素，直接出图，透明底
$xiuxian-item-art 炼丹图标按钮，手绘，直接出图，底色=#243447
$xiuxian-item-art 凝露草，直接出图，透明和白底各一版
```

纯色版从同一张透明底图合成，所以主体和构图不变。透明是 PNG 的真实透明通道，不是画出来的棋盘格。当前会话没有图像工具时只会给提示词，不会假装已出图。详见 [直接出图与底色](xiuxian-item-art/references/direct-render.md)。

## 图样示例

每行一种风格，每列一种素材；点击缩略图看单张。洞府的低对比石台给 UI 留位置，引气用向掌心收拢的灵气表现状态；炼丹按钮用丹炉符号、亮边和底部厚度表现可点击，而不是空底板。外部参考图只用于提炼画法，不随仓库分发。

**手绘**

| 物品 · 凝露草 | 状态 · 引气 | 图标按钮 · 炼丹 | 背景 · 洞府 |
| --- | --- | --- | --- |
| <a href="docs/images/dew-grass.png"><img src="docs/images/dew-grass.png" width="112" alt="手绘 物品 · 凝露草"></a> | <a href="docs/images/status/qi-induction.png"><img src="docs/images/status/qi-induction.png" width="112" alt="手绘 状态 · 引气"></a> | <a href="docs/images/style/hand-alchemy-button.png"><img src="docs/images/style/hand-alchemy-button.png" width="112" alt="手绘 图标按钮 · 炼丹"></a> | <a href="docs/images/style/hand-painted-background.png"><img src="docs/images/style/hand-painted-background.png" width="112" alt="手绘 背景 · 洞府"></a> |

**卡通像素**

| 物品 · 凝露草 | 状态 · 引气 | 图标按钮 · 炼丹 | 背景 · 洞府 |
| --- | --- | --- | --- |
| <a href="docs/images/style/pixel-item.png"><img src="docs/images/style/pixel-item.png" width="112" alt="像素 物品 · 凝露草"></a> | <a href="docs/images/style/pixel-qi-induction.png"><img src="docs/images/style/pixel-qi-induction.png" width="112" alt="像素 状态 · 引气"></a> | <a href="docs/images/style/pixel-alchemy-button-rose.png"><img src="docs/images/style/pixel-alchemy-button-rose.png" width="112" alt="像素 图标按钮 · 炼丹"></a> | <a href="docs/images/style/pixel-cave-ui-safe.png"><img src="docs/images/style/pixel-cave-ui-safe.png" width="112" alt="像素 背景 · 洞府"></a> |

表里的状态图是正向增益（Buff）。想看减益，可看[封脉的手绘／像素对照](xiuxian-item-art/references/status-icons.md#增益与减益对照)。这些是画风预览，不代表所有图都可直接用作游戏交付件。原有的四张透明图标和六张状态图也保留在 [示例素材目录](docs/images)。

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
