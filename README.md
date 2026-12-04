# 修仙资产生成 Skill · Xiuxian Asset Skill

只写一个名字，就能开始做国风 RPG 图标。适用于**道具、功法特效、增益与减益**，不依赖某个游戏的数值、命名或目录。默认带风格；已有项目风格则优先沿用。

## 快速开始

将 [`xiuxian-item-art/`](xiuxian-item-art) 整个目录复制到 Codex 已配置的 Skills 目录，保留 `references/` 和 `scripts/`。可放进项目的 `.agents/skills/`，个人使用也可安装到用户级目录；本仓库之前的安装方式 `~/.codex/skills/` 仍可用于已识别该路径的环境。新开 Codex 会话后，输入：

| 你输入 | Skill 怎么处理 |
| --- | --- |
| `$xiuxian-item-art 凝露草` | 按道具出图，自选轮廓、配色、材质和构图。 |
| `$xiuxian-item-art 火毒减益` | 按状态栏图标出图，用受扰的火焰轮廓表达减益。 |
| `$xiuxian-item-art 回澜诀，只要提示词` | 只输出完整、带风格的提示词，不生成图片。 |
| `$xiuxian-item-art 玉髓瓶，照这张图的风格` | 沿用你提供的参考风格，保留物品和交付要求。 |

只在需要时补充「类别、风格、用途或尺寸」。没指定时，不必填表：默认**国风二维手绘、单体、128×128 透明 PNG**。宿主有出图能力就生成；没有就交付可复制的完整提示词。不适用于地图、人物动画或 UI 布局。

## 默认风格怎么用

道具重材质和轮廓，功法特效重能量形态，增益和减益重小尺寸下的辨识。**风格始终写进发给图像模型的提示词，用户不用重复写。** 背包图标建议看 48 px，状态图标建议看 40 px，背景另有要求时按界面规范交付。

## 图标示例

![修仙图标示例：凝露草、朱砂护身符、青铜炼丹炉和回澜诀](docs/images/icon-examples.png)

| 位置 | 示例 | 要看什么 |
| --- | --- | --- |
| 左上 | [凝露草 · 灵草](docs/images/dew-grass.png) | 三片水滴状叶和一颗露珠，以轮廓识别。 |
| 右上 | [朱砂护身符 · 符箓](docs/images/cinnabar-talisman.png) | 赭色窄纸与连贯的朱砂抽象符纹。 |
| 左下 | [青铜炼丹炉 · 器具](docs/images/bronze-furnace.png) | 炉盖、环耳和三足，以明暗表现铜质。 |
| 右下 | [回澜诀 · 功法](docs/images/water-dragon.png) | 有实色核心的水龙弧形，不依赖暗底显形。 |

这些是为本仓库新生成的演示图，不是《挂机修仙传》的现有素材。[查看四宫格原图](docs/images/icon-examples.png)，也可以点表中名称下载单张 128×128、8 位 RGBA 透明 PNG。四张均通过透明边距检查。

## 增益与减益图标

以下六张选自《挂机修仙传》先前制作的状态图标，保留当时使用的满幅底色与透明底两种版本。点名称可打开单张 128×128 PNG。

| 预览 | 示例 | 类型 | 视觉识别点 | 背景 |
| --- | --- | --- | --- | --- |
| <img src="docs/images/status/training-strength.png" width="48" alt="锻体效果"> | [锻体效果](docs/images/status/training-strength.png) | 增益 | 金色拳势，轮廓坚实、方向向上 | 满幅底色 |
| <img src="docs/images/status/qi-induction.png" width="48" alt="引气"> | [引气](docs/images/status/qi-induction.png) | 增益 | 青蓝气流向掌心汇聚 | 满幅底色 |
| <img src="docs/images/status/cave-spirit-supply.png" width="48" alt="洞府供灵"> | [洞府供灵](docs/images/status/cave-spirit-supply.png) | 增益 | 灵阵与向上的青色灵流 | 满幅底色 |
| <img src="docs/images/status/fire-affliction.png" width="48" alt="火毒"> | [火毒](docs/images/status/fire-affliction.png) | 减益 | 火焰向内纠缠，形态不稳 | 透明底 |
| <img src="docs/images/status/sealed-meridians.png" width="48" alt="封脉"> | [封脉](docs/images/status/sealed-meridians.png) | 减益 | 交叉封束与收紧的气流 | 透明底 |
| <img src="docs/images/status/bone-erosion.png" width="48" alt="蚀骨"> | [蚀骨](docs/images/status/bone-erosion.png) | 减益 | 骨形被青绿气息侵蚀 | 透明底 |

状态栏图标与背包道具不同：同一套状态统一底型，增益与减益优先靠**形态与动势**区分，不只换颜色。见 [状态图标提示词与验收规则](xiuxian-item-art/references/status-icons.md)。

## 可选：检查透明 PNG

脚本依赖 Python 3 和 Pillow，按需在独立环境安装 Pillow，再运行：

```sh
python xiuxian-item-art/scripts/check_icon.py path/to/icon.png
```

它检查默认的 128×128、8 位 RGBA 和每边至少 13 像素透明区，不适用于满幅底色 PNG 或自定义尺寸，也不能替代小图的视觉检查。更多提示词见 [道具与功法](xiuxian-item-art/references/prompt-examples.md) 或 [增益与减益](xiuxian-item-art/references/status-icons.md)。

## 许可

文档与脚本使用 [MIT License](LICENSE)。道具与功法示例为本仓库新制；六张状态示例源自《挂机修仙传》。仅已发布示例按可适用权利随本仓库以 MIT 提供，不包含游戏源码、整套原画或外部参考图。使用外部参考或具体图像模型时，需分别确认其使用许可。
