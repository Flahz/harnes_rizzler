# AGENTS.md

Rules for any agent working in this repo. `CLAUDE.md` describes the skills; this file holds the rules the owner added on top.

## Do not keep the raw data

- Hinge conversations are not stored. Everything `/learn` writes to `memory/raw/` (chat transcripts, `_profile.md`, `_index.md`) is working data for one run only.
- At the end of the skill, once `/soul` has written `memory/soul.md`, delete all of `memory/raw/`. Nothing in that folder survives a finished run.
- If a run stops before `/soul` finishes, say so and ask the owner whether to delete the raw data or resume. Do not leave it behind without telling the owner.
- Never copy conversations anywhere else: not into an agent's own memory or notes, not into docs, commits, issues, logs, or outside services.
- Quote only the owner's own messages. In every file that is kept (`vocab.md`, `facets/`, `soul.md`, `log.md`, `handoff.md`), what another person wrote, including their profile answers, is described in brackets, for example `[they say they can't swim]`, and never quoted.
- Keep no personal information about other people. In every kept file: no names (chats are called `chat-01`, `chat-02`, ...), no job, studies, workplace, home town, contact details or photo descriptions, and no link back to a person. Bracket descriptions stay general: `[they answer about their work]`, not what the work is.
- `/talk` keeps no notes about matches. `log.md` and `handoff.md` name a chat only by the date and time it started.
- One exception, added by the owner on 2026-12-12: `memory/type/type.md` describes the owner's type as tallies across all matches. It holds counts of broad, fixed values only (age band, height band, hair colour, student or working, and so on, as listed in `templates/type.md`). It never holds a line, a name, a job, a school, a town, a quote or a photo description for one person, and no count is tied to a chat. `memory/type/seen.md` lists the start times of the chats already counted, sorted by date, and nothing else.
- What stays is the style model: `memory/stats.md`, `memory/vocab.md`, `memory/facets/` and `memory/soul.md`. The owner's profile facts live in `memory/facets/facts.md`. All of it remains private and gitignored.

## Two harnesses

This repo runs under Claude Code and under Codex. The skills are written once, in `.claude/skills/`. `.agents/skills` is a symlink to that folder, which is where Codex looks, so never copy a skill: edit the one file. `CLAUDE.md` describes each skill and lists more rules for working here. Codex does not load it on its own, so read it before changing anything.

Where a skill names a Claude Code tool, use this table under Codex:

| The skill says | Claude Code | Codex |
|---|---|---|
| Run a skill | `/learn`, `/talk 3`, ... | `$learn`, `$talk 3`, ... Text after the name is the arguments |
| Run another skill from inside a skill | the Skill tool | open that skill's `SKILL.md` under `.agents/skills/` and follow it from the top |
| Computer-use tools | ToolSearch for "computer", then request access to iPhone Mirroring | Computer Use (ChatGPT desktop app, Settings > Computer use, "Any App" turned on). Ask for iPhone Mirroring and approve it when asked |
| Spawn `soul-analyst` | the Agent tool with `subagent_type: "soul-analyst"` (`.claude/agents/soul-analyst.md`) | the `soul-analyst` agent in `.codex/agents/soul-analyst.toml` |
| AskUserQuestion | the tool | the same questions as plain text, one round per message |
| `/loop 15m /talk` | built in | not available: run `$talk` again, or use a scheduled task |
| `python3 scripts/...` | the shell | the shell, under the task's sandbox and approval settings |

Rules that hold in both:
- Every rule in this file and every "Never" list in a skill applies whichever harness is running. A missing tool is never a reason to skip a check: if the draft checker, the screenshot before sending, or the raw data deletion cannot be done, stop and tell the owner.
- The typing rules in the skills (one key press per character, the pause after "a", no clipboard) were worked out with Claude's computer use on iPhone Mirroring. Under Codex, take a screenshot of the field after typing the first message of a run and confirm it shows exactly the text. If whole-string typing works there, it may be used, and the screenshot before sending still applies.
- If the harness asks for confirmation before sending a message, let it ask. Do not work around it.
- Skydive, the voice mode of the ChatGPT desktop app, can run a skill's steps when the owner starts it and points it at this folder, but it is driven live by the owner and is not known to read skills or this file on its own. When working that way, the owner's spoken request does not replace these rules.
