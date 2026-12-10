# Claude Code adapter

Use the plugin installer or point Claude Code's standalone skill loader to the desired folder under `skills/`. For a standalone user-level setup, the optional installer links every suite skill under `~/.claude/skills/`:

```bash
bash agent-adapters/scripts/install-agent-skill.sh --claude-user
```

Run from the plugin root. Verify that the client lists the intended skills. Use the [skill entrypoints](README.md) and their relevant references so the instructions load only when needed.
