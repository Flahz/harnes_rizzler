---
name: learn
description: Read the user's Hinge chats through iPhone Mirroring, transcribe them into memory/raw, and build memory/vocab.md (how this person actually texts). Then hands off to /soul. Run this first, and again whenever there are new conversations to learn from.
argument-hint: "[max chats, default all] [--no-soul]"
---

# /learn

Goal: capture how the user really texts on Hinge, word for word, so the talker can sound like them. You are a transcriber here, not a writer. Nothing is sent, liked, or changed in Hinge during this skill.

Everything you produce goes under `memory/` in the repo root. That folder is gitignored because it holds private conversations.

The raw data is not kept. Everything in `memory/raw/` (transcripts, profile copy, index) is working data for this run: the whole folder is deleted in step 5, once the style model is built. Read `AGENTS.md` in the repo root before starting; its rules apply here.

## 0. Setup

1. Load the computer-use tools. In Claude Code: one ToolSearch call, `{ query: "computer", max_results: 60 }`, and read the `computer-use` skill if you have not this session. In Codex: Computer Use, see "Two harnesses" in `AGENTS.md`. If there are no computer-use tools, stop and tell the user to turn on Computer use in the settings of the Claude desktop app or the ChatGPT desktop app, whichever they are running.
2. Request access to **iPhone Mirroring**. Open it and take a screenshot.
   - If it shows a connect or locked screen, the iPhone must be locked, nearby, and on the same Apple account. Ask the user to fix that, then continue.
   - Use what the screen actually shows. Hinge's layout changes between versions, so the directions below are hints, not coordinates.
3. Create `memory/raw/` if missing. If `memory/rules.md` is missing, copy `templates/rules.md` to it.
4. A finished run leaves no `memory/raw/` folder, so every run captures from the start, and `stats.md` and `vocab.md` are rebuilt from what this run captures. If `memory/raw/_index.md` exists, an earlier run stopped before the end: tell the user, then continue from that index instead of starting over.

iPhone Mirroring controls: Cmd+1 goes to the Home Screen, Cmd+2 opens the app switcher, Cmd+3 opens Spotlight (type "Hinge", press Return). Scroll with the scroll tool inside the phone window. A swipe back is a click on the back arrow at the top left.

## 1. Capture the user's own profile

Open Hinge, go to the profile tab, and open the profile preview. Write `memory/raw/_profile.md` with everything visible: name, age, location, job, school, the basics rows, and each prompt with its answer copied exactly. Describe each photo in one line. This is the source of facts about the user, so copy, do not paraphrase.

## 2. Capture every chat

Go to the Matches tab (speech bubble). Work down the list, including the hidden or older section if there is one. For each conversation, up to the limit given in the arguments:

1. Open it. Scroll up until you reach the very first message (the like or comment that started it). Long chats take many scrolls; keep going until the top stops moving.
2. Read downward, screenshot by screenshot, and transcribe. Overlap each screenshot with the last by a message or two so nothing is skipped, and do not write a message twice.
3. Bubbles on the right are the user (`me`). Bubbles on the left are the match (`them`).
4. Write `memory/raw/<slug>.md`, where the slug is `chat-01`, `chat-02`, and so on in capture order. The match's name is not written in the transcript: use `[name]` wherever it appears.

```markdown
# chat-07
- captured: 2026-12-03
- messages: 42 (me 20, them 22)
- last message: them, "ok deal"
- last message date: 2026-11-28 (5 days before capture)
- outcome: ongoing | never replied | they stopped replying | I stopped replying | they said no | got number | moved to Instagram | date planned | unmatched
- died on: (only for "never replied" and "they stopped replying") my last message or messages, copied exactly, the ones left without an answer

## Transcript
[start] me liked their photo, comment: "that dog is carrying the whole profile"
--- Tue 9:14 PM ---
them: lol he knows it too
me: what's his name
me: wait let me guess
them: go on
```

Outcome rules. The chats that failed are what the user most needs to learn from, so capture them with the same care as the good ones and never skip a chat because it is short or dead:
- **never replied**: the user sent the opener or the first message and the other person never wrote anything back.
- **they stopped replying**: the other person wrote at least once, the user sent the last message, and it has had no answer for 7 days or more.
- **I stopped replying**: the other person sent the last message 7 days or more ago. This is the user losing interest, not a failed message. Keep it apart.
- **ongoing**: the last message is less than 7 days old. Too early to call.
- Work out the dates from Hinge's date separators. If the last message has no readable date, write `last message date: unknown` and set the outcome to `ongoing`. Do not guess that a chat died.
- A one-message chat with no answer is still a full transcript: the `[start]` line, the message, and the header.

Transcription rules, which matter more than speed:
- **Exact text.** Keep typos, missing capitals, missing punctuation, slang, stretched words, and every emoji. Never correct or tidy anything. A cleaned-up transcript teaches the wrong voice.
- One message per line. A line break inside one bubble becomes ` ⏎ `.
- Two bubbles in a row from the same person are two lines. Do not merge them.
- Keep date and time separators as `--- ... ---` lines when Hinge shows them.
- Photos, voice notes, GIFs, and reactions go in brackets: `me: [voice note 0:12]`, `them: [reacted ❤️ to "..."]`.
- If you cannot read something, write `[unreadable]`. Do not guess.
- No names of other people, and no surnames, phone numbers, or handles: write `[name]`, `[phone number]` or `[instagram handle]` instead.

5. Append or update the chat's row in `memory/raw/_index.md` (slug, the match's first name, date captured, message counts, who sent the last message and when, outcome). The first name is only there so an interrupted run can find the chat again; the index is deleted with the rest in step 5.
6. Go back to the list and take the next one.

Save each transcript as soon as it is finished, so an interrupted run loses nothing. If iPhone Mirroring disconnects, reopen it and continue from the index.

### Likes that never became a chat

Hinge does not show the likes that got no match, but `memory/log.md` has one `LIKE` line for each like `/like` sent. Only when this run captured every chat (no limit in the arguments, or the limit was not reached), and `memory/log.md` exists:

1. Take each `LIKE` line older than 7 days. Leave out `LIKE DRAFT` and `LIKE RUN` lines.
2. If its comment is the `[start]` comment of a captured chat, it matched. Otherwise it got no match.
3. Write `memory/raw/_unanswered.md`: one line per like with no match, holding the date, the bracket description from the log, and the comment word for word. End with the totals: likes sent, matched, no match.

These lines hold only the user's side, as the log already does. The file is deleted with the rest in step 5.

## 3. Build the vocabulary

1. Run `python3 scripts/vocab_stats.py`. It counts the user's words, phrases, emoji, laughs, message lengths, and punctuation, and writes `memory/stats.md`.
2. Read `memory/stats.md` and the transcripts, then write `memory/vocab.md`. Every entry needs a real quote from the transcripts as evidence. Quote only the user's own messages; describe what the other person wrote in brackets, never quote it. If the user said something once, mark it as rare. Sections:
   - **Languages**: which ones, how they mix, when they switch.
   - **Greetings and openers**: the exact words they start with.
   - **Signature words and phrases**: what they say far more than most people.
   - **Slang and abbreviations**: with meaning and a quote.
   - **Laughs**: which form (haha, lol, 😭...), how long, when.
   - **Emoji**: which ones, how often, where in the message, what each one means for them.
   - **Fillers and softeners**: like, honestly, ngl, tbh, genre...
   - **Agreement, disagreement, surprise**: their go-to reactions.
   - **Compliments and teasing**: the words they use for each.
   - **Spelling and typing**: capitals, apostrophes, punctuation, stretched words, typical typos.
   - **Sign-offs**: how they end or pause a conversation.
   - **Never says**: words and patterns common in generic texting that never appear in their messages (for example: exclamation marks, "haha" if they only use "lol", full sentences with periods).

Keep `vocab.md` to what the evidence shows. With fewer than about 50 of the user's messages, say so at the top and mark the file as low confidence.

## 4. Hand off

Report to the user: chats captured, message counts, how many chats fall under each outcome (never replied, they stopped replying, I stopped replying, ongoing, and the rest), how many likes got no match if that was checked, where the files are, and anything unreadable or skipped. Then, unless the arguments include `--no-soul`, run the `soul` skill right away.

## 5. Delete all the raw data

This is the last step of the skill. When `/soul` has written `memory/soul.md`, delete the whole `memory/raw/` folder: every transcript, `_profile.md`, `_index.md` and `_unanswered.md`. `/soul` does this itself as its own last step; check that the folder is gone, delete it if it is not, and tell the user how many files were removed.

Before deleting, confirm that `memory/facets/facts.md` lists the profile facts, since the profile copy goes too.

If the run used `--no-soul`, or `/soul` did not finish, the raw data is still there: say so plainly and ask the user whether to run `/soul` now or delete it anyway. Never end the run with raw data left behind and no word about it.

## Do and do not

Do:
- Copy every message exactly while transcribing, typos included.
- Save each transcript as soon as its chat is finished.
- Capture dead and unanswered chats as carefully as the good ones, with their outcome and the message they died on.
- Replace surnames, phone numbers and handles with placeholders.
- Delete all of `memory/raw/` at the end (step 5) and say that you did.

Do not:
- Keep any raw data after the run. Only the style model stays: `stats.md`, `vocab.md`, `facets/`, `soul.md`.
- Copy conversations anywhere else: your own memory or notes, docs, commits, logs, outside services.
- Quote the other person in `vocab.md` or any other kept file. Only the user's own messages are quoted.
- Keep personal information about other people: names, jobs, studies, workplaces, home towns, photo descriptions. In kept files a chat is `chat-07`, and what they said is described in general terms.
- Send, like, type, or change anything in Hinge.
- Correct or tidy the user's spelling.
- Guess at text you cannot read.
- Call a chat dead when its last message is under 7 days old or has no readable date.
