---
name: set-up-all
description: First-time setup in one command. Runs /learn to capture the user's Hinge chats, then /soul to build the personality model, checks that every file the other skills need is there and that the raw data is gone, and says what to do next. Use on a fresh clone, or to rebuild everything from the current chats.
argument-hint: "[max chats, default all]"
---

# /set-up-all

Goal: take a fresh clone to the point where `/talk` and `/like` can run, with one command. This skill adds no steps of its own to the capture or the analysis. It runs the two skills in order and checks the result.

Read `AGENTS.md` in the repo root before starting. Its rules apply here, and the two skills it runs keep theirs.

## 0. Before starting

1. If `memory/soul.md` already exists, a model is already built. Tell the user this run rebuilds `stats.md`, `vocab.md`, `facets/` and `soul.md` from the chats on the phone now, and that hand edits to those files are lost. Ask before going on. `rules.md`, `log.md`, `handoff.md` and `memory/type/` are not touched.
2. If `memory/raw/_index.md` exists, an earlier run stopped before the end. Say so. `/learn` continues from that index.
3. Tell the user the phone must be locked, nearby and connected to iPhone Mirroring, and that capture takes a few minutes per long chat.

## 1. Run /learn

Run the `learn` skill with the arguments `<max chats if given> --no-soul`. In Claude Code, call the Skill tool with `skill: "learn"` and those `args`. In Codex, open `.agents/skills/learn/SKILL.md` and follow it from the top with those arguments.

`--no-soul` is there so `/soul` runs once, as step 2 here, and not a second time from inside `/learn`. With that flag `/learn` ends by saying the raw data is still there and asking whether to run `/soul`: do not put that question to the user, the answer is step 2.

Stop here, and do not go on to step 2, if `/learn` stopped early: the phone would not connect, Hinge was not signed in, or no chat was captured. Report what it said. If raw data was left behind, say so and ask the user whether to delete it or resume, as `AGENTS.md` requires.

## 2. Run /soul

Run the `soul` skill with no arguments, so all eleven lenses run. In Claude Code, call the Skill tool with `skill: "soul"`. In Codex, open `.agents/skills/soul/SKILL.md` and follow it from the top.

`/soul` deletes `memory/raw/` as its own last step, once `memory/soul.md` is written.

## 3. Check

Confirm each of these and list any that fail:
- `memory/stats.md`, `memory/vocab.md`, `memory/soul.md` and `memory/draft_rules.txt` exist and are not empty.
- `memory/facets/` holds one file per lens in `.claude/skills/soul/lenses.md`.
- `memory/rules.md` exists. If it is missing, copy `templates/rules.md` to it.
- `memory/raw/` is gone. If `soul.md` was written and the folder is still there, delete it and say how many files were removed. If `soul.md` was not written, leave it, say so plainly, and ask the user whether to delete it or run `/soul` again.
- `python3 scripts/check_draft.py "ca va"` runs without an error.

## 4. Finish

Report: chats captured and messages counted (from the `/learn` report), which facets were written, anything that failed the check, and that the raw data was deleted.

Then say what is left for the user to do, in this order:
1. Read `memory/soul.md` and `memory/facets/facts.md` and fix anything wrong.
2. Fill in `memory/rules.md`: limits, quiet hours, what they are looking for.
3. Run `/type` to say what they go for, if they plan to use `/like`.
4. Run `/talk --dry-run` to see drafts before anything is sent.

## Never

- Run `/talk` or `/like` from this skill. Nothing is sent or liked during setup.
- Skip the raw data check, or end the run with `memory/raw/` left behind and no word about it.
- Fill in `rules.md` or the type file for the user.
