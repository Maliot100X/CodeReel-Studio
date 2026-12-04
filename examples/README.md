# Examples — dry-run plans for all five modes

Made with `codereel plan --topic "Why lighthouses still matter" --mode N --platform tiktok --seconds 45 --job dry-modeN`
(story by Gemini; nothing rendered). Each folder holds the job's `brief.json`, `story.json`, `STORY.md`, the per-shot
`plan.json`, and `commands.sh` — the exact official kit commands CodeReel would run. Paths were rewritten from the
build machine to `./` (repo) and `./kits/` (kits clone dir).

| Folder | Mode | Kits used |
|---|---|---|
| [dry-run-mode1](dry-run-mode1/) | 1 | mg-styles-15 |
| [dry-run-mode2](dry-run-mode2/) | 2 | ClaudeAnimationBase |
| [dry-run-mode3](dry-run-mode3/) | 3 | lemo-opuscar |
| [dry-run-mode4](dry-run-mode4/) | 4 | stickman-video-director (approve step waits for the user) |
| [dry-run-mode5](dry-run-mode5/) | 5 Mix-all | all four, rotating styles |

Re-create: `codereel plan --topic "…" --mode 5 --job mine && cat jobs/mine/scenes/commands.sh`.
