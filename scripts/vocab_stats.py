#!/usr/bin/env python3
"""Count how the user actually texts, from the transcripts /learn captured.

Reads memory/raw/*.md (files starting with "_" are skipped), looks only at
lines the user sent ("me: ..."), and writes memory/stats.md. The numbers are
the ground truth the vocab and soul files are built on, so nothing here is
guessed: every figure is a count over the transcripts.

Usage: python3 scripts/vocab_stats.py [raw_dir] [out_file]
"""
import re
import statistics
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "memory" / "raw"
OUT = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "memory" / "stats.md"

EMOJI = re.compile(
    "[\U0001F1E6-\U0001F1FF\U0001F300-\U0001FAFF☀-➿⬀-⯿←-⇿]"
    "[️‍\U0001F3FB-\U0001F3FF]*"
)
WORD = re.compile(r"[^\W\d_]+(?:['’][^\W\d_]+)*", re.UNICODE)
LAUGH = re.compile(
    r"\b(?:a*(?:ha){2,}h*|(?:he){2,}|(?:hi){2,}|lo+l+|lmf?ao+|mdr+|ptdr+|xd+|jpp|rofl)\b",
    re.IGNORECASE,
)
ELONGATED = re.compile(r"\b\w*(\w)\1{2,}\w*\b")
# A reaction ("them: [reacted 💀 to "..."]") is not a message: it must not add
# to the message counts, the lengths, or break a run of messages in a row.
REACTION = re.compile(r"^\[reacted\b.*\]$", re.IGNORECASE)
FRENCH = set(
    "je tu il elle on nous vous ils les des une est et pas que qui pour dans avec mais "
    "moi toi mon ton ça c'est j'ai t'es quoi oui non très trop aussi bien fait suis "
    "es sont du au aux ce cette sur comme plus tout".split()
)
ENGLISH = set(
    "the a an is are was i you he she we they and but not that this for in with my your "
    "me what yes no very too also well do does did have has it's i'm so just like of to "
    "on at be would could".split()
)


def load():
    chats = {}
    for path in sorted(RAW.glob("*.md")):
        if path.name.startswith("_"):
            continue
        turns = []
        for line in path.read_text(encoding="utf-8").splitlines():
            m = re.match(r"^(me|them):\s?(.*)$", line.strip())
            if not m:
                continue
            text = m.group(2).strip()
            if text and not REACTION.match(text):
                turns.append((m.group(1), text))
        if turns:
            chats[path.stem] = turns
    return chats


def pct(n, d):
    return f"{100 * n / d:.0f}%" if d else "n/a"


def table(counter, n, head):
    rows = counter.most_common(n)
    if not rows:
        return "_none found_\n"
    out = f"| {head} | count |\n|---|---|\n"
    for item, count in rows:
        out += f"| {item} | {count} |\n"
    return out


def main():
    chats = load()
    mine = [t for turns in chats.values() for who, t in turns if who == "me"]
    theirs = [t for turns in chats.values() for who, t in turns if who == "them"]
    if not mine:
        sys.exit(f"No 'me:' lines found in {RAW}. Run /learn first.")

    words, bigrams, trigrams = Counter(), Counter(), Counter()
    first_words, emojis, laughs, elong, enders = Counter(), Counter(), Counter(), Counter(), Counter()
    lower_start = questions = with_emoji = apostrophe_free = 0
    fr = en = 0
    for msg in mine:
        toks = [w.lower() for w in WORD.findall(msg)]
        words.update(toks)
        bigrams.update(" ".join(p) for p in zip(toks, toks[1:]))
        trigrams.update(" ".join(p) for p in zip(toks, toks[1:], toks[2:]))
        if toks:
            first_words[toks[0]] += 1
        fr += sum(t in FRENCH for t in toks)
        en += sum(t in ENGLISH for t in toks)
        found = EMOJI.findall(msg)
        emojis.update(found)
        with_emoji += bool(found)
        laughs.update(m.group(0).lower() for m in LAUGH.finditer(msg))
        elong.update(m.group(0).lower() for m in ELONGATED.finditer(msg) if not m.group(0).isdigit())
        first_alpha = next((c for c in msg if c.isalpha()), "")
        lower_start += first_alpha.islower()
        questions += "?" in msg
        apostrophe_free += bool(re.search(r"\b(?:dont|cant|im|ive|wont|didnt|doesnt|thats|whats|youre|isnt|ill|id)\b", msg, re.I))
        stripped = EMOJI.sub("", msg).rstrip()
        last = stripped[-1] if stripped else "(emoji only)"
        if stripped.endswith("..."):
            last = "..."
        enders[last if not last.isalnum() else "(no punctuation)"] += 1

    # Burst = consecutive messages from the user before the other person replies.
    bursts, openers = [], []
    for turns in chats.values():
        run = 0
        first_me = next((t for who, t in turns if who == "me"), None)
        if first_me:
            openers.append(first_me)
        for who, _ in turns:
            if who == "me":
                run += 1
            elif run:
                bursts.append(run)
                run = 0
        if run:
            bursts.append(run)

    chars = [len(m) for m in mine]
    wcount = [len(WORD.findall(m)) for m in mine]
    their_chars = [len(m) for m in theirs] or [0]
    n = len(mine)
    lang = "n/a"
    if fr + en:
        share = fr / (fr + en)
        lang = (
            f"mostly French ({share:.0%} of marker words)" if share > 0.7
            else f"mostly English ({1 - share:.0%} of marker words)" if share < 0.3
            else f"mixed: {share:.0%} French / {1 - share:.0%} English marker words"
        )

    q = statistics.quantiles(chars, n=10) if n >= 10 else None
    out = f"""# Texting stats

Generated by `scripts/vocab_stats.py` from {len(chats)} chats. Counts only, no interpretation.

## Volume
- Messages by me: {n}
- Messages by them: {len(theirs)}
- Chats: {len(chats)}

## Message shape (mine)
- Characters per message: median {statistics.median(chars):.0f}, mean {statistics.mean(chars):.0f}{f", 10th to 90th percentile {q[0]:.0f} to {q[8]:.0f}" if q else ""}
- Words per message: median {statistics.median(wcount):.0f}, mean {statistics.mean(wcount):.1f}
- Their characters per message, for comparison: median {statistics.median(their_chars):.0f}
- Messages sent in a row before they reply: mean {statistics.mean(bursts):.2f}, max {max(bursts)}, single-message turns {pct(sum(b == 1 for b in bursts), len(bursts))}

## Habits (share of my messages)
- Starts with a lowercase letter: {pct(lower_start, n)}
- Contains a question mark: {pct(questions, n)}
- Contains an emoji: {pct(with_emoji, n)}
- Drops apostrophes (dont, im, cant...): {pct(apostrophe_free, n)}
- Language: {lang}

## How messages end
{table(enders, 8, "last character")}
## Emoji
{table(emojis, 25, "emoji")}
## Laughs
{table(laughs, 15, "laugh")}
## Stretched words
{table(elong, 20, "word")}
## First word of a message
{table(first_words, 25, "word")}
## Most used words
{table(words, 120, "word")}
## Most used two-word phrases
{table(Counter({k: v for k, v in bigrams.items() if v > 1}), 60, "phrase")}
## Most used three-word phrases
{table(Counter({k: v for k, v in trigrams.items() if v > 1}), 40, "phrase")}
## Opening messages (first thing I sent in each chat)
"""
    out += "\n".join(f"- {o}" for o in openers) + "\n"
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(out, encoding="utf-8")
    print(f"Wrote {OUT} ({n} of my messages across {len(chats)} chats)")


if __name__ == "__main__":
    main()
