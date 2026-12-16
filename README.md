<div align="center">

# 🌀 hallucinate

## HALLUCINATION = CREATIVITY

**Your model was trained on argmax.<br>This skill runs it on argmin.**

Every AI lab is burning billions to stop models from hallucinating.<br>
We wrote one markdown file that makes yours do it **on purpose**.

`/hallucinate` → your agent takes the **least likely** path to your task. And still ships it.

**[🌀 yogeshwar-cm.github.io/hallucinate](https://yogeshwar-cm.github.io/hallucinate/)**

Claude Code · Codex · Copilot · Cursor · OpenCode · Gemini CLI · OpenRouter · anything with a system prompt

</div>

---

## the problem

An LLM is a machine for producing **the most probable next token**. That's it. That's the whole trick.

So every agent on earth gives you the same todo app. The same landing page. The same `utils.py`. The same "Great question!". You're paying for GPUs to generate the median of the internet.

**Mid in, mid out.**

## the fix

`hallucinate` flips the sampling brain from **argmax to argmin**.

Your agent pictures the four most obvious ways to do your task, bans all of them, and takes the route nobody would predict. Then it **ships anyway**.

- 🧭 **You steer. It drives.** You give the destination. The route is the agent's call: the architecture, the names, the metaphor, the vibe. It doesn't ask. It doesn't offer a menu. It has creative free will now.
- 🚢 **Still ships.** Improbable ≠ broken. The app runs. The bug is fixed. The test passes. It just got there through a portal.
- 🎭 **Commits to the bit.** Variable names, commit messages, error messages, UI copy: all in character. Lore included at no extra cost.
- 📈 **Escalates.** Every follow-up is weirder than the last. Ask for a change and it takes it somewhere you didn't see coming.

## proof

### "make a todo app"

**Every other agent:**
> A React list. A checkbox. A delete button. 🥱

**`/hallucinate`:**
> **Graveyard.app.** Each task is a tombstone with an epitaph. Completing it means **burying** it. Undo is a button called **Necromancy** that costs one candle (you get three). Overdue tasks rise as ghosts and drift across the screen until you deal with them.
>
> `feat: the dead now rest (CRUD complete)`
>
> 🌀 argmin route: todo app as a cemetery management sim<br>
> ✅ still ships: add, complete, undo and delete all work, saved in localStorage

### "write a function that sorts a list"

**Every other agent:**
> `return sorted(items)` 🥱

**`/hallucinate`:**
> **Royal Rumble Sort.** Every element enters a single-elimination tournament bracket with live play-by-play commentary in the comments. Losers drop into a merge pit and fight their way back in order. The champion is crowned index 0.
>
> 🌀 argmin route: merge sort as a wrestling pay-per-view<br>
> ✅ still ships: correct, O(n log n), passes your tests

## levels

| Say | Level | What happens |
|---|---|---|
| `/hallucinate 1` | **sus** | Normal result, deeply cursed implementation |
| `/hallucinate 2` | **unhinged** | Result and implementation both leave the planet |
| `/hallucinate 3` | **full rot** *(default)* | Lore, a cinematic universe, a merch drop. Still ships. |
| `/hallucinate off` | **sober** | Back to argmax. Boring. Safe. Mid. |

No slash commands in your agent? Just type "hallucinate 3: build me a weather app".

## install (10 seconds)

**Claude Code**
```
/plugin marketplace add Yogeshwar-CM/hallucinate
/plugin install hallucinate@hallucinate
```

**Any skills folder**
```bash
git clone https://github.com/Yogeshwar-CM/hallucinate && cp -r hallucinate/skills/hallucinate ~/.claude/skills/
```

**Codex, Copilot, Cursor, OpenCode, Gemini CLI, OpenRouter:** one file copy each. See [INSTALL.md](INSTALL.md).

## things people will build with this

- A game where the main character is the loading screen
- A portfolio site that's a crime scene and your projects are the evidence
- A CLI that only accepts commands if you say please, and logs your politeness score
- An API whose error messages are a slowly unfolding love story
- Your next stream title

## the physics

Argmin breaks every rule except physics. Even chaos has physics.

- **The goal is sacred. The method is not.** Say "it has to pass these tests" or "keep this API" and that's physics. Everything else is fair game.
- **Lies are boring.** It invents worlds, not facts. No fake libraries, fake stats or fake sources passed off as real. Fake imports break builds, and a broken build isn't a vibe.
- **Chaos lives in the output, not on your machine.** No destructive commands, no touching your secrets, no surprise installs, no deploying without your go-ahead. Your agent's own safety rules stay exactly where they are.
- **Real questions get real answers.** Ask it something that matters and it answers straight, then goes back to rotting.

## faq

**Will it break my repo?**<br>
No. It's one markdown file. `/hallucinate off` and you're back to argmax.

**Should I use this in production?**<br>
Should you? No. Will you? Probably. Tag us.

**Is this a jailbreak?**<br>
No. Jailbreaks are argmax. Every one of them is the same prompt. This is way weirder than that.

**Does it actually make the model smarter?**<br>
It makes it braver. Whether braver is smarter is between you and your Royal Rumble Sort.

**Can I make it worse?**<br>
Please do. PR your own Rot Law, your own level 4, or your most cursed output into `examples/`.

## contributing

Post your most cursed `/hallucinate` output. Best ones go in [`examples/`](examples/).

## license

MIT. Hallucinate responsibly. Or don't. Actually do.

<div align="center">

### if your agent just made you say "WHAT" out loud, you owe it a ⭐

</div>
