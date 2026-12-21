#!/usr/bin/env python3
"""Check a drafted Hinge message against the hard rules, before it is sent.

No model is called: these are the rules a plain test can settle, so the
writer does not have to be trusted on them. Whether a message sounds like the
user is still the writer's job.

  python3 scripts/check_draft.py "ca va super et toi"
  python3 scripts/check_draft.py "first bubble" "second bubble"
  python3 scripts/check_draft.py --like "you think im afraid"

Each argument is one bubble. Exit code 0 if every bubble passes, 1 if any
fails, 2 if the memory files are missing.

Rules come from three places:
- The phone: only lowercase letters and spaces can be typed through iPhone
  Mirroring (see the talk skill, "Send").
- memory/stats.md: the user's own laughs, stretched words and length range.
- memory/draft_rules.txt: words and phrases the user never says, and length
  ceilings. /soul writes it from facets/never.md; the user can edit it.
"""
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATS = ROOT / "memory" / "stats.md"
RULES = ROOT / "memory" / "draft_rules.txt"

# Same laugh pattern as vocab_stats.py, so "a laugh" means the same thing here.
LAUGH = re.compile(
    r"\b(?:a*(?:ha){2,}h*|(?:he){2,}|(?:hi){2,}|lo+l+|lmf?ao+|mdr+|ptdr+|xd+|jpp|rofl)\b",
    re.IGNORECASE,
)
STRETCHED = re.compile(r"\b\w*(\w)\1{2,}\w*\b")
LIKE_WORDS = (3, 8)  # the like skill: "3 to 8 words, one line"


def plain(text):
    """Lowercase, accents removed, so "Désolé" matches the rule "desole"."""
    text = unicodedata.normalize("NFKD", text.lower())
    return "".join(c for c in text if not unicodedata.combining(c))


def section(text, title):
    m = re.search(rf"^## {re.escape(title)}\n(.*?)(?=^## |\Z)", text, re.S | re.M)
    return m.group(1) if m else ""


def load_stats():
    text = STATS.read_text(encoding="utf-8")
    stats = {"laughs": set(), "no_stretch": False, "p90": None}
    m = re.search(r"10th to 90th percentile (\d+) to (\d+)", text)
    if m:
        stats["p90"] = int(m.group(2))
    for row in re.findall(r"^\| (.+?) \| \d+ \|$", section(text, "Laughs"), re.M):
        stats["laughs"].add(row.strip().lower())
    stats["no_stretch"] = "_none found_" in section(text, "Stretched words")
    return stats


def load_rules():
    rules = {"banned": [], "max-words": None, "max-chars": None}
    if not RULES.exists():
        return rules
    for line in RULES.read_text(encoding="utf-8").splitlines():
        line = line.split("#", 1)[0].strip()
        if not line:
            continue
        m = re.match(r"^(max-words|max-chars)\s*:\s*(\d+)$", line)
        if m:
            rules[m.group(1)] = int(m.group(2))
        else:
            rules["banned"].append(plain(line))
    return rules


def check(msg, stats, rules, like):
    fails, warns = [], []
    words = msg.split()

    if not msg.strip():
        return ["empty message"], []

    bad = sorted({c for c in msg if not ("a" <= c <= "z" or c == " ")})
    if bad:
        shown = " ".join("(line break)" if c == "\n" else c for c in bad)
        fails.append(f"cannot be typed on the phone, only a-z and space work: {shown}")
    if msg != msg.strip():
        fails.append("starts or ends with a space")
    if "  " in msg:
        fails.append("two spaces in a row")

    flat = plain(msg)
    for phrase in rules["banned"]:
        if re.search(rf"(?<!\w){re.escape(phrase)}(?!\w)", flat):
            fails.append(f'"{phrase}" is on the never list (memory/draft_rules.txt)')

    for m in LAUGH.finditer(flat):
        if m.group(0) not in stats["laughs"]:
            own = ", ".join(sorted(stats["laughs"])) or "none"
            fails.append(f'"{m.group(0)}" is not a laugh the user types (theirs: {own})')

    if stats["no_stretch"]:
        for m in STRETCHED.finditer(flat):
            if m.group(0) not in stats["laughs"] and not m.group(0).isdigit():
                fails.append(f'"{m.group(0)}" is a stretched word, the user never stretches')

    if rules["max-words"] and len(words) > rules["max-words"]:
        fails.append(f"{len(words)} words, the limit is {rules['max-words']}")
    if rules["max-chars"] and len(msg) > rules["max-chars"]:
        fails.append(f"{len(msg)} characters, the limit is {rules['max-chars']}")
    if like and not LIKE_WORDS[0] <= len(words) <= LIKE_WORDS[1]:
        fails.append(f"{len(words)} words, a like comment is {LIKE_WORDS[0]} to {LIKE_WORDS[1]}")

    if stats["p90"] and len(msg) > stats["p90"]:
        warns.append(f"{len(msg)} characters, longer than 9 in 10 of the user's messages ({stats['p90']})")
    return fails, warns


def main():
    args = sys.argv[1:]
    like = "--like" in args
    drafts = [a for a in args if a != "--like"]
    if not drafts:
        sys.exit(__doc__.strip())
    if not STATS.exists():
        print(f"{STATS} is missing. Run /learn first.", file=sys.stderr)
        sys.exit(2)

    stats, rules = load_stats(), load_rules()
    if not RULES.exists():
        print(f"note: {RULES.name} is missing, so no never list was checked. /soul writes it.")

    failed = False
    for msg in drafts:
        fails, warns = check(msg, stats, rules, like)
        failed = failed or bool(fails)
        words = len(msg.split())
        print(f'{"FAIL" if fails else "OK  "}  "{msg}" ({len(msg)} characters, {words} words)')
        for f in fails:
            print(f"  - {f}")
        for w in warns:
            print(f"  ~ {w}")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
