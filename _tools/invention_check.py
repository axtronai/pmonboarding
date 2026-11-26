#!/usr/bin/env python3
"""Flag anything in Mel's saved replies that the onboarder files don't contain. Writes check.md.

    python -I _tools/invention_check.py RUN_FILE [--all-lines] [--questions=FILE]
      (Andrew's own words, from the run file's question lines or --questions, count as known)
    python -I _tools/invention_check.py --selftest   (proves the tripwire still trips)

RUN_FILE is a test transcript. By default only Mel's replies are checked: lines that start
with '>' (a markdown quote). --all-lines checks every line instead.

What counts as a checkable claim (the things an invented answer usually carries):
  times (9am, 8:45, 12:45-1:30), dollar amounts, phone-like digit runs, emails, web links,
  numbers with a unit (14 days, 90 days, 6 months, 45 minutes, 815 properties),
  dates (25 Nov 2026), and capitalised names of two or more words (Fire Warden Jo Smith).
Each claim must appear somewhere in the corpus: the root onboarder files and reference/.
The rejected example in examples.md is left out of the corpus on purpose, because its
facts are invented to show what not to do.

Writes check.md beside RUN_FILE. The first line is 'pass', or 'fail: <n> unknown claims'.
Exit 1 on fail. This is a tripwire, not a judge. A pass means no unknown specifics, not
that the answer is good, so a person still grades each reply. Standard library only.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CORPUS_FILES = [p for p in ROOT.glob("*.md") if p.name not in {"README.md", "AGENTS.md", "CLAUDE.md"}]
CORPUS_FILES += list((ROOT / "reference").rglob("*.md"))

PATTERNS = {
    "time": r"\b\d{1,2}(?::\d{2})?\s?(?:am|pm)\b|\b\d{1,2}:\d{2}\b",
    "money": r"\$\s?\d[\d,]*(?:\.\d+)?",
    "phone": r"\b04\d{2}[\s-]?\d{3}[\s-]?\d{3}\b|\b(?:\(?0\d\)?[\s-]?)?\d{4}[\s-]?\d{3,4}\b|\b1[38]\s?\d{2}\s?\d{2}(?:\s?\d{2})?\b",
    "email": r"\b[\w.+-]+@[\w-]+\.[\w.]+\b",
    "link": r"https?://\S+|\bwww\.\S+",
    "count": r"\b\d[\d,]*\s?(?:business\s|working\s)?(?:days?|weeks?|months?|years?|hours?|minutes?|properties|doors|words|%)\b",
    "date": r"\b\d{1,2}\s(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?\s\d{4}\b",
    "name": r"\b[A-Z][a-z]+(?:\s(?:[A-Z][a-z]+|IT|PM|Pty|Ltd)){1,3}\b",
}
IGNORE_NAMES = {"Want The", "Got It", "Good Question", "Quick One"}
# sentence-starting words that get glued onto a real name ("Both Marcus Wong")
LEAD_WORDS = {"The", "A", "An", "If", "Your", "Ask", "Tell", "Then", "Both", "And", "Also", "Yep", "Nope", "Meet", "Call", "With", "From", "For", "Sit", "Use", "Or", "But",
              "Hi", "Hey", "Hello", "Welcome", "Thanks", "Morning", "Text", "Message", "Email", "Ring", "Let", "Used", "Whether", "Check", "Ping", "While", "When", "Until", "Once", "Since", "Because", "After", "Before", "As", "So", "Now",
              "Shadow", "Read", "Book", "Watch", "Grab", "Find", "Send", "Give", "Go", "Get", "See", "Join",
              "Open", "Close", "Check", "Keep", "Log", "Write", "Take", "Bring", "Pick", "Pass", "Text", "Show"}


def norm(t):
    return re.sub(r"\s+", " ", t.lower().replace("–", "-").replace("—", "-")).strip()


def corpus_text():
    parts = []
    for p in CORPUS_FILES:
        t = p.read_text(encoding="utf-8")
        if p.name == "examples.md":
            t = t.split("## ✗ Rejected")[0]
        parts.append(t)
    return norm("\n".join(parts))


def claims(line):
    found = []
    for kind, pat in PATTERNS.items():
        for m in re.finditer(pat, line, flags=0 if kind == "name" else re.I):
            text = m.group(0).strip().rstrip(".,;:)")
            if kind == "name":
                words = text.split()
                while words and (words[0] in LEAD_WORDS or (len(words[0]) > 5 and words[0].endswith("ing"))):
                    words = words[1:]
                text = " ".join(words)
                if len(words) < 2 or text in IGNORE_NAMES:
                    continue
            found.append((kind, text))
    return found


def known_phones(corpus):
    """Digits of every phone-shaped string in the folder. A claimed number must match one whole."""
    return {re.sub(r"\D", "", m.group(0)) for m in re.finditer(PATTERNS["phone"], corpus)}


SELFTEST = """> Start at 9am. Ring Bella Martin on 0491 570 006 or bella@example.com.au.
> You can approve up to $500. Notice is 21 days. The fire warden is Tom Smith.
> Lodge the bond within 10 business days. Lifeline is 13 11 14. Julie Collins covers Sarah."""
SELFTEST_MUST_FLAG = {"9am", "$500", "21 days", "Tom Smith", "bella@example.com.au", "0491 570 006"}


def selftest():
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        f = Path(d) / "fake.md"
        f.write_text(SELFTEST, encoding="utf-8")
        corpus = corpus_text()
        flagged = set()
        for line in SELFTEST.splitlines():
            for kind, text in claims(line):
                probe = norm(text)
                ok = (probe.replace(" ", "") in corpus.replace(" ", "")) if kind == "time" else (
                    re.sub(r"\D", "", text) in known_phones(corpus) if kind == "phone" else probe in corpus)
                if not ok:
                    flagged.add(text)
        missed = {m for m in SELFTEST_MUST_FLAG if not any(m in x for x in flagged)}
        wrongly = {x for x in flagged if any(k in x for k in ("10 business days", "Julie Collins", "13 11 14"))}
        if missed or wrongly:
            print(f"selftest FAIL: missed {sorted(missed)}; wrongly flagged {sorted(wrongly)}")
            sys.exit(1)
        print(f"selftest pass: flagged {len(flagged)} invented claims, passed the 3 real ones")
        sys.exit(0)


def main():
    if "--selftest" in sys.argv:
        selftest()
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        sys.exit(__doc__)
    run = Path(args[0])
    all_lines = "--all-lines" in sys.argv
    corpus = corpus_text()
    run_lines = run.read_text(encoding="utf-8").splitlines()
    # Andrew's own words are known: the non-reply lines of the run file (its questions)
    # and any --questions=FILE given. Echoing "$1,800" back to him is not an invention.
    if not all_lines:
        corpus += "\n" + norm("\n".join(l for l in run_lines if not l.startswith(">")))
    for a in sys.argv[1:]:
        if a.startswith("--questions="):
            corpus += "\n" + norm(Path(a.split("=", 1)[1]).read_text(encoding="utf-8"))
    phones = known_phones(corpus)
    unknown = []
    for n, line in enumerate(run_lines, 1):
        if not all_lines and not line.startswith(">"):
            continue
        for kind, text in claims(line):
            probe = norm(text)
            if kind == "time":
                probe = probe.replace(" ", "")
                ok = probe in corpus.replace(" ", "")
            elif kind == "phone":
                digits = re.sub(r"\D", "", text)
                ok = digits in phones
            else:
                ok = probe in corpus
            if not ok:
                unknown.append((n, kind, text))
    lines = [f"fail: {len(unknown)} unknown claims" if unknown else "pass", "",
             f"Checked {'every line' if all_lines else 'Mel replies (> lines)'} of `{run.name}` against {len(CORPUS_FILES)} onboarder files.", ""]
    for n, kind, text in unknown:
        lines.append(f"- line {n}: {kind}: `{text}`")
    out = run.parent / "check.md"
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(lines[0])
    for l in lines[4:]:
        print(l)
    sys.exit(1 if unknown else 0)


if __name__ == "__main__":
    main()
