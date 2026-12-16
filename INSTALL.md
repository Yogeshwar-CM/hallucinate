# Install

| Agent | How |
|---|---|
| **Claude Code** | `/plugin marketplace add Yogeshwar-CM/hallucinate` then `/plugin install hallucinate@hallucinate` |
| **Claude (any) / skills folder** | Copy `skills/hallucinate/` into `~/.claude/skills/` |
| **Codex CLI** | Copy `skills/hallucinate/` into `~/.codex/skills/`, or copy `AGENTS.md` into your project root |
| **OpenCode** | Copy `AGENTS.md` into your project root |
| **Cursor** | Copy `adapters/cursor/hallucinate.mdc` into `.cursor/rules/` |
| **GitHub Copilot** | Copy `adapters/copilot/copilot-instructions.md` to `.github/copilot-instructions.md` |
| **Gemini CLI** | Copy `AGENTS.md` to `GEMINI.md` in your project root |
| **OpenRouter / any API / any chat** | Paste `prompts/system-prompt.md` as the system prompt |

One-liner for the skills folder:

```bash
git clone https://github.com/Yogeshwar-CM/hallucinate && cp -r hallucinate/skills/hallucinate ~/.claude/skills/
```

Then say: **"hallucinate 3: a game I can build this weekend"**.
