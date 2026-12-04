# 修仙资产生成 Skill · Xiuxian Asset Skill

把一个修仙道具描述，变成同一套美术语言下的出图提示词和可验收的游戏图标。源于《挂机修仙传》的道具出图流程；本仓库只公开可复用的方法，不包含游戏源码、存档或原画。

## 能做什么

- **写提示词**：灵草、矿物、飞剑、法宝、装备、功法书、符箓、丹药和法术效果。
- **生成图标**：在宿主有图像生成能力、且用户要求出图时执行。没有出图工具也可用本 Skill 写提示词。
- **验收交付**：默认 128 × 128 RGBA PNG、透明背景、每边至少 13 px。背包等小图标再人工看 48 × 48 缩略图。脚本可检查文件规格，不判断画得好不好。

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

本仓库自行编写的文档与脚本使用 [MIT License](LICENSE)。图标示例为本仓库新生成的演示图，按可适用权利随本仓库以 MIT 提供；未分发游戏原画或外部参考图。使用外部参考图或具体图像模型时，需分别确认其使用许可。
