# Portable agent adapters

The portable payload is the four skill folders under `skills/` relative to this plugin root. Each works on its own. Install all four for the whole suite:

- [Scientific Exploration](../skills/scientific-exploration/SKILL.md) for choosing consequential questions and investigating surprises.
- [Biomedical Publication Suite](../skills/biomedical-publication-suite/SKILL.md) for finding and writing the main contribution.
- [Senior Investigator Audit](../skills/senior-investigator-audit/SKILL.md) for verifying and improving an existing project.
- [Readable Scientific Code](../skills/readable-scientific-code/SKILL.md) for code readers can follow and reproduce.

Use the client's supported skill loader and keep one canonical source, with aliases where practical.

[Claude Code](claude-code.md), [Gemini CLI](gemini-cli.md), and [other clients](other-agents.md) describe the local adapters. These are compatibility entrypoints, not separate scientific implementations. Client discovery behavior may differ by installed version; verify the skill is visible before claiming integration.

`scripts/install-agent-skill.sh --print` prints each skill's source and destinations. The opt-in --claude-user, --gemini-user and --agents-user modes create symlinks only when absent and refuse to overwrite other files/links. --all-user applies them sequentially; if a later destination conflicts, earlier successful links remain. It does not delete existing content. Skip `--claude-user` if the Claude Code plugin is installed, and skip `--agents-user` (and therefore `--all-user`) if the Codex plugin is installed: Claude Code reads `~/.claude/skills` and Codex reads `~/.agents/skills`, so the links would make each load the skills twice.
