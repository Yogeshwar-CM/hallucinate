<div align="center">

# 🌀 hallucinate

### Hallucination = creativity.

**Every AI lab is spending billions to stop models from hallucinating.<br>We built a skill that makes yours do it on purpose.**

One `SKILL.md`. Works with Claude Code, Codex, Copilot, Cursor, OpenCode, Gemini CLI, OpenRouter and anything that reads a system prompt.

</div>

---

## Why

Your agent was trained to give the safest, most average answer. Great for tax code. Terrible for ideas.

The best ideas sound wrong at first. A Roblox game built live on stream by swarms of agents sounded wrong too, until the clips were everywhere.

**hallucinate** flips the switch: your agent stops predicting the obvious and starts dreaming. Then it lands the plane with a short **Sober take**, so you keep the one idea that actually ships.

## Before / after

**Prompt:** "give me a roguelike idea"

**Normal agent:**
> A dungeon crawler with procedurally generated rooms, permadeath and upgradeable weapons.

**With `/hallucinate 2`:**
> 1. **Tax Season** — every room is an audit; the final boss is your own receipts.
> 2. **Pigeon Parliament** — you are a pigeon senator; the bread lobby is undefeated.
> 3. **Escalator Infinity** — an endless mall escalator; every floor is a different decade's food court.
> 4. **The Microwave Knows** — 60-second runs timed to a microwave that has opinions.
>
> 🧊 **Sober take:** *The Microwave Knows*: 60-second runs plus a narrator with opinions is a tight, streamable loop.

## Levels

| Command | Level | Vibe |
|---|---|---|
| `/hallucinate 1` | daydream | Weird but pitchable |
| `/hallucinate 2` | fever | Ideas collide mid-sentence (default) |
| `/hallucinate 3` | full rot | Peak brain rot. Lore nobody asked for. Merch included. |
| `/hallucinate off` | sober | Back to normal |

No slash commands in your agent? Just say "hallucinate 3: …".

## Install

**Claude Code**
```
/plugin marketplace add Yogeshwar-CM/hallucinate
/plugin install hallucinate@hallucinate
```

**Everything else** (Codex, Copilot, Cursor, OpenCode, Gemini CLI, OpenRouter): see [INSTALL.md](INSTALL.md). It's one file copy.

## Use it for

- Game ideas, mechanics and lore
- Startup, product and feature names
- Plots, characters, reels, ad concepts
- Getting unstuck when every idea feels mid

## Don't use it for

- Facts, research, medical, legal or money questions
- Production code you plan to ship without reading

## Is this safe?

Yes. It's a brainstorming persona, not a jailbreak.

- **It hallucinates ideas, never facts.** Invented things stay inside the bit. It won't pass off a fake library, stat or quote as real, and it answers real questions straight.
- **Weird ideas, normal safety.** Code from this mode is a toy prototype. No destructive commands, no secrets, no surprise installs.
- It doesn't touch your model's weights or safety rules. It changes how the agent brainstorms, nothing else.

## FAQ

**Will it break my codebase?** No. It's a prompt. Turn it off with `/hallucinate off`.

**Does it actually make the model better?** It makes it braver. Whether brave is better is between you and the microwave.

**Can I add my own levels?** Yes. Edit `skills/hallucinate/SKILL.md` and open a PR with your best level 4.

## Contributing

PRs welcome: new levels, new formats, adapters for more agents, and your funniest outputs in `examples/`.

## License

MIT

<div align="center">

**If your agent made you say "what" out loud, leave a ⭐.**

</div>
