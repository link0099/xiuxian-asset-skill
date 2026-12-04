# 修仙游戏美术提示词 Skill · Xiuxian Asset Skill

一个入口生成**物品图、状态图（Buff／Debuff）、按钮图、背景图**的出图提示词。只写素材名或一句用途，Skill 自动补齐画风、主体、配色、构图和交付要求。默认输出可直接复制的提示词，**不自动出图**。

## 快速开始

将 [`xiuxian-item-art/`](xiuxian-item-art) 整个目录装进 Codex 的 Skills 目录，保留 `references/` 和 `scripts/`。可以放在项目的 `.agents/skills/`，也可用宿主已配置的用户级目录。新开 Codex 会话后，从下面任意一句开始：

| 你输入 | 得到什么 |
| --- | --- |
| `$xiuxian-item-art 凝露草` | 物品图提示词：国风手绘、清楚剪影、透明底。 |
| `$xiuxian-item-art 火毒减益` | 状态图提示词：用向内纠缠的火势表现受扰，不只靠颜色。 |
| `$xiuxian-item-art 炼丹按钮` | 按钮素材提示词：横向无字底板，预留中央文字区。 |
| `$xiuxian-item-art 洞府背景` | 场景提示词：横向全幅，预留游戏内容叠加的位置。 |

也可以一次说「凝露草、火毒减益、炼丹按钮、洞府背景，做成同一套」。会输出**四条独立提示词**，共用美术风格，不拼成一张图。想换画风、改尺寸或指定预留区域，加几个字就行。

## 默认怎么选

- **物品与功法特效**：默认 128×128 透明 PNG。物品重材质，功法重动势。
- **增益与减益**：默认 128×128 透明 PNG；小图靠轮廓和动势识别，按需改满幅背景。
- **按钮**：默认横向独立素材；玩法名称不直接画进图，交给界面叠字。
- **背景**：默认桌面横版 16:9 满幅场景。手机竖屏或已有布局按实际用途调整，不用图标尺寸。

风格始终写进每条提示词。默认国风二维手绘，已有项目规范或用户给了参考图时优先用它。不依赖任何单一游戏的数值或文件目录。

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

它检查默认的 128×128、8 位 RGBA 和每边至少 13 像素透明区，不适用于满幅底色 PNG 或自定义尺寸，也不能替代小图的视觉检查。更多提示词见 [物品与功法](xiuxian-item-art/references/prompt-examples.md)、[增益与减益](xiuxian-item-art/references/status-icons.md) 和 [按钮与背景](xiuxian-item-art/references/ui-and-background.md)。

## 许可

文档与脚本使用 [MIT License](LICENSE)。道具与功法示例为本仓库新制；六张状态示例源自《挂机修仙传》。仅已发布示例按可适用权利随本仓库以 MIT 提供，不包含游戏源码、整套原画或外部参考图。使用外部参考或具体图像模型时，需分别确认其使用许可。
