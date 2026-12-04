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

也可以一次说「凝露草、火毒减益、炼丹按钮、洞府背景，做成同一套像素风」。会输出**四条独立提示词**，共用美术风格，不拼成一张图。想换画风、改尺寸或指定预留区域，加几个字就行。

## 默认怎么选

- **物品与功法特效**：默认 128×128 透明 PNG。物品重材质，功法重动势。
- **增益与减益**：默认 128×128 透明 PNG；小图靠轮廓和动势识别，按需改满幅背景。
- **按钮**：默认横向独立素材；玩法名称不直接画进图，交给界面叠字。
- **背景**：默认桌面横版 16:9 满幅场景。手机竖屏或已有布局按实际用途调整，不用图标尺寸。

风格始终写进每条提示词。推荐 **手绘**（细描线、清晰明暗）和 **像素**（固定网格、少色盘）两种。只写素材名时先给手绘版；加「像素」即切换，加「两种」就各给一版。已有项目规范或参考图时优先沿用。不依赖任何单一游戏的数值或文件目录。

## 图样示例

每行一种风格，每列一种素材。点击缩略图可看单张。

**手绘**

| 物品 · 凝露草 | 状态 · 火毒减益 | 按钮 · 炼丹 | 背景 · 洞府 |
| --- | --- | --- | --- |
| <a href="docs/images/dew-grass.png"><img src="docs/images/dew-grass.png" width="112" alt="手绘 物品 · 凝露草"></a> | <a href="docs/images/status/fire-affliction.png"><img src="docs/images/status/fire-affliction.png" width="112" alt="手绘 状态 · 火毒减益"></a> | <a href="docs/images/style/hand-painted-button.png"><img src="docs/images/style/hand-painted-button.png" width="112" alt="手绘 按钮 · 炼丹"></a> | <a href="docs/images/style/hand-painted-background.png"><img src="docs/images/style/hand-painted-background.png" width="112" alt="手绘 背景 · 洞府"></a> |

**像素**

| 物品 · 凝露草 | 状态 · 火毒减益 | 按钮 · 炼丹 | 背景 · 洞府 |
| --- | --- | --- | --- |
| <a href="docs/images/style/pixel-item.png"><img src="docs/images/style/pixel-item.png" width="112" alt="像素 物品 · 凝露草"></a> | <a href="docs/images/style/pixel-status.png"><img src="docs/images/style/pixel-status.png" width="112" alt="像素 状态 · 火毒减益"></a> | <a href="docs/images/style/pixel-button.png"><img src="docs/images/style/pixel-button.png" width="112" alt="像素 按钮 · 炼丹"></a> | <a href="docs/images/style/pixel-background.png"><img src="docs/images/style/pixel-background.png" width="112" alt="像素 背景 · 洞府"></a> |

这是风格对照，不代表所有预览图都可直接作为游戏交付件。原有的四张透明图标和六张状态图也保留在 [示例素材目录](docs/images)。

## 可选：检查透明 PNG

脚本依赖 Python 3 和 Pillow，按需在独立环境安装 Pillow，再运行：

```sh
python xiuxian-item-art/scripts/check_icon.py path/to/icon.png
```

它检查默认的 128×128、8 位 RGBA 和每边至少 13 像素透明区，不适用于满幅底色 PNG 或自定义尺寸，也不能替代小图的视觉检查。更多提示词见 [物品与功法](xiuxian-item-art/references/prompt-examples.md)、[增益与减益](xiuxian-item-art/references/status-icons.md) 和 [按钮与背景](xiuxian-item-art/references/ui-and-background.md)。

## 许可

文档与脚本使用 [MIT License](LICENSE)。新增的风格对照图和原道具、功法示例为本仓库新制；原有六张状态示例源自《挂机修仙传》。仅已发布示例按可适用权利随本仓库以 MIT 提供，不包含游戏源码、整套原画或外部参考图。使用外部参考或具体图像模型时，需分别确认其使用许可。
