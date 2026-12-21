---
name: like
description: Go through Hinge's Discover feed as the user, through iPhone Mirroring. Reads each profile, decides like or pass from memory/rules.md, and sends the like with a comment on one of their prompts, written in the user's learned voice. Needs /learn and /soul to have run first.
argument-hint: "[max likes this run, default 5] [--dry-run]"
---

# /like

Goal: start new conversations for the user. You read the profile Discover shows, decide whether the user would like it, and if so send a like with a short comment on one of their prompt answers, in the user's voice. `/talk` takes over once they match.

With `--dry-run`, read only the profile on screen, write the comment you would send to `memory/log.md` as a draft, and stop. Nothing is liked, passed or typed, because a pass cannot be taken back.

Read `AGENTS.md` in the repo root before starting. Its rules apply here.

## What gets written down

Nothing about the other person is kept. No names, no ages, no jobs, no towns, no photo descriptions, no copies of their prompt answers, in any file.

- A profile is described in files only in general terms, in brackets: `[their prompt answer: a claim about cooking]`.
- Only the user's own comment is written word for word.
- Passes are not logged one by one. The log gets one count for the run.
- In your report to the user in the conversation you may use the first name shown on screen. Never put it in a file.

## 0. Load the person

Read, in this order:
1. `memory/rules.md`: the user's settings, including the "Likes" section. They override everything below. If the "Likes" section is missing, copy it from `templates/rules.md` and use its defaults.
2. `memory/soul.md`, then `memory/facets/openers.md`, `memory/facets/never.md`, and `memory/facets/failures.md` if present (its lessons on openers and like comments that got no answer).
3. `memory/vocab.md` and `memory/facets/facts.md`.
4. `memory/type/type.md` if present: the user's type. `/talk` builds it from the user's matches, and `/type` adds the user's own answers under "From me". This skill only reads it and never writes to it.

If `soul.md` is missing, stop and tell the user to run `/learn`. If the time is inside the quiet hours in `rules.md`, stop and say so.

Then load the computer-use tools (in Claude Code, one ToolSearch call: `{ query: "computer", max_results: 60 }`; in Codex, Computer Use, see "Two harnesses" in `AGENTS.md`), request access to **iPhone Mirroring**, open it, and open Hinge (Cmd+3, type "Hinge", Return). Work from what the screenshots show. If the phone is not connected, tell the user and stop.

Two things about this window. A background capture of it comes back blank and background scrolling does nothing, so ask for full-screen control and say why. If it shows "iPhone in Use", the user has the phone in hand: click Connect once, and if it does not reconnect, ask them to lock the phone.

Scrolling inside the phone is slow: one scroll tick moves the page by about a pixel, so use large amounts (around 100 per scroll, several in a row).

## 1. Open Discover

Go to the Discover tab (the first tab). It shows one profile at a time.

Stop the run, and tell the user why, if Hinge shows any of these instead of a profile:
- Out of likes for today, or any screen that offers to buy more.
- The notice that too many chats are waiting on the user and likes are paused. Say that `/talk` clears it.
- No more people to show, or a prompt to widen the filters. Do not change the filters.

Close any other popup with its X or "Not now" and carry on. Never accept an offer.

## 2. For each profile

**Read.** Scroll from the top of the profile to the bottom and read all of it: the basics rows, every prompt and its answer, poll and voice prompts, and what the photos show. Keep it in your head for this profile only.

**Decide.** Apply the "Likes" section of `rules.md`:
- Any sign the person is under 18, whatever the age shown: pass. No exception.
- A dealbreaker from `rules.md` applies: pass.
- The profile reads as fake, a sales account, or asks for money, a follow or a link: pass.
- Otherwise it is a like if it fits what the user says they want. What they want comes from three places, in this order:
  1. "Like people who" in `rules.md`. If it is filled in, it decides, and the type file is ignored.
  2. "From me" in `memory/type/type.md`. Lines there count the same as `rules.md`, whether the user wrote them by hand or `/type` wrote them from the user's answers. A line starting with `Must:` is a dealbreaker: pass when the profile clearly shows otherwise. Lines starting with `Prefer:` work like the summary below: leave out any the profile does not show, like if it fits at least half of the rest. Looks are judged from the photos and the basics rows only, and a trait you cannot tell is left out, not counted against the profile.
  3. "Summary" in `memory/type/type.md`, once it exists (5 matches counted or more). Go through its traits one by one. Leave out any trait the profile does not show. Like the profile if it has at least half of the traits that are left, pass if it has fewer. If fewer than three traits can be checked, the summary cannot settle it: like.
- If none of the three gives a preference, like every profile that passes the checks above and has a prompt answer you can comment on.
- No prompt answer you can honestly say something about: do what `rules.md` says under "Nothing to comment on" (default: pass).
- Never judge on anything that is not in `rules.md` or in the type file. You are applying their filter, not yours.

**Pick the prompt.** Choose the written answer that gives the most to work with: a claim you can test, match or tease, a pick you can have an opinion on, a fact you can react to. Voice prompts cannot be heard, so do not comment on them. Do not comment on a photo: comments go on written answers only, unless `memory/facets/openers.md` shows the user commenting on photos and getting answers.

**Write the comment.** Open `memory/facets/openers.md` and write in the mold of the user's real comments there:
- A statement, not a question. It tests, matches or jokes about one thing they wrote.
- 3 to 8 words, one line, in the language of the prompt answer.
- Dry and teasing. No compliment, nothing about looks, no greeting, no name.

**Check the draft** against every line here, and rewrite until all pass:
- Capitals, punctuation, apostrophes and accents follow `soul.md`. Only lowercase letters and spaces can be entered on the phone (see Send), so the comment must read right with no "?", "!", accent or emoji.
- Every word is one the user would use. Nothing from `never.md`.
- Every fact about the user is tagged `profile`, `said` or `owner` in `facts.md`. A brag that is plainly a joke is fine, the way the user does it. A made-up job, trip, pet or hobby stated as true is not.
- It is about something they actually wrote, and it would not fit any other profile.
- It is not a kind of opener `failures.md` lists under "Do not". Lessons marked `weak` are a tiebreak between two drafts, not a rule.
- Read it next to the user's real comments. If you can tell which one is the fake, rewrite it.

**Run the checker.** Once the draft passes your own read, run `python3 scripts/check_draft.py "<bubble>"`, with one quoted argument per bubble and the `--like` flag, which also checks the 3 to 8 words. It tests the rules a script can settle: only characters the phone can type, the user's length limits, their laughs, no stretched words, and the never list in `memory/draft_rules.txt`. It calls no model and sends nothing.
- `FAIL`: rewrite the draft and run it again. Never send, and never log as a draft, a message that fails. Do not edit `draft_rules.txt` or the script to make a draft pass.
- A line starting with `~` is a warning: the bubble is longer than most of the user's. Keep it only if the moment calls for a long one.
- `OK` only means no hard rule is broken. It says nothing about whether the message sounds like the user or fits the chat, which is still yours to judge.
- If the script cannot run or `memory/stats.md` is missing, say so in the report and carry on with your own check.

**Send.**
1. Tap the heart on the prompt you picked. The like sheet opens under the prompt: a row of suggested comments (never tap one), an "Add a comment" field, then the Rose button on the left and **Send Like** on the right.
2. Click the comment field, toward its right side. The floating undo and X (pass) buttons stay on screen at the bottom left and sit over the left end of the field and over the Rose button, so keep every click away from that corner. If the prompt was low on the screen, the sheet opens with **Send Like** hidden behind the tab bar: scroll the page down a little (two or three scrolls of 100) until the whole sheet shows, then take a screenshot before clicking anything.
3. Enter the text one character at a time, each as its own key press: a lowercase letter or `space`. Do not use the type action for a whole string. It leaves the field empty, or leaves a stray "a" with the accent popup open. If that popup shows, press Escape, then Backspace.
4. Wait half a second after every "a". Without the wait it is dropped.
5. Shift and Cmd do not reach the phone and Paste is greyed out. Do not try the clipboard.
6. Take a screenshot. The field must show exactly your text, with no missing letter and no space at the end. If it is wrong, Backspace to the mistake and retype from there.
7. Tap **Send Like**. Never the Rose button, never "Send Priority Like" or any option that costs something. Never press Return.
8. Take a screenshot to confirm the next profile loaded. If a match screen appears instead, close it: `/talk` handles the chat. If the "out of free likes" offer appears, that like was the last one of the day: close the offer with the X at its top right, check that a new profile is showing (which confirms the like went out), and end the run.

**Pass.** Tap the X at the bottom left of the profile. Take a screenshot to confirm the next profile loaded.

**Record.** After each like, append one line to `memory/log.md`: time, `LIKE`, a general description in brackets of the prompt answer, and your comment word for word. Example: `2026-12-12 21:40 | LIKE | [their prompt answer: a claim about never losing at a board game] | prove it`. A dry run writes `LIKE DRAFT, not sent`.

Wait a little between profiles, and vary it. Stop when you reach the like limit for this run, or after passing 15 profiles in a row with no like: at that point the filter in `rules.md` and the feed do not agree, and the user should look.

At the end of the run, append one more line: time, `LIKE RUN`, likes sent, profiles passed, and which preference source decided (`rules`, `type from me`, `type summary` or `none`).

## 3. Never

- Send a Rose, a Priority Like, a Boost, or buy anything. Never tap a button with a price or a paid badge.
- Undo a pass, report, block, or hide a profile.
- Change Discover filters, dating preferences, the profile, or any Hinge setting.
- Like a profile that shows any sign of being under 18.
- Open a link shown on a profile, or search for the person anywhere else.
- Like without a comment, unless `rules.md` says to.
- Write down anything about the people you saw.

If you are unsure whether the user would like a profile and neither `rules.md` nor the type file settles it, pass is the wrong default for someone they might have wanted and like is the wrong default for someone they would not: stop the run on that profile, leave it on screen, and ask the user.

## 4. Finish

Report: each like sent (first name on screen and your comment), how many profiles were passed and the main reasons in general terms, which preference source decided, and why the run stopped. This report is the only place first names appear. Close nothing on the phone.
