# 修仙资产生成 Skill · Xiuxian Asset Skill

把一个修仙道具描述，变成同一套美术语言下的出图提示词和可验收的游戏图标。源于《挂机修仙传》的道具出图流程；本仓库只公开可复用的方法，不包含游戏源码、存档或原画。

## 能做什么

- **写提示词**：灵草、矿物、飞剑、法宝、装备、功法书、符箓、丹药、法术效果以及增益与厄害状态。
- **生成图标**：在宿主有图像生成能力、且用户要求出图时执行。没有出图工具也可用本 Skill 写提示词。
- **验收交付**：道具／功法默认 128 × 128 RGBA 透明 PNG、每边至少 13 px；背包等小图标看 48 × 48 缩略图。状态图标另按满幅底色或透明底交付，优先看 40 px 状态栏效果。脚本只检查透明图标的文件规格。

不适用于地图瓦片、人物动画、UI 布局或背景图。它也不是图片生成模型，不会自动安装依赖。

## 图标示例

![修仙图标示例：凝露草、朱砂护身符、青铜炼丹炉和回澜诀](docs/images/icon-examples.png)

| 位置 | 示例 | 要看什么 |
| --- | --- | --- |
| 左上 | [凝露草 · 灵草](docs/images/dew-grass.png) | 三片水滴状叶和一颗露珠，以轮廓识别。 |
| 右上 | [朱砂护身符 · 符箓](docs/images/cinnabar-talisman.png) | 赭色窄纸与连贯的朱砂抽象符纹。 |
| 左下 | [青铜炼丹炉 · 器具](docs/images/bronze-furnace.png) | 炉盖、环耳和三足，以明暗表现铜质。 |
| 右下 | [回澜诀 · 功法](docs/images/water-dragon.png) | 有实色核心的水龙弧形，不依赖暗底显形。 |

这些是为本仓库新生成的演示图，不是《挂机修仙传》的现有素材。[查看四宫格原图](docs/images/icon-examples.png)，也可以点表中名称下载单张 128×128、8 位 RGBA 透明 PNG。四张均通过透明边距检查。

## 增益与厄害图标

以下六张选自《挂机修仙传》先前制作的状态图标，保留当时使用的满幅底色与透明底两种版本。点名称可打开单张 128×128 PNG。

| 预览 | 示例 | 类型 | 视觉识别点 | 背景 |
| --- | --- | --- | --- | --- |
| <img src="docs/images/status/training-strength.png" width="48" alt="锻体效果"> | [锻体效果](docs/images/status/training-strength.png) | 增益 | 金色拳势，轮廓坚实、方向向上 | 满幅底色 |
| <img src="docs/images/status/qi-induction.png" width="48" alt="引气"> | [引气](docs/images/status/qi-induction.png) | 增益 | 青蓝气流向掌心汇聚 | 满幅底色 |
| <img src="docs/images/status/cave-spirit-supply.png" width="48" alt="洞府供灵"> | [洞府供灵](docs/images/status/cave-spirit-supply.png) | 增益 | 灵阵与向上的青色灵流 | 满幅底色 |
| <img src="docs/images/status/fire-affliction.png" width="48" alt="火毒"> | [火毒](docs/images/status/fire-affliction.png) | 厄害 | 火焰向内纠缠，形态不稳 | 透明底 |
| <img src="docs/images/status/sealed-meridians.png" width="48" alt="封脉"> | [封脉](docs/images/status/sealed-meridians.png) | 厄害 | 交叉封束与收紧的气流 | 透明底 |
| <img src="docs/images/status/bone-erosion.png" width="48" alt="蚀骨"> | [蚀骨](docs/images/status/bone-erosion.png) | 厄害 | 骨形被青绿气息侵蚀 | 透明底 |

状态栏图标与背包道具不同：同一套状态统一底型，增益与厄害优先靠**形态与动势**区分，不只换颜色。见 [状态图标提示词与验收规则](xiuxian-item-art/references/status-icons.md)。

## 安装到 Codex

下载或克隆本仓库，将整个 `xiuxian-item-art/` 目录复制到 `~/.codex/skills/`；保留里面的 `references/` 和 `scripts/`。已有同名 Skill 时先保留旧版，不要直接覆盖。新开 Codex 会话，然后输入：

> $xiuxian-item-art 为背包做一张「凝露草」图标。先给完整中文提示词，不生成图片。

或：

> $xiuxian-item-art 生成「朱砂护身符」道具图标，交付透明 PNG，并检查 48 像素下的辨识度。

支持 Agent Skills 目录格式的其他客户端可按其文档使用；本仓库未验证所有客户端。

## 可选：检查 PNG

脚本依赖 Python 3 和 Pillow，按需在独立环境安装 Pillow，再运行：

```shell
python xiuxian-item-art/scripts/check_icon.py path/to/icon.png
```

检查失败时列出原因，并返回非零退出码。检查依据是非零 alpha 边界（包括半透明光效），不能代替视觉判断。完整提示词见 [示例](xiuxian-item-art/references/prompt-examples.md)。

## 许可

本仓库自行编写的文档与脚本使用 [MIT License](LICENSE)。道具与功法示例为本仓库新制；状态示例为从游戏中选出的六张自制素材。仅这些已发布示例按可适用权利随本仓库以 MIT 提供，不包含游戏源码、整套原画或外部参考图。使用外部参考图或具体图像模型时，需分别确认其使用许可。
