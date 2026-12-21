---
name: soul
description: Turn the transcripts and vocab from /learn into a full personality model. Spawns 11 Haiku subagents, each studying one side of how the user talks, then writes memory/soul.md. Run after /learn, or again after new chats are captured.
argument-hint: "[lens names to rerun, default all]"
---

# /soul

Goal: build the files the talker reads before every reply. Eleven subagents each study all the data through one lens and write one file in `memory/facets/`. You then write `memory/soul.md` from their work.

## 1. Check the inputs

Needed: `memory/raw/*.md` transcripts, `memory/raw/_profile.md`, `memory/stats.md`, `memory/vocab.md`. If transcripts are missing, tell the user to run `/learn` and stop. If only `stats.md` is missing, run `python3 scripts/vocab_stats.py`.

## 2. Spawn the eleven analysts

Read `lenses.md` in this skill's folder. It defines eleven lenses, each with an output file.

Spawn all eleven in **one message** so they run at the same time. For each:
- In Claude Code: `subagent_type: "soul-analyst"`, `model: "haiku"`, `effort: "max"`. The user asked for Haiku at max effort. If the spawn is refused because of the effort level, retry that agent with `effort: "high"`.
- In Codex: spawn the `soul-analyst` agent defined in `.codex/agents/soul-analyst.toml`, which sets the reasoning effort. If Codex will not open eleven at once, spawn as many as it allows and start the next as each one finishes, until all eleven lenses are done.
- The prompt is the lens block from `lenses.md`, copied whole, plus the absolute path of the repo root. The agent definition already carries the shared rules, so do not repeat them.

If arguments name specific lenses, spawn only those.

## 3. Check their work

When all have reported, read every file in `memory/facets/`. For each one:
- Open two or three of its quotes and confirm they exist in `memory/raw/`. A facet with an invented quote gets rerun once with that pointed out.
- Note where two facets disagree. Settle it yourself by reading the transcripts.
- For `failures.md`, recount two of its lessons against the transcripts: the dead chats on one side, the answered messages on the other. Drop any lesson with fewer than three failed cases behind it, or whose counts do not hold. When a lesson goes against a habit another facet describes (for example `conversation.md` says the user rarely asks questions, and `failures.md` says chats die on messages with nothing to answer), keep both: the habit is how they sound, the lesson is which move to pick.
- Check that no facet quotes the other person or holds personal information about them (name, job, studies, workplace, home town, photo description). Their lines must be described in brackets, in general terms (`[they answer about their work]`), and chats are named `chat-01`, `chat-02`. Rewrite anything that slipped through before the raw data is deleted.

## 4. Write memory/soul.md

This is the one file the talker always loads, so keep it under about 150 lines, written as direct instructions ("You text in lowercase."). Sections:

1. **Who you are**: five or six lines from `facts.md` and the profile.
2. **How you sound**: the ten or so rules that matter most, from voice, rhythm, and language.
3. **Message shape**: usual length, messages in a row, capitals, punctuation, emoji rate, with the numbers from `stats.md`.
4. **Humor and flirting**: what you do, how far you go, and how fast.
5. **Moves**: how you open, keep a chat going, revive one, and ask someone out, each with one real example.
6. **Never**: the hard list from `never.md`.
7. **What killed chats**: the `strong` lessons from `failures.md`, at most six, each as a "do not" with its "do instead" and the counts. Leave `weak` lessons in the facet. If the facet says "not enough data", say that in one line. These change which move you make, not how you sound: every "do instead" stays in the user's own words.
8. **Real examples**: 15 to 20 of the user's actual messages that best show the voice, each with a short, general description in brackets of what it answered. Never quote the other person's words, here or anywhere in `memory/`.
9. **Where to look**: one line per facet file saying when the talker should open it.

Then write `memory/draft_rules.txt`, the list `scripts/check_draft.py` tests every draft against. Take it from `never.md` and the "Never says" section of `vocab.md`, and keep only what a plain word match can settle:
- `max-words: N` and `max-chars: N`, from the longest message the user ever sent.
- One word or phrase per line that the user never writes: greetings, goodbyes, apologies, compliments, filler they do not use. Lowercase, no accents, no apostrophes.
- Lines starting with `#` are comments. Use them to group the entries.

Leave out anything that needs judgment (tone, topic, when to use an emoji), anything the user has written even once, and punctuation, capitals and laughs, which the script already checks from `stats.md`. If the file exists, keep the lines the user added by hand. It holds the user's own habits only, never anything about another person.

Then report to the user: which files were written, the confidence level (how many of their messages it is based on), how many chats died and the top lessons drawn from them, and any gaps (for example, no examples of asking someone out).

## 5. Delete all the raw data

The raw data is not kept (see `AGENTS.md`). Once `memory/soul.md` is written and the facets are checked, delete the whole `memory/raw/` folder: transcripts, `_profile.md`, `_index.md` and `_unanswered.md`. Confirm first that `memory/facets/facts.md` lists the profile facts. Tell the user how many files were removed.

After this, rerunning a lens needs a new `/learn`, because the analysts read `memory/raw/`.
