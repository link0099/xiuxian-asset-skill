# Xiuxian Asset Skill

[简体中文](README.md) · [Try without installing](docs/try-it.md#english-quick-demo) · [Download ZIP](https://github.com/link0099/xiuxian-asset-skill/raw/refs/heads/main/downloads/xiuxian-item-art.zip)

**Keep the same art direction across your cultivation RPG.** Turn short requests into consistent prompts for item icons, spell effects, buffs and debuffs, UI buttons, and scene backgrounds.

## Gallery

These are individual PNG assets, not concept illustrations. Click an image to open the PNG. Item icons use transparency; status and square UI buttons can have a filled tile; scenes are standalone 16:9 backgrounds.

**Hand-painted**

| Item · Spirit pill | Buff · Qi gathering | UI · Alchemy button | Scene · Cave sanctuary |
| --- | --- | --- | --- |
| <a href="docs/images/style/hand-item-pill.png"><img src="docs/images/style/hand-item-pill.png" width="150" alt="Hand-painted: Item · Spirit pill"></a> | <a href="docs/images/status/qi-induction.png"><img src="docs/images/status/qi-induction.png" width="150" alt="Hand-painted: Buff · Qi gathering"></a> | <a href="docs/images/style/hand-alchemy-button.png"><img src="docs/images/style/hand-alchemy-button.png" width="150" alt="Hand-painted: UI · Alchemy button"></a> | <a href="docs/images/ready/hand-cave.png"><img src="docs/images/ready/hand-cave.png" width="150" alt="Hand-painted: Scene · Cave sanctuary"></a> |

**Cartoon pixel art**

| Item · Spirit pill | Buff · Qi gathering | UI · Equipment | Scene · Cave sanctuary |
| --- | --- | --- | --- |
| <a href="docs/images/style/pixel-item-pill.png"><img src="docs/images/style/pixel-item-pill.png" width="150" alt="Pixel art: Item · Spirit pill"></a> | <a href="docs/images/style/pixel-qi-induction.png"><img src="docs/images/style/pixel-qi-induction.png" width="150" alt="Pixel art: Buff · Qi gathering"></a> | <a href="docs/images/pixel-buttons/icon-equipment.png"><img src="docs/images/pixel-buttons/icon-equipment.png" width="150" alt="Pixel art: UI · Equipment"></a> | <a href="docs/images/style/pixel-cave-ui-safe.png"><img src="docs/images/style/pixel-cave-ui-safe.png" width="150" alt="Pixel art: Scene · Cave sanctuary"></a> |

Icon samples are 128 × 128; scene examples show layout and safe space for UI, with resolution chosen per project.

### Pixel-art icon buttons

Square menu buttons use bold backgrounds and readable symbols. For wide text buttons, use a separate plate with space for a UI label. The Strategy sample shows an embedded label; for reusable or localized UI, overlay the label in the app instead.

| Equipment | Character | Strategy | Meditation |
| --- | --- | --- | --- |
| <a href="docs/images/pixel-buttons/icon-equipment.png"><img src="docs/images/pixel-buttons/icon-equipment.png" width="104" alt="Pixel-art button: Equipment"></a> | <a href="docs/images/pixel-buttons/icon-characterinfo.png"><img src="docs/images/pixel-buttons/icon-characterinfo.png" width="104" alt="Pixel-art button: Character"></a> | <a href="docs/images/pixel-buttons/icon-strategy.png"><img src="docs/images/pixel-buttons/icon-strategy.png" width="104" alt="Pixel-art button: Strategy"></a> | <a href="docs/images/pixel-buttons/icon-meditate.png"><img src="docs/images/pixel-buttons/icon-meditate.png" width="104" alt="Pixel-art button: Meditation"></a> |

| Study | Cooking | Combat | Map |
| --- | --- | --- | --- |
| <a href="docs/images/pixel-buttons/icon-comprehend.png"><img src="docs/images/pixel-buttons/icon-comprehend.png" width="104" alt="Pixel-art button: Study"></a> | <a href="docs/images/pixel-buttons/icon-cooking.png"><img src="docs/images/pixel-buttons/icon-cooking.png" width="104" alt="Pixel-art button: Cooking"></a> | <a href="docs/images/pixel-buttons/icon-fight.png"><img src="docs/images/pixel-buttons/icon-fight.png" width="104" alt="Pixel-art button: Combat"></a> | <a href="docs/images/pixel-buttons/icon-map.png"><img src="docs/images/pixel-buttons/icon-map.png" width="104" alt="Pixel-art button: Map"></a> |

These eight PNGs are display examples only, not part of the Skill ZIP or its MIT license.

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
