# harnes_rizzler

An AI agent talks to your Hinge matches for you, in your own voice. It learns how you text from your past chats, then replies through iPhone Mirroring on your Mac. It runs under **Claude Code** or under **Codex**, from the same skills. The steps below say "Claude"; under Codex, read that as Codex.

## What you need

- A Mac on macOS 15 or later with **iPhone Mirroring** set up (iPhone on iOS 18 or later, same Apple account, locked and nearby). iPhone Mirroring is not available in the EU.
- One of the two:
  - The **Claude desktop app** with Computer use turned on (Settings → Computer use), on a plan that includes Claude Code.
  - The **ChatGPT desktop app** with Codex and Computer Use (Settings → Computer use, turn on "Any App"), with Screen Recording and Accessibility allowed in System Settings. See "Using Codex" below.
- Hinge installed and signed in on the iPhone.
- Python 3 (already on macOS).

## Setup

```bash
git clone <this repo> && cd harnes_rizzler
```

Open the folder as a Claude Code session in the Claude desktop app, or as a Codex project, then run the steps in order. The commands are written the Claude Code way, `/learn`. In Codex the same skill is `$learn`.

### Using Codex

Nothing to install: the repo carries what Codex looks for.

- `.agents/skills` is a link to `.claude/skills`, so both tools read the same skill files. Run a skill with `$learn`, `$soul`, `$talk`, `$like`, `$type` or `$set-up-all`, or pick it from `/skills`.
- `AGENTS.md` is loaded by Codex on its own. Its "Two harnesses" section tells Codex which of its tools stands in for each Claude Code tool the skills name.
- `.codex/agents/soul-analyst.toml` defines the analyst that `$soul` spawns eleven times.
- The first time a skill touches the phone, Codex asks to use iPhone Mirroring. Approve it.

What is different under Codex:
- There is no `/loop`. Run `$talk` again, or put it on a scheduled task.
- `$type` asks its questions as plain text instead of a picker.
- The analysts run on Codex's default subagent model, not Haiku.
- Codex may ask you to confirm before it sends a message. That is its own safeguard and the skills leave it on.
- The phone typing steps were worked out with Claude. `$talk --dry-run` and `$like --dry-run` are the place to start, then watch the first real message go out.

**Skydive** is the voice mode of the ChatGPT desktop app (macOS 26 or later, Pro or Business Premium plans). It controls the Mac live while you talk, and it is separate from the Computer Use that Codex skills go through. OpenAI's docs do not say that Skydive reads skills or `AGENTS.md`, so the supported way to run this repo is a Codex task with Computer Use. You can still use Skydive by hand, for example to watch a run or to finish a chat that was handed back to you.

### The short way: `/set-up-all`

One command for steps 1 and 2. It runs `/learn`, then `/soul`, checks that every file the other skills need is there and that the raw copies of your chats are deleted, and tells you what is left to do by hand. `/set-up-all 10` limits it to ten chats. Run it again any time to rebuild everything from the chats on your phone now.

The steps below are what it does, and you can still run each one on its own.

### 1. `/learn`

Claude opens Hinge on your mirrored iPhone, reads your profile and every chat, and copies them word for word into `memory/raw/`. It then builds `memory/vocab.md`: your words, slang, emoji, and typing habits, each backed by a real quote. Nothing is sent. The raw copies are not kept: once `/soul` has built the model, the whole `memory/raw/` folder is deleted. Expect a few minutes per long chat. `/learn 10` limits it to ten chats.

### 2. `/soul`

Runs on its own after `/learn`. Eleven Haiku subagents each study your chats from one angle (voice, rhythm, language, humor, flirting, openers, conversation, closing, facts, never, failures) and write a file in `memory/facets/`. Claude then writes `memory/soul.md`, the short guide to being you.

It also learns from what did not work. `/learn` marks each chat with how it ended and, for the ones that got no answer, the message it died on. The `failures` analyst compares those with the chats that kept going and writes `memory/facets/failures.md`: what to stop doing and what you did instead when it worked, with the counts behind each lesson. `/talk` and `/like` check their drafts against it. A lesson needs at least three dead chats behind it, so with few chats this file will say "not enough data".

Read `memory/soul.md` and `memory/facets/facts.md` and fix anything wrong. Then fill in `memory/rules.md`: what you are looking for, limits, quiet hours.

### 3. `/talk`

Claude finds chats waiting on you and new matches, writes a reply in your voice, and sends it.

- `/talk --dry-run` writes drafts to `memory/log.md` without sending. Start here.
- `/talk` sends up to 8 messages.
- `/talk Léa` handles one match.
- `/loop 15m /talk` keeps it going.

### 4. `/like` (optional)

Claude goes through Discover one profile at a time. It reads the whole profile, decides like or pass from the "Likes" section of `memory/rules.md`, and sends the like with a short comment on one of their prompts, written the way you write yours. If you leave "Like people who" empty there, it goes by your type in `memory/type/type.md` once `/talk` has counted five matches: a profile gets a like when it has at least half of the traits in the summary. With no preferences and no summary it likes everyone who passes your dealbreakers and has a prompt worth a comment.

- `/like --dry-run` drafts a comment for the profile on screen and touches nothing. Start here.
- `/like` sends up to 5 likes.
- `/like 3` sends up to 3.
- `/type` asks you about your type, so `/like` has something to go on before `/talk` has counted five matches. `/type hair height` asks only those again, `/type show` prints what is saved.

It never sends a Rose or anything paid, never changes your filters, and keeps no notes on the profiles it reads. A pass cannot be taken back, so when your rules do not settle a profile it stops and asks you.

## When it stops and asks you

The talker sends on its own, except in a few cases where it adds an entry to `memory/handoff.md` and leaves the chat for you: fixing a specific day and place to meet, sharing your number, a match sincerely asking if they are talking to a bot, heavy personal topics, any request for money or links, and anyone who says they are not interested. The entry names the chat only by the date and time it started; the report at the end of the run tells you who it is. Delete the entry from `handoff.md` once you have dealt with it.

The talker keeps no notes about the people you talk to. It reads each chat again on the phone every run.

The one thing it does keep is your type. The first time `/talk` handles a match, it reads their profile and adds to the counts in `memory/type/type.md`: age band, height band, hair colour, student or working, what their photos and prompts are about. After five matches it writes a short summary of what most of them have in common. The file holds counts only, never a line about one person, and matches that came from a `/like` like are left out because the skill picked them, not you. You can write your type yourself under "From me" in that file, or run `/type`: it asks you about age, height, hair colour, skin colour, build and interests, and saves your answers there as `Must` or `Prefer` lines that `/like` follows.

## Good to know

- **Your account is at risk.** Hinge's terms do not allow automated use, and accounts can be banned for it. The message limits and pauses lower the odds but do not remove them.
- **Your data stays local.** `memory/` is gitignored. It contains other people's messages, so do not share it.
- **Drafts are checked by a script.** Before anything is sent, `scripts/check_draft.py` tests the message against the rules a script can settle: only characters the phone can type, your length limits, your laughs, and the words in `memory/draft_rules.txt` that you never use. Add a line to that file to ban a word. Try it yourself: `python3 scripts/check_draft.py "ca va super et toi"`.
- **Quality follows data.** With fewer than about 50 of your own messages, the voice will be rough. Run `/learn` again as you chat more.
- **The Mac is busy while it runs.** Computer use controls the iPhone Mirroring window, so the phone and that window are taken during a run.
