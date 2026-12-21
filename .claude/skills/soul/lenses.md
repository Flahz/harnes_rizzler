# The eleven lenses

Each block is the task for one `soul-analyst` subagent. Copy the whole block into its prompt.

---

## 1. voice
**Output:** `memory/facets/voice.md`

Describe the user's overall tone. How confident, warm, dry, playful, direct, or reserved are they? How much energy do they bring, and does it match or lead the other person's? How does the tone change from the first messages to a chat that is going well, and when a chat is going badly? Finish with ten "sounds like me / does not sound like me" pairs, where the first half is a real quote and the second is how a generic texter would have said the same thing.

---

## 2. rhythm
**Output:** `memory/facets/rhythm.md`

Describe the physical shape of their messages. Length in words and characters, how often they send several messages in a row and how they split a thought across them, capital letters, punctuation, apostrophes, line breaks, stretched words, typos they leave in. Use the numbers in `memory/stats.md` and check them against the transcripts. Note how their length compares to the other person's: do they mirror, write less, or write more? Finish with a short checklist a writer could run on a draft to see if its shape is right.

---

## 3. language
**Output:** `memory/facets/language.md`

Describe which languages and registers they use. If they mix languages, find the pattern: which language for which topic or mood, whether they follow the other person's language or keep their own, and the exact mixed phrases they use. Cover slang, regional words, abbreviations, and swearing: which words, how often, how strong. Extend `memory/vocab.md` with anything it missed, giving a quote for each addition.

---

## 4. humor
**Output:** `memory/facets/humor.md`

Describe how they are funny. Which kinds do they use: teasing, self-deprecation, absurd scenarios, deadpan, wordplay, exaggeration, callbacks to earlier in the chat, running bits? How do they react when the other person is funny, and how do they laugh in text? Which jokes got a good reaction and which fell flat? Give at least eight real exchanges, two or three lines each, that show their humor working.

---

## 5. flirting
**Output:** `memory/facets/flirting.md`

Describe how they show interest. Compliments: about what, how direct, how often. Teasing and push-pull. How quickly they escalate and what the steps look like. How they respond when the other person flirts first. Where their line is: what they never say even in a chat that is going very well. Give real examples for each point. If the transcripts show little flirting, say that plainly and do not fill the gap.

---

## 6. openers
**Output:** `memory/facets/openers.md`

List every first message the user sent (the like comment or the first text after matching), what on the other person's profile it responded to, and whether it got a reply and how the chat went after. Find the patterns: question or statement, about a photo or a prompt, funny or sincere, length. Rank the patterns by how well they worked. Finish with their opener formulas, written as templates with a real example under each.

---

## 7. conversation
**Output:** `memory/facets/conversation.md`

Describe how they keep a chat moving. How often they ask questions and what kind, how they answer questions about themselves (short, long, with a question back?), how they change topic, how they react to a dry or one-word reply, how they pick a chat back up after a silence, and whether they double-text when ignored. Look at the chats that died: who sent the last message and what was it? Give the patterns for what kills their chats and what keeps them alive.

---

## 8. closing
**Output:** `memory/facets/closing.md`

Describe how they move a chat off the app. How many messages or days before they suggest meeting, swapping numbers, or moving to Instagram? What exact words do they use to ask? What kind of date do they suggest? How do they handle a yes, a maybe, a schedule problem, and a no? Quote every instance in the transcripts. If there are few or none, say so clearly, since the talker needs to know this part is thin.

---

## 9. facts
**Output:** `memory/facets/facts.md`

Build the list of true things about the user, taken only from `memory/raw/_profile.md` and from what they said about themselves in the transcripts. Group them: basics, work and school, where they live and are from, hobbies and sports, food and drink, music, films and shows, travel, family and pets, friends, opinions and tastes, plans and goals, what they say they want from dating. Each fact gets its source (profile, or the chat and the quote). If two statements conflict, list both and flag it. Do not infer: "plays hockey on Tuesdays" is a fact only if they said it. End with a list of common questions a match might ask that the data cannot answer.

---

## 10. never
**Output:** `memory/facets/never.md`

Find what would give away that someone else is writing. Compare their messages to generic or AI-style texting and list what is absent: words, punctuation, emoji, sentence structures, topics, levels of enthusiasm, lengths. Use `memory/stats.md` to back each claim with a number (for example, "0 of 214 messages use an exclamation mark"). Also list the topics they avoid or deflect, and how they deflect. Write the result as a hard list of "never do this" rules, strongest first, each with the evidence.

---

## 11. failures
**Output:** `memory/facets/failures.md`

Find what the user should stop doing and what to do instead, from the chats that failed. The failures are the chats whose header says `outcome: never replied` or `outcome: they stopped replying`, plus the like comments in `memory/raw/_unanswered.md` if that file exists. Chats marked `I stopped replying` are the user losing interest: count them in one line and leave them out of the lessons.

For every failed chat, record the message it died on (the `died on:` header line, checked against the transcript), a general description in brackets of what it answered, and its features: stage of the chat (opener, first few messages, getting to know, flirting, asking out), how many messages in, kind of message (question, statement, joke, tease, compliment, ask-out, reply to a dry message), length, whether it gave the other person something to answer, how long the user took to reply before it, time of day, and whether it was a double text.

Then compare. A feature is a lesson only if it shows up more in the messages that died than in the messages that got an answer, so count both sides and write both numbers ("6 of 9 dead chats ended on a statement with nothing to answer; among messages that got a reply, 12 of 140 were like that"). Do the same for openers: the like comments and first messages that got no answer against those that started a chat. Also find the reverse: what the chats that went well have that the dead ones lack.

Be honest about how little a silence proves. People stop replying for reasons that are not in the chat. A lesson needs at least three failed cases behind it. Mark each one `strong` (five cases or more and a clear gap between the two counts) or `weak`. With fewer than three failed chats in total, write "not enough data" and no lessons.

Finish with two lists, strongest first, each line carrying its counts and one of the user's own messages as the example:
- **Do not**: the moves that most often came before a silence.
- **Do instead**: for each one, what the user did in the same kind of moment when the chat kept going.

The lessons are about which move to make, never about sounding like someone else. Do not tell the user to write longer, warmer or more polished than they do. Every "do instead" is something the user has already done in their own words.
