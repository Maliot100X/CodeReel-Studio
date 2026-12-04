# Grok Bot side

| What | Where |
|---|---|
| Bot instructions (system prompt to paste into the bot) | [BOT-INSTRUCTIONS.md](BOT-INSTRUCTIONS.md) |
| Main bot skill | [../skills/codereel-studio/SKILL.md](../skills/codereel-studio/SKILL.md) |
| Teammate skills + profiles | [../skills/story-director/](../skills/story-director/), [../skills/render-qa/](../skills/render-qa/) |
| First-run skill for the template | [../skills/getting-started/SKILL.md](../skills/getting-started/SKILL.md) |
| Template, field by field | [../docs/GROK-BOT-TEMPLATE.md](../docs/GROK-BOT-TEMPLATE.md) |
| Related bot workflows (the video skills this bot had installed) | [workflows/](workflows/) — `vertical-anime-short-production`, `marketing-video-production` (the latter points at a box-local `ms-video` skill that is not part of this repo) |

Install on a Grok Bot: add the four `skills/*/SKILL.md` as skills (main bot: `codereel-studio` + `getting-started`;
create two teammates from the `PROFILE.md` + `SKILL.md` of Story Director and Render QA), paste BOT-INSTRUCTIONS.md,
then let the bot run `./setup.sh` on its box.
