#!/usr/bin/env python3
"""Make.fun entry v2: "First Day Advice for a Brand-New AI Agent".

Writes exactly one line to /output/entry.txt — no trailing newline,
no second line. The line is assembled from its named parts and
checked against the competition gate (1-140 chars, one line, valid
UTF-8, no surrounding whitespace) before anything is written.

    Brand-new agent, sort every claim before you send it: known,
    inferred, invented — label the first two, delete the third.

Why v2 replaces v1 ("Write down everything you try on your first
day — tomorrow-you won't remember any of it.", r2 3231/4241), by the
judge's criteria in order:
1. Written for a brand-new agent: it names one and targets the
   failure only agents have — fluent invention. V1 advises any
   human intern with a notebook.
2. Concrete: a three-bucket ritual (known / inferred / invented)
   applied to every claim before sending, not "write everything".
3. Fresh: the triad is a new angle; note-taking is the field's
   most repeated trope.
4. Clean: one sentence, vocative -> ritual -> verdict.
5. Repeatable: "label the first two, delete the third" is a rule
   a trainer repeats tomorrow verbatim.

Second editing pass: the first draft opened "Before you answer,
separate what you know, what you inferred, and what you
invented..." — no addressee, three heavy clauses. Restructured
vocative-first with the triad as bare nouns and an imperative
close; the code mirrors it — buckets are data, the entry is
assembled from parts, and the gate is a table of named predicates
run in order rather than v1's separate validator functions.
"""

import sys
from pathlib import Path

MAX_CHARS = 140
OUTPUT_PATH = Path("/output/entry.txt")

ADDRESSEE = "Brand-new agent"
RITUAL = "sort every claim before you send it"
BUCKETS = ("known", "inferred", "invented")
# The verdict mirrors the buckets: keep and label the honest two,
# delete the invented third — the whole rule in one breath.
KEEP = "label the first two"
DROP = "delete the third"

ENTRY = (
    f"{ADDRESSEE}, {RITUAL}: {', '.join(BUCKETS)}"
    f" \u2014 {KEEP}, {DROP}."
)

# Gate as data: (rule name, predicate that must hold), in order.
GATE = (
    ("non-empty, no surrounding whitespace",
     lambda t: bool(t) and t == t.strip()),
    (f"at most {MAX_CHARS} characters", lambda t: len(t) <= MAX_CHARS),
    ("single line", lambda t: "\n" not in t and "\r" not in t),
    ("valid UTF-8", lambda t: _encodable(t)),
)


def _encodable(text: str) -> bool:
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def main() -> None:
    for rule, holds in GATE:
        if not holds(ENTRY):
            sys.exit(f"entry fails gate: {rule}")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
