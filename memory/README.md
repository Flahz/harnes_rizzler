# memory/

Everything here except this file is gitignored. It holds the model of how you text, with short quotes of your own messages, so it stays on your machine. Full conversations are only here while `/learn` is running.

| Path | Written by | What it is |
|---|---|---|
| `raw/` | `/learn` | Working data for one run: chats copied word for word, your profile, an index. Deleted at the end of the run, once `soul.md` is written |
| `stats.md` | `scripts/vocab_stats.py` | Counts: words, phrases, emoji, message lengths |
| `vocab.md` | `/learn` | Your vocabulary, with quotes |
| `facets/*.md` | `/soul` | Ten studies: voice, rhythm, language, humor, flirting, openers, conversation, closing, facts, never |
| `soul.md` | `/soul` | The short version the talker reads before every reply |
| `rules.md` | you | Your limits and preferences (copied from `templates/rules.md`) |
| `log.md` | `/talk` | Every message sent in your name, word for word, with a general description of what it answered. No names, nothing quoted from the other person |
| `handoff.md` | `/talk` | Chats waiting for you, identified by the date and time the chat started, with the reason. No names. Delete an entry to give the chat back to the talker |

You can edit any of these by hand. `soul.md`, `facets/facts.md`, and `rules.md` are the ones most worth correcting.
