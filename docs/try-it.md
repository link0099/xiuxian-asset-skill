# 免安装试用 / Try without installing

[中文首页](../README.md) · [English README](../README.en.md) · [安装指南](install.md)

复制下面**整段**到你用的 AI 聊天工具。不用安装 Skill，不用上传参考图。这个体验只生成提示词，不调用图片工具。

```text
为修仙 RPG 写三条独立出图提示词：凝露草（3 品）、青玉飞剑（7 品）、凝元丹（3 品）。

三条共用一张风格卡：卡通像素，原生 32×32 网格，深墨绿描边，青绿色为主、暖金点缀，左上光，成组明暗硬色块，不做抗锯齿或平滑渐变。每件只画一个主体，居中，四边留白；整数倍放大为 128×128 透明 PNG，不画底板、文字、数字或水印。

灵草靠完整叶形辨认，飞剑靠清楚的直剑轮廓，丹药只画单丸。飞剑的 7 品用青玉刃、精致护手和一处局部灵光表现，不靠换色。先列一行可复用的风格卡，再输出三条可分别复制的完整提示词。
```

**怎么验收**：三条都应写明同一个网格、色板和光源；画面主体各不相同；7 品描述有材质和工艺的差异，不把数字画进图里。模型用词可以不同。生成时先验收一张，再批量做。

## 可复制风格卡

把这段改成你的美术要求，存为项目根目录的 `asset-style.md`，或在新对话贴上它。已有参考素材时可以附一张让 Agent 提取画法。

```markdown
# 项目风格卡
- 系列：青玉像素道具
- 画风：卡通像素，原生 32×32 网格，硬边色块
- 配色：青绿为主，暖金点缀，深墨绿轮廓
- 光源与构图：左上光；物品单主体、居中、轮廓不碰边
- 交付：物品 128×128 透明 PNG，不画文字和边框
```

使用时说：「沿用风格卡，做 5 品护符」。风格卡留在你的项目，不需要上传到这个仓库。

## English quick demo

Paste this into any chat model. It produces prompts only, not pictures.

```text
Write three standalone image-generation prompts for a cultivation RPG: a dew herb (grade 3), a jade sword (grade 7), and a spirit pill (grade 3).
Use one consistent style: cartoon pixel art, 32×32 native grid, jade-green palette with restrained warm gold accents, dark green outlines, and top-left lighting. Use hard color clusters, no smooth gradients. One centered subject per asset, 128×128 transparent PNG after integer upscaling, with clear margins and no text or frames.
Show the sword's grade through jade material, a refined guard, and one local glow rather than a palette swap. Give me one reusable style card and three separate, ready-to-copy prompts.
```
