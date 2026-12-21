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
