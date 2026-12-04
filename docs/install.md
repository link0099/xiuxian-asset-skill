# 安装修仙资产 Skill

先[下载 Skill ZIP](https://github.com/link0099/xiuxian-asset-skill/raw/refs/heads/main/downloads/xiuxian-item-art.zip)。本地安装先解压，复制的是里面整个 `xiuxian-item-art/`，不是单独的 `SKILL.md`，也不是 GitHub 的整库 ZIP。

## 本地 Agent
项目目录从当前项目根目录算起；`~` 是当前用户的主目录。放好后在对应项目开一个新会话。

| 平台 | 把 `xiuxian-item-art/` 放到这里 | 怎么用 |
| --- | --- | --- |
| [Codex 桌面／CLI](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills) | 项目 `.agents/skills/`；个人 `~/.agents/skills/` | 输入 `$xiuxian-item-art`，再写需求。 |
| [Claude Code](https://code.claude.com/docs/en/skills) | 项目 `.claude/skills/`；个人 `~/.claude/skills/` | 输入 `/xiuxian-item-art`，再写需求。 |
| [Cursor／Grok Build Agents Window](https://docs.grok.com/build/agents-window/skills) | 项目 `.cursor/skills/`；个人 `~/.cursor/skills/` | 打开 Agent 对话，明确说「用 xiuxian-item-art」。 |
| [GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills) | 项目 `.github/skills/`；个人 `~/.copilot/skills/` | 在会话里明确点名该 Skill。 |
| [OpenClaw](https://docs.openclaw.ai/tools/skills) | Agent 的工作区 `skills/` | 开新会话，明确点名该 Skill。 |

**Codex 更快的装法**：在 Codex 对话里输入（不是在终端运行）。[安装器用法](https://github.com/openai/skills/blob/main/README.md)

```text
$skill-installer install https://github.com/link0099/xiuxian-asset-skill/tree/main/xiuxian-item-art
```

如果 Codex 报同名目录已存在，先备份自己的旧版，再从同一个位置更新；不要同时放两个同名版本。云端 Agent 看的是云端工作区，不一定能读电脑上的个人目录。团队项目优先使用项目级目录。

## 网页端

- **[Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude)**：Customize → Skills → ＋ → Create skill → Upload a skill。上传 Skill ZIP 并启用；看不到入口先检查账号设置及组织权限。
- **[ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)**：侧边栏 Plugins → Skills → Add → Upload from your computer。若工作区开放上传，选择 Skill ZIP；如果上传器只接受其他形式，按界面提示选择解压后的 Skill，或用下面的免安装方法。能在 Codex 用，不等于当前 ChatGPT 账号有上传入口。

## 装好后试一句

> 用 xiuxian-item-art 写一条「凝露草，卡通像素，3 品」提示词，先不出图。

应得到一条带画风、轮廓、透明底和尺寸要求的提示词。然后说「沿用这个风格，直接出图」。**能加载 Skill 与能出图是两回事**：后者需要这次会话有图像生成工具；精确铺纯色也需要可用的图像处理能力。写提示词不用装 Python；可选 PNG 检验和合成脚本才需要 Python 3＋Pillow。

## 没有 Skills 入口

把 [SKILL.md](../xiuxian-item-art/SKILL.md) 粘贴到当前对话，并附上相关参考文件，例如[状态图](../xiuxian-item-art/references/status-icons.md)。然后直接说需求。这只在当前对话里使用规则，不算安装。

## 更新与包内容

本地更新用新文件夹替换旧版本；网页端按平台提示更新或重新上传。ZIP 只含 Skill、参考和可选脚本，不含示例图、游戏源码或存档。

维护者改动 Skill 后，从仓库根目录重新打包：`python -m zipfile -c downloads/xiuxian-item-art.zip xiuxian-item-art`。不要打包缓存、私有参考或项目风格卡。
