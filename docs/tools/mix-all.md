# Mode 5 — Mix-all

Each shot goes to the kit that fits its line (rules in [story.md](story.md)), each kit through its own command
([mg](mg-styles-15.md), [CAB](ClaudeAnimationBase.md), [lemo](lemo-opuscar.md), [stickman](stickman.md)). Styles
rotate inside a kit so a 60 s film does not repeat one look. All scene clips meet again in one Concat timeline.

```bash
codereel plan --topic "Why lighthouses still matter" --mode 5 --platform tiktok --seconds 45 --job demo
cat jobs/demo/scenes/commands.sh      # exact kit commands per shot, nothing rendered
codereel make --topic "..." --mode 5 --platform all --job demo   # full run
```

An example dry-run plan is in [`examples/dry-run-mode5/`](../../examples/dry-run-mode5/).
