# AGENTS.md — CodeReel Studio

Guidance for AI agents (Grok Bot, Claude Code, Codex, …) working in this repo.

- **Entry point:** `bin/codereel` (`python -m codereel`). Setup: `./setup.sh`. Self-check: `codereel doctor`.
- **Skills:** `skills/codereel-studio/SKILL.md` (main bot), `skills/story-director/SKILL.md`, `skills/render-qa/SKILL.md`.
- **Hard rule — kit isolation:** at run time nothing writes into the four kits (`kits/` or `$CODEREEL_KITS_DIR`) or `vendor/Concat`.
  Adapters in `codereel/kits/` prepare `jobs/<job>/work/<kit>/` (symlinks + the job's own files) and call each kit's official
  renderer. The only kit changes are the documented install-time patches in `patches/` (`docs/KIT-LOCAL-CHANGES.md`),
  applied once by `setup.sh` (skip with `--upstream-only`).
- **Layout:** `codereel/` pipeline · `bin/` launcher · `setup.sh` installer (`--check` verifies) · `patches/` kit patches ·
  `tools/anim-kits/` helper scripts used for the demo films · `skills/` bot + teammate skills · `docs/` guides ·
  `examples/` dry-run plans for modes 1–5 · `tests/` integration scripts · `assets/` brand + gallery stills.
- **Concat is AGPL-3.0:** it is cloned and built as a separate program and driven over its JSON-RPC API (`concat-cli api`).
  Do not copy Concat source into this repo.
- **Secrets:** keys live in `.env` only (see `.env.example`); never print them or write them to job files or logs.
- **No silent fallbacks:** when a stage falls back (Gemini → offline story, Concat → ffmpeg editor), log it and tell the user.
- **Docs to keep true:** `docs/ARCHITECTURE.md`, `docs/WORKFLOWS.md`, `docs/BUILD-LOG.md`, `docs/tools/*.md`.
- **Guides:** `docs/MANUAL-SETUP.md` (every install command), `docs/GROK-BOT-TEMPLATE.md` (bot template, field by field).
- **Tests:** `tests/concat_check.sh` (Concat integration), `codereel plan … --mode 1..5` (dry runs), `codereel qa --file …`.
