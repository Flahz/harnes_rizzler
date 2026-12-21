---
name: type
description: Ask the user about their type (age, height, hair colour, skin colour, build, what they are looking for, interests) and save the answers under "From me" in memory/type/type.md, where /like reads them. Run it any time to set or change the type by hand instead of waiting for /talk to count matches.
argument-hint: "[show | reset | trait names to ask again, e.g. hair height]"
---

# /type

Goal: write down what the user goes for, in their own answers. `/talk` learns the type slowly by counting matches. This skill asks directly, so `/like` has something to go on from the first run.

It does not touch the phone and reads no profile. Everything it writes is the user's own preference, never a fact about another person. Read `AGENTS.md` in the repo root before starting. Its rules apply here.

## Arguments

- none: ask everything.
- trait names (`hair`, `height`, `age`, `skin`, `build`, `looking`, `does`, `language`, `tone`, `interests`): ask only those and keep the other saved answers.
- `show`: print the saved answers and the tallies summary, ask nothing, write nothing.
- `reset`: after the user confirms, remove the block this skill wrote. Lines the user wrote by hand stay.

## 0. Load

1. If `memory/type/` or `memory/type/type.md` is missing, create it from `templates/type.md`, and create `memory/type/seen.md` empty.
2. Read `memory/type/type.md`. Note the block between `<!-- /type start -->` and `<!-- /type end -->` under "From me" if there is one: those are the answers from the last run.
3. Read the "Likes" section of `memory/rules.md` if the file exists.

If there are saved answers, say what they are in two or three lines before asking, so the user knows what they are changing.

## 1. Ask

Use the AskUserQuestion tool, up to four questions per call, in the three rounds below. In Codex, or anywhere that tool is missing, ask the same questions as plain text, one round per message, listing the options under each question. Every question is `multiSelect: true` unless marked otherwise. The tool takes four options at most and always adds "Other" for free text, so the lists below are final: do not add options.

"No preference" is always the last option. If the user picks it along with other values, treat the answer as no preference.

**Round 1, looks**

| Trait | Question | Options |
|---|---|---|
| age | Which ages do you go for? Pick all four if it does not matter. | 18-20, 21-23, 24-26, 27+ |
| height | What height do you go for? | under 5'3, 5'3 to 5'6, 5'7 and up, No preference |
| hair | What hair colour do you go for? Type red or anything else under Other. | Blonde, Brown, Black, No preference |
| skin | What skin colour do you go for? | Light, Medium or tan, Dark, No preference |

**Round 2, the person**

| Trait | Question | Options |
|---|---|---|
| build | What build do you go for? | Slim, Athletic, Curvy, No preference |
| looking | What should they be looking for? | Long-term, Short-term, Figuring it out, No preference |
| does | Student or working? | Student, Works, No preference |
| language | Which language should their profile be in? | French, English, No preference |

**Round 3, the profile**

| Trait | Question | Options |
|---|---|---|
| tone | What kind of prompt answers do you like? | Jokes and teasing, Sincere, List of interests, No preference |
| interests | Which interests pull you in? Type others under Other. | Sports or fitness, Music or going out, Travel or outdoors, Books, art or shows |
| strict (single choice) | How strict should /like be with these? | Preferences: like when at least half fit (Recommended), Looks are musts, Everything is a must |
| words (single choice) | Anything else about your type, in your own words? Type it under Other. | Nothing to add, Yes (type it under Other) |

Rules for the answers:
- Age never goes under 18. If the user types a lower age, do not save it, and say why.
- Take a typed "Other" answer as written. Do not tidy it, and do not guess a value the user did not give.
- If the user skips a question or the tool is not available, ask the same questions as plain text, one round per message.
- Do not comment on the answers or steer them. It is their type.

## 2. Write

Write only inside "From me" in `memory/type/type.md`, and only the block between the two markers. Replace the old block whole, or add it at the end of "From me" if there is none. Never change a line the user wrote by hand above or below it, and never touch "Matches counted", "Summary" or "Tallies": those belong to `/talk`.

When only some traits were asked again, keep the saved lines for the others.

```
<!-- /type start -->
Asked by /type on 2026-12-20.
- Must: age 21-23 or 24-26
- Prefer: height 5'3 to 5'6
- Prefer: hair brown or black
- Prefer: skin medium or tan
- Prefer: interests music or going out, travel or outdoors
- In my words: <what they typed, word for word>
<!-- /type end -->
```

- One line per trait that has a preference. A trait answered "No preference" gets no line.
- `Must` or `Prefer` comes from the "strict" answer: "Preferences" makes every line `Prefer`; "Looks are musts" makes age, height, hair, skin and build `Must` and the rest `Prefer`; "Everything is a must" makes every line `Must`. If the user typed their own rule under Other, follow it and add it as an "In my words" line.
- Use today's date.
- Nothing else goes in the block: no names, no examples of real people, nothing about a match. If the user's free text names or describes a specific person, leave that part out and tell them.

## 3. Finish

Show the block as saved, then say in a line or two how it will be used:
- `/like` treats `Must` lines as dealbreakers when a profile clearly shows otherwise, and likes a profile that fits at least half of the `Prefer` lines it can check.
- Looks are judged from the photos and the basics rows only. A trait a profile does not show is left out, not counted against it.
- If "Like people who" in `memory/rules.md` is filled in, say so plainly: it wins over this file, so these answers are ignored until that line is emptied. Do not edit `rules.md` yourself. Ask first.
- The tallies `/talk` keeps are separate and untouched. They show who the user actually matches with, which may differ from what they said here.

## Never

- Write anything about a real person, a match or a profile.
- Change the tallies, the summary, `seen.md`, or `rules.md`.
- Open the phone, Hinge, or any Hinge setting. Discover filters are the user's to change.
- Save an age under 18.
