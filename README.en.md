# Xiuxian Asset Skill

[简体中文](README.md) · [Try without installing](docs/try-it.md#english-quick-demo) · [Download ZIP](https://github.com/link0099/xiuxian-asset-skill/raw/refs/heads/main/downloads/xiuxian-item-art.zip)

**Keep the same art direction across your cultivation RPG.** Turn short requests into consistent prompts for item icons, spell effects, buffs and debuffs, UI buttons, and scene backgrounds.

| Hand-painted qi buff | Pixel-art alchemy button | One sword, two grades |
| --- | --- | --- |
| <img src="docs/images/status/qi-induction.png" width="104" alt="Hand-painted qi gathering buff"> | <img src="docs/images/style/pixel-alchemy-button-rose.png" width="104" alt="Pink pixel-art alchemy button"> | <img src="docs/images/grades/hand-sword-1.png" width="82" alt="Grade 1 jade sword"> <img src="docs/images/grades/hand-sword-9.png" width="82" alt="Grade 9 jade sword"> |

Save a style card to reuse your palette, outlines, lighting, and camera angle across sessions. Change an asset's grade through materials, craftsmanship, and effects, not just hue. Choose hand-painted or pixel art, transparent PNG or a solid background. A solid variant can reuse the same transparent master rather than redraw it.

## Install

Download and unpack the ZIP. Copy the entire `xiuxian-item-art/` folder to your project's skill directory:

| Host | Folder in your project |
| --- | --- |
| Codex | `.agents/skills/` |
| Claude Code | `.claude/skills/` |
| Cursor / Grok Build Agents Window | `.cursor/skills/` |
| GitHub Copilot CLI | `.github/skills/` |
| OpenClaw | `skills/` in the agent workspace |

For Claude or eligible ChatGPT workspaces with skill uploads enabled, use the ZIP and follow the [platform installation guide](docs/install.md), which links to official instructions.

In a new session, ask: `Use xiuxian-item-art. Write a grade-3 dew herb prompt in cartoon pixel art.` You can ask it to answer in English. The bundled instructions are written in Chinese.

The skill writes prompts by default. It only renders when requested and when your host provides an image tool. It does not bundle an image model or modify game files.

[More examples](README.md#图样示例) · [MIT license](LICENSE)
