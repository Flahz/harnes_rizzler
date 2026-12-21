# harnes_rizzler

A set of Claude Code skills that talk on Hinge as the user, by controlling their iPhone through iPhone Mirroring with computer use.

- `/learn` (`.claude/skills/learn`): transcribes the user's Hinge chats into `memory/raw/`, runs `scripts/vocab_stats.py`, writes `memory/vocab.md`, then runs `/soul`. Each transcript is marked with its outcome (never replied, they stopped replying, and so on) and the message it died on, so the failures can be studied. At the end the whole `memory/raw/` folder is deleted.
- `/soul` (`.claude/skills/soul`): spawns eleven `soul-analyst` subagents (Haiku, max effort, defined in `.claude/agents/`), one per lens in `lenses.md`, then writes `memory/soul.md`. The `failures` lens compares the chats that died with the ones that kept going and writes `memory/facets/failures.md`, which `/talk` and `/like` check drafts against.
- `/talk` (`.claude/skills/talk`): reads the memory files and replies to matches. For each match it has not counted yet, it also reads their profile and updates the tallies in `memory/type/type.md` (the user's type).
- `/like` (`.claude/skills/like`): goes through Discover, reads each profile, and sends a like with a comment in the user's voice, or passes, following the "Likes" section of `memory/rules.md`, then the user's type in `memory/type/type.md` when that section gives no preference. It only reads the type file.
- `/set-up-all` (`.claude/skills/set-up-all`): first-time setup. Runs `/learn --no-soul`, then `/soul`, then checks that the memory files exist and that `memory/raw/` is gone. It sends and likes nothing.
- `/type` (`.claude/skills/type`): asks the user about their type (age, height, hair colour, skin colour, build, interests) and writes the answers as `Must` and `Prefer` lines in its own marked block under "From me" in `memory/type/type.md`. It never touches the tallies, the phone, or anything about a real person.

- `scripts/check_draft.py`: tests a drafted message against the hard rules (characters the phone can type, length, laughs, stretched words, the never list in `memory/draft_rules.txt`) with no model call. `/talk` and `/like` run it on every draft before sending, and `/soul` writes `draft_rules.txt`.

Rules for working in this repo:
- The repo runs under Claude Code and Codex. Skills live once in `.claude/skills/`; `.agents/skills` is a symlink to it for Codex, and `.codex/agents/soul-analyst.toml` points at `.claude/agents/soul-analyst.md`. Never copy a skill or the agent text. When a skill needs a Claude Code tool, name the Codex equivalent next to it or add it to the "Two harnesses" table in `AGENTS.md`.
- `memory/` is private and gitignored. Never commit it, paste it into outside services, or quote real conversations in commits or docs.
- Transcripts are copied exactly. Never clean up the user's spelling in `memory/raw/`.
- The talker only states facts found in `memory/facets/facts.md` or `memory/raw/_profile.md`. The profile copy exists only during a `/learn` run; its facts are carried into `facts.md`.
- No raw data is kept. `memory/raw/` is deleted once `memory/soul.md` is written. See `AGENTS.md`.
- `memory/type/` holds tallies and, under "From me", the user's own stated preferences. Never a line about one person, and the tallies use only the values listed in `templates/type.md`. See `AGENTS.md`.
- The hand-back cases in the talk skill stay in place when editing it.
- The "Never" list in the like skill stays in place when editing it: no Roses or anything paid, no filter or settings changes, nothing written down about the profiles it reads.
